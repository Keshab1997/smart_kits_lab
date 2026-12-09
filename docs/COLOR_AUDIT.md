<!-- GENERATED FILE — do not edit by hand. Regenerate with:
     python3 tool/color_audit.py -->

# COLOR_AUDIT — hardcoded colours in the 35 kits

**23 hardcoded literals** across `35` scanned kits · **30/35 clean** · 0 fetch failures

## What this checks

A widget that bakes a colour into its source cannot follow `SmartTheme` — light/dark switching, preset swaps and per-app brand overrides all bounce off a literal. This audit scans `lib/**.dart` of every pinned kit for the two literal forms that defeat theming:

| literal | example |
| --- | --- |
| `Color(0x…)` | `const Color(0xFF1D4ED8)`, `Color(0x80FFFFFF)` |
| bare `0xFF……` alpha-hex | `final _shade = 0xFF101828;` in a colour table |

`Color(0x…)` spans are matched first, so the hex inside them is not counted twice. Replace a hit with a theme token (`Theme.of(context).colorScheme.primary`, `SmartTokens.*`) — or, if the value is genuinely brand data, move it into the kit's token file.

## What is excluded

Files whose path contains **`token`**, **`palette`** or **`theme`** (case-insensitive) are skipped: holding raw hex is their entire job, so flagging them would be pure noise. `*.g.dart`, `*.freezed.dart` and `generated/` are skipped as generated code. Only `lib/` is scanned — `test/`, `example/` and tooling are out of scope. `Colors.red`-style named palette references and `Color.fromARGB`/`fromRGBO` calls are not counted.

## Per-kit counts

Sorted **worst first** — the top of the table is the theming backlog.

| package | tier | hardcoded | files scanned | files exempted |
| --- | --- | --- | --- | --- |
| `admin_api_key_manager` (branch `master`) | 2 | **12** | 18 | 1 |
| `smart_share_card` | 1 | **5** | 5 | 0 |
| `app_pulse_kit` | 1 | **4** | 18 | 0 |
| `smart_review_feedback` | 1 | **1** | 9 | 0 |
| `smart_upi_qr_kit` | 1 | **1** | 5 | 0 |
| `bangla_kit` | 1 | **0** | 6 | 0 |
| `local_vault_backup` | 1 | **0** | 8 | 0 |
| `smart_admin_kit` | 1 | **0** | 8 | 0 |
| `smart_ai_chat_kit` | 1 | **0** | 6 | 0 |
| `smart_app_lock_kit` | 1 | **0** | 8 | 0 |
| `smart_charts_stats_kit` | 1 | **0** | 4 | 0 |
| `smart_cloud_sync_kit` | 1 | **0** | 6 | 0 |
| `smart_crash_diagnostics_kit` | 1 | **0** | 7 | 0 |
| `smart_csv_whatsapp_kit` | 1 | **0** | 5 | 0 |
| `smart_design_kit` | 1 | **0** | 8 | 3 |
| `smart_form_inputs_kit` | 1 | **0** | 5 | 0 |
| `smart_game_hud_kit` | 1 | **0** | 4 | 0 |
| `smart_help_faq_kit` | 1 | **0** | 5 | 0 |
| `smart_image_prep_kit` | 1 | **0** | 4 | 0 |
| `smart_legal_consent_kit` | 1 | **0** | 4 | 0 |
| `smart_onboarding_kit` | 1 | **0** | 5 | 0 |
| `smart_paywall_pro_kit` | 1 | **0** | 8 | 0 |
| `smart_pdf_export_kit` | 1 | **0** | 6 | 0 |
| `smart_permission_kit` | 1 | **0** | 5 | 0 |
| `smart_quiz_flashcard_kit` | 1 | **0** | 5 | 0 |
| `smart_search_filter_kit` | 1 | **0** | 6 | 0 |
| `smart_state_views_kit` | 1 | **0** | 5 | 0 |
| `smart_streaks_gamify_kit` | 1 | **0** | 6 | 0 |
| `smart_supabase_kit` | 1 | **0** | 6 | 0 |
| `smart_voice_speech_kit` | 1 | **0** | 8 | 0 |
| `smart_ad_kit` | 2 | **0** | 10 | 0 |
| `smart_app_updater_kit` | 2 | **0** | 9 | 0 |
| `smart_firebase_kit` | 2 | **0** | 6 | 0 |
| `smart_notify_kit` | 2 | **0** | 8 | 0 |
| `smart_ocr_ai_bridge` | 2 | **0** | 13 | 0 |

