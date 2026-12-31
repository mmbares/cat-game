# Play on iPhone and GitHub Pages

The source of truth is still `main`. Desktop and mobile play the same levels,
physics and sprites. The standalone HTML and existing Claude artifact remain
supported; the hosted build adds a web manifest and service worker separately.

## One-time GitHub setup (owner only)

1. Confirm the repository is intentionally public, including its reachable history
   and all branches. Do not use Pages to publish personal reference photos, secrets
   or drafts. Review GitHub's security/secret-scanning alerts and any old artifacts,
   releases, issues, pull requests and attachments before publishing.
2. In repository **Settings > Pages**, set **Source** to **GitHub Actions**.
   Restrict the `github-pages` environment to the default branch (`main`). Enable
   HTTPS if a custom domain is added. Do not change visibility automatically.
3. Review the implementation pull request, then merge only when validation passes
   and the owner approves public deployment. Thereafter every merged change to
   `main` is automatically eligible to publish.
4. Open the deployment link displayed in Actions, normally
   https://mmbares.github.io/cat-game/. On iPhone Safari, use Share > Add to Home
   Screen (enable Open as Web App if offered). Launch from the icon. No App Store
   or paid Apple account is needed. Turn sideways for the wider camera, but portrait
   play is supported. Use the pad and Jump simultaneously; All levels returns to
   the menu. Tap **Watch a run** below any level card or in the in-level toolbar
   to watch the original recorded solution; tap **Play** or the demo hint to
   restart the level yourself. Demo knock-offs do not count toward unlocks.
   Both replay and play work offline after caching. Existing desktop replay,
   controller and keyboard mappings remain available.
5. Play online at least once and allow the offline cache to finish before going
   offline. Updates arrive on a later online launch/reload, not during gameplay.
   iOS can clear website storage; offline availability and local saves are not
   guaranteed indefinitely. The web app and Claude artifact do not share saves.

## Shared workflow for Claude and ChatGPT

- Work on distinct branches. Do not commit or publish ChatGPT work before owner
  approval; do not publish drafts or builds from a development branch. Do not
  change repository visibility or Pages settings on the owner's behalf.
- GitHub Actions runs the full level checks and browser tests for the levels
  listed in `play/build.py`, the test room tests, menu tests and mobile PWA tests.
  PRs validate but never deploy. Main deploys only after all checks pass.
  The workflow uploads the original single HTML file as a downloadable Actions
  artifact for each successful build (subject to GitHub's retention settings).
- Build locally:
  ```sh
  python -m pip install -r requirements.txt
  python -m playwright install --with-deps chromium webkit
  node check/touch.js
  python check/published.py
  python play/build.py
  python play/pages.py
  python check/menu.py
  python check/mobile.py
  python -m http.server 8000 --directory out
  ```
  Open http://localhost:8000/pages/ on the machine running the server. Localhost
  is a secure context for service workers; a plain HTTP LAN address on iPhone is
  not. The self-contained `out/Cat game.html` still works without a server.
- Publish **that same** standalone file to the existing pinned Claude artifact
  using the README's current instructions after a finished change reaches
  `main`. GitHub Actions does not call Claude or access its account. No duplicate
  artifact, no stored Claude credential, and no handoff from an unmerged branch.
- Keep the shared touch block identical in every `*/game.js`. It is deliberately
  independent of the two engine versions. Preserve the keyboard/controller
  mappings and the ability to combine directional inputs with held jumps.
  `play/mobile.css` affects the packed game only. Keep tests for both layouts,
  multitouch, cancel/release, local saves, returning to the menu, replay/play
  switching, demo-only progress isolation, and offline play and replay.
- Add new finished levels to the existing `LEVELS` list. The published checks
  read that list rather than silently omitting newly added levels.
- Do not commit `out/`. The workflow packages output only, not the development
  tree; the hosted bundle contains executable JavaScript and game artwork, which
  anyone can inspect. The worker is scoped to the Pages repository path and
  caches the self-contained build by content hash. A failed deployment should
  leave the last successful deployment available.
- Validate on a physical iPhone (Safari and installed Home Screen app), ideally
  including both orientations, system safe areas, held jumps, interruptions,
  a connected Bluetooth controller, offline relaunch, and a subsequent update.
  Browser emulation cannot guarantee physical device behavior.

## Troubleshooting

If a build/check fails, inspect the Actions log and fix the failure on a branch.
Do not bypass validation. If Pages is not configured, the deploy job will fail
even if build/validation succeeds. If iPhone is still on the old build, return to
the menu and close/reopen while online; avoid deleting website data unless willing
to lose local progress. No service worker is registered by the standalone
file or the Claude artifact.
