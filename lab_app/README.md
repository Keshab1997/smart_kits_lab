# lab_app — smart_kits_lab demo app

`smart_kits_lab_app` is the end-to-end proof that the `smart_core` umbrella
works: one Flutter app, **one import** (`package:smart_core/smart_core.dart`)
per screen, and 16 working Tier-1 kit demos.

## Rules this package follows

- **Interface**: package `smart_kits_lab_app`, `smart_core` pulled in by path
  (`smart_core: { path: ../smart_core }`), plus `shared_preferences` for the
  kit controllers' local storage.
- **One import**: every file under `lib/screens/` imports only
  `package:smart_core/smart_core.dart` — zero direct kit imports, zero kit
  git dependencies. `shared_preferences` is used **only** by
  `test/lab_smoke_test.dart` (`SharedPreferences.setMockInitialValues`).
- **Offline**: no network calls and no platform channels anywhere in demo
  code paths or tests. Action buttons (Export PNG, PDF export, UPI pay/share,
  PIN setup, policy sheet) render but are never invoked by the smoke test.

## Demo screens (16)

| Card | Kit | Key widget |
|---|---|---|
| Design presets | `smart_design_kit` | `SmartTheme` / `SmartPreset` / `SmartBadge` / `SmartStatTile` |
| Onboarding | `smart_onboarding_kit` | `SmartOnboardingFlow` |
| Help & FAQ | `smart_help_faq_kit` | `HelpCenterScreen` |
| State views | `smart_state_views_kit` | `SmartSkeletonList` / `SmartEmptyStateView` / `SmartErrorRetryView` |
| Search & filter | `smart_search_filter_kit` | `SmartSearchBar` + `SmartDateFilterStrip` |
| Form inputs | `smart_form_inputs_kit` | `SmartAmountField` / `SmartPhoneField` |
| Charts & stats | `smart_charts_stats_kit` | `SmartBarChart` / `SmartDonutChart` / `SmartProgressRing` |
| Streaks & XP | `smart_streaks_gamify_kit` | `StreakBannerCard` / `StreakCompactChip` |
| Bangla digits | `bangla_kit` | `BanglaDigits` / `IndianCurrencyText` / `BanglaDate` / `BanglaDeadlineChip` |
| PDF export | `smart_pdf_export_kit` | `PdfExportButton` |
| Share card | `smart_share_card` | `SmartShareCardCanvas` / `ScoreShareCard` |
| UPI QR | `smart_upi_qr_kit` | `UpiPaymentCard` / `UpiQrMatrixView` |
| Consent sheet | `smart_legal_consent_kit` | `LegalSettingsSection` / `DomainDisclaimerBanner` |
| PIN lock | `smart_app_lock_kit` | `AppLockSettingsTile` |
| Analytics | `smart_analytics_kit` | `AnalyticsClient` / `FunnelTracker` / `EventLogList` |
| Referral | `smart_referral_kit` | `ReferralStore` / `InviteCodeField` / `ReferralStatusCard` |

No substitutions were needed — every demo from the brief is implemented.

**Design presets** (`lib/screens/presets_demo.dart`) is a **live playground**:
a chip row picks any of the four `smart_design_kit` presets — `azure`, `leaf`,
`noir`, `pop` — and an icon button toggles light ↔ dark. The preview panel
re-themes instantly because it is rebuilt as
`Theme(data: SmartTheme.<factory>(preset: <preset>))`, and everything inside it
resolves from that theme: a `SmartPalette` swatch row, a `SmartStatTile`, a
`SmartSectionTitle` and a `SmartBadge` trio, with a caption naming the active
factory (`SmartTheme.light(preset: azure)`, …). It imports **only**
`package:smart_core/smart_core.dart`, proving the whole design system travels
through the umbrella rather than a direct kit dependency.

Golden previews live in `test/presets_golden_test.dart`: one PNG per preset in
light (`test/goldens/<preset>_light.png`), pumped from the same
`PresetsPreviewPanel` the screen uses. Regenerate after an intentional design
change:

```bash
flutter test --update-goldens test/presets_golden_test.dart
```

Goldens are font/environment sensitive — a different engine build or CI font
stack can diff even when nothing changed; if CI reports a rendering diff, the
Captain calibrates by regenerating on the CI's pinned Flutter version.

## Checks

```bash
flutter pub get                                    # resolves the path dep
flutter analyze                                    # clean (CI: --fatal-infos)
flutter test --fail-fast test/lab_smoke_test.dart  # offline smoke test
python3 tool/preflight.py                          # from repo root
python3 tool/compat_check.py                       # check (d) activates here
```
