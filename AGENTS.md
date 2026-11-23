# AGENTS.md — 维护者说明

用户文档见 `README.md`；本文件写给维护本仓库的人和 Agent。

一个 Git 仓库同时服务 **Codex**、**Claude Code**、ZCode、WorkBuddy、Qoder、Kimi Code、MiniMax Code：共享同一份 Skill、同一套 MCP server、同一套测试，只针对不同宿主维护很薄的 manifest 适配。Trae、豆包桌面版没有插件机制，README 里写了手动配置。`osis` MCP 是 stdio：`python -P -m osis_broker --stdio` 自动拉起/复用本机 `127.0.0.1:18080` 上的 Broker 并转发（服务端在 `osis-broker` 仓库，通信契约见 `osis-broker/docs/contract.md`）。

## 仓库结构

```text
osis-ai-toolkits/
├── .agents/plugins/marketplace.json      Codex marketplace
├── .claude-plugin/marketplace.json       Claude Code marketplace(ZCode / WorkBuddy 也读它)
├── .qoder-plugin/marketplace.json        Qoder marketplace(内容同 Claude 那份)
├── kimi.plugin.json                      Kimi Code manifest(从仓库根安装,MCP 内联)
└── plugins/osis/
    ├── plugin.json            Codex 便携 manifest
    ├── mcp.json               Codex MCP 配置(osis + osis-skills)
    ├── .claude-plugin/plugin.json  Claude Code manifest
    ├── .mcp.json              Claude Code MCP 配置(同上,格式不同)
    ├── .qoder-plugin/plugin.json   Qoder manifest(MCP 内联)
    ├── .minimax-plugin/plugin.json MiniMax Code manifest(skills 逐个列出)
    ├── osis.mcp.json          MiniMax Code MCP 配置
    ├── skills/                各宿主共用;osis-skill-enhance 的 .agents/skills 是指向这里的本地联接
    │   ├── osis-engine/       ┐ 建模 skill 的桩(只有 SKILL.md),正文和模板在
    │   ├── osis-bridge-*/     │ osis-skill-server 仓库,经 osis-skills MCP 取
    │   ├── osis-module-*/     │
    │   ├── osis-edit-hmid/    ┘
    │   └── ...                本地 skill:评测、验算、计算书、定制、python-helper、截图检查
    ├── README.md
    └── tests/                 manifest 校验
```

marketplace 名称（`osis-ai-toolkits`）与 plugin slug（`osis`）发布后保持稳定，不要改。

各宿主的 MCP 配置只差格式，命令都是 `cmd /c %USERPROFILE%\.osisai\.venv\Scripts\python.exe -P -m <模块>`，不依赖插件路径变量（测试校验各份与 `.mcp.json` 一致）。osis-skills(客户端源码在 `osis-skill-server` 仓库的 `client/`)连 `https://ai.osisbim.com/skills/mcp`,用 OSIS 客户端的登录 token(`%TEMP%\osis_session.dat`),没有再读 `OSIS_SKILLS_AUTHORIZATION`。ZCode、WorkBuddy 兼容 Claude 插件格式，不另写配置。

## 更新领域 skill

- 建模 skill(`osis-engine`、`osis-bridge-*`、`osis-module-*`、`osis-edit-hmid`)和模板、构造评分器的唯一源是 `osis-skill-server` 仓库(不公开)的 `content/skills/`,在那边改、提交、`deploy/deploy.sh` 上线。本仓库公开,只放桩;那边改了 frontmatter(name / description)后,用它的 `stubs/build.py content/skills <本仓库>/plugins/osis/skills <skill 名>` 重新生成桩再提交。测试会拦下桩目录里多出的文件。
- 其余本地 skill 的唯一源就是本仓库的 `plugins/osis/skills/`，直接在这里改、在这里提交。

`osis-skill-enhance`（训练 / 评测工作台）不再存 skill：它的 `.agents/skills` 是指向这里的本地目录联接（不进 git），
两仓库须同级检出，首次检出后在那边跑一次 `python scripts/link_skills.py`。那边的训练、评测、`sync_model_conformance.py`
读写的都是本仓库这份，改动记得回到本仓库提交。

## 写 SKILL

