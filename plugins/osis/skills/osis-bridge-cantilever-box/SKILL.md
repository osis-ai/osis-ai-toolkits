---
name: osis-bridge-cantilever-box
description: 悬臂浇筑连续梁(挂篮悬浇)。三跨及以上、主跨 30~200m、变截面预应力混凝土连续箱梁,从主墩向两侧对称悬浇节段,跨中合龙,墩顶设永久支座。当总控路由到"悬臂浇筑/悬浇/节段施工/平衡悬臂/变截面悬浇梁"时使用。墩梁固结的变截面**刚构**走 `osis-bridge-rigid-frame-box`。
---

# osis-bridge-cantilever-box

本 skill 的正文在 OSIS skill 服务器上。先调 `osis-skills` MCP 的 `skill_read(name="osis-bridge-cantilever-box")` 取正文，再按正文执行；正文里引用的 `references/*.md` 用 `skill_read(name="osis-bridge-cantilever-box", file="references/...")` 取。

调用报未登录 / 登录失效时，按 `osis-login` skill 让用户扫码登录（用户也可以自己打开 OSIS 登录），登录后直接重试。没有 `skill_read` 工具时同样先登录，再重连 `osis-skills` MCP 或重启宿主。不要凭记忆建模。

`osis-skills` 的工具报"请求太频繁"时等 1 分钟再调，不要连着重试；报"达到每天 … 的上限"时把报错原话告诉用户。
