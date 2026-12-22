---
name: osis-engine
description: OSIS 桥梁建模的总控入口,建桥、做桥、按图纸或设计资料建模、在已有模型上加功能、求解、建模报错定位时使用。适用于悬浇连续梁、连续刚构、现浇箱梁、预制 T 梁、预制小箱梁、空心板等常规桥型及定制构造。按需调用桥型和专业模块技能,组织工程、写回 OSIS 并检查结果。
---

# osis-engine

本 skill 的正文在 OSIS skill 服务器上。先调 `osis-skills` MCP 的 `skill_read(name="osis-engine")` 取正文，再按正文执行；正文里引用的 `references/*.md` 用 `skill_read(name="osis-engine", file="references/...")` 取。

调用报未登录 / 登录失效时，按 `osis-login` skill 让用户扫码登录（用户也可以自己打开 OSIS 登录），登录后直接重试。没有 `skill_read` 工具时同样先登录，再重连 `osis-skills` MCP 或重启宿主。不要凭记忆建模。

`osis-skills` 的工具报"请求太频繁"时等 1 分钟再调，不要连着重试；报"达到每天 … 的上限"时把报错原话告诉用户。
