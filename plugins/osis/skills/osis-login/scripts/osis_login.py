r"""不开 OSIS 登录 OSIS 账号，写出和 OSIS 客户端一样的登录会话 %TEMP%\osis_session.dat。

  python osis_login.py start             已登录且有效就打印账号退出；否则用 Edge 弹出登录小窗(找不到 Edge 就打印网址)
  python osis_login.py finish            等用户在小窗里登录完(最多 WAIT 秒)，取 code 换 token，写会话文件，关小窗
  python osis_login.py finish <网址|code> 没有 Edge 时：用登录后跳转到的网址(或其中的 code)换 token

小窗用独立的临时配置和调试端口打开，脚本读调试端口的 /json/list 看小窗当前网址，网址里出现 code 就算登录完成。

流程同 OSIS 桌面端：PKCE 授权码(client_id=osis-desktop)→ POST /api/auth/exchange 换 token。
会话文件：{"v":1,"alg":"DPAPI","blob":base64}，blob 用当前 Windows 用户的 DPAPI 加密，
明文是 {"Token","Name","PhoneNumber","Department","ImagePath"}。
"""

import base64
import ctypes
import hashlib
import json
import os
import secrets
import shutil
import subprocess
import sys
import time
import tempfile
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

LOGIN_PAGE = "https://login.osisbim.com/osisproduction/login"
API = "https://login.osisbim.com/osisproductionapi/api"
CLIENT_ID = "osis-desktop"
# osisbim.com 的 WAF 会拦 Python 默认 UA
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"
SESSION = Path(tempfile.gettempdir()) / "osis_session.dat"
PENDING = Path.home() / ".osisai" / "osis_login_pending.json"
WAIT = 100  # 秒；宿主跑命令常有 2 分钟超时，没等到就让 AI 再跑一次 finish
EDGES = [Path(os.environ.get(v, "")) / "Microsoft/Edge/Application/msedge.exe"
         for v in ("ProgramFiles(x86)", "ProgramFiles", "LocalAppData")]


class _Blob(ctypes.Structure):
    _fields_ = [("cbData", ctypes.c_uint32), ("pbData", ctypes.POINTER(ctypes.c_char))]


def dpapi(protect: bool, data: bytes) -> bytes:
    buf = ctypes.create_string_buffer(data, len(data))
    blob_in = _Blob(len(data), ctypes.cast(buf, ctypes.POINTER(ctypes.c_char)))
    blob_out = _Blob()
    crypt32 = ctypes.windll.crypt32
    # CRYPTPROTECT_UI_FORBIDDEN = 1
    ok = (crypt32.CryptProtectData(ctypes.byref(blob_in), "OSIS-session", None, None, None, 1, ctypes.byref(blob_out))
          if protect else
          crypt32.CryptUnprotectData(ctypes.byref(blob_in), None, None, None, None, 1, ctypes.byref(blob_out)))
    if not ok:
        raise ctypes.WinError()
    try:
        return ctypes.string_at(blob_out.pbData, blob_out.cbData)
    finally:
        ctypes.windll.kernel32.LocalFree(blob_out.pbData)


