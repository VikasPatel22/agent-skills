---
name: loop-governor
description: >-
  Operational governor and circuit-breaker for autonomous AI agents. Halts infinite loops,
  detects 1-step and 2-step ping-pong tool thrashing, normalizes error vortices, and injects
  surgical interventions before budget burn. Powered by loopcircuit.
---

# Autonomous Agent Loop Governor & Anti-Thrashing Specification

**Engine:** `loopcircuit` ([PyPI v0.1.0](https://pypi.org/project/loopcircuit/))  
**Author:** Vikas Patel ([Portfolio](https://builtbyvikas.pages.dev) · [GitHub](https://github.com/VikasPatel22))  
**Purpose:** Protect autonomous AI agents against runaway execution, recursive tool thrashing, oscillating state loops, and financial budget exhaustion.

---

## 1. Core Failure Modes Governed

Autonomous agents operating with tools (file editors, bash executors, web search, database connectors) routinely fall into four catastrophic execution failure traps:

1. **Exact Repetition (Period 1):** The agent repeatedly invokes the exact same tool with identical parameters (e.g. attempting to read a missing file 10 times consecutively).
2. **Ping-Pong Oscillation (Period 2):** The agent alternates back and forth between two opposing actions (e.g., `edit_file` -> `run_test` [fail] -> `revert_file` -> `edit_file` [fail]).
3. **Wandering Cycles (Period $k \ge 3$):** The agent traverses an indirect cyclic graph of three or more actions without generating forward task progress.
4. **Error Vortex:** The agent triggers the same underlying system exception repeatedly across different commands or arguments, failing to adjust its strategy.
5. **Budget Exhaustion:** Runaway loops that drain LLM token allowances or cloud API credits overnight.

---

## 2. Detection Mechanics

### 2.1 Canonical Action Hashing
To detect cycles regardless of dictionary key ordering, parameters are serialized into canonical hashes:
- Keys are sorted lexicographically before hashing.
- Whitespace and formatting noise are stripped.
- Yields a deterministic 16-character SHA-256 fingerprint per tool invocation.

### 2.2 Error Signature Normalization
Raw stack traces contain transient noise (dynamic memory pointers like `0x7fffb802`, changing line numbers, and timestamps). The normalization engine strips this noise so recurring errors match a single signature:
```text
Raw:    OperationalError: lost connection at 0x7fa8901b line 102 (time 12:00:01)
Norm:   OperationalError: lost connection at 0xADDR line N
```

---

## 3. Intervention Protocol

When thrashing is detected, the governor executes one of three policies:

| Action | Behavior | Best Used For |
| :--- | :--- | :--- |
| **`intervene`** *(Default)* | Injects a high-priority system recovery prompt into the agent's context window. Does not crash the program. | Autonomous production agents that can self-correct. |
| **`raise`** | Trips the circuit into `OPEN` state and raises `ThrashDetectedError` or `BudgetExceededError`. | Strict test harnesses and continuous integration jobs. |
| **`warn`** | Sets circuit state to `RECOVERING`, logs telemetry, and allows continued execution on probation. | Diagnostic monitoring. |

---

## 4. Production Integration Patterns

### Pattern A: Drop-in Decorator (`@governed`)

```python
from loopcircuit import governed

@governed(
    max_steps=25,
    max_cost_usd=1.00,
    repetition_threshold=3,
    oscillation_threshold=2,
    action="intervene"
)
def run_agent_task(prompt: str, breaker=None):
    for step in plan_execution():
        # Record invocation; breaker auto-injected by decorator
        intervention = breaker.record(step.tool_name, step.tool_args)
        if intervention and intervention.should_intervene:
            inject_recovery_context(intervention.recovery_prompt)
        step.execute()
```

### Pattern B: Context Manager Loop

```python
from loopcircuit import CircuitBreaker

breaker = CircuitBreaker(
    max_steps=30,
    max_cost_usd=2.50,
    repetition_threshold=3,
    on_trip="intervene"
)

while agent.has_pending_actions():
    action = agent.next_action()
    
    with breaker.step(tool=action.name, args=action.parameters) as state:
        if state.intervention:
            agent.prepend_system_message(state.intervention.recovery_prompt)
        
        result = action.run()
        state.set_result(result)
```

---

## 5. Offline Trace Auditing CLI

To audit historical agent execution logs (JSONL format):

```bash
python scripts/audit_loop.py path/to/agent_trace.jsonl --threshold 3
```

---

## 6. Verification Checklist

Before deploying an agent to production, verify:
- [ ] Hard step ceiling is configured (e.g. `max_steps=30`).
- [ ] Financial limit is set (`max_cost_usd=X.XX`).
- [ ] Repetition threshold is set between 2 and 4.
- [ ] Error vortex normalization is active with `max_consecutive_errors=3`.
- [ ] Agent listens for `state.intervention` and prepends the recovery prompt.
