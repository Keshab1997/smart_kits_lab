<!-- GENERATED FILE — do not edit by hand. Regenerate with:
     python3 tool/kit_health.py -->

# KIT_HEALTH — hygiene backlog for the 37 kits

**37/37 fully green** · 0 fetch failures · 10 checks per kit

Sorted **worst score first** — the top of the table is the backlog. Everything here is repo hygiene (docs, gates, metadata), not API quality: see [KIT_INDEX.md](KIT_INDEX.md) for what each kit actually exports.

## Checks

| check | what it means | passing |
| --- | --- | --- |
| `readme` | README.md | 37/37 |
| `license` | LICENSE | 37/37 |
| `changelog` | CHANGELOG.md | 37/37 |
| `agents` | AGENTS.md | 37/37 |
| `preflight` | tool/preflight.py | 37/37 |
| `tests` | test/*_test.dart | 37/37 |
| `ci` | .github/workflows/*.yml | 37/37 |
| `pubspec` | version+repository+description | 37/37 |
| `main_lib` | lib/<package>.dart | 37/37 |
| `colors` | no hardcoded colours in lib/ | 37/37 |

`pubspec` needs `version:`, `repository:` (or `homepage:`) and `description:`; `main_lib` needs the pinned entrypoint (`lib/<package>.dart`) to exist.

`colors` means `lib/` holds **zero** hardcoded colour literals, so every colour can follow `SmartTheme`. The rules live in [`tool/color_audit.py`](../tool/color_audit.py) and are imported here, not copied: `Color(0x…)` and bare `0xFF……` literals, with `token|palette|theme` paths and generated files exempt. Any failure is clickable in [COLOR_AUDIT.md](COLOR_AUDIT.md), which lists the exact `file:line` for it.

## Per-kit hygiene

| package | tier | score | readme | license | changelog | agents | preflight | tests | ci | pubspec | main_lib | colors | gaps |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `app_pulse_kit` | 1 | **10/10** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | none |
| `bangla_kit` | 1 | **10/10** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | none |
| `local_vault_backup` | 1 | **10/10** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | none |
| `smart_admin_kit` | 1 | **10/10** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | none |
| `smart_ai_chat_kit` | 1 | **10/10** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | none |
| `smart_analytics_kit` | 1 | **10/10** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | none |
| `smart_app_lock_kit` | 1 | **10/10** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | none |
| `smart_charts_stats_kit` | 1 | **10/10** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | none |
| `smart_cloud_sync_kit` | 1 | **10/10** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | none |
| `smart_crash_diagnostics_kit` | 1 | **10/10** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | none |
| `smart_csv_whatsapp_kit` | 1 | **10/10** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | none |
| `smart_design_kit` | 1 | **10/10** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | none |
| `smart_form_inputs_kit` | 1 | **10/10** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | none |
| `smart_game_hud_kit` | 1 | **10/10** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | none |
| `smart_help_faq_kit` | 1 | **10/10** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | none |
| `smart_image_prep_kit` | 1 | **10/10** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | none |
| `smart_legal_consent_kit` | 1 | **10/10** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | none |
| `smart_onboarding_kit` | 1 | **10/10** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | none |
| `smart_paywall_pro_kit` | 1 | **10/10** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | none |
| `smart_pdf_export_kit` | 1 | **10/10** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | none |
| `smart_permission_kit` | 1 | **10/10** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | none |
| `smart_quiz_flashcard_kit` | 1 | **10/10** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | none |
| `smart_referral_kit` | 1 | **10/10** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | none |
| `smart_review_feedback` | 1 | **10/10** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | none |
| `smart_search_filter_kit` | 1 | **10/10** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | none |
| `smart_share_card` | 1 | **10/10** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | none |
| `smart_state_views_kit` | 1 | **10/10** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | none |
| `smart_streaks_gamify_kit` | 1 | **10/10** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | none |
| `smart_supabase_kit` | 1 | **10/10** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | none |
| `smart_upi_qr_kit` | 1 | **10/10** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | none |
| `smart_voice_speech_kit` | 1 | **10/10** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | none |
| `admin_api_key_manager` (branch `master`) | 2 | **10/10** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | none |
| `smart_ad_kit` | 2 | **10/10** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | none |
| `smart_app_updater_kit` | 2 | **10/10** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | none |
| `smart_firebase_kit` | 2 | **10/10** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | none |
| `smart_notify_kit` | 2 | **10/10** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | none |
| `smart_ocr_ai_bridge` | 2 | **10/10** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | none |

## Backlog

No gaps — every kit passes every check.

---

Generated by `tool/kit_health.py` alongside [VERSION_CATALOG.md](../VERSION_CATALOG.md) (pins), [KIT_INDEX.md](KIT_INDEX.md) (API) and [ADOPTION.md](ADOPTION.md) (app adoption).
