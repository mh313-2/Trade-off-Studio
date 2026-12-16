# Verification record

- Node.js syntax checks on `model.js`, `app.js`: passed.
- Model tests: 11 cases including conservation, reserve consumption, explicit donor, floors, locks, cross-stage budget transfer, rejection of infeasible allocations, snapshot comparison, invalid imports, 2,000 deterministic allocation attempts, and proposal validation.
- Lightweight application initialization test: exercises initial JavaScript and generated markup with stub DOM/storage. This is not a browser interaction or accessibility test.
- Static local HTTP server returned the app HTML via curl.
- Real Chromium browser navigation to localhost and to file URLs was blocked by the execution environment (`ERR_BLOCKED_BY_ADMINISTRATOR`). No visual screenshot or real browser workflow, PWA install/offline behavior, or OS-native launch was verified. The UI is not certified production-ready.

Manual release checklist on a real desktop: load the app; move a slider and check live displacement; choose explicit donor; set a minimum and lock; save alternative and commitment; edit actual hours; review/repeat/revisit; reload; export/import; import a valid and invalid AI proposal; resize project and stage caps; test keyboard navigation and narrow viewport; install PWA and relaunch offline; test macOS/Windows launcher and HTTPS Android install. Record results before native wrappers or production release.