## Entries

### `admin_api_key_manager` — 12 literals

- `lib/screens/admin_api_keys_screen.dart:678` — `Color(0xFF8B8CF8)` (Color(0x…))
- `lib/screens/admin_api_keys_screen.dart:1201` — `Color(0xFF8B8CF8)` (Color(0x…))
- `lib/screens/admin_error_logs_screen.dart:449` — `Color(0xFF0EA67A)` (Color(0x…))
- `lib/screens/admin_free_models_screen.dart:100` — `Color(0xFF8B8CF8)` (Color(0x…))
- `lib/screens/admin_key_groups_screen.dart:44` — `Color(0xFF8B8CF8)` (Color(0x…))
- `lib/screens/admin_key_groups_screen.dart:295` — `Color(0xFF4285F4)` (Color(0x…))
- `lib/screens/admin_key_groups_screen.dart:295` — `Color(0xFF8AB4F8)` (Color(0x…))
- `lib/screens/admin_key_groups_screen.dart:299` — `Color(0xFF8B8CF8)` (Color(0x…))
- `lib/screens/widgets/admin_screen_widgets.dart:751` — `Color(0xFF4285F4)` (Color(0x…))
- `lib/screens/widgets/admin_screen_widgets.dart:752` — `Color(0xFF4285F4)` (Color(0x…))
- `lib/screens/widgets/admin_screen_widgets.dart:752` — `Color(0xFF8AB4F8)` (Color(0x…))
- `lib/screens/widgets/admin_screen_widgets.dart:757` — `Color(0xFF8B8CF8)` (Color(0x…))

### `smart_share_card` — 5 literals

- `lib/src/share_card_brand.dart:12` — `Color(0xFF0F172A)` (Color(0x…))
- `lib/src/share_card_brand.dart:13` — `Color(0xFF1E293B)` (Color(0x…))
- `lib/src/share_card_brand.dart:14` — `Color(0xFF1D4ED8)` (Color(0x…))
- `lib/src/share_card_brand.dart:16` — `Color(0xFF38BDF8)` (Color(0x…))
- `lib/src/templates/share_card_templates.dart:204` — `Color(0xFF0F172A)` (Color(0x…))

### `app_pulse_kit` — 4 literals

- `lib/src/widgets/pulse_notice_banner.dart:214` — `Color(0xFF15803D)` (Color(0x…))
- `lib/src/widgets/pulse_notice_banner.dart:214` — `Color(0xFF4ADE80)` (Color(0x…))
- `lib/src/widgets/pulse_notice_banner.dart:223` — `Color(0xFFB45309)` (Color(0x…))
- `lib/src/widgets/pulse_notice_banner.dart:223` — `Color(0xFFFBBF24)` (Color(0x…))

### `smart_review_feedback` — 1 literal

- `lib/src/widgets/smart_review_sheet.dart:230` — `Color(0xFFF59E0B)` (Color(0x…))

### `smart_upi_qr_kit` — 1 literal

- `lib/src/upi_widgets.dart:19` — `Color(0xFF111827)` (Color(0x…))

---

Scanned 249 files, exempted 4. Report-only: this tool always exits 0. Generated alongside [KIT_INDEX.md](KIT_INDEX.md) (API), [KIT_HEALTH.md](KIT_HEALTH.md) (hygiene) and [ADOPTION.md](ADOPTION.md) (app adoption).
