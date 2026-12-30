# ACCT Skills（會計研究選題技能）

[English](README.md) · [简体中文](README.zh-CN.md) · **繁體中文**

五個技能，用來尋找和評判面向 The Accounting Review、Journal of Accounting
Research、Journal of Accounting and Economics 的會計研究選題。技能是純
Markdown 檔案，Claude、GPT、Gemini 或任何能讀取檔案的智慧代理都可以使用。可以用
English、简体中文或繁體中文提問，回答會使用相同的語言。

## 可以問什麼

| 你說 | 技能 | 你得到 |
|---|---|---|
| 「我沒有想法，幫我找選題」 · 幫我找研究想法 | `acct-idea-optimizer` | 選題卡片：問題、張力、機制、情境、識別設計、資料、兩個想法來源 |
| 「這個選題能發TAR嗎」 · 這個想法可行嗎 | `acct-idea-reviewer` | 淘汰測試、六維評分、結論，以及最小的修改建議 |
| 「有沒有人做過」 · 文獻檢索 | `acct-literature-searcher` | 最接近的論文、各自已經證明了什麼、還剩什麼是新的 |
| 「我這個領域最近有什麼新論文」 · 選題撞車檢查 | `acct-literature-monitor` | 附日期的新論文報告和重疊訊號 |

`acct-common` 存放共用規則和研究範圍，其餘四個技能會自行載入它。

## 安裝（一條指令）

需要 Git 和 Python 3.8 以上。在儲存庫目錄中執行：

```text
python tools/acct_skills.py install --agent claude
```

| 智慧代理 | 指令 |
|---|---|
| Claude Code | `python tools/acct_skills.py install --agent claude` |
| Codex（GPT） | `python tools/acct_skills.py install --agent codex` |
| 其他有 skills 目錄的代理 | `python tools/acct_skills.py install --target <該目錄>` |
| Gemini CLI 及沒有 skills 目錄的代理 | 無需安裝：在儲存庫目錄中開啟，代理會讀取 `GEMINI.md` / `AGENTS.md` |

安裝程式把五個技能目錄以及 `exemplars/`、`monitor/` 連結到代理的 skills
目錄，儲存庫始終是唯一來源。無法建立連結時加上 `--mode copy`。安裝後請開啟新的工作階段。

已測試：Windows 上的連結安裝和複製安裝。Claude 與 Codex 的目錄位置採用這兩個
工具文件中的預設值；Gemini 的方式依賴 Gemini CLI 讀取 `GEMINI.md`，尚未完整實測。

## 更新

```text
python tools/acct_skills.py update            # 立即拉取最新版本
python tools/acct_skills.py schedule --enable # 每週日 09:00 自動更新
python tools/acct_skills.py schedule --disable
python tools/acct_skills.py status
```

`update` 執行 `git pull --ff-only` 並重新整理複製安裝的副本；連結安裝無需其他操作。
在執行 `schedule --enable` 之前不會自動更新（Windows 上建立排程工作；macOS 和
Linux 上會印出一行 cron 設定供你加入）。

## 研究範圍

`acct-common/references/research-scope.md` 規定了領域、方法、資料（CSMAR 和列出的
WRDS 資料庫）、市場（中國和美國）、排除項、目標期刊和主題優先順序。要改變技能的工作
範圍，編輯這個檔案即可。其中不含任何個人資訊。

## 目錄結構

```text
acct-common/                共用規則、研究範圍、期刊視角
acct-idea-optimizer/        選題產生與完善
acct-idea-reviewer/         選題評審
acct-literature-searcher/   最接近文獻檢索（一次性）
acct-literature-monitor/    新文獻持續追蹤
exemplars/                  21 張論文卡片、綜合分析、閱讀清單
monitor/                    追蹤技能的紀錄與附日期的報告
evaluation/                 測試案例與評審結果
tools/acct_skills.py        安裝、更新、狀態、排程
AGENTS.md                   任何模型如何使用這些技能
work/                       儲存的選題卡片與評審（不會提交）
```

## 已知侷限

- **校準樣本少。** 評審的高分錨點基於七篇已發表論文，其中四篇來自同一期刊。
- **JAE 的範圍取自出版商目錄頁。** ScienceDirect 上的作者指南拒絕自動存取，未讀取。
- **評估有限。** 弱選題案例是人工建構的，強選題案例同時也是評分標準的錨點，
  0.3.0 版規則修訂只在為它編寫的 15 個迴歸案例上測試過。見 `evaluation/results.md`。
- **出版商網站拒絕自動存取。** 檢索使用 Crossref 和 OpenAlex，再為每篇接近的論文比對開放版本（SSRN 紀錄、NBER、機構典藏、作者網頁）；沒有開放版本的論文只讀摘要並列出供你自行開啟；在聲稱
  重疊之前仍須閱讀論文。除非提供 PDF，追蹤掃描只讀摘要。
- **掃描按需執行。** 文獻追蹤沒有排程。
- **技能檔案為英文。** 提問和回答支援三種語言，模型讀取的指令只有英文版。
- **僅在 Claude 上測試過。** 技能是純文字指令，其他模型應當可用，但尚未比較效果。
- **結論只是「是否值得繼續投入」的建議**，不是對錄用的預測。

## 致謝

感謝 mikubaka88 及其貢獻者的 [CCFA-Skills](https://github.com/mikubaka88/CCFA-Skills)。
我們參考了這套面向電腦科學會議論文的技能，來建構這套會計研究技能：入口精簡、知識下沉到
參考檔案的結構，評審與完善分離，證據規則，以及帶錨點的評審格式，都來自它的設計。
會計部分的內容是新寫的。

## 授權

MIT。CCFA-Skills 採用 MIT 授權，其版權聲明保留在 [LICENSE](LICENSE) 中；另見
[NOTICE.md](NOTICE.md)。
