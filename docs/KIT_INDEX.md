<!-- GENERATED FILE — do not edit by hand. Regenerate with:
     python3 tool/kit_index.py -->

# KIT_INDEX — which kit gives me which class/function

**37 kits** · **478 symbols** · **0 fetch failures**

Public top-level API per kit, generated from each repo's `lib/**/*.dart` (tarball of the default branch). Private (`_`) members, members inside classes, and `example/` code are excluded. Tier-1 kits are re-exported by `package:smart_core/smart_core.dart`; Tier-2 kits are **app-level** — depend on them directly. Versions and dependency classes come from `tool/kit_pins.json`; see [VERSION_CATALOG.md](../VERSION_CATALOG.md) for what each kit costs in dependencies and [MIGRATION.md](MIGRATION.md) for moving an app onto `smart_core`.

Jump to: [`app_pulse_kit`](#app-pulse-kit) · [`bangla_kit`](#bangla-kit) · [`local_vault_backup`](#local-vault-backup) · [`smart_admin_kit`](#smart-admin-kit) · [`smart_ai_chat_kit`](#smart-ai-chat-kit) · [`smart_analytics_kit`](#smart-analytics-kit) · [`smart_app_lock_kit`](#smart-app-lock-kit) · [`smart_charts_stats_kit`](#smart-charts-stats-kit) · [`smart_cloud_sync_kit`](#smart-cloud-sync-kit) · [`smart_crash_diagnostics_kit`](#smart-crash-diagnostics-kit) · [`smart_csv_whatsapp_kit`](#smart-csv-whatsapp-kit) · [`smart_design_kit`](#smart-design-kit) · [`smart_form_inputs_kit`](#smart-form-inputs-kit) · [`smart_game_hud_kit`](#smart-game-hud-kit) · [`smart_help_faq_kit`](#smart-help-faq-kit) · [`smart_image_prep_kit`](#smart-image-prep-kit) · [`smart_legal_consent_kit`](#smart-legal-consent-kit) · [`smart_onboarding_kit`](#smart-onboarding-kit) · [`smart_paywall_pro_kit`](#smart-paywall-pro-kit) · [`smart_pdf_export_kit`](#smart-pdf-export-kit) · [`smart_permission_kit`](#smart-permission-kit) · [`smart_quiz_flashcard_kit`](#smart-quiz-flashcard-kit) · [`smart_referral_kit`](#smart-referral-kit) · [`smart_review_feedback`](#smart-review-feedback) · [`smart_search_filter_kit`](#smart-search-filter-kit) · [`smart_share_card`](#smart-share-card) · [`smart_state_views_kit`](#smart-state-views-kit) · [`smart_streaks_gamify_kit`](#smart-streaks-gamify-kit) · [`smart_supabase_kit`](#smart-supabase-kit) · [`smart_upi_qr_kit`](#smart-upi-qr-kit) · [`smart_voice_speech_kit`](#smart-voice-speech-kit) · [`admin_api_key_manager`](#admin-api-key-manager) · [`smart_ad_kit`](#smart-ad-kit) · [`smart_app_updater_kit`](#smart-app-updater-kit) · [`smart_firebase_kit`](#smart-firebase-kit) · [`smart_notify_kit`](#smart-notify-kit) · [`smart_ocr_ai_bridge`](#smart-ocr-ai-bridge)

### app_pulse_kit

tier **1** · deps_class **light** · version **0.1.0** · re-exported by `smart_core` · [`Keshab1997/app_pulse_kit`](https://github.com/Keshab1997/app_pulse_kit)

| symbol | kind | one-line doc |
| --- | --- | --- |
| `AppPulse` | class | Optional singleton convenience wrapper around [AppPulseController] for apps |
| `AppPulseController` | class | Central state controller for `app_pulse_kit`. |
| `AppPulseGate` | class | Drop-in wrapper widget that automatically enforces: |
| `AppVersion` | class | Parsed semantic version with optional pre-release tag and numeric build |
| `CachedPulseEntry` | class | Cached config snapshot stored locally for instant startup & offline support. |
| `CallbackPulseSource` | class | Adapts any async callback returning a JSON map (for example Firestore, |
| `ForceUpdateScreen` | class | Full-screen blocking UI displayed when the installed version is below |
| `HttpJsonPulseSource` | class | Fetches a JSON [PulseConfig] from any HTTPS endpoint (such as GitHub Raw, |
| `InMemoryPulseStorage` | class | Ephemeral in-memory storage ideal for unit tests and stateless demos. |
| `launchPulseUrl` | function | Launches [url] externally via `url_launcher`, failing silently if invalid. |
| `MaintenanceConfig` | class | Remote maintenance mode state. |
| `MaintenanceScreen` | class | Full-screen blocking UI displayed when [MaintenanceConfig.enabled] is true. |
| `MemoryPulseSource` | class | In-memory [PulseConfigSource] useful for tests, demos, and local previews. |
| `PulseClock` | typedef | Clock callback for deterministic testing. |
| `PulseConfig` | class | Root remote configuration snapshot consumed by [AppPulseController]. |
| `PulseConfigSource` | class | Strategy interface for loading [PulseConfig] from any remote or local source. |
| `PulseDebugSheet` | class | Developer / QA inspector bottom sheet for inspecting live `app_pulse_kit |
| `PulseFeatureBuilder` | class | Reactive widget that rebuilds whenever a remote feature flag changes (via |
| `PulseFeatureWidgetBuilder` | typedef | Builder invoked with the current boolean state of a remote feature flag. |
| `PulseForceUpdateBuilder` | typedef | Custom builder for the blocking force-update UI. |
| `PulseMaintenanceBuilder` | typedef | Custom builder for the blocking maintenance UI. |
| `PulseNotice` | class | A remote in-app announcement banner with optional schedule and version |
| `PulseNoticeBanner` | class | Drop-in announcement banner that listens to [AppPulseController] and renders |
| `PulseNoticeBuilder` | typedef | Custom builder for rendering a [PulseNotice]. |
| `PulseNoticeSeverity` | enum | Visual severity of an in-app announcement banner. |
| `PulseSourceException` | class | Exception thrown when a [PulseConfigSource] fails to load or parse config. |
| `PulseStatusTokens` | class | Semantic status accents for `PulseNoticeBanner`. |
| `PulseStorage` | class | Persistence contract for caching config, snoozes, and dismissed notices. |
| `PulseStrings` | class | User-facing strings used by the built-in `app_pulse_kit` UI components. |
| `PulseUrlHandler` | typedef | Optional custom URL opener callback (e.g. for testing or custom in-app routing). |
| `SharedPrefsPulseStorage` | class | Default persistent storage backed by [SharedPreferences]. |
| `showSoftUpdateDialog` | function | Shows [SoftUpdateDialog] and returns `true` if the user tapped Update, |
| `SoftUpdateDialog` | class | Material 3 dialog prompting the user about an optional (soft) app update. |
| `SoftUpdateSnooze` | class | Record of when a user snoozed a soft update prompt. |
| `UpdateConfig` | class | Remote version policy and release metadata. |
| `UpdateStatus` | enum | Result of comparing the installed app version against [UpdateConfig]. |

### bangla_kit

tier **1** · deps_class **pure** · version **0.1.0** · re-exported by `smart_core` · [`Keshab1997/bangla_kit`](https://github.com/Keshab1997/bangla_kit)

| symbol | kind | one-line doc |
| --- | --- | --- |
| `BanglaDate` | class | Bengali Gregorian date, time-of-day, and relative time / deadline formatter. |
| `BanglaDeadlineChip` | class | Urgency-colored chip displaying a future deadline (`আজই শেষ`, `৩ দিন বাকি`, |
| `BanglaDigits` | class | Fast conversion & parsing utilities between ASCII (`0-9`) and Bengali (`০-৯`) |
| `BanglaDigitsStringX` | extension | Ergonomic string extensions for Bengali/English numeral conversion. |
| `BanglaLanguageSwitch` | class | Compact pill toggle switching cleanly between English (`EN`) and Bengali (`বাংলা`). |
| `BanglaNumberWords` | class | Converts integers & currency amounts into natural Bengali and Indian-English |
| `IndianCurrency` | class | Indian numbering system formatter (`1,25,000`, Lakh/Crore compact notation) |
| `IndianCurrencyText` | class | Drop-in text widget formatting an amount with [IndianCurrency]. |
| `SouthAsianCurrency` | enum | Common South Asian currency presets. |

### local_vault_backup

tier **1** · deps_class **light** · version **0.1.0** · re-exported by `smart_core` · [`Keshab1997/local_vault_backup`](https://github.com/Keshab1997/local_vault_backup)

| symbol | kind | one-line doc |
| --- | --- | --- |
| `CallbackVaultAdapter` | class | Simple callback-based [VaultDataAdapter] for quick wiring. |
| `VaultAppMismatchException` | class | Thrown when attempting to restore a backup created by a different app. |
| `VaultAuthException` | class | Thrown when decryption fails due to a wrong password or tampered ciphertext. |
| `VaultBackupCard` | class | Ready-made Material 3 Backup & Restore card with optional password |
| `VaultBackupEngine` | class | Core backup & restore engine handling envelopes, SHA-256 integrity checks, |
| `VaultBackupPreview` | class | Safe metadata preview of a backup file, readable even before decrypting. |
| `VaultChecksumException` | class | Thrown when SHA-256 integrity verification fails (file modified or truncated). |
| `VaultCryptoBox` | class | Pure-Dart authenticated symmetric encryption box using: |
| `VaultDataAdapter` | class | Adapter bridging your app's database (SQLite, Hive, SharedPreferences, Isar) |
| `VaultException` | class | Base exception for all `local_vault_backup` errors. |
| `VaultFormatException` | class | Thrown when backup bytes/JSON are corrupt or missing required envelope fields. |
| `VaultMigrationException` | class | Thrown when a backup's `schemaVersion` cannot be migrated to the current app schema. |
| `VaultMigrationStep` | typedef | Transforms a backup payload map from one schema version to the next. |
| `VaultMigrator` | class | Sequential schema migration runner (`v1 -> v2 -> v3`). |
| `VaultPasswordRequiredException` | class | Thrown when an encrypted backup is opened without supplying a password. |
| `VaultPickBytesHandler` | typedef | Callback that picks backup bytes from disk/cloud (e.g. via `file_picker`). |
| `VaultRestoreResult` | class | Result returned after a successful restore operation. |
| `VaultSaveBytesHandler` | typedef | Callback that saves or shares generated backup bytes (e.g. via `share_plus |
| `VaultStrings` | class | Localized UI copy for [VaultBackupCard] (English & বাংলা presets included). |

### smart_admin_kit

tier **1** · deps_class **light** · version **0.1.0** · re-exported by `smart_core` · [`Keshab1997/smart_admin_kit`](https://github.com/Keshab1997/smart_admin_kit)

| symbol | kind | one-line doc |
| --- | --- | --- |
| `AdminAnnouncement` | class |  |
| `AdminAnnouncementBanner` | class | Shows the currently active announcement (if any) as a dismissible banner. |
| `AdminAuditEntry` | class |  |
| `AdminAuditLogView` | class | Read-only audit log list (who did what, when). |
| `AdminBackendAdapter` | class | Port to whatever backend the host app uses (Firebase, Supabase, REST…). |
| `AdminGateController` | class | Gates the in-app admin section: |
| `AdminRemoteController` | class | Offline-first remote control for the whole app: boolean feature flags, |
| `AdminRole` | enum |  |
| `AdminRoleX` | extension |  |
| `AdminStatCard` | class | Compact dashboard stat card for the admin home grid. |
| `AdminStrings` | class |  |
| `AdminUserListTile` | class | One managed user row: name, email, role chip, ban state and actions. |
| `AdminUserManager` | class | Admin-side user management: searchable list, ban/unban, role changes — |
| `AdminUserRecord` | class |  |
| `AnnouncementSeverity` | enum |  |
| `CallbackAdminAdapter` | class | Adapter built from closures — wire only what the app actually uses. |
| `HiddenAdminUnlockArea` | class | Wrap the hidden trigger (e.g. the About page version row). Each tap |
| `InMemoryAdminAdapter` | class | Fully working in-memory backend for widget tests, demos and previews. |
| `MaintenanceGate` | class | Full-screen takeover while maintenance mode is on. Admins can bypass it |
| `MaintenanceState` | class |  |
| `RemoteControlState` | class | Everything an app needs to be remotely steered by its admin: |

### smart_ai_chat_kit

tier **1** · deps_class **light** · version **0.1.0** · re-exported by `smart_core` · [`Keshab1997/smart_ai_chat_kit`](https://github.com/Keshab1997/smart_ai_chat_kit)

| symbol | kind | one-line doc |
| --- | --- | --- |
| `AiChatBubble` | class |  |
| `AiChatController` | class |  |
| `AiChatMessage` | class |  |
| `AiChatStrings` | class |  |
| `AiChatView` | class |  |
| `AiCompletionBackend` | class |  |
| `AiMessageRole` | enum |  |
| `AiPromptCache` | class |  |
| `AiQuotaBanner` | class |  |
| `AiQuotaController` | class |  |
| `CallbackAiBackend` | class |  |
| `FakeAiBackend` | class |  |

### smart_analytics_kit

tier **1** · deps_class **light** · version **0.1.0** · re-exported by `smart_core` · [`Keshab1997/smart_analytics_kit`](https://github.com/Keshab1997/smart_analytics_kit)

| symbol | kind | one-line doc |
| --- | --- | --- |
| `AnalyticsClient` | class | Local event store: logs events into a bounded ring buffer in |
| `AnalyticsEvent` | class | A single recorded product-analytics event. |
| `AnalyticsSink` | class | Transport hook — the **only** way data leaves this kit. |
| `EventLogList` | class | Themed, read-only view of [AnalyticsClient.recent] — newest first. |
| `FunnelDefinition` | class | Declares a funnel: an ordered list of step ids under one id. |
| `FunnelEvents` | class | Event names the funnel tracker writes. Three names keep the stored stream |
| `FunnelProgress` | class | Conversion snapshot for one funnel, derived entirely from logged events. |
| `FunnelTracker` | class | Logs funnel lifecycle events to an [AnalyticsClient] and derives progress. |
| `MemoryAnalyticsSink` | class | A sink that keeps events in memory — handy for tests and debug screens. |
| `NoopAnalyticsSink` | class | A sink that discards everything — the default when no transport is wired. |
| `SessionTracker` | class | Tracks an app session across restarts: id, start time, last heartbeat. |

### smart_app_lock_kit

tier **1** · deps_class **light** · version **0.1.0** · re-exported by `smart_core` · [`Keshab1997/smart_app_lock_kit`](https://github.com/Keshab1997/smart_app_lock_kit)

| symbol | kind | one-line doc |
| --- | --- | --- |
| `AppLockController` | class | Manages salted PIN storage, brute-force cooldowns, background grace-period |
| `AppLockGate` | class | Wraps an app or screen, auto-locking after backgrounding and presenting a |
| `AppLockSettingsTile` | class | Drop-in Settings widget for enabling, changing, or disabling App Lock PIN |
| `AppLockStrings` | class | Built-in English & বাংলা strings for `smart_app_lock_kit`. |
| `BiometricBackend` | class | Pluggable biometric authenticator so apps can wire `local_auth` in 1 line |
| `CallbackBiometricBackend` | class | 1-line adapter for `local_auth` or custom platform biometric checks. |
| `FakeBiometricBackend` | class | Deterministic biometric fake for widget and unit tests. |
| `NoopBiometricBackend` | class | Default safe backend when no native biometric plugin is wired. |
| `PinHasher` | class | Salted SHA-256 PIN hashing with constant-time digest comparison. |
| `PinSetupSheet` | class | Two-step modal bottom sheet for creating and confirming a new PIN. |

### smart_charts_stats_kit

tier **1** · deps_class **pure** · version **0.1.0** · re-exported by `smart_core` · [`Keshab1997/smart_charts_stats_kit`](https://github.com/Keshab1997/smart_charts_stats_kit)

| symbol | kind | one-line doc |
| --- | --- | --- |
| `ChartBarDatum` | class |  |
| `ChartSliceDatum` | class |  |
| `ChartStrings` | class |  |
| `ChartValueFormatter` | class |  |
| `SmartBarChart` | class |  |
| `SmartDonutChart` | class |  |
| `SmartProgressRing` | class |  |
| `SmartTrendSparkline` | class |  |

### smart_cloud_sync_kit

tier **1** · deps_class **light** · version **0.1.0** · re-exported by `smart_core` · [`Keshab1997/smart_cloud_sync_kit`](https://github.com/Keshab1997/smart_cloud_sync_kit)

| symbol | kind | one-line doc |
| --- | --- | --- |
| `CallbackCloudAdapter` | class |  |
| `CloudConflictResolver` | class |  |
| `CloudRemoteAdapter` | class |  |
| `CloudSyncRecord` | class |  |
| `CloudSyncSettingsTile` | class |  |
| `CloudSyncStatusPill` | class |  |
| `CloudSyncStrings` | class |  |
| `ConflictStrategy` | enum |  |
| `InMemoryCloudAdapter` | class |  |
| `OutboxEntry` | class |  |
| `SmartCloudSyncController` | class |  |

### smart_crash_diagnostics_kit

tier **1** · deps_class **light** · version **0.1.0** · re-exported by `smart_core` · [`Keshab1997/smart_crash_diagnostics_kit`](https://github.com/Keshab1997/smart_crash_diagnostics_kit)

| symbol | kind | one-line doc |
| --- | --- | --- |
| `CrashDiagnosticsController` | class | Offline-first ring-buffer controller for capturing uncaught Flutter/async |
| `DiagnosticBreadcrumb` | class | A lightweight breadcrumb captured prior to an error or user feedback report. |
| `DiagnosticErrorEntry` | class | A sanitized error or crash event persisted in the offline ring-buffer. |
| `DiagnosticsInspectorSheet` | class | Material 3 modal bottom sheet inspecting recent breadcrumbs & captured |
| `DiagnosticsSettingsTile` | class | Drop-in Settings tile showing captured error count and opening |
| `DiagnosticsStrings` | class | Built-in English & বাংলা UI strings for `smart_crash_diagnostics_kit`. |
| `SecretRedactor` | class | Scrubs API keys, Bearer tokens, JWTs, and emails from error messages and |

### smart_csv_whatsapp_kit

tier **1** · deps_class **pure** · version **0.1.0** · re-exported by `smart_core` · [`Keshab1997/smart_csv_whatsapp_kit`](https://github.com/Keshab1997/smart_csv_whatsapp_kit)

| symbol | kind | one-line doc |
| --- | --- | --- |
| `CsvExportActionTile` | class |  |
| `CsvWhatsAppStrings` | class |  |
| `SmartCsvCodec` | class |  |
| `WhatsAppReminderCard` | class |  |
| `WhatsAppTemplateBuilder` | class |  |

### smart_design_kit

tier **1** · deps_class **pure** · version **0.2.0** · re-exported by `smart_core` · [`Keshab1997/smart_design_kit`](https://github.com/Keshab1997/smart_design_kit)

| symbol | kind | one-line doc |
| --- | --- | --- |
| `SmartBadge` | class | A small tonal pill: statuses, counts, eyebrow labels, plan names. |
| `SmartBadgeSize` | enum | Sizes a [SmartBadge] can take. |
| `SmartBadgeTone` | enum | Tones a [SmartBadge] can take. |
| `SmartHeroHeader` | class | A per-preset hero / stat band — the top of a home, onboarding or profile |
| `SmartPalette` | class | An immutable, fully specified colour palette for one preset at one |
| `SmartPreset` | enum | The four curated identities shipped with `smart_design_kit`. |
| `SmartPresetLabel` | extension | Human-readable preset name, for pickers, debug banners and docs. |
| `SmartSectionTitle` | class | A section header: title, optional subtitle, optional trailing action. |
| `SmartShape` | class | Corner-radius tokens and ready-made [ShapeBorder]s. |
| `SmartShapeForPreset` | class | Per-preset radius character, so a preset's shape identity is data rather |
| `SmartStatTile` | class | A label / value / icon card — the unit of every dashboard and summary row. |
| `SmartStatTone` | enum | Which preset accent a [SmartStatTile] paints itself with. |
| `SmartTheme` | class | The single entry point: turn a [SmartPreset] into a Material 3 [ThemeData]. |
| `SmartThemeDefaults` | class | Package-wide defaults, kept in one place so `SmartTheme` and the widgets |
| `SmartTokens` | class | Carries the fully resolved [SmartPalette] on the [ThemeData]. |
| `smartToneColor` | function | The accent colour for [tone] in [palette] — exposed so callers can tint a |
| `SmartType` | class | The Material 3 type scale, tuned for **Bengali (Bangla) glyphs** and for the |

### smart_form_inputs_kit

tier **1** · deps_class **pure** · version **0.1.0** · re-exported by `smart_core` · [`Keshab1997/smart_form_inputs_kit`](https://github.com/Keshab1997/smart_form_inputs_kit)

| symbol | kind | one-line doc |
| --- | --- | --- |
| `BanglaDigitCodec` | class | Pure-Dart digit normalizer & numeric parser supporting English (`0-9`), |
| `BanglaSafeNumberInputFormatter` | class | Allows typing both English (`0-9`) and Bengali (`০-৯`) digits smoothly |
| `FormInputStrings` | class | Localized labels and validation error messages for [smart_form_inputs_kit]. |
| `SmartAmountField` | class | Material 3 currency/number form field accepting both `0-9` and `০-৯`, |
| `SmartPhoneField` | class | Material 3 phone number input field supporting English & Bengali digits |
| `SmartValidators` | class | Stateless, composable form field validators supporting both English and |

### smart_game_hud_kit

tier **1** · deps_class **light** · version **0.1.0** · re-exported by `smart_core` · [`Keshab1997/smart_game_hud_kit`](https://github.com/Keshab1997/smart_game_hud_kit)

| symbol | kind | one-line doc |
| --- | --- | --- |
| `GameHudController` | class |  |
| `GameHudStrings` | class |  |
| `GameOverOverlayCard` | class |  |
| `GameRunPhase` | enum |  |
| `GameTopHudBar` | class |  |

### smart_help_faq_kit

tier **1** · deps_class **light** · version **0.1.0** · re-exported by `smart_core` · [`Keshab1997/smart_help_faq_kit`](https://github.com/Keshab1997/smart_help_faq_kit)

| symbol | kind | one-line doc |
| --- | --- | --- |
| `FaqItem` | class | Single bilingual FAQ entry decoupled from UI widgets. |
| `FaqPresets` | class | Ready-to-use universal FAQs applicable across offline-first Flutter apps. |
| `HelpCenterScreen` | class | Full searchable offline Help & FAQ screen (`EN` + `বাংলা`). |
| `HelpFaqController` | class | Decoupled controller managing FAQ search/category filtering, helpfulness |
| `HelpFaqStrings` | class | Localized strings for [smart_help_faq_kit] (`en` + `bn`). |
| `HelpSettingsTile` | class | 1-line Settings tile that opens [HelpCenterScreen]. |
| `QuickTipBanner` | class | Dismissible first-time inline coach tip banner backed by [HelpFaqController]. |
| `SupportContactCard` | class | Bottom support card for Email / WhatsApp / 1-tap Copy Email. |
| `SupportContactConfig` | class | Support channel metadata and optional URI launcher hook. |
| `SupportUriBuilder` | class | Pure-Dart builder for `mailto:` and `https://wa.me/` support links. |

### smart_image_prep_kit

tier **1** · deps_class **light** · version **0.1.0** · re-exported by `smart_core` · [`Keshab1997/smart_image_prep_kit`](https://github.com/Keshab1997/smart_image_prep_kit)

| symbol | kind | one-line doc |
| --- | --- | --- |
| `ImagePrepMode` | enum |  |
| `ImagePrepModeSelector` | class |  |
| `ImagePrepPreset` | class |  |
| `ImagePrepStatsBadge` | class |  |
| `ImagePrepStrings` | class |  |
| `PreparedImageResult` | class |  |
| `SmartImagePreprocessor` | class |  |

### smart_legal_consent_kit

tier **1** · deps_class **light** · version **0.1.0** · re-exported by `smart_core` · [`Keshab1997/smart_legal_consent_kit`](https://github.com/Keshab1997/smart_legal_consent_kit)

| symbol | kind | one-line doc |
| --- | --- | --- |
| `AiFlagReport` | class |  |
| `AiOutputReportSheet` | class |  |
| `AiReportFlagButton` | class |  |
| `AiReportReason` | enum |  |
| `DomainDisclaimerBanner` | class |  |
| `LegalConsentController` | class |  |
| `LegalDomain` | enum |  |
| `LegalSettingsSection` | class |  |
| `LegalStrings` | class |  |
| `PolicyDocumentSheet` | class |  |

### smart_onboarding_kit

tier **1** · deps_class **light** · version **0.1.0** · re-exported by `smart_core` · [`Keshab1997/smart_onboarding_kit`](https://github.com/Keshab1997/smart_onboarding_kit)

| symbol | kind | one-line doc |
| --- | --- | --- |
| `OnboardingController` | class | Persists onboarding completion and the last seen app version for |
| `OnboardingSlide` | class | A single walkthrough slide supporting both English and বাংলা copy. |
| `SmartOnboardingFlow` | class | Full-screen Material 3 onboarding walkthrough with live English / বাংলা |
| `WhatsNewRelease` | class | Release changelog highlights for [WhatsNewSheet]. |
| `WhatsNewSheet` | class | Material 3 bottom sheet displaying release highlights in English or বাংলা. |

### smart_paywall_pro_kit

tier **1** · deps_class **light** · version **0.1.0** · re-exported by `smart_core` · [`Keshab1997/smart_paywall_pro_kit`](https://github.com/Keshab1997/smart_paywall_pro_kit)

| symbol | kind | one-line doc |
| --- | --- | --- |
| `BillingBackend` | class | Pluggable store billing adapter (`in_app_purchase` / RevenueCat / custom). |
| `CallbackBillingBackend` | class | Callback billing adapter so apps connect Play Billing without version locks. |
| `FakeBillingBackend` | class | Deterministic billing backend for tests and offline previews. |
| `PaywallStrings` | class | Built-in English & বাংলা UI strings for `smart_paywall_pro_kit`. |
| `PromoCodeHasher` | class | Hashes promo/VIP codes (trimmed, uppercased) with SHA-256 so raw promo codes |
| `ProPlanSpec` | class | A subscription or one-time unlock plan displayed on [SmartPaywallSheet]. |
| `ProStatusSettingsTile` | class | Drop-in Settings tile displaying Pro status or opening [SmartPaywallSheet]. |
| `SmartPaywallController` | class | Manages permanent Pro entitlements, 24h rewarded ad-free passes, and offline |
| `SmartPaywallSheet` | class | Material 3 EN + বাংলা Pro upgrade sheet with plan cards, optional 24h |

### smart_pdf_export_kit

tier **1** · deps_class **light** · version **0.1.0** · re-exported by `smart_core` · [`Keshab1997/smart_pdf_export_kit`](https://github.com/Keshab1997/smart_pdf_export_kit)

| symbol | kind | one-line doc |
| --- | --- | --- |
| `PdfExportButton` | class | Material 3 button that generates PDF bytes asynchronously, manages its own |
| `PdfFontPack` | class | Font configuration for `smart_pdf_export_kit`. |
| `PdfLedgerReportSpec` | class | Specification for a tabular ledger / khata / expense PDF report. |
| `PdfReceiptLineItem` | class | Single line item in an invoice or POS receipt PDF. |
| `PdfReceiptSpec` | class | Specification for an invoice or POS receipt PDF. |
| `PdfScannedDocSpec` | class | Specification for converting 1..N scanned page images (+ optional OCR notes) |
| `PdfStrings` | class | Built-in English & বাংলা UI strings for `smart_pdf_export_kit`. |
| `PdfSummaryMetric` | class | Summary KPI pill rendered above a PDF ledger table. |
| `PdfTextGuard` | class | Prevents `Helvetica has no Unicode support` crashes when generating PDFs |
| `SmartPdfExporter` | class | Pure-Dart PDF generator for ledger tables, invoices/receipts, and scanned |

### smart_permission_kit

tier **1** · deps_class **light** · version **0.1.0** · re-exported by `smart_core` · [`Keshab1997/smart_permission_kit`](https://github.com/Keshab1997/smart_permission_kit)

| symbol | kind | one-line doc |
| --- | --- | --- |
| `CallbackPermissionGateway` | class | 1-line callback adapter for wiring `permission_handler` or platform channels. |
| `FakePermissionGateway` | class | Deterministic in-memory gateway for widget tests, Web previews, and Safe-Boot. |
| `iconForPermissionType` | function | Icon helper for [SmartPermissionType]. |
| `PermissionGateway` | class | Pluggable OS permission bridge so apps never suffer version conflicts. |
| `PermissionRationaleSheet` | class | Play Store Prominent Disclosure sheet explaining why a permission is needed. |
| `PermissionSettingsRecoverySheet` | class | Recovery sheet shown when Android permanently blocks the OS permission prompt. |
| `PermissionSettingsTile` | class | Drop-in Settings list tile displaying live permission state and 1-tap action. |
| `PermissionStrings` | class | Localized Play Store Prominent Disclosure & recovery strings (`en` + `bn`). |
| `SmartPermissionController` | class | Coordinates Play Store rationale sheets, OS permission requests, denial |
| `SmartPermissionStatus` | enum | Normalized permission state independent of third-party plugin versions. |
| `SmartPermissionStatusX` | extension |  |
| `SmartPermissionType` | enum | Standard runtime permissions commonly requested in Flutter apps. |

### smart_quiz_flashcard_kit

tier **1** · deps_class **light** · version **0.1.0** · re-exported by `smart_core` · [`Keshab1997/smart_quiz_flashcard_kit`](https://github.com/Keshab1997/smart_quiz_flashcard_kit)

| symbol | kind | one-line doc |
| --- | --- | --- |
| `FlashcardDeckController` | class |  |
| `FlashcardFlipCard` | class |  |
| `FlashcardItem` | class |  |
| `McqQuestionCard` | class |  |
| `MistakeBank` | class |  |
| `QuizConfig` | class |  |
| `QuizQuestion` | class |  |
| `QuizResultSummary` | class |  |
| `QuizScoreSummaryCard` | class |  |
| `QuizSessionController` | class |  |
| `QuizStrings` | class |  |
| `Sm2Progress` | class |  |

### smart_referral_kit

tier **1** · deps_class **light** · version **0.1.0** · re-exported by `smart_core` · [`Keshab1997/smart_referral_kit`](https://github.com/Keshab1997/smart_referral_kit)

| symbol | kind | one-line doc |
| --- | --- | --- |
| `buildInviteLink` | function | Builds an invite link for [code] on top of [base]. |
| `InviteCode` | class | A9-character invite code:8 data characters plus1 checksum character. |
| `InviteCodeField` | class | Formatted, validating invite-code input. |
| `InviteLinkParser` | class | Pure-string invite-link parser — no network, no platform behaviour. |
| `ParsedInvite` | class | An invite extracted from a link by [InviteLinkParser]. |
| `ReferralStatus` | enum | Lifecycle of a referral attribution. |
| `ReferralStatusCard` | class | Compact status card for the referral lifecycle. |
| `ReferralStore` | class | Offline-first referral attribution backed by `shared_preferences`. |

### smart_review_feedback

tier **1** · deps_class **light** · version **0.1.0** · re-exported by `smart_core` · [`Keshab1997/smart_review_feedback`](https://github.com/Keshab1997/smart_review_feedback)

| symbol | kind | one-line doc |
| --- | --- | --- |
| `CallbackFeedbackSink` | class | Adapts any async callback (such as Firestore, Supabase, or your own API) |
| `EmailFeedbackSink` | class | Zero-server fallback that opens the user's email client (`mailto:`) |
| `FakeStoreReviewAdapter` | class | Deterministic in-memory adapter for unit and widget tests. |
| `FeedbackDeliveryException` | class | Exception raised when a [FeedbackSink] fails to deliver a [FeedbackReport]. |
| `FeedbackReport` | class | Structured improvement feedback submitted by a user from [SmartReviewSheet]. |
| `FeedbackSink` | class | Destination for 1–3 star user improvement feedback. |
| `InAppReviewAdapter` | class | Default production adapter backed by `in_app_review` + `url_launcher`. |
| `InMemoryReviewStorage` | class | Ephemeral storage ideal for unit/widget tests. |
| `MemoryFeedbackSink` | class | In-memory sink for tests and local demos. |
| `MultiFeedbackSink` | class | Delivers feedback to multiple sinks concurrently (succeeds if at least one |
| `ReviewClock` | typedef | Clock callback for deterministic testing. |
| `ReviewDiagnostics` | class | Non-PII diagnostic metadata automatically attached to a [FeedbackReport]. |
| `ReviewSheetTokens` | class | Star-rating accent for the review sheet. |
| `ReviewStateSnapshot` | class | Persisted engagement & cooldown state tracked by [SmartReviewController]. |
| `ReviewStorage` | class | Persistence interface for [ReviewStateSnapshot]. |
| `ReviewStrings` | class | User-facing strings for [SmartReviewSheet]. |
| `ReviewTriggerRules` | class | Eligibility thresholds and cooldowns controlling when [SmartReviewController] |
| `SharedPrefsReviewStorage` | class | Default persistent storage backed by [SharedPreferences]. |
| `SmartReview` | class | Optional singleton convenience facade for one-line setup: |
| `SmartReviewController` | class | Central controller tracking engagement milestones, evaluating eligibility |
| `SmartReviewOutcome` | enum | Outcome returned when [SmartReviewSheet] closes. |
| `SmartReviewSheet` | class | 2-step Material 3 bottom sheet for smart rating & feedback collection. |
| `StoreReviewAdapter` | class | Abstraction over platform store review APIs so tests never hit native channels. |
| `TelegramFeedbackSink` | class | Sends a formatted feedback alert to a Telegram chat via Telegram Bot API. |
| `WebhookFeedbackSink` | class | Delivers [FeedbackReport] as a JSON `POST` to any HTTPS webhook (Cloudflare |

### smart_search_filter_kit

tier **1** · deps_class **light** · version **0.1.0** · re-exported by `smart_core` · [`Keshab1997/smart_search_filter_kit`](https://github.com/Keshab1997/smart_search_filter_kit)

| symbol | kind | one-line doc |
| --- | --- | --- |
| `SearchFilterStrings` | class | Localized strings for [smart_search_filter_kit] (`en` and `bn`). |
| `SmartDateFilterStrip` | class | Horizontal 1-tap date filter strip (`All`, `Today`, `7 Days`, `This Month`, `Custom`). |
| `SmartDatePreset` | enum | Common date filter presets used across ledger, notes, quiz, and scanner apps. |
| `SmartDatePresetResolver` | class | Resolves [SmartDatePreset] values into inclusive calendar bounds. |
| `SmartQueryMatcher` | class | Pure-Dart search normalizer and multi-token scorer that treats Bengali |
| `SmartSearchBar` | class | Material 3 search input bar with recent-search chips and optional sort button. |
| `SmartSearchFilterController` | class | Decoupled controller managing debounced search text, persistent recent |
| `SmartSortBottomSheet` | class | Material 3 modal bottom sheet for choosing a [SmartSortOption]. |
| `SmartSortOption` | class | Named sorting option with localized English & Bengali labels. |

### smart_share_card

tier **1** · deps_class **pure** · version **0.1.0** · re-exported by `smart_core` · [`Keshab1997/smart_share_card`](https://github.com/Keshab1997/smart_share_card)

| symbol | kind | one-line doc |
| --- | --- | --- |
| `BrandedShareCardShell` | class | Shared branded gradient frame used by all built-in share cards. |
| `JobAlertShareCard` | class | Job / exam alert card (ideal for Karmopath WhatsApp & Telegram sharing). |
| `ScoreShareCard` | class | Quiz / exam score challenge card (ideal for Quizbaaz, SpeakEasy). |
| `ShareCardBrand` | class | Visual branding attached to every exported share card. |
| `ShareCardCaption` | class | Helper to build clean English or বাংলা WhatsApp / Telegram share captions |
| `ShareCardTokens` | class | Brand palette for exported share cards. |
| `SmartShareCardCanvas` | class | Wraps a share card template inside a [RepaintBoundary] linked to |
| `SmartShareCardController` | class | Controller that captures any [SmartShareCardCanvas] into crisp PNG bytes |
| `StreakShareCard` | class | Streak / achievement milestone card (ideal for SpeakEasy, GrammarBondhu). |
| `SummaryShareCard` | class | Key-value financial / receipt / summary card (ideal for Khoroch Diary). |

### smart_state_views_kit

tier **1** · deps_class **pure** · version **0.1.0** · re-exported by `smart_core` · [`Keshab1997/smart_state_views_kit`](https://github.com/Keshab1997/smart_state_views_kit)

| symbol | kind | one-line doc |
| --- | --- | --- |
| `SmartAsyncState` | class | Pure-Dart immutable state container decoupled from widgets. |
| `SmartAsyncStateView` | class | Declarative widget switcher for [SmartAsyncState]. |
| `SmartAsyncStatus` | enum | Lifecycle phase of an asynchronous screen or section. |
| `SmartEmptyStateView` | class | Polished Material 3 empty state card with icon badge and optional actions. |
| `SmartErrorRetryView` | class | Friendly offline/server error view with 1-tap Retry and optional details. |
| `SmartShimmerEffect` | class | Applies a theme-driven shimmer sweep over skeleton children. |
| `SmartSkeletonBone` | class | Rounded placeholder block using the active [ColorScheme]. |
| `SmartSkeletonList` | class | Ready-to-drop skeleton card list for loading screens. |
| `StateViewStrings` | class | Localized strings for [smart_state_views_kit] (`en` and `bn`). |

### smart_streaks_gamify_kit

tier **1** · deps_class **light** · version **0.1.0** · re-exported by `smart_core` · [`Keshab1997/smart_streaks_gamify_kit`](https://github.com/Keshab1997/smart_streaks_gamify_kit)

| symbol | kind | one-line doc |
| --- | --- | --- |
| `StreakBannerCard` | class | Material 3 streak summary card with fire badge, freeze shields, XP progress, |
| `StreakCompactChip` | class | Compact AppBar pill badge displaying the current streak count (`🔥 7` / `🔥 ৭`). |
| `StreakController` | class | Persistent daily streak, freeze shield, and XP leveling engine. |
| `StreakDayStatus` | class | One slot in the 7-day rolling streak strip. |
| `StreakStrings` | class | Built-in English & বাংলা UI strings and digit formatter for |
| `StreakUpdateResult` | class | Outcome returned by [StreakController.recordActivity]. |

### smart_supabase_kit

tier **1** · deps_class **light** · version **0.1.0** · re-exported by `smart_core` · [`Keshab1997/smart_supabase_kit`](https://github.com/Keshab1997/smart_supabase_kit)

| symbol | kind | one-line doc |
| --- | --- | --- |
| `search_path` | constant |  |
| `SmartSupabaseController` | class |  |
| `SupabaseAccountCard` | class |  |
| `SupabaseApiException` | class |  |
| `SupabaseAuthSheet` | class |  |
| `SupabaseConfig` | class |  |
| `SupabaseRlsTemplates` | class |  |
| `SupabaseStrings` | class |  |
| `SupabaseUserSession` | class |  |

### smart_upi_qr_kit

tier **1** · deps_class **light** · version **0.1.0** · re-exported by `smart_core` · [`Keshab1997/smart_upi_qr_kit`](https://github.com/Keshab1997/smart_upi_qr_kit)

| symbol | kind | one-line doc |
| --- | --- | --- |
| `InvoiceBreakdown` | class |  |
| `InvoiceCalculator` | class |  |
| `UpiPaymentCard` | class |  |
| `upiQrInkColor` | constant | Default ink colour for the UPI QR matrix. |
| `UpiQrMatrixView` | class |  |
| `UpiStrings` | class |  |
| `UpiUriBuilder` | class |  |

### smart_voice_speech_kit

tier **1** · deps_class **light** · version **0.1.0** · re-exported by `smart_core` · [`Keshab1997/smart_voice_speech_kit`](https://github.com/Keshab1997/smart_voice_speech_kit)

| symbol | kind | one-line doc |
| --- | --- | --- |
| `CallbackVoiceBackend` | class | 1-line callback adapter for `flutter_tts` and `speech_to_text`. |
| `FakeVoiceBackend` | class | Deterministic voice backend for unit & widget tests. |
| `NoopVoiceBackend` | class | Safe default backend when no native TTS/STT plugin is attached yet. |
| `SmartVoiceController` | class | Manages EN/বাংলা TTS playback, sentence chunking, speed presets, and STT. |
| `SpeakIconButton` | class | Material 3 play/stop speaker button for reading a passage aloud. |
| `SpeechChunker` | class | Splits long English or বাংলা passages at sentence boundaries (`.`, `।`, `?`, |
| `VoiceBackend` | class | Pluggable TTS + STT adapter so apps wire `flutter_tts` / `speech_to_text |
| `VoiceSettingsTile` | class | Drop-in Settings tile with a Slow / Normal / Fast TTS speed selector. |
| `VoiceSpeedPreset` | enum | Learner-friendly TTS playback speed presets. |
| `VoiceStrings` | class | Built-in English & বাংলা UI strings for `smart_voice_speech_kit`. |

### admin_api_key_manager

tier **2** · deps_class **platform** · version **1.7.3** · app-level · [`Keshab1997/admin_api_key_manager`](https://github.com/Keshab1997/admin_api_key_manager) (branch `master`)

| symbol | kind | one-line doc |
| --- | --- | --- |
| `AdminApiKey` | class | A single admin-managed API key (Gemini / OpenRouter / any OpenAI-compatible |
| `AdminApiKeysScreen` | class | Minimal, self-contained admin screen for managing the Firestore-backed |
| `AdminEmptyState` | class |  |
| `AdminErrorLogsScreen` | class | Read-only view of `api_error_logs`, the collection [ApiKeyManager] fills in |
| `AdminErrorState` | class |  |
| `AdminFreeModelsScreen` | class | Explorer for free models — fetches OpenRouter's public catalog and |
| `AdminKeyCard` | class |  |
| `AdminKeyFilter` | enum |  |
| `AdminKeyGroup` | class | Per-provider group configuration stored in Firestore `admin_key_groups |
| `AdminKeyGroupsScreen` | class | Per-provider settings for the key pool, stored in Firestore |
| `AdminKeyRow` | class | The read-only form of a key that the list needs: the live key plus the |
| `AdminPill` | class |  |
| `AdminReorderView` | class | Drag-to-reorder, in its own mode with an explicit save. |
| `AdminStat` | class |  |
| `AdminSummary` | class |  |
| `ApiErrorLog` | class | A single failed AI call, batched and written to Firestore `api_error_logs |
| `ApiKeyManager` | class | Drop-in manager for a Firestore-backed pool of admin API keys. |
| `applyPriorities` | function | Writes [priorityAssignments] to Firestore in one batch. |
| `classifyKeyPoolError` | function | Classify a Firestore/stream error without importing Firestore types, so the |
| `deleteKeys` | function | Deletes [keys] in one batch. |
| `filterModels` | function | Simple in-memory filter — keeps the widget stateless and testable. |
| `filterSources` | function | Case-insensitive search over the directory, plus a provider-only switch — |
| `FreeModel` | class | A model entry discovered from a provider's public catalog (e.g. OpenRouter). |
| `FreeModelDiscovery` | class | Fetches the public model catalog from OpenRouter and filters for free models. |
| `FreeModelFetchException` | class |  |
| `FreeSource` | class | One free-model source in the directory. |
| `FreeSourceKind` | enum | How a [FreeSource] relates to the models it serves. |
| `googleBrandBlue` | constant | Google identity colours for provider badges. |
| `googleBrandBlueLight` | constant |  |
| `KeyAdminPalette` | class | State + accent colours for the admin screens, as a [ThemeExtension] so the |
| `KeyCache` | class | Self-contained Hive cache for the key manager. The original app kept these |
| `KeyCooldown` | class | A key on cooldown until [until] (set after a failed API call). |
| `KeyPoolFailure` | enum | Why a key-pool read failed, in the four shapes a screen should render |
| `KeyPoolSelector` | class | Pure key-selection logic, extracted from ApiKeyManager so it can be unit |
| `keysSafeToDelete` | function | Keys worth deleting in one go: the ones the admin disabled *and* that have |
| `keysToDisable` | function | Keys a bulk "disable" should touch: every key that is currently active. |
| `keysToEnable` | function | Keys a bulk "enable" should touch: every key that is currently inactive. |
| `kFreeSources` | constant | The directory, newest check first. Keep it short: a list of thirty gateways |
| `pingKeyStatus` | function | Lightweight provider ping (a 5-token "Hi") that returns the raw HTTP status |
| `priorityAssignments` | function | The priority assignment produced by a reorder: the given keys in their new |
| `ProviderAvatar` | class |  |
| `ProviderDefaults` | class | The endpoint and model that go together for a given provider. |
| `resolveOpenRouterModel` | function | OpenRouter serves models as `provider/model` ids (e.g. `openai/gpt-4o-mini`). |
| `setActive` | function | Applies [isActive] to [keys] in one batch. |

### smart_ad_kit

tier **2** · deps_class **platform** · version **0.1.0** · app-level · [`Keshab1997/smart_ad_kit`](https://github.com/Keshab1997/smart_ad_kit)

| symbol | kind | one-line doc |
| --- | --- | --- |
| `AdBackend` | class | Platform abstraction over Google Mobile Ads so [SmartAdController] and |
| `AdConsentStatus` | enum | High-level UMP / GDPR consent state. |
| `AdDiagnosticsSheet` | class | Material 3 diagnostic bottom sheet showing live AdMob state (Test vs Live |
| `AdDiagnosticsSnapshot` | class | Live snapshot of `SmartAdController` state for debug sheets and logs. |
| `AdStrings` | class | User-facing strings for rewarded unlock dialogs and snackbars. |
| `AdUnitIds` | class | Platform-aware AdMob unit IDs with automatic Google test ID fallback in |
| `BannerAdHandle` | class | Handle to a loaded banner ad that can be rendered inside [SmartBannerAd]. |
| `FakeAdBackend` | class | Deterministic in-memory [AdBackend] for unit & widget tests (and preview |
| `GoogleMobileAdsBackend` | class | Production [AdBackend] powered by `google_mobile_ads`. |
| `InterstitialStatus` | enum | Outcome of calling `SmartAdController.recordActionAndMaybeShowInterstitial`. |
| `RewardedResult` | class | Outcome of a rewarded ad request. |
| `RewardedStatus` | enum | Outcome of calling `SmartAdController.showRewarded` or |
| `SmartAdConfig` | class | Configuration for [SmartAdController]. |
| `SmartAdController` | class | Central controller for AdMob monetization with: |
| `SmartAdFormat` | enum | Supported AdMob formats managed by `smart_ad_kit`. |
| `SmartBannerAd` | class | Drop-in adaptive AdMob banner widget that: |

### smart_app_updater_kit

tier **2** · deps_class **platform** · version **0.1.0** · app-level · [`Keshab1997/smart_app_updater_kit`](https://github.com/Keshab1997/smart_app_updater_kit)

| symbol | kind | one-line doc |
| --- | --- | --- |
| `DiscoveredUpdateChannel` | enum | Origin of a discovered update. |
| `FakePlayStoreUpdateAdapter` | class | Deterministic in-memory Play Store adapter for widget tests. |
| `GitHubAssetSelector` | class | Selects the best `.apk` asset URL from a GitHub Release `assets` array. |
| `GitHubReleaseCandidate` | class | Candidate update discovered from GitHub `/releases/latest` or `/tags`. |
| `GitHubReleaseUpdateSource` | class | Queries GitHub Releases (`/releases/latest`) with automatic fallback to |
| `NativePlayStoreUpdateAdapter` | class | Production Play Store adapter (Android `in_app_update` + Web/Desktop no-op). |
| `platformCheckPlayUpdate` | function |  |
| `platformCompletePlayUpdate` | function |  |
| `platformStartFlexiblePlayUpdate` | function |  |
| `PlayStoreUpdateAdapter` | class | Pluggable adapter over Google Play In-App Updates (`in_app_update`). |
| `PlayUpdateAvailability` | class | Normalized Google Play In-App Update availability. |
| `ReleaseNotesParser` | class | Extracts clean, human-readable bullet points from a GitHub Release body. |
| `SemVerTag` | class | Parsed semantic version supporting GitHub tags like `v1.0.31`, |
| `SmartAppUpdaterController` | class | Unified Play Store + GitHub Release/`v*` tag update controller inspired by |
| `SmartUpdateBanner` | class | Non-intrusive dashboard banner modeled after `quizbaaz` (`availableUpdate |
| `SmartUpdateCenterScreen` | class | Full Material 3 Update Center screen supporting both Play Store Flexible |
| `UpdateBannerMode` | enum | Active state of the non-intrusive dashboard [SmartUpdateBanner]. |
| `UpdateInstallPhase` | enum | Progress state of an in-app update flow. |
| `UpdaterStrings` | class | Localized strings for [smart_app_updater_kit] (`en` + `bn`). |
| `UpdateSettingsTile` | class | 1-line Settings tile showing live update status badge (`EN` + `বাংলা`). |
| `UpdateSourceMode` | enum | Priority order when checking Play Store vs GitHub Releases/tags. |

### smart_firebase_kit

tier **2** · deps_class **platform** · version **0.1.0** · app-level · [`Keshab1997/smart_firebase_kit`](https://github.com/Keshab1997/smart_firebase_kit)

| symbol | kind | one-line doc |
| --- | --- | --- |
| `FirebaseAccountCard` | class |  |
| `FirebaseAuthSession` | class |  |
| `FirebaseAuthSheet` | class |  |
| `FirebaseBootResult` | class |  |
| `FirebaseKitStrings` | class |  |
| `FirebaseSafeBoot` | class |  |
| `FirestoreUserStore` | class |  |
| `InMemoryFirestoreUserStore` | class |  |
| `LiveCloudFirestoreStore` | class |  |
| `SmartFirebaseAuthController` | class |  |

### smart_notify_kit

tier **2** · deps_class **platform** · version **0.1.0** · app-level · [`Keshab1997/smart_notify_kit`](https://github.com/Keshab1997/smart_notify_kit)

| symbol | kind | one-line doc |
| --- | --- | --- |
| `DeadlineReminderSpec` | class | Specification for scheduling deadline reminders (e.g., job/exam last date). |
| `FakeNotificationBackend` | class | Deterministic in-memory [NotificationBackend] for tests and previews. |
| `FlutterLocalNotificationsBackend` | class | Production [NotificationBackend] backed by `flutter_local_notifications`. |
| `NotificationBackend` | class | Platform abstraction over `flutter_local_notifications` so all scheduling |
| `NotifyStrings` | class | User-facing strings for permission pre-dialogs and reminder settings UI. |
| `QuietHours` | class | Time window during which notifications should not disturb the user |
| `ReminderSettingsTile` | class | Drop-in Material 3 settings tile for toggling a daily reminder ON/OFF and |
| `ScheduledNotification` | class | Describes a scheduled notification stored/inspected by [NotificationBackend]. |
| `SmartNotifyController` | class | Central controller for local reminders, daily streaks, and deadline alerts. |

### smart_ocr_ai_bridge

tier **2** · deps_class **platform** · version **1.1.0** · app-level · [`Keshab1997/smart_ocr_ai_bridge`](https://github.com/Keshab1997/smart_ocr_ai_bridge)

| symbol | kind | one-line doc |
| --- | --- | --- |
| `BridgeApiKey` | class | Lightweight representation of an API key from `admin_api_key_manager |
| `calculateOcrScore` | function | Character-weighted OCR quality scoring function: |
| `compactOcrText` | function | Compacts raw OCR text before sending it to an LLM so no tokens are wasted |
| `defaultPlatformScriptRunner` | function | Default on-device ML Kit script pass runner for Android/iOS (`dart:io`). |
| `estimateTextTokens` | function | Estimates LLM token count for a text string (~4 chars per token for Latin, |
| `extractJsonObject` | function | Extracts and parses a JSON object or array from an LLM response that may be |
| `extractPlatformFromBytes` | function | Extracts text from image bytes via a temporary file on `dart:io` platforms. |
| `extractPlatformFromFilePath` | function | Extracts text from a local file path on `dart:io` platforms. |
| `formatStructuredBlocks` | function | Formats spatial OCR blocks into compact numbered sections so text-only LLMs |
| `isUnicodeLetterOrDigit` | function | Checks whether [rune] is a Unicode letter or decimal digit. |
| `isUnicodeWhitespace` | function | Checks whether [rune] is Unicode whitespace. |
| `KeyFailureReporter` | typedef |  |
| `KeyPoolAdapter` | class | Connects `SmartOcrAiBridge` to `ApiKeyManager.instance` from |
| `KeySuccessReporter` | typedef |  |
| `MultilingualOcrExtractor` | class | Runs all 5 Google ML Kit Text Recognition v2 scripts concurrently on-device |
| `NextKeyGetter` | typedef |  |
| `OcrExtractionResult` | class | Complete extraction result from the 5-script on-device ML Kit pipeline. |
| `OcrPromptCache` | class | Deterministic in-memory LRU cache for OCR+Prompt responses so repeat scans |
| `OcrRoutingMode` | enum | Controls how `SmartOcrAiBridge` routes an image to the AI model to |
| `OcrScript` | enum | Script identifiers matching ML Kit Text Recognition v2 scripts without |
| `PlatformOcrExtractor` | class | Abstract contract for platform OCR extraction. |
| `readPlatformFileBytes` | function | Reads raw bytes from a local file path on `dart:io` platforms. |
| `runScriptPasses` | function | Picks the highest-scoring [OcrExtractionResult] from concurrent script passes. |
| `ScriptOcrPass` | class | Output from a single script recognizer including both full text and spatial blocks. |
| `ScriptPassRunner` | typedef |  |
| `selectBestOcrResult` | function | Picks the non-blank trimmed result with the highest [calculateOcrScore]. |
| `SmartEntity` | class |  |
| `SmartEntityExtractor` | class | Offline zero-token extractor for emails, phone numbers, URLs, currency |
| `SmartEntityType` | enum | Represents a single structured entity detected offline from OCR text. |
| `SmartOcrAiBridge` | class | Main drop-in bridge combining 5-script on-device ML Kit OCR with |
| `SmartOcrAiBridgeException` | class | Exception thrown when no healthy API key is available or all retry attempts |
| `SmartOcrAiResult` | class | Complete response returned by `SmartOcrAiBridge.instance.analyzeImage(...)`. |
| `TokenSavingsReport` | class | Quantifies the LLM token reduction achieved by extracting text on-device |

---

Generated by `tool/kit_index.py` — 37/37 kits indexed with at least one public symbol. Re-run after any kit release; the index is descriptive, never a substitute for the kit's own README.
