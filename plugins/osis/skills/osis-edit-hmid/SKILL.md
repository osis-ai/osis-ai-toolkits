---
name: osis-edit-hmid
description: 把已有模型的跨中梁高 h_mid 改到用户指定值。只改截面 H、与跨中同高的边跨现浇、悬浇渐变段抛物线比例,以及桥台节点 z=-h_mid;写回跑 prep/main.py。用户说改跨中梁高、h_mid、跨中截面高度、把跨中改成 Xm 时使用。禁止改钢束、禁止构造评测。
---

# osis-edit-hmid

本 skill 的正文在 OSIS skill 服务器上。先调 `osis-skills` MCP 的 `skill_read(name="osis-edit-hmid")` 取正文，再按正文执行；正文里引用的 `references/*.md` 用 `skill_read(name="osis-edit-hmid", file="references/...")` 取。

没有 `skill_read` 工具，或调用报未登录 / 登录失效时，告诉用户：在 OSIS 中登录后重启 OSIS-AI 再试。不要凭记忆建模。

`osis-skills` 的工具报"请求太频繁"时等 1 分钟再调，不要连着重试；报"达到每天 … 的上限"时把报错原话告诉用户。
