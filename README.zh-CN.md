<div align="center">

[English](README.md) · **简体中文** · [日本語](README.ja.md)

<p>
  <a href="https://github.com/RitOnchain/100x-claude-engineer">
    <img alt="100x Claude Engineer：一只穿连帽衫的猫在 Claude 标志前用笔记本电脑写代码。" src="assets/banner.png" width="100%">
  </a>
</p>

[![You + 100x Claude Engineer = the power of 100 engineers](https://img.shields.io/badge/You_%2B_100x_Claude_Engineer_%3D-the_power_of_100_engineers-D97757?style=for-the-badge&labelColor=1F1E1D)](#这是什么)

[![Claude Code plugin](https://img.shields.io/badge/Claude_Code-plugin-D97757?style=flat-square&logo=claude&logoColor=white)](#安装)
[![Skills](https://img.shields.io/badge/skills-7-D97757?style=flat-square)](#你能得到什么)
[![Specialist lenses](https://img.shields.io/badge/specialist_lenses-12-D97757?style=flat-square)](#你的-100x-团队)
[![Playbooks](https://img.shields.io/badge/playbooks-10-D97757?style=flat-square)](#你能得到什么)
[![CI](https://img.shields.io/github/actions/workflow/status/RitOnchain/100x-claude-engineer/ci.yml?branch=main&style=flat-square&label=tests&logo=github)](https://github.com/RitOnchain/100x-claude-engineer/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-1F1E1D?style=flat-square)](LICENSE)

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain)
[![Claude Code tools](https://img.shields.io/badge/Claude_Code_tools-quants.md-2b4c7e?style=for-the-badge)](https://quants.md)

**[🚀 安装](#安装)** &nbsp;·&nbsp; **[🧠 你的 100x 团队](#你的-100x-团队)** &nbsp;·&nbsp; **[🎬 看它工作](#看它工作)** &nbsp;·&nbsp; **[⚙️ 工作原理](#工作原理)** &nbsp;·&nbsp; **[🧪 真实示例](#真实示例)** &nbsp;·&nbsp; **[📚 文档](#文档)**

⭐ 如果它帮你节省了时间，请给仓库点个 Star，让更多人发现它；关注 [@RitOnchain](https://x.com/RitOnchain)，几乎每天都有新的免费工具或指南。

</div>

---

## 这是什么

输入 `/100x:build a Telegram agent that handles all my GTM`，你的资深架构师、安全负责人和 QA 会出现在每一个提示里。**而且没人找你要股份。**

12 个资深角色先规划、再构建，并在 Claude 被允许说“完成”之前证明它真的能用。

> 本页是英文 README 的翻译。如有出入，以[英文版](README.md)为准。命令和提示词保持英文，可以直接复制使用。

> [!NOTE]
> **中国大陆用户请注意：** 根据 Anthropic 的[支持地区政策](https://www.anthropic.com/legal/supported-regions)，Claude、Claude Code 和 Claude API 不向中国大陆（以及香港、澳门）提供服务。
>
> 好消息是，本项目的核心方法是一个普通的技能文件（`SKILL.md` + 参考文档），可以在支持技能的其他编程助手里，配合 DeepSeek、Kimi、GLM 等模型使用。以 **OpenCode + DeepSeek** 为例：
>
> 1. 安装 [OpenCode](https://opencode.ai)，在其中运行 `/connect`，选择 DeepSeek，填入你在 [DeepSeek 开放平台](https://platform.deepseek.com) 获取的 API Key（[DeepSeek 官方说明](https://api-docs.deepseek.com/zh-cn/guides/coding_agents)）。
> 2. 下载技能包并解压到 OpenCode 的技能目录：
>    ```bash
>    mkdir -p ~/.config/opencode/skills
>    curl -L -o 100x-engineer.zip https://github.com/RitOnchain/100x-claude-engineer/raw/main/dist/100x-engineer.zip
>    unzip 100x-engineer.zip -d ~/.config/opencode/skills
>    ```
>    解压后应得到 `~/.config/opencode/skills/100x-engineer/SKILL.md`（[OpenCode 技能文档](https://opencode.ai/docs/skills)）。
> 3. 在项目目录里直接说你要构建什么，例如 “build a Telegram agent that handles all my GTM”。OpenCode 会在相关时自动加载 `100x-engineer` 技能。
>
> 其他支持 `SKILL.md` 技能的编程助手也可以用同样的方式放入这个技能包。注意：`/100x:...` 斜杠命令和停止守卫是 Claude Code 插件独有的；技能版保留同样的规划、专家视角和检查方法。

## 安装

在 Claude Code 中：

```text
/plugin marketplace add RitOnchain/100x-claude-engineer
/plugin install 100x@ritonchain
```

然后给它一个任务：

```text
/100x:build a Telegram agent that handles all my GTM
```

需要 Claude Code，以及可用 `python3` 调用的 Python 3.9+（macOS、Linux，或 Windows 上的 WSL）。不需要安装其他任何东西。更多安装方式与卸载方法：[docs/install.md](docs/install.md)。

### 在 Claude 应用中（桌面版和网页版）

插件是为 Claude Code 制作的。同一套方法也提供了一个 Claude 应用技能版本：

[![Try it in Claude](https://img.shields.io/badge/Try_it_in_Claude-no_install-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=Read%20https%3A%2F%2Fgithub.com%2FRitOnchain%2F100x-claude-engineer%2Fblob%2Fmain%2Fclaude-app%2FSKILL.md%20and%20follow%20that%20method%20for%20this%20conversation.%20Its%20references%2F%20files%20are%20in%20the%20engine%2F%20folder%20of%20the%20same%20repo%20%28lenses%2C%20playbooks%2C%20unslop.md%2C%20templates%2Fplan.md%29%3A%20read%20only%20the%20ones%20my%20task%20needs.%20Start%20by%20asking%20me%20what%20I%20want%20to%20build%2C%20one%20question%20at%20a%20time.)
[![Download for the Claude app](https://img.shields.io/badge/Download-skill_ZIP-1F1E1D?style=for-the-badge)](https://github.com/RitOnchain/100x-claude-engineer/raw/main/dist/100x-engineer.zip)

**Try it in Claude** 会打开一个对话，让 Claude 从本仓库读取这套方法。无需安装，但需要开启网页访问。**Download** 会下载 `100x-engineer.zip`。在 Claude 应用的 **Customize → Skills → + → Upload a skill**（[claude.ai/customize/skills](https://claude.ai/customize/skills)）上传一次，之后每当你让 Claude 构建东西时它都会使用这个技能。

## 你的 100x 团队

每个中型或大型任务都会得到它需要的资深角色，而且只有这些。橙色卡片是他们在我们[录制的运行](docs/examples/)中构建 Telegram GTM 代理时发现的真实问题：

<img alt="你的 100x 团队：Architect、Backend、API、Data、Security、Frontend、Accessibility、Performance、Reliability、QA、DevOps、Product。六张卡片展示了录制运行中发现的真实问题。" src="assets/team-dark.svg" width="100%">

此外，**10 个 playbook** 为反复出现的任务准备好了现成方案（登录、支付、上传、后台任务等），**unslop** 步骤会去掉 UI、代码和文案里千篇一律的“AI 味”。

## 看它工作

<p align="center">
  <img src="assets/demo.svg" width="100%" alt="录制的运行：/100x:build a Telegram agent that handles all my GTM。写代码前处理了四个风险，评审发现一个真实 bug，9/9 项检查通过，故意植入的 bug 被抓到，任务状态为 PROVEN。">
</p>

<sub>一次真实运行，压缩为关键行。完整的计划、报告和它构建的代码：<a href="docs/examples/01-telegram-gtm-agent/">示例 1</a>。</sub>

## 工作原理

1. **只建一次地图，少读很多文件。** 一个纯 Python 脚本（不调用 AI）为你的项目写出一页地图：技术栈、命令、目录、路由、数据模型、环境变量。Claude 读这张地图而不是在整个仓库里乱翻，`x100 find` 会把它直接指向任务相关的文件。刷新时只重新读取改动过的文件。
2. **像团队一样思考，但只做必要的量。** 每个任务先评估大小。错别字直接修，不做计划。一个功能会得到一屏长的计划，来自对应的 playbook（登录、支付、上传……），并且只调用它涉及的专家视角：安全、后端、数据、前端等。你得到的是默认方案，而不是一堆问题。
3. **说“完成”之前先证明。** 每个计划都以真实命令构成的检查收尾。代码一变，凭证就会失效；风险最高的检查会在植入的 bug 上被证明确实能失败；停止守卫会阻止 Claude 在仍有未证明项时结束。

```mermaid
flowchart LR
    P["/100x:build a Telegram agent<br/>that handles all my GTM"] --> M["读取地图<br/>(~1–3k tokens)"]
    M --> S{"评估任务大小"}
    S -->|极小 / 小| B["构建 + 运行相关测试"]
    S -->|中 / 大| L["Playbook + 只用需要的<br/>专家视角 → 计划"]
    L --> B2["小步构建"]
    B2 --> C["x100 check all<br/>+ 一个植入的 bug"]
    C -->|仍有未通过的检查| G["停止守卫：<br/>继续"]
    G --> B2
    C -->|全部证明| D["x100 done → 报告"]
```

## 你能得到什么

| 命令 | 作用 |
|---|---|
| `/100x:build <task>` | 完整流程：地图、评估大小、计划、构建、证明、交付。遇到构建类请求时 Claude 也会自动使用它。 |
| `/100x:plan <task>` | 只给出一屏计划，带可修改的默认方案。不改动任何东西。 |
| `/100x:fix <problem>` | 复现问题，找到真正原因，写一个修复前会失败的测试，然后证明。 |
| `/100x:review [scope]` | 由全新上下文的评审代理做资深评审：按严重程度排序的问题，附文件、行号和修复方法。 |
| `/100x:map` | 建立或刷新项目地图，并用 8 行总结项目。 |
| `/100x:unslop [scope]` | 找出千篇一律的 AI 风格 UI、代码和文案，换成有意的设计选择。 |
| `/100x:status` | 当前任务进展到哪里；在休息或用量上限之后继续。 |

内部包含：**12 个专家视角**（架构、后端、API、数据、安全、前端、无障碍、性能、可靠性、测试、DevOps、产品）、**10 个 playbook**（登录、CRUD API、支付、文件上传、后台任务、搜索、通知、实时、仪表盘、新项目）、一份 **unslop 指南**、一个评审代理和两个 hook。Claude Code 统计的常驻开销约为 739 tokens；专家视角和 playbook 只在任务需要时加载。

## 真实示例

- [**一个提示词做出 Telegram GTM 代理**](docs/examples/01-telegram-gtm-agent/)：`build a Telegram agent that handles all my GTM`。它保存线索、起草外联消息、跟踪跟进并发送每日摘要。只有你的聊天能使用它。评审发现一个真实 bug（崩溃可能丢失线索），9/9 项检查通过，植入的 bug 被抓到。附完整代码。
- [**给这个代理加一个功能**](docs/examples/02-add-lead-scoring/)：`add lead scoring`。每条线索获得 0–100 的分数，`/top` 显示最好的五条。已有数据库可以安全升级，5/5 项检查通过，植入的 bug 被抓到。
- [**评审不是我们写的代码**](docs/examples/03-review-existing-code/)：一个开源 Next.js 应用的 API 路由。发现一个阻断问题：未登录的请求可以通过它的帖子所有权检查。

在五个真实仓库上的地图速度（19 到 7,033 个文件）：冷启动不到 4 秒，热启动不到 0.3 秒，地图从不超过 10 KB。[基准测试](docs/benchmarks.md)。

## 局限

- **它让 Claude 更周全，但不是完美。** 检查只能证明它测试的内容。请阅读计划里的 “Out of scope” 一行。
- **计划需要一点前期开销。** 中型和大型任务会在计划和检查上花一些 tokens；极小任务直接跳过。我们还没有用模型运行测量每个会话总共节省的 tokens，[基准测试](docs/benchmarks.md)只覆盖地图。
- **地图基于模式匹配。** 它能为常见框架（Next.js、Express、FastAPI、Django、Flask、Rails、Laravel、Spring、Go、Rust web）找到路由、模型和环境变量。特殊配置可能显示的路由更少；`x100 find` 仍会搜索路径和符号。
- **停止守卫每轮只拦截一次**，之后会让 Claude 停下并说明原因，所以它永远不会把会话困住。
- **Windows** 需要 WSL（hook 调用 `python3`）。
- **一切都留在你的电脑上。** 引擎不发起任何网络请求，只写入你项目中的 `.100x/` 文件夹。

## 常见问题

**它会拖慢小任务吗？** 不会。极小任务完全跳过计划，小任务只有三行计划。只有中型和大型任务才有完整的计划和检查。

**它会改变我的代码风格或添加库吗？** 它遵循地图显示的内容，并且被要求绝不添加与你已有库功能重复的库。

**如果我想中途停止任务？** 直接说。Claude 会运行 `x100 close "reason"`，守卫随之关闭。需要你输入时，它会自己暂停守卫。

**我应该提交 `.100x/` 吗？** 由你决定。里面是地图、计划和凭证。个人项目可以忽略它，团队项目可以提交以共享地图。

**可以只用地图吗？** 可以：运行 `/100x:map`，然后问 Claude 任何问题。SessionStart hook 会让每个新会话都指向这张地图。

## 文档

| 页面 | 内容 |
|---|---|
| [Install](docs/install.md) | Claude Code、Claude 应用、手动安装、卸载、环境要求 |
| [How it works](docs/how-it-works.md) | 地图、路由、专家视角、playbook、检查、hook 和 `.100x/` 文件夹 |
| [Benchmarks](docs/benchmarks.md) | 五个真实仓库上的地图速度和大小 |
| [Examples](docs/examples/) | 三次录制的运行，含计划、凭证和 diff |

（文档页面为英文。）

## 贡献与安全

欢迎提出想法、新的 playbook 和专家视角改进。见 [CONTRIBUTING.md](CONTRIBUTING.md)。报告安全问题请见 [SECURITY.md](SECURITY.md)。

## 更多来自 @RitOnchain

| | |
|---|---|
| [quants.md](https://quants.md) | 面向交易者的 Claude Code 组件：[skills](https://quants.md/skills/)、[agents](https://quants.md/agents/)、MCP 服务器、hook、券商接入 |
| [hft.md](https://hft.md) | 交互式 3D 量化金融：课程、公式、面试题 |
| [The Claude Quant Playbook](https://hft.md/claude-quant/) | 用 Claude 构建交易系统 |
| [awesome-claude-trading](https://github.com/RitOnchain/awesome-claude-trading) | 用 Claude 做系统化交易的免费课程和工具包 |

> [!TIP]
> **喜欢这个？** 我几乎每天都在 𝕏 上为 Claude 用户发布新的免费工具或指南。
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain)

## 许可证

MIT © Venus（[@RitOnchain](https://x.com/RitOnchain)）。见 [LICENSE](LICENSE)。

<sub>非官方社区项目。与 Anthropic 无关联，也未获其认可。Claude 和 Claude 标志是 Anthropic, PBC 的商标。</sub>
