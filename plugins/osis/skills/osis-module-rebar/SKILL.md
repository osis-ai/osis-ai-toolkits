---
name: osis-module-rebar
description: 普通钢筋建模模块。在已建截面上布置普通钢筋(纵筋、箍筋、弯起筋、腹板竖筋、点筋)。用户要配筋、改箍筋,或验算需要钢筋时使用。只布置,不验算。
---

# osis-module-rebar

本 skill 的正文在 OSIS skill 服务器上。先调 `osis-skills` MCP 的 `skill_read(name="osis-module-rebar")` 取正文，再按正文执行；正文里引用的 `references/*.md` 用 `skill_read(name="osis-module-rebar", file="references/...")` 取。

没有 `skill_read` 工具，或调用报未登录 / 登录失效时，告诉用户：在 OSIS 中登录后重启 OSIS-AI 再试。不要凭记忆建模。
