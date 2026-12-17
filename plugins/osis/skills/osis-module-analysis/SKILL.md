---
name: osis-module-analysis
description: 分析设置模块。生成 `prep/_9_analysis.py`,创建沉降组(支座不均匀沉降)和活载分析(车道 + 移动荷载体系 + 活载工况 + 横向折减 + 冲击系数)。当总控按依赖顺序加载到本模块时使用。
---

# osis-module-analysis

本 skill 的正文在 OSIS skill 服务器上。先调 `osis-skills` MCP 的 `skill_read(name="osis-module-analysis")` 取正文，再按正文执行；正文里引用的 `references/*.md` 用 `skill_read(name="osis-module-analysis", file="references/...")` 取。

调用报未登录 / 登录失效时，按 `osis-login` skill 让用户扫码登录（用户也可以自己打开 OSIS 登录），登录后直接重试。没有 `skill_read` 工具时同样先登录，再重连 `osis-skills` MCP 或重启宿主。不要凭记忆建模。

`osis-skills` 的工具报"请求太频繁"时等 1 分钟再调，不要连着重试；报"达到每天 … 的上限"时把报错原话告诉用户。
