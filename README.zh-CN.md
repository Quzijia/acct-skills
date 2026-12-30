# ACCT Skills（会计研究选题技能）

[English](README.md) · **简体中文** · [繁體中文](README.zh-TW.md)

五个技能，用来寻找和评判面向 The Accounting Review、Journal of Accounting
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

`acct-common` 存放共享规则和研究范围，其余四个技能会自行加载它。

## 安装（一条命令）

需要 Git 和 Python 3.8 以上。在仓库目录中运行：

```text
python tools/acct_skills.py install --agent claude
```

| 智能体 | 命令 |
|---|---|
| Claude Code | `python tools/acct_skills.py install --agent claude` |
| Codex（GPT） | `python tools/acct_skills.py install --agent codex` |
| 其他有 skills 目录的智能体 | `python tools/acct_skills.py install --target <该目录>` |
| Gemini CLI 及没有 skills 目录的智能体 | 无需安装：在仓库目录中打开，智能体会读取 `GEMINI.md` / `AGENTS.md` |

安装器把五个技能目录以及 `exemplars/`、`monitor/` 链接到智能体的 skills
目录，仓库始终是唯一来源。无法创建链接时加上 `--mode copy`。安装后请开启新会话。

已测试：Windows 上的链接安装和复制安装。Claude 与 Codex 的目录位置采用这两个
工具文档中的默认值；Gemini 的方式依赖 Gemini CLI 读取 `GEMINI.md`，尚未完整实测。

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

## 研究范围

`acct-common/references/research-scope.md` 规定了领域、方法、数据（CSMAR 和列出的
WRDS 数据库）、市场（中国和美国）、排除项、目标期刊和主题优先级。要改变技能的工作
范围，编辑这个文件即可。其中不含任何个人信息。

## 目录结构

```text
acct-common/                共享规则、研究范围、期刊视角
acct-idea-optimizer/        选题生成与完善
acct-idea-reviewer/         选题评审
acct-literature-searcher/   最接近文献检索（一次性）
acct-literature-monitor/    新文献持续追踪
exemplars/                  21 张论文卡片、综合分析、阅读清单
monitor/                    追踪技能的记录与带日期的报告
evaluation/                 测试案例与评审结果
tools/acct_skills.py        安装、更新、状态、定时
AGENTS.md                   任何模型如何使用这些技能
work/                       保存的选题卡片与评审（不会提交）
```

## 已知局限

- **校准样本少。** 评审的高分锚点基于七篇已发表论文，其中四篇来自同一期刊。
- **JAE 的范围取自出版商目录页。** ScienceDirect 上的作者指南拒绝自动访问，未读取。
- **评估有限。** 弱选题案例是人工构造的，强选题案例同时也是评分标准的锚点，
  0.3.0 版规则修订只在为它编写的 15 个回归案例上测试过。见 `evaluation/results.md`。
- **出版商网站拒绝自动访问。** 检索使用 Crossref 和 OpenAlex，再为每篇接近的论文匹配开放版本（SSRN 记录、NBER、机构库、作者主页）；没有开放版本的论文只读摘要并列出供你自行打开；在声称
  重叠之前仍须阅读论文。除非提供 PDF，追踪扫描只读摘要。
- **扫描按需运行。** 文献追踪没有定时任务。
- **技能文件为英文。** 提问和回答支持三种语言，模型读取的指令只有英文版。
- **仅在 Claude 上测试过。** 技能是纯文本指令，其他模型应当可用，但尚未比较效果。
- **结论只是“是否值得继续投入”的建议**，不是对录用的预测。

## 致谢

感谢 mikubaka88 及其贡献者的 [CCFA-Skills](https://github.com/mikubaka88/CCFA-Skills)。
我们参考了这套面向计算机会议论文的技能，来构建这套会计研究技能：入口精简、知识下沉到
参考文件的结构，评审与完善分离，证据规则，以及带锚点的评审格式，都来自它的设计。
会计部分的内容是新写的。

## 许可

MIT。CCFA-Skills 采用 MIT 许可，其版权声明保留在 [LICENSE](LICENSE) 中；另见
[NOTICE.md](NOTICE.md)。
