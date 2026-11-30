---
name: tui-harness
description: >-
  High-performance Terminal User Interface (TUI), 24-bit TrueColor shimmer wave reasoning animation,
  20+ spinner catalog, KaTeX math-to-Unicode renderer, and live Git Diff TUI for AI agents. Powered by tuiharness.
---

# High-Performance Agent Terminal UI & Cybernetic Cockpit Specification

**Engine:** `tuiharness` ([PyPI v0.1.0](https://pypi.org/project/tuiharness/))  
**Author:** Vikas Patel ([Portfolio](https://builtbyvikas.pages.dev) · [GitHub](https://github.com/VikasPatel22))  
**Purpose:** Provide autonomous AI agents with high-performance terminal user interfaces, 24-bit TrueColor shimmer wave reasoning animations, KaTeX-to-Unicode math rendering, and live interactive git diff visualizers.

---

## 1. Core Visual Capabilities

`tuiharness` brings modern, cybernetic terminal capabilities to agent runtimes without heavyweight external curses/TUI dependencies:

1. **24-Bit TrueColor Shimmer Waves (30-60 FPS)**: Renders sweeping sinusoidal color gradients across reasoning text to indicate live agent thought processes.
2. **20+ Spinner Catalog**: Smooth ANSI spinners with auto-detection of terminal UTF-8 capabilities (`dots`, `arc`, `cyber`, `matrix`, `pulse`, etc.).
3. **KaTeX / LaTeX Math to Terminal Unicode**: Fast in-memory parsing converting LaTeX formulas (e.g. `\Delta F_0 = \sum_{i=1}^N \alpha_i \sqrt{\theta_i}`) directly into readable terminal Unicode in **0.054ms**.
4. **Live Surgical Git Diff TUI**: Unified and side-by-side terminal diffs with intraline character-level word highlighting and box-drawing borders.
5. **Zero External Dependencies**: 100% pure Python standard library (`sys`, `time`, `threading`, `re`, `os`). Consumes < 1MB RAM.

---

## 2. Core Python SDK Patterns

### Pattern A: 24-Bit TrueColor Shimmer Reasoning Animation

```python
import time
from tuiharness import TUIHarness

tui = TUIHarness(theme="cyberpunk")

# Sweeps a luminous shimmer gradient while the agent reasons
with tui.shimmer("Synthesizing architectural reasoning trace..."):
    time.sleep(1.5)

print("Reasoning complete.")
```

### Pattern B: Surgical Git Diff TUI (Unified & Side-by-Side)

```python
old_code = """def connect(timeout=10):
    return open_socket(timeout)
"""

new_code = """def connect(timeout=30, retries=3):
    return open_socket(timeout, retries=retries)
"""

# Render side-by-side terminal diff with intraline word highlights:
diff_output = tui.diff("network/client.py", old_code, new_code, side_by_side=True)
print(diff_output)
```

### Pattern C: LaTeX / KaTeX Math to Terminal Unicode

```python
# Renders formulas directly into Unicode with sub-0.1ms parse latency:
latex_formula = r"\Delta F_0 = \sum_{i=1}^N [ \alpha_i \cdot \sqrt{\theta_i} ] + \lambda \cdot \|\theta\|^2"
tui.print_math(latex_formula)
```

### Pattern D: Spinner Context Manager

```python
# Run any task with an animated cyber spinner:
with tui.spinner("Executing sandboxed unit test suite...", style="cyber"):
    run_tests()
```

---

## 3. CLI Commands

```bash
# Launch interactive visual demonstration
tuiharness demo

# Inspect side-by-side diff between two files
tuiharness diff file_a.py file_b.py --side-by-side

# Run sub-millisecond latency benchmarks
tuiharness benchmark
```

---

## 4. Empirical Benchmarks

Benchmarked locally on Python 3.11 with zero external runtime dependencies (1,000 iterations):

| Metric | P50 Latency | Throughput | Zero Dependency |
| :--- | :--- | :--- | :---: |
| **LaTeX Math Parse** | **0.054 ms** / formula | 18,500+ formulas/sec | Pure Python |
| **Markdown Render** | **0.059 ms** / document | 16,900+ docs/sec | Pure Python |
| **Surgical Diff Render** | **0.103 ms** / diff | 9,700+ diffs/sec | Pure Python |
