# VERSION_CATALOG

<!-- GENERATED FILE — do not edit by hand. Regenerate with:
     python3 tool/gen_catalog.py   (add --fetch to refresh pin versions) -->

Canonical kit registry: **37 kits** — 31 Tier-1 (go through `smart_core`), 6 Tier-2 (always direct).

Registry source: `tool/kit_pins.json`. Umbrella: `smart_core` 0.1.0 — 31 Tier-1 kits pinned.

`deps_class` — **pure**: nothing beyond `flutter` · **light**: only `shared_preferences`/`url_launcher`/`http`/`crypto`/`package_info_plus`/`in_app_review`/`pdf`/`qr`/`image` · **platform**: anything else (Firebase, ads, notifications, ML Kit, …).

## Tier-1 kits (re-exported by `smart_core`)

| package | repo | tier | deps_class | version | in_smart_core |
| --- | --- | --- | --- | --- | --- |
| `app_pulse_kit` | `Keshab1997/app_pulse_kit` | 1 | light | 0.1.0 | yes |
| `bangla_kit` | `Keshab1997/bangla_kit` | 1 | pure | 0.1.0 | yes |
| `local_vault_backup` | `Keshab1997/local_vault_backup` | 1 | light | 0.1.0 | yes |
| `smart_admin_kit` | `Keshab1997/smart_admin_kit` | 1 | light | 0.1.0 | yes |
| `smart_ai_chat_kit` | `Keshab1997/smart_ai_chat_kit` | 1 | light | 0.1.0 | yes |
| `smart_analytics_kit` | `Keshab1997/smart_analytics_kit` | 1 | light | 0.1.0 | yes |
| `smart_app_lock_kit` | `Keshab1997/smart_app_lock_kit` | 1 | light | 0.1.0 | yes |
| `smart_charts_stats_kit` | `Keshab1997/smart_charts_stats_kit` | 1 | pure | 0.1.0 | yes |
| `smart_cloud_sync_kit` | `Keshab1997/smart_cloud_sync_kit` | 1 | light | 0.1.0 | yes |
| `smart_crash_diagnostics_kit` | `Keshab1997/smart_crash_diagnostics_kit` | 1 | light | 0.1.0 | yes |
| `smart_csv_whatsapp_kit` | `Keshab1997/smart_csv_whatsapp_kit` | 1 | pure | 0.1.0 | yes |
| `smart_design_kit` | `Keshab1997/smart_design_kit` | 1 | pure | 0.2.0 | yes |
| `smart_form_inputs_kit` | `Keshab1997/smart_form_inputs_kit` | 1 | pure | 0.1.0 | yes |
| `smart_game_hud_kit` | `Keshab1997/smart_game_hud_kit` | 1 | light | 0.1.0 | yes |
| `smart_help_faq_kit` | `Keshab1997/smart_help_faq_kit` | 1 | light | 0.1.0 | yes |
| `smart_image_prep_kit` | `Keshab1997/smart_image_prep_kit` | 1 | light | 0.1.0 | yes |
| `smart_legal_consent_kit` | `Keshab1997/smart_legal_consent_kit` | 1 | light | 0.1.0 | yes |
| `smart_onboarding_kit` | `Keshab1997/smart_onboarding_kit` | 1 | light | 0.1.0 | yes |
| `smart_paywall_pro_kit` | `Keshab1997/smart_paywall_pro_kit` | 1 | light | 0.1.0 | yes |
| `smart_pdf_export_kit` | `Keshab1997/smart_pdf_export_kit` | 1 | light | 0.1.0 | yes |
| `smart_permission_kit` | `Keshab1997/smart_permission_kit` | 1 | light | 0.1.0 | yes |
| `smart_quiz_flashcard_kit` | `Keshab1997/smart_quiz_flashcard_kit` | 1 | light | 0.1.0 | yes |
| `smart_referral_kit` | `Keshab1997/smart_referral_kit` | 1 | light | 0.1.0 | yes |
| `smart_review_feedback` | `Keshab1997/smart_review_feedback` | 1 | light | 0.1.0 | yes |
| `smart_search_filter_kit` | `Keshab1997/smart_search_filter_kit` | 1 | light | 0.1.0 | yes |
| `smart_share_card` | `Keshab1997/smart_share_card` | 1 | pure | 0.1.0 | yes |
| `smart_state_views_kit` | `Keshab1997/smart_state_views_kit` | 1 | pure | 0.1.0 | yes |
| `smart_streaks_gamify_kit` | `Keshab1997/smart_streaks_gamify_kit` | 1 | light | 0.1.0 | yes |
| `smart_supabase_kit` | `Keshab1997/smart_supabase_kit` | 1 | light | 0.1.0 | yes |
| `smart_upi_qr_kit` | `Keshab1997/smart_upi_qr_kit` | 1 | light | 0.1.0 | yes |
| `smart_voice_speech_kit` | `Keshab1997/smart_voice_speech_kit` | 1 | light | 0.1.0 | yes |

## Tier-2 kits (direct dependencies, never re-exported)

| package | repo | tier | deps_class | version | in_smart_core |
| --- | --- | --- | --- | --- | --- |
| `admin_api_key_manager` | `Keshab1997/admin_api_key_manager` | 2 | platform | 1.7.3 | no |
| `smart_ad_kit` | `Keshab1997/smart_ad_kit` | 2 | platform | 0.1.0 | no |
| `smart_app_updater_kit` | `Keshab1997/smart_app_updater_kit` | 2 | platform | 0.1.0 | no |
| `smart_firebase_kit` | `Keshab1997/smart_firebase_kit` | 2 | platform | 0.1.0 | no |
| `smart_notify_kit` | `Keshab1997/smart_notify_kit` | 2 | platform | 0.1.0 | no |
| `smart_ocr_ai_bridge` | `Keshab1997/smart_ocr_ai_bridge` | 2 | platform | 1.1.0 | no |

## Lab app

`lab_app` is package `smart_kits_lab_app` (1.0.0+1) and depends on the umbrella by path (`../smart_core`).

## Totals

- kits: 37 (31 Tier-1 + 6 Tier-2)
- deps_class `pure`: 7
- deps_class `light`: 24
- deps_class `platform`: 6
- Tier-1 pinned into `smart_core`: 31/31
