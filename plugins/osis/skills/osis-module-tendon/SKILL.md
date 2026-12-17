---
name: osis-module-tendon
description: 预应力钢束建模模块。钢束规格(prop)、线型曲线(arc2d/arc3d)、钢束形状(shape + layout)、贴底束 bottom() 机制与钢束出梁排查、改跨径时怎么改钢束、改每束根数。有哪些钢束、叫什么由桥型层和模板决定。写或改钢束时使用。
---

# osis-module-tendon

本 skill 的正文在 OSIS skill 服务器上。先调 `osis-skills` MCP 的 `skill_read(name="osis-module-tendon")` 取正文，再按正文执行；正文里引用的 `references/*.md` 用 `skill_read(name="osis-module-tendon", file="references/...")` 取。

调用报未登录 / 登录失效时，按 `osis-login` skill 让用户扫码登录（用户也可以自己打开 OSIS 登录），登录后直接重试。没有 `skill_read` 工具时同样先登录，再重连 `osis-skills` MCP 或重启宿主。不要凭记忆建模。

`osis-skills` 的工具报"请求太频繁"时等 1 分钟再调，不要连着重试；报"达到每天 … 的上限"时把报错原话告诉用户。
