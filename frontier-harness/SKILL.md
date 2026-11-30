---
name: frontier-harness
description: Operational protocol for AI agents to execute surgical diffs, orchestrate subagents, enforce path boundaries, run containerized tests, and manage time-travel checkpoints using frontierharness.
---

# Frontier Harness: Agent Execution, Safety & Cognitive Protocol

When building, editing, or maintaining software, autonomous AI agents MUST follow this protocol to guarantee zero file corruption, zero infinite loops, and deterministic verification.

---

## 1. Core Operating Tenets

1. **Never Rewrite Entire Files**: Agents must perform surgical line-by-line diff replacements (`edit_file`) rather than dumping 500-line full-file rewrites (`write_file`). Full rewrites burn tokens, introduce syntax regressions, and risk truncation.
2. **Strict Workspace Boundaries**: Every path must be validated inside the project root (`PathTraversalError`). Agents never access parent directories, credentials, or system paths.
3. **Triad Role Specialization**:
   - **`Explorer`**: Strictly read-only exploration (`read_file`, `list_dir`). Blocked from disk mutations.
   - **`Implementer`**: Surgical code diffing (`edit_file`, `write_file`) and targeted setup.
   - **`Verifier`**: Syntax verification and automated test execution.
4. **Time-Travel Safety**: Always create a checkpoint before modifying critical files so unwanted edits can be undone instantly via `/undo` or `rewind`.
5. **Human-in-the-Loop Diff Approval**: For interactive tasks, present colorized unified diffs (`+6 -1`) and wait for human confirmation (`[y/n/a]`) before committing changes to disk.

---

## 2. Surgical Diffing Rules

When modifying files, agents must use `frontierharness.engine.ToolEngine` or `edit_file`:

- **Target Exactness**: The `target` string must match the exact existing characters, including whitespace and indentation.
- **Uniqueness Check**: If the target matches multiple times in the file, agents must provide surrounding context lines so the target matches exactly once.
- **Atomic Writes**: Writes must use temporary staging files and atomic replacement (`os.replace`) to prevent file corruption mid-write.

---

## 3. Automated Verification & Self-Healing

1. **AST Syntax Validation**: Before claiming completion, the agent MUST verify language syntax (e.g. Python AST or JSON parse).
2. **Automated Test Runners**: Run the project's test suite (`pytest`, `npm test`, etc.) with strict timeouts (`timeout_seconds`).
3. **Self-Healing Loop**: If a test fails:
   - Extract the failure traceback from `VerificationReport.diagnostics`.
   - Formulate a surgical patch addressing only the failing lines.
   - Re-verify. Never guess or overwrite unrelated files.

---

## 4. Time-Travel Checkpoint & Rewind (`/undo`)

Before executing multi-file refactors:
```python
from frontierharness import ToolEngine, AdaptiveOrchestrator

orchestrator = AdaptiveOrchestrator(engine=engine)
# The orchestrator automatically creates pre-step checkpoints
# If a step fails or the user rejects:
orchestrator.undo()  # Restores modified files & unlinks newly created files
```

---

## 5. Ephemeral Container Sandboxing

When executing untrusted commands or test suites that should not access the host network:
- Route commands through `DockerSandbox(image="python:3.11-slim", network_disabled=True)`.
- Mount workspace read-write, but isolate network access (`--network none`) and cap memory (`-m 1g`).
