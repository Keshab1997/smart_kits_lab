/// smart_core — umbrella package for the Smart Kits family.
///
/// One import pulls in every Tier-1 kit:
///
/// ```dart
/// import 'package:smart_core/smart_core.dart';
/// ```
///
/// Tier-2 kits (`admin_api_key_manager`, `smart_ad_kit`,
/// `smart_app_updater_kit`, `smart_firebase_kit`, `smart_notify_kit`,
/// `smart_ocr_ai_bridge`) are intentionally **not** re-exported — depend on
/// them directly when an app needs them.
library;

// ---------------------------------------------------------------------------
// Tier-1 kits (31)
// ---------------------------------------------------------------------------

export 'package:app_pulse_kit/app_pulse_kit.dart';
export 'package:bangla_kit/bangla_kit.dart';
export 'package:local_vault_backup/local_vault_backup.dart';
export 'package:smart_admin_kit/smart_admin_kit.dart';
export 'package:smart_analytics_kit/smart_analytics_kit.dart';
export 'package:smart_ai_chat_kit/smart_ai_chat_kit.dart';
export 'package:smart_app_lock_kit/smart_app_lock_kit.dart';
export 'package:smart_charts_stats_kit/smart_charts_stats_kit.dart';
export 'package:smart_cloud_sync_kit/smart_cloud_sync_kit.dart';
export 'package:smart_crash_diagnostics_kit/smart_crash_diagnostics_kit.dart';
export 'package:smart_design_kit/smart_design_kit.dart';
export 'package:smart_csv_whatsapp_kit/smart_csv_whatsapp_kit.dart';
export 'package:smart_form_inputs_kit/smart_form_inputs_kit.dart';
export 'package:smart_game_hud_kit/smart_game_hud_kit.dart';
export 'package:smart_help_faq_kit/smart_help_faq_kit.dart';
export 'package:smart_image_prep_kit/smart_image_prep_kit.dart';
export 'package:smart_legal_consent_kit/smart_legal_consent_kit.dart';
export 'package:smart_onboarding_kit/smart_onboarding_kit.dart';
export 'package:smart_paywall_pro_kit/smart_paywall_pro_kit.dart';
export 'package:smart_permission_kit/smart_permission_kit.dart';
export 'package:smart_pdf_export_kit/smart_pdf_export_kit.dart';
export 'package:smart_quiz_flashcard_kit/smart_quiz_flashcard_kit.dart';
export 'package:smart_referral_kit/smart_referral_kit.dart';
export 'package:smart_review_feedback/smart_review_feedback.dart';
export 'package:smart_search_filter_kit/smart_search_filter_kit.dart';
export 'package:smart_share_card/smart_share_card.dart';
export 'package:smart_state_views_kit/smart_state_views_kit.dart';
export 'package:smart_streaks_gamify_kit/smart_streaks_gamify_kit.dart';
export 'package:smart_supabase_kit/smart_supabase_kit.dart';
export 'package:smart_upi_qr_kit/smart_upi_qr_kit.dart';
export 'package:smart_voice_speech_kit/smart_voice_speech_kit.dart';
