import 'package:flutter/material.dart'; // ignore: deprecated_member_use
import 'package:smart_core/smart_core.dart';

/// smart_form_inputs_kit demo: currency amount field with quick-add chips
/// and a locale-aware phone field. Pure text editing — no platform channels.
class FormInputsDemoScreen extends StatelessWidget {
  const FormInputsDemoScreen({super.key});

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    return Scaffold(
      appBar: AppBar(title: const Text('Form inputs')),
      body: ListView(
        padding: const EdgeInsets.all(16),
        children: <Widget>[
          Text('Amount', style: theme.textTheme.titleMedium),
          const SizedBox(height: 8),
          const SmartAmountField(
            labelText: 'Amount',
            hintText: 'e.g. 499.50',
          ),
          const SizedBox(height: 24),
          Text('Phone', style: theme.textTheme.titleMedium),
          const SizedBox(height: 8),
          const SmartPhoneField(labelText: 'Phone number'),
          const SizedBox(height: 24),
          Text(
            'Both fields validate locally — Bangla digits are accepted and '
            'normalised by the kit.',
            style: theme.textTheme.bodySmall?.copyWith(
              color: theme.colorScheme.onSurfaceVariant,
            ),
          ),
        ],
      ),
    );
  }
}
