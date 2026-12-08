<!-- GENERATED FILE — do not edit by hand. Regenerate with:
     python3 tool/kit_health.py -->

# KIT_HEALTH — hygiene backlog for the 35 kits

**1/35 fully green** · 0 fetch failures · 9 checks per kit

Sorted **worst score first** — the top of the table is the backlog. Everything here is repo hygiene (docs, gates, metadata), not API quality: see [KIT_INDEX.md](KIT_INDEX.md) for what each kit actually exports.

## Checks

| check | what it means | passing |
| --- | --- | --- |
| `readme` | README.md | 35/35 |
| `license` | LICENSE | 34/35 |
| `changelog` | CHANGELOG.md | 35/35 |
| `agents` | AGENTS.md | 34/35 |
| `preflight` | tool/preflight.py | 35/35 |
| `tests` | test/*_test.dart | 35/35 |
| `ci` | .github/workflows/*.yml | 2/35 |
| `pubspec` | version+repository+description | 35/35 |
| `main_lib` | lib/<package>.dart | 35/35 |

`pubspec` needs `version:`, `repository:` (or `homepage:`) and `description:`; `main_lib` needs the pinned entrypoint (`lib/<package>.dart`) to exist.

## Per-kit hygiene

| package | tier | score | readme | license | changelog | agents | preflight | tests | ci | pubspec | main_lib | gaps |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `smart_design_kit` | 1 | **7/9** | ✅ | ❌ | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | license, agents |
| `app_pulse_kit` | 1 | **8/9** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ci |
| `bangla_kit` | 1 | **8/9** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ci |
| `local_vault_backup` | 1 | **8/9** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ci |
| `smart_admin_kit` | 1 | **8/9** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ci |
| `smart_ai_chat_kit` | 1 | **8/9** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ci |
| `smart_app_lock_kit` | 1 | **8/9** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ci |
| `smart_charts_stats_kit` | 1 | **8/9** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ci |
| `smart_cloud_sync_kit` | 1 | **8/9** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ci |
| `smart_crash_diagnostics_kit` | 1 | **8/9** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ci |
| `smart_csv_whatsapp_kit` | 1 | **8/9** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ci |
| `smart_form_inputs_kit` | 1 | **8/9** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ci |
| `smart_game_hud_kit` | 1 | **8/9** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ci |
| `smart_help_faq_kit` | 1 | **8/9** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ci |
| `smart_image_prep_kit` | 1 | **8/9** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ci |
| `smart_legal_consent_kit` | 1 | **8/9** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ci |
| `smart_onboarding_kit` | 1 | **8/9** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ci |
| `smart_paywall_pro_kit` | 1 | **8/9** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ci |
| `smart_pdf_export_kit` | 1 | **8/9** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ci |
| `smart_permission_kit` | 1 | **8/9** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ci |
| `smart_quiz_flashcard_kit` | 1 | **8/9** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ci |
| `smart_review_feedback` | 1 | **8/9** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ci |
| `smart_search_filter_kit` | 1 | **8/9** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ci |
| `smart_share_card` | 1 | **8/9** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ci |
| `smart_state_views_kit` | 1 | **8/9** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ci |
| `smart_streaks_gamify_kit` | 1 | **8/9** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ci |
| `smart_supabase_kit` | 1 | **8/9** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ci |
| `smart_upi_qr_kit` | 1 | **8/9** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ci |
| `smart_voice_speech_kit` | 1 | **8/9** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ci |
| `smart_ad_kit` | 2 | **8/9** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ci |
| `smart_app_updater_kit` | 2 | **8/9** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ci |
| `smart_firebase_kit` | 2 | **8/9** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ci |
| `smart_notify_kit` | 2 | **8/9** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ci |
| `smart_ocr_ai_bridge` | 2 | **8/9** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ci |
| `admin_api_key_manager` (branch `master`) | 2 | **9/9** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | none |

## Backlog

- **`license`** (LICENSE) — 1 kit: `smart_design_kit`
- **`agents`** (AGENTS.md) — 1 kit: `smart_design_kit`
- **`ci`** (.github/workflows/*.yml) — 33 kits: `app_pulse_kit`, `bangla_kit`, `local_vault_backup`, `smart_admin_kit`, `smart_ai_chat_kit`, `smart_app_lock_kit`, `smart_charts_stats_kit`, `smart_cloud_sync_kit`, `smart_crash_diagnostics_kit`, `smart_csv_whatsapp_kit`, `smart_form_inputs_kit`, `smart_game_hud_kit`, `smart_help_faq_kit`, `smart_image_prep_kit`, `smart_legal_consent_kit`, `smart_onboarding_kit`, `smart_paywall_pro_kit`, `smart_pdf_export_kit`, `smart_permission_kit`, `smart_quiz_flashcard_kit`, `smart_review_feedback`, `smart_search_filter_kit`, `smart_share_card`, `smart_state_views_kit`, `smart_streaks_gamify_kit`, `smart_supabase_kit`, `smart_upi_qr_kit`, `smart_voice_speech_kit`, `smart_ad_kit`, `smart_app_updater_kit`, `smart_firebase_kit`, `smart_notify_kit`, `smart_ocr_ai_bridge`

---

Generated by `tool/kit_health.py` alongside [VERSION_CATALOG.md](../VERSION_CATALOG.md) (pins), [KIT_INDEX.md](KIT_INDEX.md) (API) and [ADOPTION.md](ADOPTION.md) (app adoption).
