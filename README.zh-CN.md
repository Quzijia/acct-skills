# ACCT Skills（会计研究选题技能）

[English](README.md) · **简体中文** · [繁體中文](README.zh-TW.md)

七个技能，用来寻找和评判面向 The Accounting Review、Journal of Accounting
Research、Journal of Accounting and Economics 的会计研究选题。技能是纯
Markdown 文件，Claude、GPT、Gemini 或任何能读文件的智能体都可以使用。可以用
English、简体中文或繁體中文提问，回答会使用相同的语言。

## 可以问什么

| 你说 | 技能 | 你得到 |
|---|---|---|
| “我没有想法，帮我找选题” · 帮我找研究想法 | `acct-idea-optimizer` | 选题卡片：问题、张力、机制、情境、识别设计、数据、两个想法来源 |
| “这个选题能发TAR吗” · 这个想法靠谱吗 | `acct-idea-reviewer` | 淘汰测试、六维评分、结论，以及最小的修改建议 |
| “有没有人做过” · 文献检索 | `acct-literature-searcher` | 最接近的论文、各自已经证明了什么、还剩什么是新的 |
| “我这个领域最近有什么新论文” · 选题撞车检查 | `acct-literature-monitor` | 带日期的新论文报告和重叠信号 |
| “把这篇论文做成卡片” | `acct-paper-to-card` | 为你提供的一篇论文生成一张范例卡片 |
| “按我的领域调整” | `acct-field-adapter` | 根据你的论文建立的私有领域画像 |

`acct-common` 存放共享规则和研究范围，其余四个技能会自行加载它。

追踪技能的示例：

- “过去 30 天成本性态研究有什么新论文？”
- “检查最近有没有人做过这个选题：<公开的主题词>。”
- “哪些新论文引用了 Banker, Byzalov and Chen 2013？”

扫描只在你提出时运行，没有定时任务。

## 安装（一条命令）

需要 Git 和 Python 3.8 以上。在仓库目录中运行：

```text
python tools/acct_skills.py install --agent claude
```

| 智能体 | 命令 |
|---|---|
| Claude Code | `python tools/acct_skills.py install --agent claude` |
| Codex（GPT） | `python tools/acct_skills.py install --agent codex`（链接到 Codex 文档指定的 `~/.agents/skills`） |
| Gemini CLI | `python tools/acct_skills.py install --agent gemini`（链接到 `~/.gemini/skills`） |
| 其他有 skills 目录的智能体 | `python tools/acct_skills.py install --target <该目录>` |
| 没有 skills 目录的智能体 | 无需安装：在仓库目录中打开，智能体会读取 `AGENTS.md` |
| 网页聊天应用 | `python tools/build_bundle.py`，然后上传 `dist/` 中的文件 |

### 不克隆仓库的安装方式：插件和扩展

| 智能体 | 命令 | 得到什么 |
|---|---|---|
| Claude Code 插件 | `/plugin marketplace add <owner>/<repo>`，然后 `/plugin install acct-skills@acct-skills` | 全部七个技能，以 `/acct-skills:acct-idea-reviewer` 等形式调用 |
| Codex 插件 | `codex plugin marketplace add <owner>/<repo>`，然后在插件目录中安装“Accounting Research Skills” | `skills/` 中的七个技能，名称带前缀：显式调用请写 `$acct-skills:acct-idea-reviewer`（在 Codex CLI 0.180.0 的测试中，短名称 `$acct-idea-reviewer` 没有调起技能）；直接用自然语言提问仍会按描述自动选用技能 |
| Gemini CLI 扩展 | `gemini extensions install https://github.com/<owner>/<repo>` | `skills/` 中的七个技能，并把 `GEMINI.md` 作为上下文加载 |

插件和扩展是只读副本，每次更新都会被替换，所以写在技能旁边的内容会丢失：领域画像、
追踪记录和保存的工作。适合试用。日常使用请克隆仓库并运行上面的安装器，它把技能链接到
你的工作副本，这些目录得以保留。

安装器把七个技能目录以及 `skills/exemplars/`、`skills/monitor/` 和私有的 `skills/profile/` 链接到智能体的 skills
目录，仓库始终是唯一来源。无法创建链接时加上 `--mode copy`。安装后请开启新会话。

已测试：Windows 上向 Claude Code 的链接安装和复制安装，以及用 `claude plugin validate`
校验 Claude Code 插件清单。Codex 和 Gemini 的目录位置、Codex 插件文件和 Gemini 扩展文件
依据这两个工具 2026-12-30 的文档，均未完整实测；Codex 市场条目使用的本地路径写法在其文档中
有说明但没有示例。

## 更新

```text
python tools/acct_skills.py update            # 立即拉取最新版本
python tools/acct_skills.py schedule --enable # 每周日 09:00 自动更新
python tools/acct_skills.py schedule --disable
python tools/acct_skills.py status
```

`update` 执行 `git pull --ff-only` 并刷新复制安装的副本；链接安装无需其他操作。
在运行 `schedule --enable` 之前不会自动更新（Windows 上创建计划任务；macOS 和
Linux 上会打印一行 cron 配置供你添加）。

## 按你的领域调整

