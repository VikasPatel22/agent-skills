# Vikas Patel — Production Agent Skills Suite

A curated registry of production-grade, deterministic skills and operational specifications for autonomous AI agents, coding assistants, and multi-agent systems.

Authored and engineered by **Vikas Patel** ([Portfolio](https://builtbyvikas.pages.dev) · [GitHub](https://github.com/VikasPatel22)).

---

## The Core Production Skills Suite

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                                     Vikas Patel Production Agent Skills Suite                                                      │
├────────────────────┬───────────────────────┬───────────────────────────┬────────────────────────┬──────────────────────┬─────────────────┬─────────┤
│  frontend-design   │     loop-governor     │    grounding-verifier     │    frontier-harness    │    chaos-breaker     │ search-harness  │   tui-  │
│      (UI / UX)     │   (Runtime Safety)    │     (Truth & Fact RAG)    │  (Execution & Sandbox) │ (Adversarial Stress) │ (Free Web Intel)│ harness │
│  Bespoke human UIs │ 24.3μs loop governor  │  9.4ms factual verifier   │  Surgical line diffs,  │ Fuzzing, fault breaks│ 0.37ms scraper, │ Shimmer │
│  with 0 AI tells   │ & anti-thrash breaker │  & numerical drift audit  │  subagents, /undo & ops│ & self-healing triage│ free DDG search │ diff UI │
└────────────────────┴───────────────────────┴───────────────────────────┴────────────────────────┴──────────────────────┴─────────────────┴─────────┘
```

---

## Published Skills Directory

| Skill | Category | Description | Tools & Specs |
| :--- | :--- | :--- | :--- |
| **[`frontier-harness`](./frontier-harness/SKILL.md)** | **Agent Execution & Safety** | Surgical diffing (`edit_file`), subagent triad delegation (Explorer, Implementer, Verifier), Docker container sandboxing, interactive visual diff approval (`+6 -1`), and time-travel rewind. Powered by [`frontierharness`](https://pypi.org/project/frontierharness/). | [SKILL.md](./frontier-harness/SKILL.md)<br/>[`harness_ctl.py`](./frontier-harness/scripts/harness_ctl.py) |
| **[`search-harness`](./search-harness/SKILL.md)** | **Free Web Intelligence** | 100% subscription-free live web search (DuckDuckGo, SearXNG, Wikipedia), Firecrawl-killer in-memory HTML to Markdown scraper in 0.37ms, recursive crawler, and sub-0.05ms GroundAnchor audit. Powered by [`searchharnes`](https://pypi.org/project/searchharnes/). | [SKILL.md](./search-harness/SKILL.md)<br/>[`web_search.py`](./search-harness/scripts/web_search.py) |
| **[`tui-harness`](./tui-harness/SKILL.md)** | **Terminal Cockpit & UI** | 24-bit TrueColor shimmer wave reasoning animation, 20+ spinner catalog, KaTeX LaTeX-to-Unicode math rendering, and live side-by-side Git Diff TUI. Powered by [`tuiharness`](https://pypi.org/project/tuiharness/). | [SKILL.md](./tui-harness/SKILL.md)<br/>[`tui_ctl.py`](./tui-harness/scripts/tui_ctl.py) |
| **[`loop-governor`](./loop-governor/SKILL.md)** | **Agent Loop Safety** | High-frequency circuit breaker halting infinite loops, ping-pong tool thrashing (<100μs), and error vortices before token budget exhaustion. Powered by [`loopcircuit`](https://pypi.org/project/loopcircuit/). | [SKILL.md](./loop-governor/SKILL.md)<br/>[`audit_loop.py`](./loop-governor/scripts/audit_loop.py) |
| **[`grounding-verifier`](./grounding-verifier/SKILL.md)** | **Deterministic RAG** | Sub-50ms CPU verifier auditing agent responses against source context. Detects numerical drift, polarity flips, and strips hallucinations with zero API costs. Powered by [`groundanchor`](https://pypi.org/project/groundanchor/). | [SKILL.md](./grounding-verifier/SKILL.md)<br/>[`verify_grounding.py`](./grounding-verifier/scripts/verify_grounding.py) |
| **[`chaos-breaker`](./chaos-breaker/SKILL.md)** | **Adversarial Stress-Testing** | Relentless "Red Team" chaos monkey protocol. Attacks newly authored code with boundary mutations (nulls, NaNs, type inversions, injection probes), generates forensic breakage reports, and executes self-healing remediation. | [SKILL.md](./chaos-breaker/SKILL.md)<br/>[`chaos_fuzz.py`](./chaos-breaker/scripts/chaos_fuzz.py) |
| **[`frontend-design`](./frontend-design/SKILL.md)** | **Bespoke UI / UX** | Operational constraints forcing agents to build human-crafted, non-AI-generated interfaces with strict typographic ratios, tinted neutrals, and accessibility floors. | [SKILL.md](./frontend-design/SKILL.md)<br/>[`lint_design.py`](./frontend-design/scripts/lint_design.py)<br/>[`showcase.html`](./frontend-design/examples/showcase.html) |

---

## ⚡ Quickstart: 1-Click Universal Installation

Deploy all skills directly into your local agent environment with a single terminal command:

### On Windows (PowerShell):
```powershell
# Installs globally to ~/.gemini/config/skills:
powershell -ExecutionPolicy Bypass -File .\install.ps1 -Target global

# Or install to a custom directory on your machine:
powershell -ExecutionPolicy Bypass -File .\install.ps1 -CustomPath "D:\my-custom-skills"
```

### On macOS / Linux (Bash):
```bash
# Global installation:
bash install.sh global

# Or install to a custom directory:
bash install.sh custom /path/to/custom/skills
```

---

## Verified Benchmarks

* **`frontierharness`**: **1.08 ms** read P50, **2.38 ms** write P50, **8.03 ms** surgical diff P50, 31/31 unit tests passing, zero dependencies.
* **`loopcircuit`**: **24.3 μs** P50 per-step overhead (sub-1ms verified), **4,690+ tool ops/sec**, **0.8 μs** recovery prompt synthesis.
* **`groundanchor`**: **9.4 ms** P50 verification latency, **100.0% recall** on numerical drift & polarity inversions, **1.1 ms** automated response sanitization.
* **`searchharnes`**: **0.374 ms** HTML-to-Markdown parse (2.67M docs/sec), **0.021 ms** grounding verification (48M audits/sec), zero dependencies.
* **`tuiharness`**: **0.054 ms** LaTeX math parse, **0.059 ms** markdown render, **0.103 ms** surgical diff render, 24-bit TrueColor.

---

## License

MIT License. Designed and maintained by Vikas Patel.
