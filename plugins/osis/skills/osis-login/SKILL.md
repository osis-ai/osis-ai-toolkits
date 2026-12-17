---
name: osis-login
description: 不开 OSIS 登录 OSIS 账号:弹出 OSIS 登录窗口,用户扫码(或用手机验证码)登录后自动保存登录会话,写到 OSIS 客户端同样的位置。osis-skills 的工具(skill_read、模板、构造评分)没有、报未登录或登录失效,或用户说"登录 OSIS""扫码登录"时使用。
---

# 不开 OSIS 登录

OSIS 客户端登录后会把会话写进 `%TEMP%\osis_session.dat`,osis-skills MCP 每次请求都从这里读 token。本 skill 走和 OSIS 客户端相同的网页登录流程,写出同样的文件,不用打开 OSIS。

下文 `py` = `%USERPROFILE%\.osisai\.venv\Scripts\python.exe`,`login.py` = 本 skill 目录下的 `scripts/osis_login.py`。

## 步骤

1. 运行 `py login.py start`。
   - 输出"已登录:…":会话还有效,不用登录,直接按第 3 步处理。
   - 输出"已弹出 OSIS 登录窗口":告诉用户"请在弹出的 OSIS 登录窗口里用微信扫码(或手机验证码)登录",然后马上做第 2 步,不用等用户回话。
2. 运行 `py login.py finish`。它会等用户登录完(每次最多约 100 秒),自己从窗口里取登录结果、写会话文件、关窗口。
   - 输出"登录成功:姓名 手机号":完成。
   - 退出码 2("还没登录完成"):窗口还开着。提醒用户扫码,再跑一次 `finish`。
   - "登录窗口已关闭"、换 token 失败、state 不匹配:回到第 1 步重来。
3. 回去重试刚才报未登录的调用,直接就能用。osis-skills 一个工具都没有的(旧版客户端,或宿主启动时连不上服务器),要重连 osis-skills MCP(如 Claude Code 的 `/mcp`),或者重启宿主。

本机没有 Edge 时,`start` 会打印登录网址:用宿主的浏览器(或 `py -m webbrowser "<网址>"`)打开。用户登录后,页面会跳到 `…/osisproduction/login?code=…&state=…`,读出(或请用户复制)这个网址,运行 `py login.py finish "<网址>"`。

## 写出的数据

- 位置:`%TEMP%\osis_session.dat`,和 OSIS 客户端写的是同一个文件,OSIS 之后再登录会覆盖它。
- 外层:`{"v": 1, "alg": "DPAPI", "blob": "<base64>"}`。
- `blob` 用当前 Windows 用户的 DPAPI 加密,解开是 `{"Token", "Name", "PhoneNumber", "Department", "ImagePath"}`。
- 中间状态:`start` 把 PKCE verifier、state 和登录窗口的进程号、临时配置目录存在 `%USERPROFILE%\.osisai\osis_login_pending.json`,`finish` 成功后连同窗口和临时目录一起清掉。

不要把 token、code 或会话文件内容打印出来,也不要发给用户。
