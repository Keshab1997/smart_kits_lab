# Migration guide — individual kits → `smart_core`

`smart_core` is the umbrella package for the **28 Tier-1 kits**. Depending on it
replaces up to 28 separate `git:` dependencies with one line and one import.

This guide moves an app from per-kit dependencies to the umbrella. It is
mechanical: swap the dependency block, rewrite imports, run the gate.

Read [VERSION_CATALOG.md](../VERSION_CATALOG.md) for the canonical kit list,
tiers, `deps_class` and pinned versions. That file is generated from
`tool/kit_pins.json` — treat it as the source of truth, not this guide.

---

## 1. Before / after pubspec

### Before — one git dependency per kit

```yaml
name: my_app
version: 1.0.0

dependencies:
  flutter:
    sdk: flutter

  # Tier-1 kits, one by one
  app_pulse_kit:
    git:
      url: https://github.com/Keshab1997/app_pulse_kit
      ref: main
  bangla_kit:
    git:
      url: https://github.com/Keshab1997/bangla_kit
      ref: main
  smart_onboarding_kit:
    git:
      url: https://github.com/Keshab1997/smart_onboarding_kit
      ref: main
  smart_state_views_kit:
    git:
      url: https://github.com/Keshab1997/smart_state_views_kit
      ref: main
  # ... up to 28 of these

  # Tier-2 kits stay direct — see §3
  smart_notify_kit:
    git:
      url: https://github.com/Keshab1997/smart_notify_kit
      ref: main
```

### After — one umbrella dependency

```yaml
name: my_app
version: 1.0.0

dependencies:
  flutter:
    sdk: flutter

  # All 28 Tier-1 kits, re-exported
  smart_core:
    git:
      url: https://github.com/Keshab1997/smart_core
      ref: main

  # Tier-2 kits stay direct — see §3
  smart_notify_kit:
    git:
      url: https://github.com/Keshab1997/smart_notify_kit
      ref: main
```

Inside this monorepo (the lab app) the umbrella is a **path** dependency, and a
consumer app following the repo convention should use the same shape:

```yaml
dependencies:
  smart_core:
    path: smart_core          # from the repo root; ../smart_core from a sibling package
```

Rules:

- **Delete every Tier-1 `git:` block.** `tool/compat_check.py` check (c) fails if
  the umbrella pins a non-Tier-1 kit, and check (b) fails if the catalog drifts.
- Keep `flutter: sdk: flutter`.
- Never list a Tier-1 kit *and* `smart_core`.
- Do not edit versions by hand — run `python3 tool/gen_catalog.py --fetch` to
  refresh `tool/kit_pins.json` from upstream, then regenerate the catalog.

Published-to-pub.dev `path:`/`version:` forms work the same way; only the source
line changes.

---

## 2. Import rewrite

One import replaces many:

```dart
// BEFORE
import 'package:bangla_kit/bangla_kit.dart';
import 'package:smart_onboarding_kit/smart_onboarding_kit.dart';
import 'package:smart_state_views_kit/smart_state_views_kit.dart';

// AFTER
import 'package:smart_core/smart_core.dart';
```

| Before (`package:<kit>/...`) | After |
| --- | --- |
| `package:app_pulse_kit/app_pulse_kit.dart` | `package:smart_core/smart_core.dart` |
| `package:bangla_kit/bangla_kit.dart` | `package:smart_core/smart_core.dart` |
| `package:local_vault_backup/local_vault_backup.dart` | `package:smart_core/smart_core.dart` |
| `package:smart_*_kit/smart_*_kit.dart` (any Tier-1, 28 total) | `package:smart_core/smart_core.dart` |
| `package:smart_review_feedback/smart_review_feedback.dart` | `package:smart_core/smart_core.dart` |
| `package:smart_share_card/smart_share_card.dart` | `package:smart_core/smart_core.dart` |

Conventions that hold for every pin (`main_lib` in `tool/kit_pins.json`):

- kit entrypoint: `package:<kit>/<kit>.dart`
- umbrella entrypoint: `package:smart_core/smart_core.dart` — the **only**
  supported import into the umbrella. Deep imports
  (`package:smart_core/src/...`) are not part of the contract.

### Mechanical rewrite (macOS/Linux, ripgrep + sed)

```bash
# 1. find every kit import in the app
rg -n "package:(app_pulse_kit|bangla_kit|local_vault_backup|smart_[a-z_]+)/" lib test

# 2. collapse them to the umbrella (repeat until the diff is empty)
rg -l "package:(app_pulse_kit|bangla_kit|local_vault_backup|smart_[a-z_]+)/" lib test \
  | xargs sed -i '' -E \
      's|^import .package:(app_pulse_kit\|bangla_kit\|local_vault_backup\|smart_[a-z_]+)/[a-z_]+\.dart.;$|import '"'"'package:smart_core/smart_core.dart'"'"';|'

# 3. dedupe the resulting identical imports, then `dart format` + build
```

