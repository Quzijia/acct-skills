# ACCT Skills（会计研究选题技能）

[English](README.md) · **简体中文** · [繁體中文](README.zh-TW.md)

七个技能，用来寻找和评判面向 The Accounting Review、Journal of Accounting
Research、Journal of Accounting and Economics 的会计研究选题。技能是纯
Markdown 文件，Claude、GPT、Gemini 或任何能读文件的智能体都可以使用。可以用
English、简体中文或繁體中文提问，回答会使用相同的语言。

## 快速开始

```text
git clone https://github.com/Quzijia/acct-skills
cd acct-skills
python tools/acct_skills.py install --agent claude     # 或 codex、gemini、--target <技能目录>
```

没有 git？等仓库的 Releases 页面发布 `acct-skills-<版本>.zip` 后下载解压，运行同一条安装命令并加上 `--mode copy`。
然后开启新会话，直接问“这个选题值得做吗？”。随口一问会得到简短回答：先说该做什么，再给结论和下一步检查。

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
| Claude Code 插件 | `/plugin marketplace add Quzijia/acct-skills`，然后 `/plugin install acct-skills@acct-skills` | 全部七个技能，以 `/acct-skills:acct-idea-reviewer` 等形式调用 |
| Codex 插件 | `codex plugin marketplace add Quzijia/acct-skills`，然后在插件目录中安装“Accounting Research Skills” | `skills/` 中的七个技能，名称带前缀：显式调用请写 `$acct-skills:acct-idea-reviewer`（在 Codex CLI 0.180.0 的测试中，短名称 `$acct-idea-reviewer` 没有调起技能）；直接用自然语言提问仍会按描述自动选用技能 |
| Gemini CLI 扩展 | `gemini extensions install https://github.com/Quzijia/acct-skills` | `skills/` 中的七个技能，并把 `GEMINI.md` 作为上下文加载 |

从你自己的克隆安装插件时，先生成一份干净副本，这样插件缓存不会收到你的私有文件
（领域画像、追踪记录、收件箱、工作目录）：

```text
python tools/stage_plugin.py
claude plugin marketplace add ./dist/plugin-stage
claude plugin install acct-skills@acct-skills
codex plugin marketplace add ./dist/plugin-stage
codex plugin add acct-skills@acct-skills
```

不要把工作副本本身添加为插件市场。如果已经注册了名为 `acct-skills` 的市场（例如来自 GitHub），先移除它。

不支持 `npx skills add` 这类通用安装器：它们只复制七个技能目录，会漏掉 `exemplars/`、`monitor/` 和 `profile/`。
`python tools/acct_skills.py doctor --target <目录>` 会报告这种状态，并给出修复用的安装命令。

插件和扩展是只读副本，每次更新都会被替换，所以写在技能旁边的内容会丢失：领域画像、
追踪记录和保存的工作。适合试用。日常使用请克隆仓库并运行上面的安装器，它把技能链接到
你的工作副本，这些目录得以保留。

安装器把七个技能目录以及 `skills/exemplars/`、`skills/monitor/` 和私有的 `skills/profile/` 链接到智能体的 skills
目录，仓库始终是唯一来源。无法创建链接时加上 `--mode copy`。安装后请开启新会话。

已测试：Windows 上向 Claude Code 的链接安装和复制安装；用 `claude plugin validate` 校验
Claude Code 插件清单；Codex 在 Windows（CLI 0.180.0）和 Linux 上从链接安装和本地插件两种方式
都识别并加载了全部七个技能；评审测试分别用 Claude 模型和 Codex 中的 GPT 运行过。Gemini 的
目录位置和扩展文件依据其文档编写，尚未完整实测。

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

更新会保留收件箱文件、你自己的卡片、领域画像、追踪记录和 PDF。如果你修改过某个程序文件，`update` 会停下并指出它；`install --force` 会换成发布版本，不会动你的数据。**从 0.6.2 或更早版本升级：** 先运行 `git pull --ff-only`，再运行 `python tools/acct_skills.py update --no-pull`，然后运行 `status`；仓库根目录下残留的 `profile/`、`monitor/` 或收件箱文件会被复制到 `skills/`，确认后请自行删除旧目录。

## 按你的领域调整

仓库中发布的范围（`skills/acct-common/references/research-scope.md`）是中性的：任何会计领域、
公开数据、TAR/JAR/JAE。适配你的领域有三种方式，从轻到重：

