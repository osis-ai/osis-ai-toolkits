---
name: osis-module-node
description: 节点建模模块。生成 `prep/_5_node.py`,逐个创建主梁节点和桥墩/桥台节点。节点怎么分布由桥型层 SKILL 决定,本模块只管创建写法。当总控按依赖顺序加载到本模块时使用。
---

# osis-module-node

本 skill 的正文在 OSIS skill 服务器上。先调 `osis-skills` MCP 的 `skill_read(name="osis-module-node")` 取正文，再按正文执行；正文里引用的 `references/*.md` 用 `skill_read(name="osis-module-node", file="references/...")` 取。

调用报未登录 / 登录失效时，按 `osis-login` skill 让用户扫码登录（用户也可以自己打开 OSIS 登录），登录后直接重试。没有 `skill_read` 工具时同样先登录，再重连 `osis-skills` MCP 或重启宿主。不要凭记忆建模。

`osis-skills` 的工具报"请求太频繁"时等 1 分钟再调，不要连着重试；报"达到每天 … 的上限"时把报错原话告诉用户。
