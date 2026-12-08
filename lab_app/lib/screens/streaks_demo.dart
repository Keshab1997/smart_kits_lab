import 'package:flutter/material.dart'; // ignore: deprecated_member_use
import 'package:smart_core/smart_core.dart';

/// smart_streaks_gamify_kit demo: 7-day streak strip plus XP level. The
/// controller loads through SharedPreferences (mocked in tests).
class StreaksDemoScreen extends StatefulWidget {
  const StreaksDemoScreen({super.key});

  @override
  State<StreaksDemoScreen> createState() => _StreaksDemoScreenState();
}

class _StreaksDemoScreenState extends State<StreaksDemoScreen> {
  late final Future<StreakController> _future;
  StreakController? _controller;

  @override
  void initState() {
    super.initState();
    _future = StreakController.init().then((StreakController controller) {
      _controller = controller;
      return controller;
    });
  }

  @override
  void dispose() {
    _controller?.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    return Scaffold(
      appBar: AppBar(title: const Text('Streaks & XP')),
      body: FutureBuilder<StreakController>(
        future: _future,
        builder: (BuildContext context, AsyncSnapshot<StreakController> snap) {
          final controller = snap.data;
          if (controller == null) {
            return const Center(child: CircularProgressIndicator());
          }
          return ListView(
            padding: const EdgeInsets.all(16),
            children: <Widget>[
              StreakBannerCard(controller: controller),
              const SizedBox(height: 12),
              Row(
                children: <Widget>[
                  StreakCompactChip(controller: controller),
                ],
              ),
              const SizedBox(height: 16),
              Card(
                child: Padding(
                  padding: const EdgeInsets.all(16),
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: <Widget>[
                      Text(
                        'Level ${controller.level}',
                        style: theme.textTheme.titleMedium,
                      ),
                      const SizedBox(height: 8),
                      LinearProgressIndicator(
                        value: controller.levelProgress,
                      ),
                      const SizedBox(height: 8),
                      Text(
                        '${controller.totalXp} XP · best streak '
                        '${controller.longestStreak} days · '
                        '${controller.availableFreezes} freezes',
                        style: theme.textTheme.bodySmall,
                      ),
                    ],
                  ),
                ),
              ),
            ],
          );
        },
      ),
    );
  }
}
