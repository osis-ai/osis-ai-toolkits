---
name: osis-engine
description: OSIS 桥梁建模的总控入口。判断任务类型、按受力体系路由桥型、模板优先、写回 OSIS、失败修复、参数不足时用提问工具反问用户。当用户要从零建模、修改已有模型、在已有模型上加功能、求解、或建模报错需要定位时,先用本 SKILL。它只管流程,具体建模 API 在模块层,桥型方案在桥型层。
---

# osis-engine

本 skill 的正文在 OSIS skill 服务器上。先调 `osis-skills` MCP 的 `skill_read(name="osis-engine")` 取正文，再按正文执行；正文里引用的 `references/*.md` 用 `skill_read(name="osis-engine", file="references/...")` 取。

没有 `skill_read` 工具，或调用报未登录 / 登录失效时，告诉用户：在 OSIS 中登录后重启 OSIS-AI 再试。不要凭记忆建模。

`osis-skills` 的工具报"请求太频繁"时等 1 分钟再调，不要连着重试；报"达到每天 … 的上限"时把报错原话告诉用户。
