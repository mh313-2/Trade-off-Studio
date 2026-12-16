# Product design and decision model

## Intent

A person and an agent can both fail to see the sacrifice attached to a desirable gain. An independent priority slider with no resource coupling invites perfectionism: everything can be “very important.” The studio makes resource scarcity explicit and exposes the best available alternative rather than pretending all improvements can be obtained simultaneously.

## Separation of concepts

- Project objective: desired external result, not a teaching method.
- Operating mode: a specialized starting policy (Exploration, Execution, Exam efficient, Exam maximum score, Mastery, Business, Career). Each has a preferential rule and a sacrifice, not a universal optimum.
- Stage: its own goal, mode, budget, activities, exit criterion, review/revisit condition, and assumptions or user state.
- Allocation: integer planned hours, independently observed actual hours, protected minimum, optional lock, and qualitative consequence of reducing it.
- Decision: time-stamped snapshot, reasoning/evidence and accepted sacrifice. Alternatives are saved independently, without replacing the commitment.
- Review: evidence-driven revision, repeat, advance, or reopen. Current plans may change without rewriting historical decisions.

## Exact accounting

For project cap P, stage budgets B_j, planned activity hours x_ji, protected minima m_ji:

```
0 <= sum_j B_j <= P
0 <= sum_i x_ji <= B_j
0 <= m_ji <= x_ji
project reserve = P - sum_j B_j
stage reserve = B_j - sum_i x_ji
```

Increasing an activity by d consumes the stage reserve first. Any remainder must be displaced from unlocked donor activities above their protected minima. The user can choose the donor explicitly; automatic mode takes from the largest movable allocation first (a transparent heuristic, not a utility optimizer). The signed changes plus the reserve change sum to zero. An infeasible request is rejected, never silently financed by expanding the budget. Reductions return hours to reserve. Cross-stage transfers use project reserve first, then a selected donor's unallocated hours. They cannot silently remove scheduled work. Explicit project cap changes require a recorded external cost.

Hours are a resource ledger, not utility. The opportunity cost of an extra hour is the next-best forgone use of that hour, which cannot be inferred merely from quantity. Qualitative consequences are hypotheses. No invented performance scores, confidence estimates, or fake Pareto frontiers are shown. The mode determines the defaults, not the value of every outcome.

## Multi-stage and iteration

The project is an ordered path, not one static optimization problem. Stages can have different policies and criteria; the user may select any stage. Review can repeat a stage or return to an earlier one. Each stage has its own reference and journal snapshots, with cumulative actual effort. Actual overruns are visible and not silently clamped to the plan. Current budget constraints apply to planned effort, not an automatically enforced remaining-effort schedule. A later model should distinguish completed spend, remaining commitment, calendar deadlines, and irreversible actions.

## Architecture

- `model.js`: framework-independent resource model, validation, proposal-to-state conversion, snapshots and comparison.
- `app.js`: generated DOM, controls, dialogs, review and journal flows, external-AI prompt, local persistence, JSON import/export.
- `style.css`: desktop-first visual system with responsive fallback.
- `manifest.webmanifest`, `sw.js`, icons: standard PWA shell.
- `launch.py`: loopback static server; no backend, accounts, or secrets.
- `build_portable.py`: deterministic single-file HTML distribution.

## Deliberate sacrifices in this release

We prioritize visual resource coupling and decision history over native packaging, sophisticated mathematical optimization, multiple simultaneous resource ledgers, direct LLM integration, collaborative/cloud synchronization, and complex graph workflows. Hours are whole numbers; energy, money, uncertainty, deadlines, dependencies and personal life opportunity costs are represented only as text. The path supports revisiting stages but is not a full dependency graph, stochastic dynamic program, or automated policy optimizer. There is one active workspace and no stage deletion or drag-to-reorder in this version. Alternatives are compared against current state from the journal, rather than a multi-scenario simulation. The service worker uses a cache-first shell; deployment must bump its cache version for updates.

## Later integration

Keep the model and versioned JSON independent of native wrappers. Once the interaction is validated, introduce a storage adapter and a typed contract for AI-generated proposals. For native delivery consider a thin webview shell or equivalent cross-platform wrapper. Add platform-specific build/signing/installation tests only after the web experience works. Future iBook integration should exchange validated versioned documents, not grant arbitrary HTML access to native storage. Do not assume iBook's sandbox or feature freeze has changed.

## Acceptance criteria

1. No increase can exceed its stage cap without an explicit budget transfer.
2. Moving a control shows the exact resource lost before or upon application, plus a clearly labeled possible consequence.
3. Locked and minimum allocations survive reallocation.
4. Stage and project totals remain coherent.
5. Commitments and sacrifices survive revisiting or revising a stage.
6. A generated proposal is rejected if its shape or budgets are invalid.
7. Decisions can be exported to a portable format and restored.

Next validation: use the app for an actual learning or delivery decision, observe whether the cost display changes behavior, and choose one improvement based on that evidence.
