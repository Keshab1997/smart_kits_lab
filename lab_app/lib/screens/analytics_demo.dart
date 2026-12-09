import 'package:flutter/material.dart'; // ignore: deprecated_member_use
import 'package:smart_core/smart_core.dart';

/// smart_analytics_kit demo: session + funnel stats and an event timeline
/// over mock local data — a preview of the kit's offline event store.
///
/// Presentation only: every colour comes from the lab theme — born-clean,
/// no hardcoded colour literals anywhere in this file.
class AnalyticsDemoScreen extends StatelessWidget {
  const AnalyticsDemoScreen({super.key});

  /// Mock timeline: (event, detail, kind).
  static const List<(String, String, String)> events = <(String, String, String)>[
    ('app_open', '09:14 · session_start', 'session'),
    ('onboarding_step', '09:15 · step=2', 'step'),
    ('invite_opened', '11:40 · source=share', 'invite'),
    ('checkout_started', '14:02 · cart=3', 'funnel'),
    ('purchase_completed', '14:05 · order=1042', 'goal'),
  ];

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    return Scaffold(
      appBar: AppBar(title: const Text('Analytics Demo')),
      body: ListView(
        padding: const EdgeInsets.all(16),
        children: <Widget>[
          const SmartSectionTitle(
            title: 'Sessions',
            subtitle: 'Last 7 days · stored on device',
          ),
          const Row(
            children: <Widget>[
              Expanded(
                child: SmartStatTile(
                  label: 'Sessions',
                  value: '1,284',
                  icon: Icons.timeline_rounded,
                ),
              ),
              SizedBox(width: 12),
              Expanded(
                child: SmartStatTile(
                  label: 'Active users',
                  value: '312',
                  icon: Icons.group_rounded,
                ),
              ),
            ],
          ),
          const SizedBox(height: 8),
          const Row(
            children: <Widget>[
              Expanded(
                child: SmartStatTile(
                  label: 'Retention',
                  value: '46%',
                  icon: Icons.repeat_rounded,
                ),
              ),
              SizedBox(width: 12),
              Expanded(
                child: SmartStatTile(
                  label: 'Events',
                  value: '5.2k',
                  icon: Icons.bolt_rounded,
                ),
              ),
            ],
          ),
          const SizedBox(height: 24),
          const SmartSectionTitle(
            title: 'Funnel',
            subtitle: 'Onboarding → first invite',
          ),
          const SmartBarChart(
            items: <ChartBarDatum>[
              ChartBarDatum(label: 'Opened', value: 1000),
              ChartBarDatum(label: 'Signed up', value: 640),
              ChartBarDatum(label: 'Invited', value: 380),
              ChartBarDatum(label: 'Converted', value: 210),
            ],
          ),
          const SizedBox(height: 24),
          const SmartSectionTitle(
            title: 'Event timeline',
            subtitle: 'Newest first',
            trailing: SmartBadge('local'),
          ),
          for (final (name, detail, kind) in events)
            Card(
              margin: const EdgeInsets.only(bottom: 8),
              child: ListTile(
                leading: Icon(
                  Icons.event_rounded,
                  color: theme.colorScheme.primary,
                ),
                title: Text(name, style: theme.textTheme.bodyLarge),
                subtitle: Text(
                  detail,
                  style: theme.textTheme.bodySmall?.copyWith(
                    color: theme.colorScheme.onSurfaceVariant,
                  ),
                ),
                trailing: SmartBadge(kind),
              ),
            ),
        ],
      ),
    );
  }
}
