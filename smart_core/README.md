# smart_core

Umbrella package for the **Smart Kits** family. One dependency, one import,
31 Tier-1 Flutter kits.

```yaml
dependencies:
  smart_core:
    git:
      url: https://github.com/Keshab1997/smart_kits_lab.git
      path: smart_core
```

```dart
import 'package:smart_core/smart_core.dart';
```

Every kit's public API becomes available through that single import — no
`package:bangla_kit/bangla_kit.dart` lines scattered through your app.

- Version: `0.1.0`
- SDK: Dart `>=3.4.0 <4.0.0`, Flutter `>=3.22.0`
- `publish_to: none` — this package ships by git/path, never to pub.dev

## What's inside — 31 Tier-1 kits

| # | Kit | Umbrella export |
|---|---|---|
| 1 | `app_pulse_kit` | ✅ |
| 2 | `bangla_kit` | ✅ |
| 3 | `local_vault_backup` | ✅ |
| 4 | `smart_admin_kit` | ✅ |
| 5 | `smart_analytics_kit` | ✅ |
| 6 | `smart_ai_chat_kit` | ✅ |
| 7 | `smart_app_lock_kit` | ✅ |
| 8 | `smart_charts_stats_kit` | ✅ |
| 9 | `smart_cloud_sync_kit` | ✅ |
| 10 | `smart_crash_diagnostics_kit` | ✅ |
| 11 | `smart_design_kit` | ✅ |
| 12 | `smart_csv_whatsapp_kit` | ✅ |
| 13 | `smart_form_inputs_kit` | ✅ |
| 14 | `smart_game_hud_kit` | ✅ |
| 15 | `smart_help_faq_kit` | ✅ |
| 16 | `smart_image_prep_kit` | ✅ |
| 17 | `smart_legal_consent_kit` | ✅ |
| 18 | `smart_onboarding_kit` | ✅ |
| 19 | `smart_paywall_pro_kit` | ✅ |
| 20 | `smart_permission_kit` | ✅ |
| 21 | `smart_pdf_export_kit` | ✅ |
| 22 | `smart_quiz_flashcard_kit` | ✅ |
| 23 | `smart_referral_kit` | ✅ |
| 24 | `smart_review_feedback` | ✅ |
| 25 | `smart_search_filter_kit` | ✅ |
| 26 | `smart_share_card` | ✅ |
| 27 | `smart_state_views_kit` | ✅ |
| 28 | `smart_streaks_gamify_kit` | ✅ |
| 29 | `smart_supabase_kit` | ✅ |
| 30 | `smart_upi_qr_kit` | ✅ |
| 31 | `smart_voice_speech_kit` | ✅ |

All 31 are pulled as **git dependencies** (`https://github.com/Keshab1997/<kit>.git`,
no `ref` pin — each umbrella resolves to the kits' `main`). The export line for
each one is `export 'package:<kit>/<kit>.dart';`.

## Not re-exported

**No kit is hidden.** Zero symbol collisions across all 31 Tier-1 libraries,
and `flutter analyze` confirms it — so the barrel re-exports
every kit in full, with no `hide` clauses. `smart_design_kit` was verified the
same way: `SmartTheme`, `SmartPreset`, `SmartPalette`, `SmartShape`, `SmartType`,
`SmartBadge`, `SmartHeroHeader`, `SmartSectionTitle` and `SmartStatTile` are all
collision-free against the other 30.

**Tier-2 kits are deliberately excluded** — depend on them directly when you
need them:

`admin_api_key_manager` · `smart_ad_kit` · `smart_app_updater_kit` ·
`smart_firebase_kit` · `smart_notify_kit` · `smart_ocr_ai_bridge`

## SharedPreferences

`smart_core` adds `shared_preferences: ^2.3.2` as a direct dependency because
the smoke test drives a SharedPreferences-backed kit
(`smart_streaks_gamify_kit`) end to end. Your app initializes it as usual:

```dart
SharedPreferences.setMockInitialValues({}); // tests
final prefs = await SharedPreferences.getInstance(); // app
```

## Design system — `smart_design_kit`

The umbrella carries the fleet's token-driven Material 3 design system, so a
new app gets its whole theme from the same one import:

```dart
import 'package:smart_core/smart_core.dart';

MaterialApp(
  theme: SmartTheme.light(preset: SmartPreset.leaf),
  darkTheme: SmartTheme.dark(preset: SmartPreset.noir),
);
```

Four presets — `SmartPreset.azure`, `.leaf`, `.noir`, `.pop` — each ship a light
**and** a dark `ThemeData`, plus raw `SmartPalette` tokens for painters and the
`SmartBadge` / `SmartHeroHeader` / `SmartSectionTitle` / `SmartStatTile` widgets.

## Smoke test — what it proves

`test/smart_core_smoke_test.dart` imports **only** `package:smart_core/smart_core.dart`
and runs **13 tests** covering:

1. **Exports resolve** — a representative symbol per kit family is reachable
   from the single import (BanglaDigits, BanglaDate, ChartValueFormatter,
   ChartBarDatum, SmartValidators, SmartQueryMatcher, StateViewStrings,
   ChartStrings, SmartAsyncStatus, IndianCurrency).
2. **bangla_kit → smart_form_inputs_kit** — `৫০০` written by bangla_kit parses
   back to `500` via `BanglaDigitCodec` and passes `SmartValidators.positiveAmount`.
3. **bangla_kit → smart_charts_stats_kit** — Indian currency grouping and
   Bengali compact-currency agree (`₹১,২৫,০০০`, `₹১.৩লাখ`).
4. **smart_search_filter_kit → smart_state_views_kit** — ranked search results
   fold into `SmartAsyncState.data`, no-hits into `SmartAsyncState.empty`.
5. **smart_streaks_gamify_kit** — a SharedPreferences-backed streak survives a
   controller reload (mock prefs via `SharedPreferences.setMockInitialValues`).
6. **Design system** — `SmartTheme.light()`/`.dark()` build for all four
   presets, `SmartPalette.of(preset, brightness).primary` resolves (and light ≠
   dark per preset), and the design widgets are reachable.
7. **Widgets build** — `SmartEmptyStateView`, `SmartBarChart` and a
   `TextFormField` validated by `SmartValidators` all render together.
8. **New Tier-1 kits through the umbrella** — `AnalyticsClient` logs an event
   a `FunnelTracker` converts, and `InviteCode` + `buildInviteLink` +
   `InviteLinkParser` round-trip a referral link.

Run it:

```bash
cd smart_core
flutter pub get
flutter analyze                                   # clean
flutter test --fail-fast test/smart_core_smoke_test.dart
```

## Design notes

- **Umbrella, not a wrapper.** Nothing is re-implemented here; `smart_core`
  only re-exports. Fixes belong in the individual kit repos.
- **No version pinning.** Each `pub get` resolves the kits' current `main`, so
  the umbrella stays compatible with the kit fleet without churn. Reproducible
  builds get a `pubspec.lock` — commit it where reproducibility matters.
- **Apps can still import a kit directly** for a narrower dependency graph; the
  umbrella just removes the 30-line boilerplate.

## License

Internal Smart Kits fleet package — `publish_to: none`.
