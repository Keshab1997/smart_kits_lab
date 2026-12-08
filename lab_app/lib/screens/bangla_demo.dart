import 'package:flutter/material.dart'; // ignore: deprecated_member_use
import 'package:smart_core/smart_core.dart';

/// bangla_kit demo: Bangla digits, dates, currency text, deadline chip, and
/// the EN/বাংলা language switch — all pure formatting, fully offline.
class BanglaDemoScreen extends StatefulWidget {
  const BanglaDemoScreen({super.key});

  @override
  State<BanglaDemoScreen> createState() => _BanglaDemoScreenState();
}

class _BanglaDemoScreenState extends State<BanglaDemoScreen> {
  bool _bangla = true;

  void _toggle(bool value) {
    setState(() => _bangla = value);
  }

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    return Scaffold(
      appBar: AppBar(title: const Text('Bangla digits')),
      body: ListView(
        padding: const EdgeInsets.all(16),
        children: <Widget>[
          BanglaLanguageSwitch(isBangla: _bangla, onChanged: _toggle),
          const SizedBox(height: 20),
          Text('Digits', style: theme.textTheme.titleMedium),
          const SizedBox(height: 4),
          Text(
            '${BanglaDigits.toBangla('987654')} → '
            '${BanglaDigits.toEnglish('৯৮৭৬৫৪')}',
            style: theme.textTheme.headlineSmall,
          ),
          const SizedBox(height: 20),
          Text('Currency', style: theme.textTheme.titleMedium),
          const SizedBox(height: 4),
          IndianCurrencyText(
            125450.5,
            bangla: _bangla,
            style: theme.textTheme.headlineSmall,
          ),
          const SizedBox(height: 20),
          Text('Date', style: theme.textTheme.titleMedium),
          const SizedBox(height: 4),
          Text(
            BanglaDate.formatDate(DateTime(2026, 12, 8), bangla: _bangla),
            style: theme.textTheme.titleLarge,
          ),
          const SizedBox(height: 4),
          Text(
            BanglaDate.formatWeekdayDate(
              DateTime(2026, 12, 8),
              bangla: _bangla,
            ),
            style: theme.textTheme.bodyMedium,
          ),
          const SizedBox(height: 20),
          Text('Deadline chip', style: theme.textTheme.titleMedium),
          const SizedBox(height: 8),
          BanglaDeadlineChip(deadline: DateTime(2026, 12, 31)),
        ],
      ),
    );
  }
}
