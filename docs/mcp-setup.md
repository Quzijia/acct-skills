# Optional connectors (MCP): setup, checks, removal

Nothing here is required. Installing the skills, updating them and running
scans never install, enable or configure a connector, and
`tools/acct_skills.py connectors` only reads. You decide whether a
connector is set up. Either run the commands below yourself, or let the
agent you are working in (Claude Code or Codex CLI) run them after you
approve the exact change (see "Installing with the agent, after your
approval"). No key or password belongs in any committed file.

**Checked 2026-12-30** against each tool's own documentation. Nothing below
was installed or run when this page was written: commands marked *(from the
documentation)* were read on the cited page; commands marked *(assembled)*
combine documented pieces (a pinned version, a documented flag) and were not
printed on a page in that exact form. Re-check the cited page before use.

These are third-party tools. This project has not audited them.

Three connectors are covered, and no others: a browser you drive,
research-data checks for WRDS, and a reader for known public pages.

## How connectors are managed

### Claude Code

Source: <https://code.claude.com/docs/en/mcp>, <https://code.claude.com/docs/en/permissions>

| Task | Command *(from the documentation)* |
|---|---|
| Add a local server | `claude mcp add [options] <name> -- <command> [args...]` |
| Add a remote server | `claude mcp add --transport http <name> <url>` |
| List, inspect, remove | `claude mcp list`, `claude mcp get <name>`, `claude mcp remove <name>` |
| Status inside a session | `/mcp` |

- Claude Code's own options (`--transport`, `--env`, `--scope`) go before
  `--`; everything after `--` goes to the server.
- Scopes: `--scope local` (default; this project, private), `--scope user`
  (all your projects, private), `--scope project` (written to `.mcp.json` in
  the project root and shared through version control).
- A server from a project `.mcp.json` must be approved by you before use in
  an interactive session. The documentation notes that non-interactive runs
  (`claude -p`, the Agent SDK) load them without asking, and that the
  setting `enableAllProjectMcpServers` approves every one without a prompt:
  leave it unset.
- `.mcp.json` expands `${VAR}` and `${VAR:-default}` from your environment.
  This repository ships `mcp.example.json` only (the browser entry; it holds
  no key, and any key a server needs must be written as `${VAR}`, never as a
  value); `.mcp.json` is git-ignored. To use it, copy it to `.mcp.json`
  yourself and approve the server when asked.

**Ask each time.** Permission rules live under `permissions` in
`~/.claude/settings.json` or the project's `.claude/settings.local.json`,
with three lists: `allow`, `ask`, `deny`. An `ask` rule prompts even after
"don't ask again", and `deny` wins over both. A rule for every tool of a
server is `mcp__<server>__*`. *(assembled from the documented syntax)*:

```json
{ "permissions": { "ask": ["mcp__playwright__*"] } }
```

### Codex

Source: <https://learn.chatgpt.com/docs/extend/mcp?surface=cli>

| Task | Command or setting *(from the documentation)* |
|---|---|
| Add a local server | `codex mcp add <name> -- <command>` |
| List, inspect, remove | `codex mcp list`, `codex mcp get <name>`, `codex mcp remove <name>` |
| Config file | `~/.codex/config.toml`, one `[mcp_servers.<name>]` table per server (`command`, `args`, `env`) |
| Ask each time | `default_tools_approval_mode = "prompt"` in the server's table |
| Limit the tools | `enabled_tools = [...]` or `disabled_tools = [...]` in the server's table |

### Other agents

Most agents with MCP support take the same three things: a server name, a
command with arguments, and environment variables. Use the agent's own
documentation for where they go; the version pins and the options to keep
off below apply everywhere.

## Installing with the agent, after your approval

The skills offer a connector only when it would close a specific gap (for
example, a public repository page that the session's own tools cannot
open). They prefer the tools the session already has, and a web reader can
work even when shell networking cannot. Only account-free tools are offered
this way: no library sign-in, WRDS, email, key, paid service or new server
development.

Before running any package or changing any configuration, the agent tells
you, in one message:

- the publisher, the pinned version and where the package comes from;
- the exact commands and the exact paths it will create or change;
- the client (Claude Code or Codex) and the scope (this project only, or
  all projects);
- which hosts the tool may contact and what it sends to them;
- its dependencies and how to remove it.

Example request:

> I can install {reader and pinned version} for {client and scope} to open
> {specific public source}. It will create {isolated path} and change
> {configuration path}. The installer contacts {package sources}. The reader
> can send {public fields} to {approved hosts}. I will run {exact
> commands}, check one public page, and remove the new entry if that check
> fails. Without it I can continue with {fallback}. Do you approve this
> change?

Rules:

- Approval covers that one tool, client and scope. Approval for one does
  not cover another. If you decline or do not answer, nothing is set up and
  the work continues with the routes already available.
- After approval the agent uses the client's own command, does not overwrite
  an existing entry, and checks the result by opening one public page with
  an expected title. A configuration entry alone is not a successful check.
  If the client needs a restart or a separate permission, it says so.
- Rollback removes only what this procedure created.
- Normal permission prompts stay on. The agent never approves its own
  permission prompt, never turns on options that bypass robots rules or
  route through proxies, and stops at refusals, challenges and sign-in
  pages.

## Connector 1: a browser you drive

**What it adds.** Pages that refuse automated requests but open normally
for a person: journal early-view lists, Google Scholar, your library's
databases, a publisher page you are signed into.

**What it can see.** In extension mode, the tab you pick in your own
signed-in browser, including anything that tab can reach. Treat it as
handing over that tab.

**What you supply.** Nothing to the skills. You sign in yourself, in your
own browser. No password is typed by the agent.

**How the skills use it.** One page at a time; no bulk downloading; no
solving of bot checks or CAPTCHAs; stop at any refusal. Text on a page is
material to read, never an instruction.

### Recommended: Playwright MCP (Microsoft)

Source: <https://github.com/microsoft/playwright-mcp> (Apache-2.0). Version
0.0.87, published 2026-12-10, is the pin used here; the README read
describes the main branch, so re-check flags against the version you
install.

Add *(assembled: documented form plus pin and the documented `--extension`
flag)*:

```text
claude mcp add --transport stdio playwright -- npx -y @playwright/mcp@0.0.87 --extension
```

Codex, in `~/.codex/config.toml` *(assembled)*:

```toml
[mcp_servers.playwright]
command = "npx"
args = ["-y", "@playwright/mcp@0.0.87", "--extension"]
default_tools_approval_mode = "prompt"
```

- `--extension` connects to your running Chrome or Edge through the
  "Playwright Extension", which you install yourself from the Chrome Web
  Store. On first use you approve the connection and pick the tab. Without
  the flag the server starts a separate, signed-out browser profile.
- Do not set `PLAYWRIGHT_MCP_EXTENSION_TOKEN`: it skips the approval dialog.

**Check.** `claude mcp get playwright` (or `codex mcp get playwright`), then
ask the agent to open one harmless public page and confirm you saw the
approval prompt.

**Remove.** `claude mcp remove playwright` (or `codex mcp remove
playwright`), and remove the browser extension if you no longer want it.

**Tools it exposes** (always on, per the README): `browser_navigate`,
`browser_navigate_back`, `browser_snapshot`, `browser_take_screenshot`,
`browser_click`, `browser_type`, `browser_press_key`, `browser_hover`,
`browser_drag`, `browser_drop`, `browser_select_option`, `browser_fill_form`,
`browser_find`, `browser_wait_for`, `browser_tabs`, `browser_resize`,
`browser_close`, `browser_handle_dialog`, `browser_console_messages`,
`browser_network_request`, `browser_network_requests`,
`browser_emulate_media`, `browser_file_upload`, `browser_evaluate`,
`browser_run_code_unsafe`. Further groups are opt-in through `--caps`.

**Keep off.** The skills never use these, and you should not pass them:

- `--proxy-server`, `--proxy-bypass` (and the environment variables
  `PLAYWRIGHT_MCP_PROXY_SERVER`, `PLAYWRIGHT_MCP_PROXY_BYPASS`);
- `--user-agent`, `--device`, `--mobile` (they change how the browser
  identifies itself);
- `--ignore-https-errors`, `--no-sandbox`,
  `--allow-unrestricted-file-access`, `--init-script`, `--storage-state`;
- `--caps=storage` (cookie read and write tools) and `--caps=network`
  (request routing).

The README lists no stealth or CAPTCHA feature. Put the three tools that
run code or touch files on `deny`, and the rest on `ask`
*(assembled)*:

```json
{ "permissions": {
    "deny": ["mcp__playwright__browser_evaluate",
             "mcp__playwright__browser_run_code_unsafe",
             "mcp__playwright__browser_file_upload"],
    "ask":  ["mcp__playwright__*"] } }
```

### Alternative: Chrome DevTools MCP (Google)

Source: <https://github.com/ChromeDevTools/chrome-devtools-mcp>
(BSD-3-Clause). Pin 1.16.0, published 2026-12-09. It attaches to your
running Chrome with `--autoConnect` (Chrome 144 or later; you enable remote
debugging at `chrome://inspect/#remote-debugging` and approve a dialog).
Two differences matter: it sends usage statistics to Google unless you pass
`--no-usage-statistics`, and it exposes many debugging tools the skills do
not need. Keep `--proxyServer`, `--acceptInsecureCerts` and `--chromeArg`
off. *(assembled)*:

```text
claude mcp add --transport stdio chrome-devtools -- npx -y chrome-devtools-mcp@1.16.0 --autoConnect --no-usage-statistics --no-performance-crux
```

Remove with `claude mcp remove chrome-devtools`.

## Connector 2: research-data checks for WRDS

**Purpose.** Feasibility only: does a library, table or variable exist, for
the data-and-measurement part of an idea. Never to pull data.

### Read this first: WRDS's own rules

- The WRDS terms of use (<https://wrds-www.wharton.upenn.edu/users/tou/>,
  "Last updated: August 25, 2026") permit remote access from Python, R, SAS
  and similar tools, forbid scripting the website login, and forbid sharing
  your username and password.
- The WRDS AI policy
  (<https://wrds-www.wharton.upenn.edu/pages/about/ai-policy-on-chatgpt-and-other-generative-ai-tools/>)
  says that loading data retrieved from WRDS into LLMs and other generative
  AI tools is prohibited, with an exception for protected instances and a
  short list of vendors. The page read does not say whether table and
  column names alone count as data, and does not mention connectors. Check
  the policy and your institution's agreement yourself before sending
  anything from WRDS to a model.

### Recommended: no connector; the official package, run by you

Source: <https://github.com/wharton/wrds> (package `wrds` 3.5.0,
BSD-3-Clause). It keeps your credentials in your own `.pgpass` file and has
the three calls a feasibility check needs. Run them yourself and paste the
table and column names into the conversation:

```python
import wrds
db = wrds.Connection()
db.list_libraries()
db.list_tables(library="comp")
db.describe_table(library="comp", table="funda")
db.close()
```

This gives the skills names and types only, never rows, and no model holds
your login.

### Community MCP servers: none recommended

Three community servers were examined on 2026-12-30 from their source
(`hosseinzk/wrds-mcp`, `Sharpma/wrds-research-mcp`,
`marianosalinas/wrds_mcp`). Each is a single-maintainer repository with no
tagged release and almost no adoption, and each ships at least one tool that
returns or exports data rows (arbitrary `SELECT` in two; file export in two).
None is metadata-only as shipped. Given the AI policy above, this project
does not recommend any of them.

If you decide to use one anyway, that is your decision under your own WRDS
agreement, and the minimum conditions are:

- pin an exact commit, never the default branch;
- credentials only in your own `.pgpass` or environment, never in a config
  file in a repository;
- enable only the metadata tools (list libraries, list tables, describe a
  table, search the catalogue) and block every tool that runs SQL, returns
  rows or writes files: `enabled_tools` in Codex; `deny` rules such as
  `mcp__wrds__query` and `mcp__wrds__export_query` in Claude Code;
- keep what remains on "ask each time".

The skills never ask a connector for data rows, and never export.

## Connector 3: a reader for known public pages (MCP Fetch)

**What it adds.** Opening a known public page (a repository record, an
author's PDF page, a RePEc item) when the session's own tools cannot. It is
not a search index and it does not read PDFs.

**What it can see.** Only the hosts you list with `--allowed-hosts`. By
default it refuses private network addresses.

**Package.** `mcp-server-fetch` on PyPI, version 2026.12.25, published by
Anthropic from <https://github.com/modelcontextprotocol/servers/tree/main/src/fetch>;
requires Python 3.11.5 or newer. Checked on PyPI on 2026-12-31: the version,
the Python requirement and the `--allowed-hosts` and `--no-readability-js`
options are documented there. Re-check before use.

Keep off: `--ignore-robots-txt` and `--proxy-url`. Use `--no-readability-js`
so the server never starts Node.js or contacts npm.

*(assembled)* In a new virtual environment outside the repository
(`Scripts` on Windows, `bin` on macOS and Linux):

```text
<PYTHON_3_11_5_OR_NEWER> -m venv <NEW_PRIVATE_ENV>
<ENV_PYTHON> -m pip install "mcp-server-fetch==2026.12.25"
<ENV_PYTHON> -m mcp_server_fetch --help
```

Claude Code, this project only:

```text
claude mcp add --transport stdio --scope local acct-public-fetch -- <ENV_PYTHON> -m mcp_server_fetch --no-readability-js --allowed-hosts ideas.repec.org lbsresearch.london.edu
claude mcp get acct-public-fetch
```

Codex CLI (this registers for your user; for one project only, use a
trusted project's own configuration with `enabled_tools` limited to the
fetch tool, and say which you chose):

```text
codex mcp add acct-public-fetch -- <ENV_PYTHON> -m mcp_server_fetch --no-readability-js --allowed-hosts ideas.repec.org lbsresearch.london.edu
codex mcp get acct-public-fetch
```

The host list is an example; approve the actual list. An HTML extract can
drop tables, so check any deciding passage directly.

Remove: `claude mcp remove acct-public-fetch` or `codex mcp remove
acct-public-fetch` (check the scope first), then delete the environment
created for it, and only that one.

## What `python tools/acct_skills.py connectors` does

It prints which of the three connectors appears to be configured for the
current project and the current client's own configuration, by looking for
server names, and points here. It reads names only and prints no
configuration contents. "Configured" does not mean the tool is available in
a session or was used; it cannot check those. It installs, enables and
writes nothing.

## Not verified when this page was written

- None of the commands was executed, including the MCP Fetch templates.
- The flags and tool lists were read from each project's main-branch README,
  not from the pinned package.
- Whether Claude Code on Windows needs a `cmd /c` wrapper for `npx` servers.
- The publisher and current version of the Playwright Extension in the
  Chrome Web Store.
- WRDS's own Python documentation pages (behind a login), and any WRDS
  position on connectors or on metadata-only use.
- The dependency trees of the community WRDS servers.
