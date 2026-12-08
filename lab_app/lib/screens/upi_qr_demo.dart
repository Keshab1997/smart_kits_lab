import 'package:flutter/material.dart'; // ignore: deprecated_member_use
import 'package:smart_core/smart_core.dart';

/// smart_upi_qr_kit demo: UPI payment card plus the QR matrix for the same
/// payment URI. The QR is encoded locally; no payment or network call is
/// made unless a user taps the card's buttons (not done in tests).
class UpiQrDemoScreen extends StatelessWidget {
  const UpiQrDemoScreen({super.key});

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    const vpa = 'smartlab@okaxis';
    final uri = UpiUriBuilder.buildPayUri(
      vpa: vpa,
      payeeName: 'Smart Kits Lab',
      amount: 499,
      note: 'Demo payment',
    );
    return Scaffold(
      appBar: AppBar(title: const Text('UPI QR')),
      body: ListView(
        padding: const EdgeInsets.all(16),
        children: <Widget>[
          const UpiPaymentCard(
            vpa: vpa,
            payeeName: 'Smart Kits Lab',
            amount: 499,
            note: 'Demo payment for the lab',
          ),
          const SizedBox(height: 20),
          Text('Payment QR', style: theme.textTheme.titleMedium),
          const SizedBox(height: 4),
          Text(
            uri,
            style: theme.textTheme.bodySmall?.copyWith(
              color: theme.colorScheme.onSurfaceVariant,
            ),
          ),
          const SizedBox(height: 12),
          Center(child: UpiQrMatrixView(data: uri, size: 200)),
        ],
      ),
    );
  }
}
