---
name: osis-bridge-conventional-box
description: 常规现浇箱梁。单箱单室/双室/三室/四室,等截面或变截面连续梁,跨径 20~60m,桥宽 9~21m,**整跨支架现浇**,没有预制、架设、悬浇。当总控路由到"常规箱梁/现浇箱梁/单箱单室/单箱双室/单箱三室/单箱四室/等截面连续梁/变截面连续梁/匝道箱梁"时使用。
---

# osis-bridge-conventional-box

本 skill 的正文在 OSIS skill 服务器上。先调 `osis-skills` MCP 的 `skill_read(name="osis-bridge-conventional-box")` 取正文，再按正文执行；正文里引用的 `references/*.md` 用 `skill_read(name="osis-bridge-conventional-box", file="references/...")` 取。

调用报未登录 / 登录失效时，按 `osis-login` skill 让用户扫码登录（用户也可以自己打开 OSIS 登录），登录后直接重试。没有 `skill_read` 工具时同样先登录，再重连 `osis-skills` MCP 或重启宿主。不要凭记忆建模。

`osis-skills` 的工具报"请求太频繁"时等 1 分钟再调，不要连着重试；报"达到每天 … 的上限"时把报错原话告诉用户。