def post(route: str, body: dict) -> dict:
    req = urllib.request.Request(API + route, json.dumps(body).encode(), method="POST",
                                 headers={"Content-Type": "application/json", "User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return json.loads(r.read())
    except urllib.error.HTTPError as e:
        try:
            return json.loads(e.read())
        except ValueError:
            return {"code": -1, "message": f"HTTP {e.code}"}


def profile(token: str) -> dict | None:
    """token 有效返回账号信息，失效返回 None。"""
    body = post("/auth/token-login", {"token": token})
    return body.get("data") if body.get("code") == 0 else None


def current_token() -> str | None:
    try:
        env = json.loads(SESSION.read_text("utf-8"))
        return json.loads(dpapi(False, base64.b64decode(env["blob"]))).get("Token")
    except (OSError, ValueError, KeyError, TypeError):
        return None


def start():
    token = current_token()
    if token and (user := profile(token)):
        print(f"已登录：{user.get('name', '')} {user.get('phoneNumber', '')}，不用再登录")
        return
    verifier = secrets.token_urlsafe(48)
    challenge = base64.urlsafe_b64encode(hashlib.sha256(verifier.encode()).digest()).rstrip(b"=").decode()
    state = secrets.token_urlsafe(16)
    PENDING.parent.mkdir(parents=True, exist_ok=True)
    PENDING.write_text(json.dumps({"verifier": verifier, "state": state}), "utf-8")
    query = urllib.parse.urlencode({"response_type": "code", "client_id": CLIENT_ID,
                                    "code_challenge_method": "S256", "code_challenge": challenge, "state": state})
    url = f"{LOGIN_PAGE}?{query}"
    pending = {"verifier": verifier, "state": state}
    edge = next((e for e in EDGES if e.is_file()), None)
    if edge:
        profile_dir = Path(tempfile.mkdtemp(prefix="osis-login-"))
        # 独立配置目录 = 独立的 Edge 进程，不碰用户自己开着的 Edge
        proc = subprocess.Popen([str(edge), f"--app={url}", f"--user-data-dir={profile_dir}",
                                 "--remote-debugging-port=0", "--no-first-run", "--window-size=520,760"],
                                creationflags=subprocess.DETACHED_PROCESS | subprocess.CREATE_NEW_PROCESS_GROUP)
        pending |= {"profile": str(profile_dir), "pid": proc.pid}
    PENDING.write_text(json.dumps(pending), "utf-8")
    if edge:
        print("已弹出 OSIS 登录窗口。请用户在窗口里扫码(或用手机验证码)登录，然后运行 finish")
    else:
        print(f"没找到 Edge。在浏览器打开下面的网址，登录后把跳转到的网址传给 finish：\n{url}")


def landed_url(profile_dir: Path) -> str | None:
    """登录小窗跳到带 code 的网址时返回它；窗口被关了就报错退出。"""
    local = urllib.request.build_opener(urllib.request.ProxyHandler({}))  # 别让系统代理接管 127.0.0.1
    try:
        port = (profile_dir / "DevToolsActivePort").read_text().split()[0]
    except (OSError, IndexError):
        return None  # Edge 还在启动
    try:
        with local.open(f"http://127.0.0.1:{port}/json/list", timeout=3) as r:
            targets = json.loads(r.read())
    except (OSError, ValueError):
        targets = []  # 端口连不上 = Edge 已退出
    if not targets:
        sys.exit("登录窗口已关闭：重新运行 start")
    return next((t["url"] for t in targets if "code=" in t.get("url", "")), None)


def close_window(pending: dict):
    if pid := pending.get("pid"):
        subprocess.run(["taskkill", "/PID", str(pid), "/T", "/F"], capture_output=True)
    if profile_dir := pending.get("profile"):
        time.sleep(1)  # 等 Edge 放开文件
        shutil.rmtree(profile_dir, ignore_errors=True)


def finish(arg: str | None):
    if not PENDING.is_file():
        sys.exit("没有待完成的登录：先运行 start")
    pending = json.loads(PENDING.read_text("utf-8"))
    if arg is None:
        if "profile" not in pending:
            sys.exit("这次登录没有弹窗：把登录后跳转到的网址传给 finish")
        deadline = time.monotonic() + WAIT
        while not (arg := landed_url(Path(pending["profile"]))):
            if time.monotonic() > deadline:
                print("用户还没登录完成，窗口还开着；提醒用户扫码后再运行 finish")
                sys.exit(2)
            time.sleep(1)
        close_window(pending)
    query = urllib.parse.parse_qs(urllib.parse.urlsplit(arg).query)
    code = query["code"][0] if "code" in query else arg.strip()
    if "state" in query and query["state"][0] != pending["state"]:
        sys.exit("state 不匹配：这个网址不是本次 start 发起的登录，重新运行 start")
    body = post("/auth/exchange", {"grant_type": "authorization_code", "code": code,
                                   "code_verifier": pending["verifier"], "client_id": CLIENT_ID})
    data = body.get("data") or {}
    token = data.get("token") or data.get("access_token")
    if body.get("code") != 0 or not token:
        sys.exit(f"换 token 失败：{body.get('message', body)}。code 只能用一次，重新运行 start")
    user = profile(token) or {}
    session = {"Token": token, "Name": user.get("name", ""), "PhoneNumber": user.get("phoneNumber", ""),
               "Department": user.get("department", ""), "ImagePath": user.get("imagePath", "")}
    blob = base64.b64encode(dpapi(True, json.dumps(session, ensure_ascii=False).encode())).decode()
    SESSION.write_text(json.dumps({"v": 1, "alg": "DPAPI", "blob": blob}), "utf-8")
    PENDING.unlink()
    print(f"登录成功：{session['Name']} {session['PhoneNumber']}，已写入 {SESSION}")


if __name__ == "__main__":
    if sys.platform != "win32":
        sys.exit("只支持 Windows")
    if len(sys.argv) == 2 and sys.argv[1] == "start":
        start()
    elif len(sys.argv) in (2, 3) and sys.argv[1] == "finish":
        finish(sys.argv[2] if len(sys.argv) == 3 else None)
    else:
        sys.exit(__doc__)
