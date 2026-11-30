# Vikas Patel — Production Agent Skills Suite

A curated registry of production-grade, deterministic skills and operational specifications for autonomous AI agents, coding assistants, and multi-agent systems.

Authored and engineered by **Vikas Patel** ([Portfolio](https://builtbyvikas.pages.dev) · [GitHub](https://github.com/VikasPatel22)).

---

## The Core Penta-Suite

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                       Vikas Patel Production Agent Skills Suite                                        │
├────────────────────┬───────────────────────┬───────────────────────────┬────────────────────────┬──────────────────────┤
│  frontend-design   │     loop-governor     │    grounding-verifier     │    frontier-harness    │    chaos-breaker     │
│      (UI / UX)     │   (Runtime Safety)    │     (Truth & Fact RAG)    │  (Execution & Sandboxing│ (Adversarial Stress) │
│  Bespoke human UIs │ 24.3μs loop governor  │  9.4ms factual verifier   │  Surgical line diffs,  │ Fuzzing, fault breaks│
│  with 0 AI tells   │ & anti-thrash breaker │  & numerical drift audit  │  subagents, /undo & ops│ & self-healing triage│
└────────────────────┴───────────────────────┴───────────────────────────┴────────────────────────┴──────────────────────┘
```

---

## Published Skills Directory

| Skill | Category | Description | Tools & Specs |
| :--- | :--- | :--- | :--- |
| **[`frontier-harness`](./frontier-harness/SKILL.md)** | **Agent Execution & Safety** | Surgical diffing (`edit_file`), subagent triad delegation (Explorer, Implementer, Verifier), Docker container sandboxing, interactive visual diff approval (`+6 -1`), and time-travel rewind. Powered by [`frontierharness`](https://pypi.org/project/frontierharness/). | [SKILL.md](./frontier-harness/SKILL.md)<br/>[`harness_ctl.py`](./frontier-harness/scripts/harness_ctl.py) |
| **[`chaos-breaker`](./chaos-breaker/SKILL.md)** | **Adversarial Stress-Testing** | Relentless "Red Team" chaos monkey protocol. Attacks newly authored code with boundary mutations (nulls, NaNs, type inversions, injection probes), generates forensic breakage reports, and executes self-healing remediation. | [SKILL.md](./chaos-breaker/SKILL.md)<br/>[`chaos_fuzz.py`](./chaos-breaker/scripts/chaos_fuzz.py) |
| **[`frontend-design`](./frontend-design/SKILL.md)** | **Bespoke UI / UX** | Operational constraints forcing agents to build human-crafted, non-AI-generated interfaces with strict typographic ratios, tinted neutrals, and accessibility floors. | [SKILL.md](./frontend-design/SKILL.md)<br/>[`lint_design.py`](./frontend-design/scripts/lint_design.py)<br/>[`showcase.html`](./frontend-design/examples/showcase.html) |
| **[`loop-governor`](./loop-governor/SKILL.md)** | **Agent Loop Safety** | High-frequency circuit breaker halting infinite loops, ping-pong tool thrashing (<100μs), and error vortices before token budget exhaustion. Powered by [`loopcircuit`](https://pypi.org/project/loopcircuit/). | [SKILL.md](./loop-governor/SKILL.md)<br/>[`audit_loop.py`](./loop-governor/scripts/audit_loop.py) |
| **[`grounding-verifier`](./grounding-verifier/SKILL.md)** | **Deterministic RAG** | Sub-50ms CPU verifier auditing agent responses against source context. Detects numerical drift, polarity flips, and strips hallucinations with zero API costs. Powered by [`groundanchor`](https://pypi.org/project/groundanchor/). | [SKILL.md](./grounding-verifier/SKILL.md)<br/>[`verify_grounding.py`](./grounding-verifier/scripts/verify_grounding.py) |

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

---

## License

MIT License. Designed and maintained by Vikas Patel.