- 工程师说的是"建桥 / 做桥 / 出一座桥"，即使实际是在已有桥上改。description 的触发词用这种说法，不放"改桥 / 改跨径 / 换钢束 / 局部修改"之类，否则 LLM 会走错流程。
- description 只负责让 LLM 知道该加载这个 skill：保持简短（约 150–200 字），不写精确匹配 / 近邻套用 / 从零建模这些内部机制，它们写在正文里。
- 分层：engine 写流程（任务分类、完整建模的 3 档交付、与 OSIS 交互、失败定位）；桥型 skill 写工程方案和模板（本桥型 3 档怎么落地、模板匹配规则）；module skill 只写 API 和约束，不写流程。3 档的说明只出现在 engine 和桥型 skill 里。
- 任务分 4 类：完整建模、局部修改、求解 / 查询、失败修复。3 档是完整建模内部的交付方式，不替代任务分类。
- 不写会随模板库变化而过时的话（"现有 13 个模板""本桥型暂无模板""某模板有 bug"），写成"以模板清单（`template_list`）/ 所选模板 `_N` 为准"。模板本身的问题报告给用户，不写进 SKILL。
- 一件事只说一遍：标题、表格里已经说过的，后面不要再用"核心原则"之类重复。

## 分支

`next` 开发，`main` 发布(用户从 main 更新、下载 zip)。受力评分暂不对外：发布时 `git checkout main && git merge next && git merge hide-mechanics`。`hide-mechanics` 分支只有一个提交：去掉 `test_mechanics.py` 和它的测试，`osis-auto-testconformance` 只讲构造评分。合过一次以后，这个提交就留在 main 上，以后再合 next 时它还在；冲突的地方保留隐藏写法，跑完测试再 push。

## 发布新版本

1. 五处版本号一起改：`plugins/osis/plugin.json`、`plugins/osis/.claude-plugin/plugin.json`、`plugins/osis/.qoder-plugin/plugin.json`、`plugins/osis/.minimax-plugin/plugin.json`、`kimi.plugin.json`（测试会校验一致）。增删 skill 时同步 `.minimax-plugin/plugin.json` 的 `skills` 列表。**版本号不变，各宿主都不认为有更新。**
   插件介绍文案分几处重复，改功能介绍时一起改（测试不校验）：短介绍 `description` 在 Claude / Qoder / Kimi manifest 和 Claude、Qoder 两份 marketplace；长介绍在 Codex `longDescription`、Kimi `interface.longDescription`、MiniMax `description`；示例提问在 Codex `defaultPrompt`、MiniMax `exampleQueries`（MiniMax 没有侧边栏，写"在浏览器里打开"）。
2. 跑测试（见下），提交并 push —— 在线用户据此更新；离线用户下载的 main 分支 zip（README 里的直链）也随之更新，不用另外打包。

更新行为实测（2026-10）：

- Claude Code：`claude plugin marketplace update` 只刷新清单，不更新已装插件；更新插件用 `claude plugin update`。第三方 marketplace 自动更新默认关。
- Codex：`codex plugin marketplace upgrade` 会一并更新已装插件；本地目录 marketplace 需重新 `codex plugin add`。
- 两家都不能直接装 zip，只接受目录 / git / GitHub 源。

同步到 OSIS 安装包并打包：`D:\tmp\toolkits-2.0.1\pack.py <toolkits 仓库> <安装包>\opencode\.agents\skills <输出 zip>`。它把 `plugins/osis/skills` 下被 git 跟踪的文件按工作区原样（CRLF）复制过去，并打成 zip。不要用 `git archive`，它输出 LF。它只复制不删除，先清空目标目录里的官方 skill，否则旧版留下的文件（如建模 skill 改成桩前的 `references/`）还在。安装包已不用 `.xskill`，skill 直接放在 `.agents\skills`。

## 测试

```bat
%USERPROFILE%\.osisai\.venv\Scripts\python.exe -m pytest plugins/osis/tests -q
```

没有那个 venv 时用 uv：`D:/uv/uv.exe run --no-project --with pytest --with pyyaml --with httpx python -m pytest plugins/osis/tests -q`

覆盖：marketplace 结构、各宿主 manifest 字段、各宿主 MCP 配置与 `.mcp.json` 一致、五处版本号一致、MiniMax skills 列表与目录一致、端口全仓一致性、Skill 完整性、建模 skill 只有桩；`test_tendon_steel.py` 要用同级 `osis-skill-server` 仓库里的模板，没有就跳过；若本机服务正在运行，额外验证 MCP 可连。

## 相关仓库

| 仓库 | 职责 |
|---|---|
| `osis-ai-toolkits`（本仓库） | MCP 配置、本地 Skill 和建模 skill 的桩、各宿主插件 manifest |
| `osis-skill-server` | 建模 skill 正文、模板、构造评分的远程 MCP 服务和本地客户端 `osis_skill_client` |
| `osis-skill-enhance` | skill 训练 / 评测工作台（`.agents/skills` 联接到本仓库） |
| `osis-broker` | 本机 MCP 服务端：实例注册、代理、MCP Server、API 文档检索、WebUI |
| `osis-python-runtime` | `runtime-bootstrap`：准备 `~/.osisai/.venv` |
