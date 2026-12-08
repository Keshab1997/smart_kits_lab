import 'package:flutter/material.dart'; // ignore: deprecated_member_use
import 'package:smart_core/smart_core.dart';

/// smart_legal_consent_kit demo: consent/privacy settings section with the
/// domain disclaimer banner. The "View privacy policy" sheet renders on
/// tap but is not opened by the offline smoke test.
class ConsentDemoScreen extends StatefulWidget {
  const ConsentDemoScreen({super.key});

  @override
  State<ConsentDemoScreen> createState() => _ConsentDemoScreenState();
}

class _ConsentDemoScreenState extends State<ConsentDemoScreen> {
  late final Future<LegalConsentController> _future;
  LegalConsentController? _controller;

  @override
  void initState() {
    super.initState();
    _future = LegalConsentController.create().then((ctrl) {
      _controller = ctrl;
      return ctrl;
    });
  }

  @override
  void dispose() {
    _controller?.dispose();
    super.dispose();
  }

  Future<void> _showPolicySheet(BuildContext context) {
    return showModalBottomSheet<void>(
      context: context,
      isScrollControlled: true,
      showDragHandle: true,
      builder: (sheetContext) => const PolicyDocumentSheet(
        title: 'Privacy Policy',
        bodyText:
            'Smart Kits Lab keeps every demo on this device. No account, no '
            'analytics, no network calls: your entries, streaks, and '
            'preferences are stored locally with SharedPreferences and never '
            'leave the phone.',
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Consent sheet')),
      body: FutureBuilder<LegalConsentController>(
        future: _future,
        builder: (BuildContext context, AsyncSnapshot<LegalConsentController> snap) {
          final controller = snap.data;
          if (controller == null) {
            return const Center(child: CircularProgressIndicator());
          }
          return ListView(
            padding: const EdgeInsets.all(16),
            children: <Widget>[
              const DomainDisclaimerBanner(),
              const SizedBox(height: 12),
              LegalSettingsSection(
                controller: controller,
                privacyPolicySummary:
                    'Everything in this demo stays on your device. Data is '
                    'saved with SharedPreferences and can be wiped from the '
                    'section below.',
              ),
              const SizedBox(height: 16),
              OutlinedButton.icon(
                onPressed: () => _showPolicySheet(context),
                icon: const Icon(Icons.description_outlined),
                label: const Text('View privacy policy'),
              ),
            ],
          );
        },
      ),
    );
  }
}