仓库中发布的范围（`skills/acct-common/references/research-scope.md`）是中性的：任何会计领域、
公开数据、TAR/JAR/JAE。要让技能适配你的领域，把你领域的论文交给 `acct-field-adapter`
（PDF 放在 `skills/exemplars/inbox/`，或在聊天中上传）。它为每篇论文写一张卡片，并在 `skills/profile/`
中生成领域画像；该目录被 git 忽略，不会发布。每个技能在默认范围之后加载这份画像。

- 少于 5 篇只生成卡片；5 到 9 篇生成“暂定”画像；10 篇以上（其中 5 篇通读）生成完整画像。
- 画像可以改变范围、例子、主题群、期刊和追踪词，不会改变证据规则、淘汰测试、评分维度、
  权重和区间。
- `python tools/acct_skills.py profile status` 查看；`profile reset` 删除并恢复默认。

## 论文获取与可选连接器

出版商网站拒绝自动访问，因此检索和追踪技能按会话实际具备的获取级别工作
（`skills/acct-common/references/paper-access.md`）：

| 级别 | 会话具备 | 可以期待 |
|---|---|---|
| A | 只有对话 | 依据你粘贴或上传的内容 |
| B | 网页搜索和上传（聊天应用） | 通过搜索发现论文；全文来自你上传的 PDF |
| C | 命令行和网络（命令行智能体） | 索引查询、期刊订阅源、把开放版本当作文件阅读 |
| D | C 加上你启用的连接器 | 需要你自己浏览器的页面；数据核对 |

`docs/mcp-setup.md` 记录了两个连接器：由你自己操作的浏览器，以及用于 WRDS 可行性核对的
研究数据连接器。两者都需要你主动启用：本仓库不安装、不配置任何东西，每条命令由你自己
运行，密钥不会提交。`python tools/acct_skills.py connectors` 只打印它们的状态。

## 在网页聊天中使用

```text
python tools/build_bundle.py
```

会生成 `dist/`（被 git 忽略）：每个技能一个 Markdown 文件、一个 `acct-all-skills.md`，
以及每个技能一个 zip。上传文件，说明需求，再上传关键论文的 PDF。那里的获取级别是 A 或 B。

## 目录结构

```text
skills/acct-common/                共享规则、研究范围、期刊视角
skills/acct-idea-optimizer/        选题生成与完善
skills/acct-idea-reviewer/         选题评审
skills/acct-literature-searcher/   最接近文献检索（一次性）
skills/acct-literature-monitor/    新文献持续追踪
skills/acct-paper-to-card/         把一篇论文做成范例卡片
skills/acct-field-adapter/         根据你的论文建立私有领域画像
skills/exemplars/                  21 张论文卡片、综合分析、阅读清单
skills/monitor/                    追踪技能的记录与报告（仅本地，不发布）
skills/profile/                    你的领域画像和追踪清单（仅本地，不发布）
evaluation/                 测试案例与评审结果
docs/mcp-setup.md           可选连接器：设置、检查、移除
tools/acct_skills.py        安装、更新、状态、定时、连接器、画像
tools/build_bundle.py       生成网页聊天用的打包文件（写入 dist/）
tools/check_repo.py         发布前的检查
AGENTS.md                   任何模型如何使用这些技能
work/                       保存的选题卡片与评审（不会提交）
```

## 已知局限

- **校准样本少。** 评审的高分锚点基于七篇已发表论文，其中四篇来自同一期刊。
- **JAE 的范围取自出版商目录页。** 作者指南的内容来自所有者提供的摘要，未直接读取。
- **评估有限。** 弱选题案例是人工构造的，强选题案例同时也是评分标准的锚点，
  0.3.0 版规则修订只在为它编写的 15 个回归案例上测试过。见 `evaluation/results.md`。
- **出版商网站拒绝自动访问。** 检索使用 Crossref 和 OpenAlex，再为每篇接近的论文匹配开放版本（SSRN 记录、NBER、机构库、作者主页）；没有开放版本的论文只读摘要并列出供你自行打开；在声称
  重叠之前仍须阅读论文。除非提供 PDF，追踪扫描只读摘要。
- **0.4.0 的新功能测试很少。** 领域适配尚未在其他领域的论文上运行，网页聊天打包文件尚未在聊天应用中试用，连接器命令来自文档、未实际配置。
- **扫描按需运行。** 文献追踪没有定时任务。
- **技能文件为英文。** 提问和回答支持三种语言，模型读取的指令只有英文版。
- **仅在 Claude 上测试过。** 技能是纯文本指令，其他模型应当可用，但尚未比较效果。
- **结论只是“是否值得继续投入”的建议**，不是对录用的预测。

## 致谢

感谢 mikubaka88 及其贡献者的 [CCFA-Skills](https://github.com/mikubaka88/CCFA-Skills)。
我们参考了这套面向计算机会议论文的技能，来构建这套会计研究技能：入口精简、知识下沉到
参考文件的结构，评审与完善分离，证据规则，以及带锚点的评审格式，都来自它的设计。
会计部分的内容是新写的。

感谢 [evewyyy](https://github.com/evewyyy) 对这套技能所做的人工检查和提出的反馈意见。

我们借助 [Codex](https://github.com/codex) 中的 OpenAI GPT，验证了全部七个技能在 Windows 上的安装和加载，
并发现了仓库检查脚本中的两处问题。

## 许可

MIT。CCFA-Skills 采用 MIT 许可，其版权声明保留在 [LICENSE](LICENSE) 中；另见
[NOTICE.md](NOTICE.md)。
