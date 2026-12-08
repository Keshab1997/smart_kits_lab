import 'package:flutter/material.dart'; // ignore: deprecated_member_use
import 'package:smart_core/smart_core.dart';

/// smart_app_lock_kit demo: PIN lock settings tile (switch + change-PIN
/// row). The setup sheet renders on tap but is not opened by the offline
/// smoke test; the biometric backend is the kit's offline Noop default.
class AppLockDemoScreen extends StatefulWidget {
  const AppLockDemoScreen({super.key});

  @override
  State<AppLockDemoScreen> createState() => _AppLockDemoScreenState();
}

class _AppLockDemoScreenState extends State<AppLockDemoScreen> {
  late final Future<AppLockController> _future;
  AppLockController? _controller;

  @override
  void initState() {
    super.initState();
    _future = AppLockController.init().then((ctrl) {
      _controller = ctrl;
      return ctrl;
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
      appBar: AppBar(title: const Text('PIN lock')),
      body: FutureBuilder<AppLockController>(
        future: _future,
        builder: (BuildContext context, AsyncSnapshot<AppLockController> snap) {
          final controller = snap.data;
          if (controller == null) {
            return const Center(child: CircularProgressIndicator());
          }
          return ListView(
            padding: const EdgeInsets.all(16),
            children: <Widget>[
              Text('App lock', style: theme.textTheme.titleMedium),
              const SizedBox(height: 4),
              Text(
                'Salted SHA-256 PIN with brute-force cooldowns. Toggle the '
                'switch to open the PIN setup sheet (not done in tests).',
                style: theme.textTheme.bodySmall?.copyWith(
                  color: theme.colorScheme.onSurfaceVariant,
                ),
              ),
              const SizedBox(height: 8),
              Card(
                child: AppLockSettingsTile(controller: controller),
              ),
              const SizedBox(height: 16),
              Text(
                controller.isPinEnabled
                    ? 'PIN is enabled on this device.'
                    : 'No PIN set yet.',
                style: theme.textTheme.bodyMedium,
              ),
            ],
          );
        },
      ),
    );
  }
}
