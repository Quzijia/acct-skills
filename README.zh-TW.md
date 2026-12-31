# ACCT Skills（會計研究選題技能）

[English](README.md) · [简体中文](README.zh-CN.md) · **繁體中文**

七個技能，用來尋找和評判面向 The Accounting Review、Journal of Accounting
Research、Journal of Accounting and Economics 的會計研究選題。技能是純
Markdown 檔案，Claude、GPT、Gemini 或任何能讀取檔案的智慧代理都可以使用。可以用
English、简体中文或繁體中文提問，回答會使用相同的語言。

## 快速開始

```text
git clone https://github.com/Quzijia/acct-skills
cd acct-skills
python tools/acct_skills.py install --agent claude     # 或 codex、gemini、--target <技能目錄>
```

沒有 git？等儲存庫的 Releases 頁面發布 `acct-skills-<版本>.zip` 後下載解壓，執行同一條安裝指令並加上 `--mode copy`。
然後開啟新工作階段，直接問「這個選題值得做嗎？」。隨口一問會得到簡短回答：先說該做什麼，再給結論和下一步檢查。

## 可以問什麼

| 你說 | 技能 | 你得到 |
|---|---|---|
| 「我沒有想法，幫我找選題」 · 幫我找研究想法 | `acct-idea-optimizer` | 選題卡片：問題、張力、機制、情境、識別設計、資料、兩個想法來源 |
| 「這個選題能發TAR嗎」 · 這個想法可行嗎 | `acct-idea-reviewer` | 淘汰測試、六維評分、結論，以及最小的修改建議 |
| 「有沒有人做過」 · 文獻檢索 | `acct-literature-searcher` | 最接近的論文、各自已經證明了什麼、還剩什麼是新的 |
| 「我這個領域最近有什麼新論文」 · 選題撞車檢查 | `acct-literature-monitor` | 附日期的新論文報告和重疊訊號 |
| 「把這篇論文做成卡片」 | `acct-paper-to-card` | 為你提供的一篇論文產生一張範例卡片 |
| 「按我的領域調整」 | `acct-field-adapter` | 根據你的論文建立的私有領域畫像 |

`acct-common` 存放共用規則和研究範圍，其餘四個技能會自行載入它。

追蹤技能的範例：

- 「過去 30 天成本習性研究有什麼新論文？」
- 「檢查最近有沒有人做過這個選題：<公開的主題詞>。」
- 「哪些新論文引用了 Banker, Byzalov and Chen 2013？」

掃描只在你提出時執行，沒有排程。

## 安裝（一條指令）

需要 Git 和 Python 3.8 以上。在儲存庫目錄中執行：

```text
python tools/acct_skills.py install --agent claude
```

| 智慧代理 | 指令 |
|---|---|
| Claude Code | `python tools/acct_skills.py install --agent claude` |
| Codex（GPT） | `python tools/acct_skills.py install --agent codex`（連結到 Codex 文件指定的 `~/.agents/skills`） |
| Gemini CLI | `python tools/acct_skills.py install --agent gemini`（連結到 `~/.gemini/skills`） |
| 其他有 skills 目錄的代理 | `python tools/acct_skills.py install --target <該目錄>` |
| 沒有 skills 目錄的代理 | 無需安裝：在儲存庫目錄中開啟，代理會讀取 `AGENTS.md` |
| 網頁聊天應用 | `python tools/build_bundle.py`，然後上傳 `dist/` 中的檔案 |

### 不複製儲存庫的安裝方式：外掛和擴充

| 智慧代理 | 指令 | 得到什麼 |
|---|---|---|
| Claude Code 外掛 | `/plugin marketplace add Quzijia/acct-skills`，然後 `/plugin install acct-skills@acct-skills` | 全部七個技能，以 `/acct-skills:acct-idea-reviewer` 等形式呼叫 |
| Codex 外掛 | `codex plugin marketplace add Quzijia/acct-skills`，然後在外掛目錄中安裝「Accounting Research Skills」 | `skills/` 中的七個技能，名稱帶前綴：明確呼叫請寫 `$acct-skills:acct-idea-reviewer`（在 Codex CLI 0.180.0 的測試中，短名稱 `$acct-idea-reviewer` 沒有叫用技能）；直接用自然語言提問仍會依描述自動選用技能 |
| Gemini CLI 擴充 | `gemini extensions install https://github.com/Quzijia/acct-skills` | `skills/` 中的七個技能，並把 `GEMINI.md` 作為上下文載入 |

從你自己的複製安裝外掛時，先產生一份乾淨副本，這樣外掛快取不會收到你的私人檔案
（領域畫像、追蹤紀錄、收件匣、工作目錄）：

```text
python tools/stage_plugin.py
claude plugin marketplace add ./dist/plugin-stage
claude plugin install acct-skills@acct-skills
codex plugin marketplace add ./dist/plugin-stage
codex plugin add acct-skills@acct-skills
```

