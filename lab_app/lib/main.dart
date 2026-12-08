import 'package:flutter/material.dart'; // ignore: deprecated_member_use
import 'package:smart_kits_lab_app/home.dart';
import 'package:smart_kits_lab_app/theme/lab_theme.dart';

void main() {
  runApp(const LabApp());
}

/// Root of the Smart Kits lab app.
///
/// Material 3 shell only — every kit import lives inside the individual
/// demo screens under `lib/screens/`, each of which pulls in the whole
/// Tier-1 family with a single `package:smart_core/smart_core.dart` import.
class LabApp extends StatelessWidget {
  const LabApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Smart Kits Lab',
      debugShowCheckedModeBanner: false,
      theme: LabTheme.light(),
      home: const LabHome(),
    );
  }
}
