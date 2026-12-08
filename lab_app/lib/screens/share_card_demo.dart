import 'package:flutter/material.dart'; // ignore: deprecated_member_use
import 'package:smart_core/smart_core.dart';

/// smart_share_card demo: a branded quiz-score share card wrapped in the
/// capture canvas. The Export PNG button renders but is never pressed by
/// the offline smoke test.
class ShareCardDemoScreen extends StatefulWidget {
  const ShareCardDemoScreen({super.key});

  @override
  State<ShareCardDemoScreen> createState() => _ShareCardDemoScreenState();
}

class _ShareCardDemoScreenState extends State<ShareCardDemoScreen> {
  final SmartShareCardController _shareController = SmartShareCardController();

  Future<void> _exportPng() async {
    await _shareController.capturePng();
  }

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    return Scaffold(
      appBar: AppBar(title: const Text('Share card')),
      body: ListView(
        padding: const EdgeInsets.all(16),
        children: <Widget>[
          Text('Score share card', style: theme.textTheme.titleMedium),
          const SizedBox(height: 4),
          Text(
            'Captured as a crisp PNG through the RepaintBoundary canvas. '
            'The button below is not pressed by the smoke test.',
            style: theme.textTheme.bodySmall?.copyWith(
              color: theme.colorScheme.onSurfaceVariant,
            ),
          ),
          const SizedBox(height: 16),
          Center(
            child: SmartShareCardCanvas(
              controller: _shareController,
              child: const ScoreShareCard(
                brand: ShareCardBrand(
                  appName: 'Smart Kits Lab',
                  tagline: 'Every Tier-1 kit, one import',
                  footerCta: 'Try the lab on GitHub',
                ),
                scoreText: '18/20',
                quizTitle: 'Smart Kits Weekly Quiz',
                accuracyText: '90% accuracy',
              ),
            ),
          ),
          const SizedBox(height: 20),
          FilledButton.icon(
            onPressed: _exportPng,
            icon: const Icon(Icons.share_rounded),
            label: const Text('Export PNG'),
          ),
        ],
      ),
    );
  }
}