- **只管这一次：** 在提问里直接说，例如“这次我做 A 股审计，偏档案研究，只用公开公告，不假设我有 CSMAR、CNRDS 或 WRDS。无须保存画像。”不会写入任何文件。
- **快速画像，不用论文：** 说“快速画像”。只问三个问题：领域和方法、你能用的数据库、目标期刊和市场。审计、税务、管理会计、财务报告、实验研究都有起步模板。写明能用的数据库后，评审不再把数据得分限制在 3 分。
- **用论文建立画像：** 把你领域的论文交给 `acct-field-adapter`
（PDF 放在 `skills/exemplars/inbox/`，或在聊天中上传）。它为每篇论文写一张卡片，并在 `skills/profile/`
中生成领域画像；该目录被 git 忽略，不会发布。每个技能在默认范围之后加载这份画像。

- 少于 5 篇只生成卡片；5 到 9 篇生成“暂定”画像；10 篇以上（其中 5 篇通读）生成完整画像。
- 画像可以改变范围、例子、主题群、期刊和追踪词，不会改变证据规则、淘汰测试、评分维度、
  权重和区间。
- `python tools/acct_skills.py profile status` 查看；`profile reset` 删除并恢复默认。
- 你自己的论文卡片存放在 `skills/profile/cards/`，有独立的索引，更新时会保留；内置范例卡片只读。
  `python tools/acct_skills.py cards --query 关键词` 同时列出两类卡片；`cards --export 目录` 导出你自己的卡片。

## 论文获取与可选连接器

出版商网站拒绝自动访问，因此检索和追踪技能按会话实际具备的获取级别工作
（`skills/acct-common/references/paper-access.md`）：

| 级别 | 会话具备 | 可以期待 |
|---|---|---|
| A | 只有对话 | 依据你粘贴或上传的内容 |
| B | 网页搜索和上传（聊天应用） | 通过搜索发现论文；全文来自聊天工具能打开的文章页面，或你上传的 PDF |
| C | 命令行和网络（命令行智能体） | 索引查询、期刊订阅源、把开放版本当作文件阅读 |
| D | C 加上你启用的连接器 | 需要你自己浏览器的页面；数据核对 |

`docs/mcp-setup.md` 记录了三个连接器：由你自己操作的浏览器、用于 WRDS 可行性核对的
研究数据连接器，以及读取已知公开网页的阅读器。三者都需要你主动启用：安装或更新技能
不会配置任何连接器，密钥不会提交。你可以自己运行命令，也可以让 Claude Code 或 Codex
在你批准它说明的具体改动（工具、版本、命令、路径、访问的网站、卸载方法）之后代为运行。
`python tools/acct_skills.py connectors` 只打印它们的状态。

## 在网页聊天中使用

```text
python tools/build_bundle.py
```

会生成 `dist/`（被 git 忽略）：每个技能一个 Markdown 文件、一个 `acct-all-skills.md`，
以及每个技能一个 zip。上传文件，说明需求，再上传关键论文的 PDF。那里的获取级别是 A 或 B。每个打包文件都包含该技能引用的全部文件；技能以外的文件标为“(not included)”，私有目录标为“(private, not included)”。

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
tools/stage_plugin.py       从已跟踪文件生成干净的插件副本（写入 dist/plugin-stage）
tools/check_repo.py         发布前的检查（检查解压副本时用 --archive-only）
tests/                      离线测试：python -m unittest discover -s tests
AGENTS.md                   任何模型如何使用这些技能
work/                       保存的选题卡片与评审（不会提交）
```

## 已知局限

- **校准样本少。** 评审的高分锚点基于七篇已发表论文，其中四篇来自同一期刊，全部是档案研究；没有税务、实验或分析式研究的锚点。人工标注只来自一位研究者。
- **JAE 的范围取自出版商目录页。** 作者指南的内容来自所有者提供的摘要，未直接读取。
- **评估有限。** 弱选题案例是人工构造的，而且比已发表论文的案例短；强选题案例同时也是评分标准的锚点，
  所以仅凭“分得开”还不足以说明判断力。见 `evaluation/results.md`。
- **出版商网站拒绝自动访问。** 检索使用 Crossref 和 OpenAlex，再为每篇接近的论文匹配开放版本（SSRN 记录、NBER、机构库、作者主页）；没有开放版本的论文只读摘要并列出供你自行打开；在声称
  重叠之前仍须阅读论文。除非提供 PDF，追踪扫描只读摘要。
- **部分功能测试较少。** 领域适配已在另一个领域（审计）上运行过；网页聊天打包文件已生成并检查，但尚未在聊天应用中实际使用；连接器命令尚未实际运行。
- **扫描按需运行。** 文献追踪没有定时任务。
- **指令为英文，回答用你的语言。** 技能文件用英文写成，每个技能的描述都包含简体和繁体中文的触发词。用英文、简体中文或繁體中文提问，就会用同一种语言回答。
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
