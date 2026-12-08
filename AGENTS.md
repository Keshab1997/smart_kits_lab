# AGENTS.md — smart_kits_lab worker contract

Read this once before editing. The Captain's task message is authoritative for
**what** to build; this file is authoritative for **where** and **how**.

## Repo purpose

One umbrella package (`smart_core`) + one lab app (`lab_app`) that prove all
Tier-1 kits resolve, analyze and test together, guarded by `tool/compat_check.py`
and the `Flutter CI` workflow.

## File ownership (never edit outside your row)

| Owner | Files |
|---|---|
| Captain | `README.md`, `AGENTS.md`, `.gitignore`, `.github/**`, `tool/preflight.py`, `tool/dart_preflight.py`, integration commits |
| Worker A | `smart_core/**` (own `pubspec.yaml`, `lib/`, `test/`, `README.md`, `CHANGELOG.md`, `analysis_options.yaml`) |
| Worker B | `lab_app/**` (own `pubspec.yaml`, `lib/`, `test/`, `README.md`, `analysis_options.yaml`) |
| Worker C | `tool/gen_catalog.py`, `tool/compat_check.py`, `tool/kit_pins.json`, `VERSION_CATALOG.md`, `docs/**` |

Shared surfaces (`pubspec.yaml` at repo root — there is none, `.github/**`,
`AGENTS.md`, `tool/preflight.py`) are the Captain's. Need a shared change?
Finish your owned files, then report the exact edit needed.

## Interfaces (exact — both sides depend on them)

- Package name `smart_core`, entrypoint `package:smart_core/smart_core.dart`.
- Tier-1 kit list lives in `tool/kit_pins.json` (`tier: "1"`). If you must drop
  a kit from the umbrella because of an export collision, keep the pin, set
  `"umbrella": false` in the report (not the file — Worker C owns pins), and
  list it in `smart_core/README.md` under **Not re-exported**.
- `lab_app` depends on the umbrella **by path**: `smart_core: { path: ../smart_core }`.
- `lab_app` package name: `smart_kits_lab_app`.
- Kit main library convention: `package:<kit>/<kit>.dart` — verify, don't assume.

## Check policy (exactly this, nothing more)

| The change | Cheap local check |
|---|---|
| anything | `python3 tool/preflight.py` from repo root (fast.py push runs it) |
| a Dart edit | `flutter test --fail-fast test/<name>_test.dart` in the package dir |

Never run `flutter build apk|aab|web`, `gradlew`, `flutter analyze`, or the
full suite unless the Captain's task explicitly says so. CI is the broad gate;
the Captain dispatches it — workers never do.

## Push

```bash
python3 /home/user/agent-bootstrap/fast.py repo smart_kits_lab   # clone / repair / pull main
python3 /home/user/agent-bootstrap/fast.py push smart_kits_lab -m "<type>(<scope>): <msg>" -- <your files only>
```

No branches, no PRs, no force-push. Push straight to `main`, then report in
the `Worker <A|B|C> DONE — Keshab1997/smart_kits_lab` format from
`WORKER_PROMPT.md`.

## Flutter SDK (first Dart task in a fresh sandbox)

```bash
[ -x /var/tmp/flutter/bin/flutter ] || bash <(curl -fsSL https://raw.githubusercontent.com/Keshab1997/flutter-bootstrap/main/setup.sh) --root /var/tmp/flutter --quiet --json
export PATH=/var/tmp/flutter/bin:$PATH PUB_CACHE=/var/tmp/pub-cache
```
