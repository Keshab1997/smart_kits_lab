import 'package:flutter/material.dart'; // ignore: deprecated_member_use
import 'package:smart_core/smart_core.dart';

/// smart_charts_stats_kit demo: weekly bar chart, category donut, and a
/// progress ring — all painted locally from static data.
class ChartsDemoScreen extends StatelessWidget {
  const ChartsDemoScreen({super.key});

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    return Scaffold(
      appBar: AppBar(title: const Text('Charts & stats')),
      body: ListView(
        padding: const EdgeInsets.all(16),
        children: <Widget>[
          Text('Weekly spend', style: theme.textTheme.titleMedium),
          const SizedBox(height: 12),
          const SmartBarChart(
            items: <ChartBarDatum>[
              ChartBarDatum(label: 'Mon', value: 450),
              ChartBarDatum(label: 'Tue', value: 820),
              ChartBarDatum(label: 'Wed', value: 610),
              ChartBarDatum(label: 'Thu', value: 940),
              ChartBarDatum(label: 'Fri', value: 1280),
              ChartBarDatum(label: 'Sat', value: 760),
              ChartBarDatum(label: 'Sun', value: 530),
            ],
          ),
          const SizedBox(height: 24),
          Text('By category', style: theme.textTheme.titleMedium),
          const SizedBox(height: 12),
          const SmartDonutChart(
            slices: <ChartSliceDatum>[
              ChartSliceDatum(
                label: 'Food',
                value: 45,
                color: Color(0xFF2A6FDB),
              ),
              ChartSliceDatum(
                label: 'Travel',
                value: 30,
                color: Color(0xFFF59E0B),
              ),
              ChartSliceDatum(
                label: 'Bills',
                value: 25,
                color: Color(0xFF10B981),
              ),
            ],
          ),
          const SizedBox(height: 24),
          Text('Monthly goal', style: theme.textTheme.titleMedium),
          const SizedBox(height: 12),
          const Center(
            child: SmartProgressRing(
              progress: 0.72,
              subtitle: 'of ₹20,000',
            ),
          ),
        ],
      ),
    );
  }
}
