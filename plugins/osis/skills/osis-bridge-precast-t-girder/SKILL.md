---
name: osis-bridge-precast-t-girder
description: 预制 T 梁(单梁模型)。两类体系:预制简支(架设即成桥)、先简支后连续(架设后浇墩顶湿接缝、张拉负弯矩束、体系转换)。跨径 13~40m。当总控路由到"预制 T 梁/先简支后连续 T 梁/简支变连续 T 梁/预制简支 T 梁"时使用。
---

# osis-bridge-precast-t-girder

本 skill 的正文在 OSIS skill 服务器上。先调 `osis-skills` MCP 的 `skill_read(name="osis-bridge-precast-t-girder")` 取正文，再按正文执行；正文里引用的 `references/*.md` 用 `skill_read(name="osis-bridge-precast-t-girder", file="references/...")` 取。

没有 `skill_read` 工具，或调用报未登录 / 登录失效时，告诉用户：在 OSIS 中登录后重启 OSIS-AI 再试。不要凭记忆建模。

`osis-skills` 的工具报"请求太频繁"时等 1 分钟再调，不要连着重试；报"达到每天 … 的上限"时把报错原话告诉用户。
