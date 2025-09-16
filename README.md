# NIST Agentic Workflow

Automates retrieval of recent **NIST SP 800** updates, extracts content, filters for **software-engineering relevance**, and generates a concise **Markdown summary**. Optionally, it opens a **GitHub Pull Request** with the latest summary.

Repo: `VaishnaviVatti27/agenticAI_workflow_NIST`

---

## What it does

1. **Search** trusted NIST sources (CSRC / NIST / NVL) for the latest SP 800 items.  
2. **Extract** pages to Markdown (PDFs skipped by default).  
3. **Filter** for topics that matter to software teams: SDLC/SSDF, CI/CD, IaC, code review, SAST/DAST, SBOM, supply chain, containers/cloud, and handling CUI/PII.  
4. **Summarize** into a single `nist_summary.md`.  
5. **Publish (optional)**: open a PR adding/updating `summaries/nist_summary.md`.

---

## Project layout

```
app/
  main.py         # CLI entry point
  agents.py       # LangGraph wiring
  search.py       # DuckDuckGo (ddgs) search
  extract.py      # fetch and convert to Markdown
  filter.py       # keep only software/IT-relevant sections
  summarize.py    # final one-page Markdown summary
  publish.py      # optional PR creation
  llm.py          # LLM wrapper
requirements.txt
Dockerfile
.env.example      # copy to .env and fill in
nist_summary.md   # sample output (optional)
```

---

## Prerequisites

- Python **3.10+**
- An **OpenAI API key** (default model: `gpt-4o-mini`)
- (Optional) GitHub repo + a fine-grained PAT if you want auto-PRs

---

## Setup

```powershell
# 1) Clone
git clone https://github.com/VaishnaviVatti27/agenticAI_workflow_NIST.git
cd agenticAI_workflow_NIST

# 2) Virtual env
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -U pip wheel setuptools
.\.venv\Scripts\python.exe -m pip install -r requirements.txt

# 3) Copy env template
copy .env.example .env
```

Edit `.env`:

```ini
# LLM provider + model
LLM_PROVIDER=openai
OPENAI_API_KEY=YOUR_OPENAI_KEY
OPENAI_MODEL=gpt-4o-mini

# Search topic (default)
TOPIC=site:csrc.nist.gov/publications/detail ("SP 800-171" OR "SP 800-53" OR "SP 800-218" OR SSDF) NOT filetype:pdf
TOP_K=15

# Optional: GitHub PR publishing
# GITHUB_TOKEN=ghp_your_fine_grained_pat
# GITHUB_REPO=VaishnaviVatti27/agenticAI_workflow_NIST
# GITHUB_BASE_BRANCH=main
# GITHUB_DOCS_DIR=summaries
```

> `.env` is ignored by Git; don’t commit secrets.

---

## Run

### Generate a summary (default topic)

```powershell
.\.venv\Scripts\python.exe -m app.main --out nist_summary.md
```

### Override the topic (PowerShell examples)

```powershell
$Q = 'site:csrc.nist.gov/publications/detail ("SP 800-53" OR SSDF) NOT filetype:pdf'
.\.venv\Scripts\python.exe -m app.main --topic "$Q" --out nist_summary.md
```

Or inline with escaped quotes:

```powershell
.\.venv\Scripts\python.exe -m app.main --topic "site:csrc.nist.gov ""SP 800-171"" NOT filetype:pdf" --out nist_summary.md
```

---

## Publish as a Pull Request (optional)

1) In `.env` set:

```ini
GITHUB_TOKEN=ghp_your_fine_grained_pat   # repo-scoped
GITHUB_REPO=VaishnaviVatti27/agenticAI_workflow_NIST
GITHUB_BASE_BRANCH=main
GITHUB_DOCS_DIR=summaries
```

Token permissions (fine-grained PAT):
- Repository access: this repo
- **Contents**: Read & Write
- **Pull requests**: Read & Write

2) Run:

```powershell
.\.venv\Scripts\python.exe -m app.main --publish --out nist_summary.md
```

This creates/updates `summaries/nist_summary.md` and opens a PR.  
The console prints the PR URL.

---

## Docker (optional)

```bash
docker build -t nist-agent .
docker run --rm -e OPENAI_API_KEY=YOUR_KEY nist-agent
```

Custom topic:

```bash
docker run --rm -e OPENAI_API_KEY=YOUR_KEY -e TOPIC='site:csrc.nist.gov "SP 800-171" NOT filetype:pdf' nist-agent
```

---

## Troubleshooting

**PowerShell script execution disabled**  
Run as Admin once:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

**Push blocked by secret scanning**  
If a real key was committed, remove it, amend, and force-push:
```powershell
git rm --cached .env
git commit --amend --no-edit
git push -f origin main
```
Rotate the leaked key in your provider.

**Search returns “No results found.”**  
Use a simpler query first:
```powershell
.\.venv\Scripts\python.exe -m app.main --topic 'site:csrc.nist.gov "SP 800-171"' --out nist_summary.md
```

**Proxy/Firewall**  
If your network blocks DuckDuckGo or outbound requests, try another network.

---

## Notes

- The LangGraph pipeline is: `search → extract → filter → summarize → (publish)`.
- Filtering is opinionated toward software/security engineering and SSDF-aligned practices.
- PDFs are excluded by default via the query; you can include them by removing `NOT filetype:pdf`.

---

## Contributing

Small, focused PRs are welcome (linting, tests, GitHub Action for scheduled runs, PDF parsing improvements).

---

## License

Add a license (MIT/Apache-2.0/BSD-3-Clause) if you plan to open-source.

---

### Quick sanity check

```powershell
.\.venv\Scripts\python.exe -c "from app.config import settings; print('provider=',settings.llm_provider); print('has_key=',bool(settings.openai_api_key)); print('topic=',settings.topic[:80]+'...'); print('top_k=',settings.top_k)"
```
