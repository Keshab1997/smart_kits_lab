import 'package:flutter/material.dart'; // ignore: deprecated_member_use
import 'package:smart_core/smart_core.dart';

/// smart_state_views_kit demo: skeleton loading, empty, and error+retry
/// views side by side. Retry/clear actions are rendered but do nothing —
/// the smoke test never invokes them.
class StateViewsDemoScreen extends StatelessWidget {
  const StateViewsDemoScreen({super.key});

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    return Scaffold(
      appBar: AppBar(title: const Text('State views')),
      body: ListView(
        padding: const EdgeInsets.all(16),
        children: <Widget>[
          Text('Skeleton loading', style: theme.textTheme.titleMedium),
          const SizedBox(height: 8),
          const SizedBox(
            height: 240,
            child: SmartSkeletonList(itemCount: 3),
          ),
          const SizedBox(height: 24),
          Text('Empty state', style: theme.textTheme.titleMedium),
          const SizedBox(height: 8),
          SizedBox(
            height: 260,
            child: SmartEmptyStateView(
              title: 'Nothing here yet',
              subtitle: 'Add your first entry to see it show up in this list.',
              actionLabel: 'Add entry',
              onAction: _noop,
            ),
          ),
          const SizedBox(height: 24),
          Text('Error + retry', style: theme.textTheme.titleMedium),
          const SizedBox(height: 8),
          SizedBox(
            height: 280,
            child: SmartErrorRetryView(
              onRetry: _noop,
              title: 'Could not load your data',
              message: 'Something went wrong. Try again in a moment.',
            ),
          ),
        ],
      ),
    );
  }
}

void _noop() {}
