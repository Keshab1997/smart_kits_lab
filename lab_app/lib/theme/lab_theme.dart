import 'package:flutter/material.dart'; // ignore: deprecated_member_use

/// Material 3 theme factory for the Smart Kits lab app.
class LabTheme {
  /// Light Material 3 theme seeded from the lab's primary blue.
  static ThemeData light() {
    return ThemeData(
      useMaterial3: true,
      brightness: Brightness.light,
      colorSchemeSeed: const Color(0xFF2A6FDB),
    );
  }
}
