# Trade-off Studio 1.0.0 — Web-first MVP

**Make trade-offs visible. Make decisions intentional. Remember what you chose.**

Trade-off Studio is a desktop-first, local-first decision workspace. It does not award arbitrary “optimization scores.” It shows the resource that a gain displaces, the possible consequence, the evidence you need, and the decision you already made.

## Run and install

- **Portable:** open `Trade-off Studio.html` (the self-contained version) in a browser. No setup, accounts, API keys, or network required. File-URL storage behavior depends on your browser; use Export as a backup.
- **macOS:** extract the ZIP, then double-click `Start macOS.command` (requires Python 3). If macOS blocks an unsigned script, open Terminal in this folder and run `python3 launch.py` instead.
- **Windows:** extract the ZIP, then double-click `Start Windows.cmd` (requires Python 3 on PATH or the `py` launcher).
- **Any desktop with Python 3:** run `python3 launch.py` (or `python launch.py`) from the extracted directory. The launcher binds to `127.0.0.1:8765` and opens the browser. Keep the terminal open while using the server.
- **Install as a PWA:** with the app served on localhost, open it in a browser that supports PWA installation (e.g. Chrome or Edge), then use the browser's Install app menu, or the in-app Install button if offered. The service worker caches the app shell for offline use after the first successful load. Installation and offline launch depend on the browser and OS.
- **Android / other devices:** host the static source on HTTPS (e.g. GitHub Pages), open the hosted URL on the device, then use the browser's Install or Add to Home Screen option. The localhost server only accepts connections from the computer that runs it. There is no APK in this release.

The native `.app`/`.dmg`, `.exe`/`.msi`, and Android APK packages are not built; the PWA is the first cross-platform delivery mechanism. No native iBook integration has been added.

## First decision

1. Open the example project. Discover has 16h, Build has 24h, Evaluate & learn has 20h; the project cap is 64h. The extra 4h is unassigned project reserve.
2. In Discover, set a reference. Exploration starts at 6h, Foundations at 4h, Prototype at 3h, Delivery at 2h, and stage reserve at 1h.
3. Choose Foundations as the donor. Increase Explore from 6h to 9h. The first hour consumes reserve, and the next two take 2h from Foundations. The stage budget is still 16h. Inspect the price panel and reference comparison.
4. Edit an activity to specify its minimum, lock, expected loss, or actual hours. Locked or protected time cannot be taken automatically.
5. Save an alternative, then commit a decision with an explicit reason and sacrifice. Review the journal later to compare with the current plan.
6. Record actual hours and review. Repeat the same stage, advance, or revisit an earlier stage when evidence changes. A repeat is a revision within the existing project cap, not a fresh time grant; actual hours are cumulative until edited.
7. Transfer stage budget via Move stage budget. Unallocated project reserve is consumed first; any additional hours must come from unallocated time in a named donor stage. Reduce that stage's activities first if necessary. Increasing the whole project budget requires a written outside opportunity cost.

## Generative UI workflow

The app's UI is generated from structured state rather than a fixed list of objectives. Choose a mode to initialize a stage, then change the activities to suit it. In **Import AI proposal**, copy the supplied generation prompt into an AI assistant. Paste the returned JSON into the workspace. The app validates it before rendering stage-specific controls. You can also use the example proposal without AI. **Copy context for AI** exports the current stage, budget, commitments and strategy for further analysis. The app does not directly call an LLM; this is a deliberate no-key workflow, not an autonomous agent.

## Persistence and privacy

One active project is saved to browser localStorage for the current origin; use Export/Import to manage separate projects or transfer between devices. The app does not upload data. Import validates the resource invariants; JSON is not executed. Journal snapshots are independent of later edits, but not cryptographically immutable. Export before replacing your workspace or changing browser/origin. Clearing site data or changing origin can remove access to local storage. Do not rely on browser storage as your only backup.

## Development

No build pipeline or npm install required. Files are plain HTML, CSS, JavaScript and a Python launcher. With Node.js 18+ run `npm test`. With Python 3 run `python3 launch.py`. To regenerate the portable HTML from the source run `python3 build_portable.py`. The canonical source files are `index.html`, `style.css`, `model.js`, `app.js`, and the PWA assets. `Trade-off Studio.html` is a generated distribution artifact.

For GitHub Pages: upload the source tree to the repository, then enable Pages for the branch and root directory in repository Settings. The app uses relative paths and requires no API server. Update the service-worker cache version when changing deployed assets. Test installation and offline launch on target platforms before publishing a release. See `DESIGN.md` and `TESTING.md` for the architecture and known limitations.