不要把工作副本本身加為外掛市集。如果已經註冊了名為 `acct-skills` 的市集（例如來自 GitHub），先移除它。

不支援 `npx skills add` 這類通用安裝器：它們只複製七個技能目錄，會漏掉 `exemplars/`、`monitor/` 和 `profile/`。
`python tools/acct_skills.py doctor --target <目錄>` 會報告這種狀態，並給出修復用的安裝指令。

外掛和擴充是唯讀副本，每次更新都會被取代，所以寫在技能旁邊的內容會遺失：領域畫像、
追蹤紀錄和儲存的工作。適合試用。日常使用請複製儲存庫並執行上面的安裝程式，它把技能連結到
你的工作副本，這些目錄得以保留。

安裝程式把七個技能目錄以及 `skills/exemplars/`、`skills/monitor/` 和私有的 `skills/profile/` 連結到代理的 skills
目錄，儲存庫始終是唯一來源。無法建立連結時加上 `--mode copy`。安裝後請開啟新的工作階段。

已測試：Windows 上向 Claude Code 的連結安裝和複製安裝；用 `claude plugin validate` 驗證
Claude Code 外掛清單；Codex 在 Windows（CLI 0.180.0）和 Linux 上從連結安裝和本機外掛兩種方式
都識別並載入了全部七個技能；評審測試分別用 Claude 模型和 Codex 中的 GPT 執行過。Gemini 的
目錄位置和擴充檔案依據其文件撰寫，尚未完整實測。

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

更新會保留收件匣檔案、你自己的卡片、領域畫像、追蹤紀錄和 PDF。如果你修改過某個程式檔案，`update` 會停下並指出它；`install --force` 會換成發布版本，不會動你的資料。**從 0.6.2 或更早版本升級：** 先執行 `git pull --ff-only`，再執行 `python tools/acct_skills.py update --no-pull`，然後執行 `status`；儲存庫根目錄下殘留的 `profile/`、`monitor/` 或收件匣檔案會被複製到 `skills/`，確認後請自行刪除舊目錄。

## 按你的領域調整

儲存庫中發布的範圍（`skills/acct-common/references/research-scope.md`）是中性的：任何會計領域、
公開資料、TAR/JAR/JAE。適配你的領域有三種方式，從輕到重：

- **只管這一次：** 在提問裡直接說，例如「這次我做 A 股審計，偏檔案研究，只用公開公告，不假設我有 CSMAR、CNRDS 或 WRDS。無須保存畫像。」不會寫入任何檔案。
- **快速畫像，不用論文：** 說「快速畫像」。只問三個問題：領域和方法、你能用的資料庫、目標期刊和市場。審計、稅務、管理會計、財務報告、實驗研究都有起步範本。寫明能用的資料庫後，評審不再把資料得分限制在 3 分。
- **用論文建立畫像：** 把你領域的論文交給 `acct-field-adapter`
（PDF 放在 `skills/exemplars/inbox/`，或在聊天中上傳）。它為每篇論文寫一張卡片，並在 `skills/profile/`
中產生領域畫像；該目錄被 git 忽略，不會發布。每個技能在預設範圍之後載入這份畫像。

- 少於 5 篇只產生卡片；5 到 9 篇產生「暫定」畫像；10 篇以上（其中 5 篇通讀）產生完整畫像。
- 畫像可以改變範圍、例子、主題群、期刊和追蹤詞，不會改變證據規則、淘汰測試、評分維度、
  權重和區間。
- `python tools/acct_skills.py profile status` 檢視；`profile reset` 刪除並恢復預設。
- 你自己的論文卡片存放在 `skills/profile/cards/`，有獨立的索引，更新時會保留；內建範例卡片唯讀。
  `python tools/acct_skills.py cards --query 關鍵詞` 同時列出兩類卡片；`cards --export 目錄` 匯出你自己的卡片。

## 論文取得與可選連接器

出版商網站拒絕自動存取，因此檢索和追蹤技能按工作階段實際具備的取得級別運作
（`skills/acct-common/references/paper-access.md`）：

| 級別 | 工作階段具備 | 可以期待 |
|---|---|---|
| A | 只有對話 | 依據你貼上或上傳的內容 |
| B | 網頁搜尋和上傳（聊天應用） | 透過搜尋發現論文；全文來自聊天工具能開啟的文章頁面，或你上傳的 PDF |
| C | 命令列和網路（命令列代理） | 索引查詢、期刊訂閱源、把開放版本當作檔案閱讀 |
| D | C 加上你啟用的連接器 | 需要你自己瀏覽器的頁面；資料核對 |

