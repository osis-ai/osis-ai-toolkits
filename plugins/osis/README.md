# OSIS Plugin

给 Codex、Claude Code 等 Agent 用的 OSIS 插件。**同一个 Skill 源、同一套 MCP server**，各宿主只差 manifest 与 MCP 配置格式。

## 组成

| 文件 | 宿主 | 作用 |
|---|---|---|
| `plugin.json` | Codex | 便携 manifest（`agent-plugins.org` schema） |
| `mcp.json` | Codex | MCP 配置 |
| `.claude-plugin/plugin.json` | Claude Code | manifest（`name` 必填、kebab-case） |
| `.mcp.json` | Claude Code（ZCode、WorkBuddy 同样读这套） | MCP 配置 |
| `.qoder-plugin/plugin.json` | Qoder | manifest，MCP 内联 |
| `.minimax-plugin/plugin.json` | MiniMax Code | manifest，skills 逐个列出 |
| `osis.mcp.json` | MiniMax Code | MCP 配置 |
| `../../kimi.plugin.json` | Kimi Code | manifest（在仓库根，从仓库根安装），MCP 内联 |
| `skills/` | 全部共用 | 领域 skill 唯一源 |
| `tests/` | — | manifest 与 Skill 校验 |

各宿主配置同两个 MCP server(都用 OSIS 环境的 Python;`-P` 不把 cwd(宿主的项目目录)加进 sys.path,防止项目里的同名 .py 盖掉依赖;`cmd /c` 负责展开 `%USERPROFILE%`,Codex 不展开 command 里的变量)：

| server | 类型 | 说明 |
|---|---|---|
| `osis` | stdio `cmd /c %USERPROFILE%\.osisai\.venv\Scripts\python.exe -P -m osis_broker --stdio` | OSIS Agent Broker。本机 `127.0.0.1:18080` 没有 Broker 就后台拉起一个(独立进程,OSIS 与其他会话共用,会话结束不退出),再把 MCP 消息转发给它;不用手动启动 Broker |
| `osis-skills` | stdio `cmd /c %USERPROFILE%\.osisai\.venv\Scripts\python.exe -P -m osis_skill_client`(客户端在 `osis-skill-server` 仓库的 `client/`) | 连 OSIS skill 服务器(`https://ai.osisbim.com/skills/mcp`):建模 skill 正文、桥梁模板、构造评分。模板 zip 由客户端直接解到工程目录,上传的命令流由客户端读文件,文件内容不经过模型。鉴权用 OSIS 客户端的登录 token(每次请求现读 `%TEMP%\osis_session.dat`,DPAPI 解密),没有再读环境变量 `OSIS_SKILLS_AUTHORIZATION`(完整的 `Bearer ...`);只在启动时取工具列表,没登录时启动后没有工具 |

## Skill

- 建模 skill(`osis-engine`、`osis-bridge-*`、`osis-module-*`、`osis-edit-hmid`)只在服务器上。这里只有 `osis-engine` 的桩:frontmatter 照抄,正文让 Agent 调 `skill_read` 去服务器取,桥型、模块 skill 再由 engine 按需取,服务器新增桥型不用更新插件。正文和模板的唯一源在 `osis-skill-server` 仓库(不公开)的 `content/skills/`,桩用那边的 `stubs/build.py` 生成,不要在这里手改。
- 其余是本地 skill(`osis-auto-testconformance`、`osis-check`、`osis-calcbook`、`osis-customize-osisai`、`osis-python-helper`、`osis-screenshot-check`),**本目录就是唯一源,直接在这里改**。
- `osis-skill-enhance`（训练 / 评测工作台）的 `.agents/skills` 是指向本目录的本地联接，那边读写的也是这一份。
- 宿主中立写法规范见 `osis-skill-enhance/SKILL编写规则.md §11`。

## MCP 工具

```text
list_instances()                           列出可用实例
get_instance_info(instance_id)             操作前二次确认
api_glob(pattern)                          通配符列 API(限定名 / engine.x.y 路径)
api_grep(pattern)                          正则搜签名与 docstring
api_read(symbol)                           单个 API 全文;歧义列候选
execute_python(instance_id, code, timeout) 核心:在实例里执行 Python
execute_apdl(instance_id, script|file)     执行 APDL 命令流(片段或 .sml/.out)
show_model(instance_id | project)          模型三维预览,返回预览页链接
get_selection(instance_id | project)       读用户在预览里选中的对象
open_model_panel(instance_id | project)    在对话旁开预览面板(Codex 等支持 MCP App 的客户端)

# osis-skills
skill_read(name, file)                     取建模 skill 正文 / references
template_list(bridge)                      列某桥型的模板名
template_seed(spec, outputDir, ...)        选模板写进工程 py/;悬浇三跨可带 spans 改跨径
conformance_score(outFilePath, ...)        上传命令流做构造评分
```

- `instance_id="solver"`:仅求解器模式,不开 OSIS 界面,由 Broker 启动求解器;脚本或 APDL 命令流文件在 `<项目目录>/py/` 下时打开(没有就新建)该项目,成功后保存。
- 预览按项目存快照(`<项目目录>/viewer/`),Agent 执行代码后自动刷新;不支持 MCP App 的客户端用内置浏览器或本机浏览器打开链接(或 <http://127.0.0.1:18080/>),内容相同。
- 用户在预览里点选的对象,Agent 用 `get_selection` 读到类型和编号/名称,用来处理"改我选中的对象"这类请求。

怎么用这些工具（选实例、查 API、写回、失败处理等规矩）由 Broker 在 MCP server instructions 里下发，
各工具的参数说明在工具描述里；插件不再单独带 `osis` skill。需要 osis-broker ≥ 1.0.12(`--stdio`)。

不把几百个 OSIS API 做成 Tool —— 复杂操作由 Agent 写 Python 走 `execute_python`。
`api_*` 的内容来自 OSIS 执行环境里 `pyosis` 的真实签名与 docstring，与已安装版本对应。

## 故障排查

- **MCP 连不上** → 看 `~/.osisai/logs/stdio.log` 与 `broker.log`;常见原因是还没打开过 OSIS(`~/.osisai/.venv` 未装好),或里面的 osis-broker 低于 1.0.12。不要去猜 OSIS 端口。
- **`list_instances` 为空** → OSIS 没打开,或 OSIS 还没向 Broker 发心跳。
- **没有 `skill_read` 等工具** → 启动 Agent 时没登录 OSIS(或连不上服务器),原因在客户端的 stderr;在 OSIS 里登录后重启 Agent 应用。
- **改 MCP 配置** → 所有宿主的配置（见上表）必须同步。`tests/test_manifests.py` 会拦下不一致。

## 测试

```bat
%USERPROFILE%\.osisai\.venv\Scripts\python.exe -m pytest plugins/osis/tests -q
```
