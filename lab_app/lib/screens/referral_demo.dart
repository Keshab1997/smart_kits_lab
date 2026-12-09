import 'package:flutter/material.dart'; // ignore: deprecated_member_use
import 'package:smart_core/smart_core.dart';

/// smart_referral_kit demo: invite flow (code → link → status) plus a mock
/// referral ledger — a preview of the kit's attribution store.
///
/// Presentation only: every colour comes from the lab theme — born-clean,
/// no hardcoded colour literals anywhere in this file.
class ReferralDemoScreen extends StatelessWidget {
  const ReferralDemoScreen({super.key});

  /// Mock invite code shown on the card.
  static const String demoCode = 'QR7K2M9XA';

  /// Mock ledger: (who, code, when, status).
  static const List<(String, String, String, String)> ledger =
      <(String, String, String, String)>[
    ('Ananya S.', 'QR7K2M9XA', '2 days ago', 'converted'),
    ('Ravi P.', 'M2QX9PTF', '5 days ago', 'pending'),
    ('Meera D.', '9XABCD12', '1 week ago', 'converted'),
  ];

  void _copyMockLink(BuildContext context) {
    ScaffoldMessenger.of(context).showSnackBar(
      const SnackBar(content: Text('Invite link copied (mock)')),
    );
  }

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    return Scaffold(
      appBar: AppBar(title: const Text('Referral Demo')),
      body: ListView(
        padding: const EdgeInsets.all(16),
        children: <Widget>[
          const SmartSectionTitle(
            title: 'Your invite code',
            subtitle: 'The kit builds the text — your app does the sharing',
          ),
          Card(
            child: Padding(
              padding: const EdgeInsets.all(16),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: <Widget>[
                  Text(
                    demoCode,
                    style: theme.textTheme.headlineSmall?.copyWith(
                      fontWeight: FontWeight.w600,
                      letterSpacing: 8,
                    ),
                  ),
                  const SizedBox(height: 8),
                  Text(
                    'https://example.com/invite/$demoCode',
                    maxLines: 1,
                    overflow: TextOverflow.ellipsis,
                    style: theme.textTheme.bodySmall?.copyWith(
                      color: theme.colorScheme.onSurfaceVariant,
                    ),
                  ),
                  const SizedBox(height: 12),
                  Row(
                    children: <Widget>[
                      FilledButton.icon(
                        onPressed: () => _copyMockLink(context),
                        icon: const Icon(Icons.copy_rounded),
                        label: const Text('Copy link'),
                      ),
                      const SizedBox(width: 8),
                      OutlinedButton.icon(
                        onPressed: () => _copyMockLink(context),
                        icon: const Icon(Icons.share_rounded),
                        label: const Text('Share…'),
                      ),
                    ],
                  ),
                ],
              ),
            ),
          ),
          const SizedBox(height: 24),
          const SmartSectionTitle(
            title: 'Invite flow',
            subtitle: 'Share → sign up → convert',
          ),
          Card(
            child: Column(
              children: <Widget>[
                ListTile(
                  leading: Icon(
                    Icons.check_circle_rounded,
                    color: theme.colorScheme.primary,
                  ),
                  title: const Text('Share your link'),
                  trailing: const SmartBadge('done'),
                ),
                ListTile(
                  leading: Icon(
                    Icons.check_circle_rounded,
                    color: theme.colorScheme.primary,
                  ),
                  title: const Text('Friend signs up'),
                  trailing: const SmartBadge('done'),
                ),
                ListTile(
                  leading: Icon(
                    Icons.radio_button_unchecked_rounded,
                    color: theme.colorScheme.outline,
                  ),
                  title: const Text('First purchase'),
                  trailing: const SmartBadge('waiting'),
                ),
              ],
            ),
          ),
          const SizedBox(height: 24),
          const SmartSectionTitle(
            title: 'Status',
            subtitle: 'Attribution resolved offline',
          ),
          Card(
            child: ListTile(
              leading: Icon(
                Icons.verified_rounded,
                color: theme.colorScheme.tertiary,
              ),
              title: const Text('Referral converted'),
              subtitle: Text('Invited by $demoCode · 2 days ago'),
              trailing: const SmartBadge('converted', tone: SmartBadgeTone.secondary),
            ),
          ),
          const SizedBox(height: 24),
          const SmartSectionTitle(
            title: 'Referral ledger',
            subtitle: 'Mock records',
            trailing: SmartBadge('mock'),
          ),
          const Row(
            children: <Widget>[
              Expanded(
                child: SmartStatTile(
                  label: 'Invited',
                  value: '12',
                  icon: Icons.person_add_alt_1_rounded,
                ),
              ),
              SizedBox(width: 12),
              Expanded(
                child: SmartStatTile(
                  label: 'Converted',
                  value: '3',
                  icon: Icons.verified_rounded,
                ),
              ),
            ],
          ),
          const SizedBox(height: 8),
          for (final (who, code, ago, status) in ledger)
            Card(
              margin: const EdgeInsets.only(bottom: 8),
              child: ListTile(
                leading: Icon(
                  Icons.person_rounded,
                  color: theme.colorScheme.primary,
                ),
                title: Text(who, style: theme.textTheme.bodyLarge),
                subtitle: Text(
                  '$code · $ago',
                  style: theme.textTheme.bodySmall?.copyWith(
                    color: theme.colorScheme.onSurfaceVariant,
                  ),
                ),
                trailing: SmartBadge(
                  status,
                  tone: status == 'converted'
                      ? SmartBadgeTone.secondary
                      : SmartBadgeTone.tertiary,
                ),
              ),
            ),
        ],
      ),
    );
  }
}
