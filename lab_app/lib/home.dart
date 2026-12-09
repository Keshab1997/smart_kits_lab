import 'package:flutter/material.dart'; // ignore: deprecated_member_use
import 'package:smart_kits_lab_app/screens/analytics_demo.dart';
import 'package:smart_kits_lab_app/screens/app_lock_demo.dart';
import 'package:smart_kits_lab_app/screens/bangla_demo.dart';
import 'package:smart_kits_lab_app/screens/charts_demo.dart';
import 'package:smart_kits_lab_app/screens/consent_demo.dart';
import 'package:smart_kits_lab_app/screens/form_inputs_demo.dart';
import 'package:smart_kits_lab_app/screens/help_faq_demo.dart';
import 'package:smart_kits_lab_app/screens/onboarding_demo.dart';
import 'package:smart_kits_lab_app/screens/pdf_export_demo.dart';
import 'package:smart_kits_lab_app/screens/presets_demo.dart';
import 'package:smart_kits_lab_app/screens/referral_demo.dart';
import 'package:smart_kits_lab_app/screens/search_filter_demo.dart';
import 'package:smart_kits_lab_app/screens/share_card_demo.dart';
import 'package:smart_kits_lab_app/screens/state_views_demo.dart';
import 'package:smart_kits_lab_app/screens/streaks_demo.dart';
import 'package:smart_kits_lab_app/screens/upi_qr_demo.dart';

/// One entry on the lab home screen: card title, the kit it demos, and the
/// route builder for its demo screen.
class LabDemoEntry {
  const LabDemoEntry({
    required this.title,
    required this.kit,
    required this.builder,
  });

  final String title;
  final String kit;
  final WidgetBuilder builder;
}

/// Every demo the lab ships. The offline smoke test iterates this list to
/// assert the card list and to open each screen in turn.
final List<LabDemoEntry> kLabDemos = <LabDemoEntry>[
  LabDemoEntry(
    title: 'Design presets',
    kit: 'smart_design_kit',
    builder: (_) => const PresetsDemoScreen(),
  ),
  LabDemoEntry(
    title: 'Onboarding',
    kit: 'smart_onboarding_kit',
    builder: (_) => const OnboardingDemoScreen(),
  ),
  LabDemoEntry(
    title: 'Help & FAQ',
    kit: 'smart_help_faq_kit',
    builder: (_) => const HelpFaqDemoScreen(),
  ),
  LabDemoEntry(
    title: 'State views',
    kit: 'smart_state_views_kit',
    builder: (_) => const StateViewsDemoScreen(),
  ),
  LabDemoEntry(
    title: 'Search & filter',
    kit: 'smart_search_filter_kit',
    builder: (_) => const SearchFilterDemoScreen(),
  ),
  LabDemoEntry(
    title: 'Form inputs',
    kit: 'smart_form_inputs_kit',
    builder: (_) => const FormInputsDemoScreen(),
  ),
  LabDemoEntry(
    title: 'Charts & stats',
    kit: 'smart_charts_stats_kit',
    builder: (_) => const ChartsDemoScreen(),
  ),
  LabDemoEntry(
    title: 'Streaks & XP',
    kit: 'smart_streaks_gamify_kit',
    builder: (_) => const StreaksDemoScreen(),
  ),
  LabDemoEntry(
    title: 'Bangla digits',
    kit: 'bangla_kit',
    builder: (_) => const BanglaDemoScreen(),
  ),
  LabDemoEntry(
    title: 'PDF export',
    kit: 'smart_pdf_export_kit',
    builder: (_) => const PdfExportDemoScreen(),
  ),
  LabDemoEntry(
    title: 'Share card',
    kit: 'smart_share_card',
    builder: (_) => const ShareCardDemoScreen(),
  ),
  LabDemoEntry(
    title: 'UPI QR',
    kit: 'smart_upi_qr_kit',
    builder: (_) => const UpiQrDemoScreen(),
  ),
  LabDemoEntry(
    title: 'Consent sheet',
    kit: 'smart_legal_consent_kit',
    builder: (_) => const ConsentDemoScreen(),
  ),
  LabDemoEntry(
    title: 'PIN lock',
    kit: 'smart_app_lock_kit',
    builder: (_) => const AppLockDemoScreen(),
  ),
  LabDemoEntry(
    title: 'Analytics Demo',
    kit: 'smart_analytics_kit',
    builder: (_) => const AnalyticsDemoScreen(),
  ),
  LabDemoEntry(
    title: 'Referral Demo',
    kit: 'smart_referral_kit',
    builder: (_) => const ReferralDemoScreen(),
  ),
];

/// Home screen: one card per demo, each opening its kit's demo route.
class LabHome extends StatelessWidget {
  const LabHome({super.key});

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    return Scaffold(
      appBar: AppBar(title: const Text('Smart Kits Lab')),
      body: ListView(
        padding: const EdgeInsets.fromLTRB(16, 16, 16, 32),
        children: <Widget>[
          Padding(
            padding: const EdgeInsets.only(bottom: 12),
            child: Text(
              'Tier-1 kit demos — every screen imports only '
              'package:smart_core/smart_core.dart',
              style: theme.textTheme.bodyMedium?.copyWith(
                color: theme.colorScheme.onSurfaceVariant,
              ),
            ),
          ),
          for (final demo in kLabDemos)
            Card(
              margin: const EdgeInsets.only(bottom: 10),
              child: ListTile(
                title: Text(demo.title),
                subtitle: Text(demo.kit),
                trailing: const Icon(Icons.chevron_right_rounded),
                onTap: () => Navigator.of(context).push(
                  MaterialPageRoute<void>(builder: demo.builder),
                ),
              ),
            ),
        ],
      ),
    );
  }
}
