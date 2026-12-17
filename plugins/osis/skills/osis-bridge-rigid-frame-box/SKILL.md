---
name: osis-bridge-rigid-frame-box
description: 变截面连续刚构。主跨 ≥ 60m、**墩梁固结、主墩无永久支座**的预应力混凝土连续刚构,双肢薄壁墩或单肢墩,悬臂浇筑。当总控路由到"连续刚构/墩梁固结/无永久支座"时使用;名称里有「刚构」就走本项。墩顶设支座的变截面悬浇梁走 `osis-bridge-cantilever-box`。
---

# osis-bridge-rigid-frame-box

本 skill 的正文在 OSIS skill 服务器上。先调 `osis-skills` MCP 的 `skill_read(name="osis-bridge-rigid-frame-box")` 取正文，再按正文执行；正文里引用的 `references/*.md` 用 `skill_read(name="osis-bridge-rigid-frame-box", file="references/...")` 取。

调用报未登录 / 登录失效时，按 `osis-login` skill 让用户扫码登录（用户也可以自己打开 OSIS 登录），登录后直接重试。没有 `skill_read` 工具时同样先登录，再重连 `osis-skills` MCP 或重启宿主。不要凭记忆建模。

`osis-skills` 的工具报"请求太频繁"时等 1 分钟再调，不要连着重试；报"达到每天 … 的上限"时把报错原话告诉用户。
