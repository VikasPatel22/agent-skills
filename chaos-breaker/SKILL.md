---
name: chaos-breaker
description: >-
  Adversarial stress-testing, chaos injection, and automated self-healing protocol for AI agents.
  Attacks newly implemented code with boundary edge cases, mutational fuzzing, concurrency simulations,
  and fault injection to expose crashes before production, emitting forensic breakage reports and guiding surgical remediation.
---

# Chaos Breaker: Adversarial Stress-Testing & Self-Healing Protocol

**Author:** Vikas Patel ([Portfolio](https://builtbyvikas.pages.dev) · [GitHub](https://github.com/VikasPatel22))  
**Purpose:** Eliminates the optimism bias of AI coding agents. Forces agents to adopt an adversarial "Red Team" mindset that attacks, stress-tests, and attempts to break newly authored code before claiming completion.

---

## 1. The Anti-Optimism Directive

AI agents are inherently optimistic: they write code, test a single valid input (the "happy path"), observe a successful return, and falsely report that the feature is complete and production-ready.

**The Golden Law of Chaos Breaker:**  
> Code that has only survived its author's intended inputs is untested code.  
> You must assume the environment is hostile, users pass malicious or malformed payloads, networks disconnect midway, and disks fill up. Never declare a feature complete until it has survived intentional, systematic attack.

---

## 2. The 4-Stage Adversarial Loop

Whenever you author or modify code (functions, APIs, CLI commands, state handlers), you must execute this 4-stage protocol:

```
[ Stage 1: Diff Triage ]  Identify touched public symbols, input parameters, and assumptions.
           │
           ▼
[ Stage 2: Attack Vector Execution ]  Run the 5 adversarial vectors (Fuzzing, Faults, Boundaries).
           │
           ▼
[ Stage 3: Forensic Breakage Report ]  Catalog all unhandled crashes, memory leaks, and silent errors.
           │
           ▼
[ Stage 4: Surgical Remediation ]  Patch with defensive guards and re-attack until 100% resilient.
```

---

## 3. The 5 Adversarial Attack Vectors

### Vector 1: Boundary & Type Inversion
Never test numbers with just `1` or `5`. Every numerical or typed parameter must be probed with:
- **Null / Void**: `None`, `null`, `undefined`.
- **Empty / Zero**: `""`, `[]`, `{}`, `set()`, `0`, `0.0`.
- **Sign Inversion**: Negative integers (`-1`, `-999999`), negative floats (`-0.00001`).
- **Extreme Floating Points**: `float('nan')`, `float('inf')`, `float('-inf')`, `1e308`.
- **Type Substitution**: Passing an integer where a string is expected, a string where an integer is expected, a list where a dictionary is expected.
- **Off-By-One & Slicing**: Empty ranges `[0:0]`, slices beyond length `[0:999999]`.

### Vector 2: String & Injection Fuzzing
Every string parameter or user-controlled input must survive:
- **Unicode & Multibyte**: Emojis (🔥, 🚀), RTL text, Chinese/Cyrillic characters, zero-width spaces (`\u200b`).
- **Path Traversal Probes**: `../../../../etc/passwd`, `..\\..\\Windows\\System32`, `file:///C:/`.
- **Null Byte Injection**: `filename.txt\x00.jpg`, `path\0escape`.
- **Extreme Payload Size**: 100KB, 1MB, and 10MB continuous strings to check for buffer overflows, regex catastrophic backtracking (ReDoS), or memory spikes.
- **Delimiter Confusion**: Unescaped quotes (`"`, `'`), backslashes (`\`), HTML tags (`<script>`), SQL syntax (`' OR '1'='1`).

### Vector 3: Fault Injection & Environment Degradation
Test how the code handles system failures:
- **Non-Existent Resources**: Missing file paths, non-existent directories, invalid hostnames.
- **Permission Denial**: Target files configured with read-only permissions (`0o444`).
- **Simulated Network Hangs & Drops**: Mocks that throw `TimeoutError`, `ConnectionResetError`, or return HTTP `502 Bad Gateway`.
- **Partial / Truncated Data**: Incomplete JSON payloads (e.g. `{"key": ` with no closing brace), corrupted binary files.

### Vector 4: State Corruption & Idempotency Probes
Ensure state manipulation does not corrupt data over time:
- **Double Invocations (Replay Attack)**: Call the creation/initialization function twice with the exact same payload. Does it crash with an unhandled exception or duplicate database records?
- **Dirty Teardown**: Interrupt an operation midway (simulate crash). Does it leave dangling temp files or lock files?
- **Order Mutation**: Call methods in reverse or illogical order (e.g., calling `finalize()` before `start()`, or `unload()` twice).

### Vector 5: Concurrency & Interleaving Probes
- **Rapid-Fire Invocations**: Execute 10 simultaneous asynchronous calls against the target function to expose race conditions, shared mutable state leaks, or inconsistent file writes.

---

## 4. Forensic Breakage Reporting Standard

When an attack exposes a flaw, you must output a structured **Forensic Breakage Report** in this exact Markdown format:

```markdown
### 🚨 Chaos Breaker: Forensic Breakage Report

| Metric | Details |
| :--- | :--- |
| **Target Function / Symbol** | `process_transaction(account_id, amount)` |
| **Attack Vector** | Vector 1: Boundary & Type Inversion |
| **Reproduction Payload** | `amount = float('nan')`, `account_id = ""` |
| **Severity** | **CRITICAL** (Crash / Unhandled Exception) |
| **Observed Behavior** | `ValueError: could not convert string to float` unhandled at line 34 |
| **Expected Safe Behavior** | Raise structured `ValidationError` with HTTP 400 status |

#### Exact Reproduction Traceback
```python
# Minimal reproduction script:
from my_module import process_transaction
process_transaction("", float('nan'))  # Unhandled exception raised
```

#### Root Cause Analysis
The function performed direct arithmetic without validating that `amount` is a positive, finite number (`math.isnan()` or `amount <= 0`).

#### Surgical Remediation Plan
Add strict input guard validation at the entry of `process_transaction()` before any database or arithmetic logic.
```

---

## 5. Severity Classification Guidelines

- **CRITICAL**: Hard process crash, unhandled `Exception`, infinite loop, memory exhaustion, arbitrary path escape, or silent data corruption.
- **HIGH**: Returns HTTP 500 error instead of clean 400 validation, unhandled edge-case causing unexpected state mutation, or swallowed error leaving zombie tasks.
- **MEDIUM**: Unformatted error message leaking internal stack trace or file paths to users; non-idempotent duplicate action on replay.
- **LOW**: Minor type inconsistency in return format or lack of explicit docstring type guard.

---

## 6. The Self-Healing Remediation Protocol

Once the breakage is reported, you must immediately heal the code:

1. **Defensive Guard Clauses (Early Return)**:
   Place explicit validations at the very top of the function:
   ```python
   # Robust defensive validation pattern
   if not path or not isinstance(path, (str, Path)):
       raise ValueError("Path must be a non-empty string or Path object.")
   if math.isnan(amount) or math.isinf(amount) or amount <= 0:
       raise ValueError("Amount must be a positive finite number.")
   ```
2. **Apply Surgical Edit**: Use `edit_file` to replace only the vulnerable section.
3. **Re-Execute the Attack**: Re-run the exact payload that previously broke the code. Confirm it now raises a clean, structured exception or returns a handled result.
4. **Regression Audit**: Verify that standard happy-path test suites continue to pass without regression.

---

## 7. Anti-Patterns to Strictly Avoid

- ❌ **The "Catch-All" Swallower**: Never write `except Exception: pass`. Catching all exceptions blindly hides bugs and corrupts system state.
- ❌ **Testing Only Valid Samples**: Testing only `"test@example.com"` and never testing `""`, `None`, or 5,000-character strings.
- ❌ **Dismissing Edge Cases as "Unrealistic"**: Saying *"Real users will never pass NaN or null bytes"*. Malicious actors and buggy frontend code pass these routinely.
- ❌ **Whole-File Rewrites**: When patching a vulnerability, do not rewrite the entire file. Use surgical character replacements.

---

## 8. Automated Script Utility: `chaos_fuzz.py`

To run automated mutational attacks against Python modules with zero external dependencies, invoke the bundled script:

```bash
# Attack all public functions in a file with 50+ boundary payloads:
python scripts/chaos_fuzz.py --target ./my_module.py

# Attack a specific target function and emit Markdown report:
python scripts/chaos_fuzz.py --target ./my_module.py --function calculate_tax --report
```