Note: sed syntax differs between BSD (macOS, `sed -i ''`) and GNU
(`sed -i`). Verify with `git diff` before committing — restore any line that was
Tier-2 (see §3).

### Symbol collisions

If two kits export the same top-level name, the umbrella resolves it with a
`hide`/`show` in its own export list, and anything not re-exported is listed in
`smart_core/README.md` under **Not re-exported**. For a symbol that is not
re-exported, either import the kit directly (Tier-1 kits remain valid direct
dependencies — the umbrella is additive, not exclusive) or use the prefixed
accessor the umbrella exposes.

---

## 3. What stays direct

Do **not** move these behind the umbrella:

1. **All six Tier-2 kits** — `admin_api_key_manager`, `smart_ad_kit`,
   `smart_app_updater_kit`, `smart_firebase_kit`, `smart_notify_kit`,
   `smart_ocr_ai_bridge`. They are `deps_class: platform` (Firebase, ads,
   notifications, ML Kit) and stay explicit so native setup is visible in the
   app's pubspec.
2. **Anything not re-exported** — check `smart_core/README.md` → **Not
   re-exported** for the authoritative list. A Tier-1 kit may stay a direct
   dependency when the app needs a symbol the umbrella deliberately hides.
3. **Non-kit packages** — `http`, `shared_preferences`, `provider`,
   `flutter_localizations`, etc. are the app's business, not the umbrella's.
4. **`dev_dependencies`** — `flutter_test`, `flutter_lints`, and every
   `integration_test` entry stay exactly as they are.

A Tier-1 kit that remains direct for one of the reasons above is still pinned in
`tool/kit_pins.json`; the pin is the registry, not a dependency edge.

---

## 4. Pre-merge checklist

Run from the repo root. Every line must be green before you merge.

```bash
# 0. pins + catalog + umbrella + lab app agree
python3 tool/gen_catalog.py            # regenerate (idempotent)
python3 tool/compat_check.py           # exit 0 required

# 1. catalog is stable — run twice, compare
python3 tool/gen_catalog.py && sha1sum VERSION_CATALOG.md
python3 tool/gen_catalog.py && sha1sum VERSION_CATALOG.md   # same hash

# 2. cheap repo gate
python3 tool/preflight.py              # exit 0 required

# 3. no stale per-kit dependency survives
rg -n "Keshab1997/(app_pulse_kit|bangla_kit|local_vault_backup|smart_[a-z_]+)" \
   --glob 'pubspec.yaml' --glob '!tool/**'

# 4. app side
(cd smart_core && flutter pub get && flutter test --fail-fast)
(cd lab_app   && flutter pub get && flutter test --fail-fast)
```

- [ ] `tool/kit_pins.json` has **34** entries (28 Tier-1 + 6 Tier-2), sorted by
      tier then package, versions matching upstream `pubspec.yaml`.
- [ ] `VERSION_CATALOG.md` regenerated in the same commit as any pin change.
- [ ] `python3 tool/compat_check.py` exits **0** (checks (c)/(d) must print
      `OK`, not `SKIPPED`, once `smart_core/` and `lab_app/` exist).
- [ ] Every Tier-1 `git:` dependency removed from the app; `smart_core` is the
      only umbrella line.
- [ ] `lab_app` depends on `smart_core` **by path**.
- [ ] All `package:<Tier-1 kit>/...` imports rewritten to
      `package:smart_core/smart_core.dart`.
- [ ] Tier-2 kits + anything in **Not re-exported** still direct.
- [ ] No `hide`/`show` collisions left unresolved (`dart format` + a clean
      `flutter test` is the proof).
- [ ] `AGENTS.md` ownership table untouched; shared surfaces
      (`pubspec.yaml` at root, `.github/**`, `tool/preflight.py`) unmodified.

CI (`Flutter CI`) is the broad gate — the Captain dispatches it. Workers stop at
`tool/preflight.py` + `tool/compat_check.py`.

---

## Rollback

Re-add the specific Tier-1 `git:` blocks you removed, restore the
`package:<kit>/<kit>.dart` imports, and delete the `smart_core` entry. Because
the umbrella pins are only a registry (`tool/kit_pins.json`), pins do not need to
change on rollback — rerun `python3 tool/compat_check.py` to confirm.
