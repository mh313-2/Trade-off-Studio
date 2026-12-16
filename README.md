# Trade-off Studio

**Make the cost of a choice visible before you commit.**

Trade-off Studio is a desktop-first, local-first decision workspace for decisions where improving one outcome consumes resources that could have supported another.

## Current prototype

The first committed version is a single-file web prototype (index.html). It includes:

- Three example stages: Discover, Build, Evaluate.
- A finite project time budget and stage-level activity allocations.
- Interactive allocation changes that consume reserve first and then displace a selected activity.
- A live explanation of the hours gained and displaced, with qualitative consequences.
- Explicit decision commitments: why you chose a direction and what sacrifice you accept.
- A local decision journal and JSON export.
- Browser-local persistence. No account, API key, server, or external service is required.

## Run locally

Open index.html in a modern browser. The app uses browser localStorage; behavior for local-file URLs varies by browser. Export your decisions as JSON for backup.

For a local HTTP server with Python 3:

```bash
python3 -m http.server 8000
```

Then open http://localhost:8000.

## Important limitations

This is an initial prototype, not the complete multi-platform release. It is not yet a PWA, native macOS/Windows/Android app, or direct AI-connected agent. The stage model and opportunity-cost descriptions are examples that need to be adapted to a real project. Hours are the only quantified resource. Qualitative consequences are hypotheses, not calculated utility scores. The current allocation controls support a simple single-stage donor selection; cross-stage transfers, robust import validation, automated tests, accessibility review, and full scenario comparison remain future work.

## Product principle

No strategy is universally optimal. Exam performance, durable mastery, career development, and personal wellbeing can require different objectives and different sacrifices. Trade-off Studio should make those choices explicit rather than hiding them behind one generalized score.

The central distinction is between:
- **Accounting:** exactly which resource is consumed or displaced.
- **Consequence:** what may be lost as a result, which requires context and evidence.

A good decision record captures both the reason for the choice and the sacrifice knowingly accepted.

## Roadmap

1. Validate the resource accounting and loss representation with real decisions.
2. Add multi-stage budgets, iteration/revisit logic, baselines, and scenario comparisons.
3. Add structured AI proposal generation and validated import.
4. Add PWA installation and offline behavior.
5. Evaluate native wrappers for macOS, Windows, and Android.
6. Consider integration with iBook only after the standalone product's core model is validated.

## License

No license has been selected yet. All rights reserved by default until the project owner chooses and adds an open-source license.