`docs/mcp-setup.md` 記錄了三個連接器：由你自己操作的瀏覽器、用於 WRDS 可行性核對的
研究資料連接器，以及讀取已知公開網頁的閱讀器。三者都需要你主動啟用：安裝或更新技能
不會設定任何連接器，金鑰不會提交。你可以自己執行指令，也可以讓 Claude Code 或 Codex
在你核准它說明的具體變更（工具、版本、指令、路徑、存取的網站、移除方法）之後代為執行。
`python tools/acct_skills.py connectors` 只印出它們的狀態。

## 在網頁聊天中使用

```text
python tools/build_bundle.py
```

會產生 `dist/`（被 git 忽略）：每個技能一個 Markdown 檔案、一個 `acct-all-skills.md`，
以及每個技能一個 zip。上傳檔案，說明需求，再上傳關鍵論文的 PDF。那裡的取得級別是 A 或 B。每個打包檔都包含該技能引用的全部檔案；技能以外的檔案標為「(not included)」，私人目錄標為「(private, not included)」。

## 目錄結構

```text
skills/acct-common/                共用規則、研究範圍、期刊視角
skills/acct-idea-optimizer/        選題產生與完善
skills/acct-idea-reviewer/         選題評審
skills/acct-literature-searcher/   最接近文獻檢索（一次性）
skills/acct-literature-monitor/    新文獻持續追蹤
skills/acct-paper-to-card/         把一篇論文做成範例卡片
skills/acct-field-adapter/         根據你的論文建立私有領域畫像
skills/exemplars/                  21 張論文卡片、綜合分析、閱讀清單
skills/monitor/                    追蹤技能的紀錄與報告（僅本機，不發布）
skills/profile/                    你的領域畫像和追蹤清單（僅本機，不發布）
evaluation/                 測試案例與評審結果
docs/mcp-setup.md           可選連接器：設定、檢查、移除
tools/acct_skills.py        安裝、更新、狀態、排程、連接器、畫像
tools/build_bundle.py       產生網頁聊天用的打包檔（寫入 dist/）
tools/stage_plugin.py       從已追蹤檔案產生乾淨的外掛副本（寫入 dist/plugin-stage）
tools/check_repo.py         發布前的檢查（檢查解壓副本時用 --archive-only）
tests/                      離線測試：python -m unittest discover -s tests
AGENTS.md                   任何模型如何使用這些技能
work/                       儲存的選題卡片與評審（不會提交）
```

## 已知侷限

- **校準樣本少。** 評審的高分錨點基於七篇已發表論文，其中四篇來自同一期刊，全部是檔案研究；沒有稅務、實驗或分析式研究的錨點。人工標註只來自一位研究者。
- **JAE 的範圍取自出版商目錄頁。** 作者指南的內容來自擁有者提供的摘要，未直接讀取。
- **評估有限。** 弱選題案例是人工建構的，而且比已發表論文的案例短；強選題案例同時也是評分標準的錨點，
  所以僅憑「分得開」還不足以說明判斷力。見 `evaluation/results.md`。
- **出版商網站拒絕自動存取。** 檢索使用 Crossref 和 OpenAlex，再為每篇接近的論文比對開放版本（SSRN 紀錄、NBER、機構典藏、作者網頁）；沒有開放版本的論文只讀摘要並列出供你自行開啟；在聲稱
  重疊之前仍須閱讀論文。除非提供 PDF，追蹤掃描只讀摘要。
- **部分功能測試較少。** 領域適配已在另一個領域（審計）上執行過；網頁聊天打包檔已產生並檢查，但尚未在聊天應用中實際使用；連接器指令尚未實際執行。
- **掃描按需執行。** 文獻追蹤沒有排程。
- **指令為英文，回答用你的語言。** 技能檔案以英文撰寫，每個技能的描述都包含簡體和繁體中文的觸發詞。用英文、简体中文或繁體中文提問，就會用同一種語言回答。
- **結論只是「是否值得繼續投入」的建議**，不是對錄用的預測。

## 致謝

感謝 mikubaka88 及其貢獻者的 [CCFA-Skills](https://github.com/mikubaka88/CCFA-Skills)。
我們參考了這套面向電腦科學會議論文的技能，來建構這套會計研究技能：入口精簡、知識下沉到
參考檔案的結構，評審與完善分離，證據規則，以及帶錨點的評審格式，都來自它的設計。
會計部分的內容是新寫的。

感謝 [evewyyy](https://github.com/evewyyy) 對這套技能所做的人工檢查和提出的回饋意見。

我們借助 [Codex](https://github.com/codex) 中的 OpenAI GPT，驗證了全部七個技能在 Windows 上的安裝和載入，
並發現了儲存庫檢查腳本中的兩處問題。

## 授權

MIT。CCFA-Skills 採用 MIT 授權，其版權聲明保留在 [LICENSE](LICENSE) 中；另見
[NOTICE.md](NOTICE.md)。
