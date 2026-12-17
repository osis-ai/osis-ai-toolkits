# OSIS AI Toolkits

让 Codex、Claude Code、WorkBuddy 等 Agent 直接操作 [OSIS 桥梁设计分析软件](https://www.osisbim.com/osis/home/) 的插件。建模技能和桥梁模板从 OSIS 服务器获取，需登录 OSIS 账号(打开 OSIS 登录，或由 AI 弹出窗口扫码登录)；构造评分会把模型命令流上传到 OSIS 服务器评分，其余都在本机运行。

安装后，可以直接对 Agent 说：

> 检查当前模型，修改材料参数后进行求解。
>
> 帮我在侧边栏打开当前模型的快照。
>
> 修改当前选中截面的偏心为底。

## 功能

- **操作 OSIS**：Agent 写 pyosis 代码或 APDL 命令流，在 OSIS 里建模、修改、计算、查结果；同时开着多个 OSIS 时可以指定操作哪一个。写代码前先查本机 pyosis 的真实接口文档。
- **仅求解器模式**：不开 OSIS 界面也能建模计算。脚本放在 `<项目目录>/py/` 下时，自动打开（没有就新建）对应项目，运行成功后自动保存。
- **模型三维预览**：节点、单元、截面实体，以及边界、荷载、钢束、施工阶段等对象树。快照按项目保存，OSIS 关了也能看，Agent 改完模型后自动刷新。
  - Codex 桌面版：左侧栏「更多」里有 **OSIS**；让 Agent 显示模型时，它会在对话旁打开预览面板。
  - 其他客户端：用客户端自带的浏览器（内置浏览器、网页预览窗口等）或本机浏览器打开 <http://127.0.0.1:18080/>；让 Agent 显示模型时，它会给出预览页链接。
- **选中对象交给 Agent**：在预览里点选节点、单元，或在对象树里选截面、材料、荷载等，Agent 能读到你选了什么，直接说"修改当前选中截面的偏心为底"即可。刷新预览后选中状态保留。
- **桥梁领域技能**：常见桥型的建模模板、模块化建模、构造与受力评分、验算和计算书等流程。建模技能、模板和构造评分在 OSIS 服务器上，用当前 OSIS 账号的登录凭证，不用配 key。

## 使用前提

- OSIS 版本 **> 5.01**
- 使用时 OSIS 已打开（或求解器已得到授权）
- OSIS 的 Python 环境 `%USERPROFILE%\.osisai\.venv` 里装有 osis-broker **≥ 1.1.8** 和 osis-skill-client **≥ 0.1.0**（随 OSIS 安装）
- 在 OSIS 里登录过（建模技能、模板和构造评分要用）。登录后要重启 Agent 应用才能用上

> **首次使用前，先打开一次 OSIS，等它自动装好 Python 环境（`%USERPROFILE%\.osisai\.venv`）再启用本插件。**

## 安装

如果连不上 GitHub，可以使用 Gitee 仓库 <https://gitee.com/osis-ai/osis-ai-toolkits>。支持 Git 仓库 URL 的客户端可以在添加插件市场时直接填写这个地址，也可以从 Gitee 下载 `main` 分支的 ZIP，按下方的离线安装步骤操作。

### Claude Code

```text
/plugin marketplace add osis-ai/osis-ai-toolkits
/plugin install osis@osis-ai-toolkits
```

新开一个会话即可使用。

### Codex

```text
codex plugin marketplace add osis-ai/osis-ai-toolkits
codex plugin add osis@osis-ai-toolkits
```

也可以在 Codex 的 `/plugins` 中安装 **OSIS**。

**Codex 桌面版（ChatGPT）图形界面安装：**

1. 左侧栏「自定义」→「插件」，右上角「添加」→「添加插件市场」：

   ![打开添加插件市场](docs/images/codex-1-open-marketplace.png)

2. 来源填 `osis-ai/osis-ai-toolkits`，其余留空，点「添加市场」：

   ![添加插件市场](docs/images/codex-2-add-marketplace.png)

3. 切到「个人」，在 **OSIS AI Toolkits** 下安装 **OSIS**：

   ![安装 OSIS](docs/images/codex-3-install-osis.png)

4. 装好后，左侧栏「更多」（**…**）里会出现 **OSIS**，点开就是模型预览页面：

   ![从侧栏打开 OSIS](docs/images/codex-4-open-app.png)

效果：左边是 OSIS 预览页面，右边对话里让 Agent 修改选中截面，改完预览自动刷新：

![Codex 中的 OSIS 页面](docs/images/codex-5-model-preview.png)

### WorkBuddy

1. 左侧栏「专家·技能·连接器」→「技能」→「套件」，点市场列表右侧的 **+**：

   ![打开添加市场](docs/images/workbuddy-1-open-marketplace.png)

2. 在「市场源」中填写以下任一地址，然后点「提交」。**GitHub 访问不稳定时，优先用 Gitee。**

   - **Gitee**：填写 `https://gitee.com/osis-ai/osis-ai-toolkits.git`。[打开 Gitee 仓库](https://gitee.com/osis-ai/osis-ai-toolkits)
   - **GitHub**：填写 `osis-ai/osis-ai-toolkits`。

   ![填写 GitHub 市场源的示例](docs/images/workbuddy-2-add-marketplace.png)

3. 切到 **osis-ai-toolkits** 市场，点 **osis** 卡片上的 **+** 安装：

   ![安装 osis](docs/images/workbuddy-3-install-osis.png)

装好后新建任务即可使用。让 Agent 打开模型并显示到侧边浏览器的效果：

![WorkBuddy 中的模型预览](docs/images/workbuddy-4-model-preview.png)

### 其他平台

| 平台 | 安装 |
|---|---|
| ZCode | 设置 → 插件 → 创建 → 添加市场，填 `osis-ai/osis-ai-toolkits`，再装 **osis** |
| WorkBuddy / CodeBuddy | `codebuddy plugin marketplace add osis-ai/osis-ai-toolkits`，再 `codebuddy plugin install osis@osis-ai-toolkits` |
| Qoder CLI | `qodercli plugins marketplace add osis-ai/osis-ai-toolkits`，再 `qodercli plugins install osis` |
| Qoder IDE | 把 `plugins/osis` 目录**里面的内容**打成 zip（zip 根目录直接是 `.qoder-plugin/`），扩展 → 插件 → 添加插件 → 上传插件 |
| Kimi Code | `/plugins install https://github.com/osis-ai/osis-ai-toolkits` |
| MiniMax Code | 插件 → 导入，选 GitHub 目录 `osis-ai/osis-ai-toolkits` 下的 `plugins/osis`，或把该目录内容打成 zip 导入（zip 根目录直接是 `.minimax-plugin/`） |
| Trae / 豆包桌面版 | 没有插件机制，按下面手动配 |

**Trae / 豆包桌面版手动配置**（先按下文「离线安装」第 1、2 步拿到 `D:\osis-ai-toolkits-main`）：

1. 技能：
   - Trae：把 `plugins\osis\skills` 下的各技能目录拷到 `%USERPROFILE%\.trae-cn\skills`（国际版为 `%USERPROFILE%\.trae\skills`）：
     `xcopy /E /I /Y D:\osis-ai-toolkits-main\plugins\osis\skills %USERPROFILE%\.trae-cn\skills`
   - 豆包：技能 · 连接器 · 伙伴 → 我的技能 → 新建 → 上传技能，逐个上传 `plugins\osis\skills` 下的技能目录。
2. MCP：
   - Trae：设置 → MCP → 添加 → 手动配置，粘贴下面的 JSON。
   - 豆包：技能 · 连接器 · 伙伴 → 新建 → 新建自定义连接器，传输类型选 STDIO，按下面 JSON 每个 server 各建一个（命令 `cmd`，参数照填）。

```json
{
  "mcpServers": {
    "osis": {
      "command": "cmd",
      "args": ["/c", "%USERPROFILE%\\.osisai\\.venv\\Scripts\\python.exe", "-P", "-m", "osis_broker", "--stdio"]
    },
    "osis-skills": {
      "command": "cmd",
      "args": ["/c", "%USERPROFILE%\\.osisai\\.venv\\Scripts\\python.exe", "-P", "-m", "osis_skill_client"]
    }
  }
}
```

### 离线安装（zip）

适合命令行连不上 GitHub 的电脑。Claude Code 和 Codex 都**不能直接装 zip**，必须先解压：

1. 下载 `main` 分支的 ZIP。可直接从 [GitHub 下载](https://github.com/osis-ai/osis-ai-toolkits/archive/refs/heads/main.zip)，也可以打开 [Gitee 仓库](https://gitee.com/osis-ai/osis-ai-toolkits)，切到 `main` 分支后下载 ZIP。
2. 解压到**固定位置**，如 `D:\`，得到 `D:\osis-ai-toolkits-main`（之后更新要覆盖到同一目录，别删）。
3. 安装：

   ```text
   :: Claude Code
   claude plugin marketplace add D:\osis-ai-toolkits-main
   claude plugin install osis@osis-ai-toolkits

   :: Codex
   codex plugin marketplace add D:\osis-ai-toolkits-main
   codex plugin add osis@osis-ai-toolkits
   ```

## 更新

| 场景 | Claude Code | Codex |
|---|---|---|
| 在线，自动 | `/plugin` → **Marketplaces** → 选 `osis-ai-toolkits` → **Enable auto-update**（默认关，开一次即可）。之后每次启动自动检查，下次会话生效 | 不支持自动更新 |
| 在线，手动 | `claude plugin update osis@osis-ai-toolkits` | `codex plugin marketplace upgrade` |
| 离线 | 重新下载上面的 zip，解压**覆盖**到原目录，再 `claude plugin update osis@osis-ai-toolkits` | 新 zip 解压覆盖到原目录，再 `codex plugin add osis@osis-ai-toolkits` |

其他平台在各自的插件管理页更新。更新后重开会话生效。

## 卸载

```text
:: Claude Code
claude plugin uninstall osis@osis-ai-toolkits
claude plugin marketplace remove osis-ai-toolkits     :: 可选，连同 marketplace 一起删

:: Codex
codex plugin remove osis@osis-ai-toolkits
codex plugin marketplace remove osis-ai-toolkits      :: 可选
```

其他平台在各自的插件管理页卸载。
