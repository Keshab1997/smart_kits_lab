import 'package:flutter/material.dart'; // ignore: deprecated_member_use
import 'package:smart_core/smart_core.dart';

/// smart_analytics_kit demo, wired to the real kit: an [AnalyticsClient] ring
/// buffer seeded with app + funnel events, a [FunnelTracker] deriving
/// conversion from those events, and the kit's own [EventLogList] rendering
/// the stored stream newest-first.
///
/// Fully offline: the kit performs no network I/O, and the screen never
/// touches a platform channel directly — persistence stays inside the kit.
/// Every colour comes from the lab theme — no hardcoded literals.
class AnalyticsDemoScreen extends StatefulWidget {
  const AnalyticsDemoScreen({super.key});

  @override
  State<AnalyticsDemoScreen> createState() => _AnalyticsDemoScreenState();
}

class _AnalyticsDemoScreenState extends State<AnalyticsDemoScreen> {
  late final AnalyticsClient _client;
  late final FunnelTracker _funnels;
  late final String _sessionId;
  var _taps = 0;

  static const _funnelId = 'claim_invite';

  @override
  void initState() {
    super.initState();
    _client = AnalyticsClient();
    _funnels = FunnelTracker(_client);
    _sessionId = SessionTracker().start();
    // Deterministic seed: 3 app events + a funnel entered twice and
    // completed once, so the screen always opens on 50% conversion.
    _client.log('app_open', <String, Object?>{'lang': 'bn'});
    _client.log('invite_opened', <String, Object?>{'source': 'share'});
    _client.log('checkout_started', <String, Object?>{'cart_items': 3});
    _funnels.enter(_funnelId);
    _funnels.step(_funnelId, 'enter_code');
    _funnels.complete(_funnelId);
    _funnels.enter(_funnelId);
  }

  @override
  void dispose() {
    _client.dispose();
    super.dispose();
  }

  void _logTap() {
    _taps++;
    _client.log('demo_tap', <String, Object?>{'n': _taps});
    setState(() {});
  }

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final progress = _funnels.progress(_funnelId);
    final events = _client.recent;
    final conversionPct = (progress.conversion * 100).round();
    final bars = <ChartBarDatum>[
      ChartBarDatum(label: 'Entered', value: progress.entered.toDouble()),
      for (final step in progress.stepCounts.entries)
        ChartBarDatum(label: step.key, value: step.value.toDouble()),
      ChartBarDatum(label: 'Completed', value: progress.completed.toDouble()),
    ];
    return Scaffold(
      appBar: AppBar(title: const Text('Analytics Demo')),
      body: ListView(
        padding: const EdgeInsets.all(16),
        children: <Widget>[
          const SmartSectionTitle(
            title: 'Sessions',
            subtitle: 'Local event store · no network, ever',
          ),
          Row(
            children: <Widget>[
              Expanded(
                child: SmartStatTile(
                  label: 'Events',
                  value: '${events.length}',
                  icon: Icons.timeline_rounded,
                ),
              ),
              const SizedBox(width: 12),
              Expanded(
                child: SmartStatTile(
                  label: 'Conversion',
                  value: '$conversionPct%',
                  icon: Icons.group_rounded,
                ),
              ),
            ],
          ),
          const SizedBox(height: 8),
          Row(
            children: <Widget>[
              Expanded(
                child: SmartStatTile(
                  label: 'Funnel entered',
                  value: '${progress.entered}',
                  icon: Icons.repeat_rounded,
                ),
              ),
              const SizedBox(width: 12),
              Expanded(
                child: SmartStatTile(
                  label: 'Completed',
                  value: '${progress.completed}',
                  icon: Icons.bolt_rounded,
                ),
              ),
            ],
          ),
          const SizedBox(height: 8),
          Text(
            'Session $_sessionId · stored on device',
            maxLines: 1,
            overflow: TextOverflow.ellipsis,
            style: theme.textTheme.bodySmall?.copyWith(
              color: theme.colorScheme.onSurfaceVariant,
            ),
          ),
          const SizedBox(height: 24),
          const SmartSectionTitle(
            title: 'Funnel',
            subtitle: 'claim_invite · derived from stored events',
          ),
          SmartBarChart(items: bars),
          const SizedBox(height: 24),
          const SmartSectionTitle(
            title: 'Event log',
            subtitle: 'Newest first · the kit’s own widget',
            trailing: SmartBadge('local'),
          ),
          SizedBox(
            height: 320,
            child: EventLogList(client: _client),
          ),
          const SizedBox(height: 16),
          FilledButton.icon(
            onPressed: _logTap,
            icon: const Icon(Icons.add_rounded),
            label: const Text('Log demo event'),
          ),
        ],
      ),
    );
  }
}
