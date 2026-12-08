import 'dart:async';

import 'package:flutter/material.dart'; // ignore: deprecated_member_use
import 'package:smart_core/smart_core.dart';

/// smart_help_faq_kit demo: the drop-in Help Center with search, category
/// chips, and helpful-vote rows (backed by SharedPreferences, mocked in
/// tests via `SharedPreferences.setMockInitialValues`).
class HelpFaqDemoScreen extends StatefulWidget {
  const HelpFaqDemoScreen({super.key});

  @override
  State<HelpFaqDemoScreen> createState() => _HelpFaqDemoScreenState();
}

class _HelpFaqDemoScreenState extends State<HelpFaqDemoScreen> {
  late final HelpFaqController _controller;

  @override
  void initState() {
    super.initState();
    _controller = HelpFaqController();
    unawaited(_controller.init());
  }

  @override
  void dispose() {
    _controller.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    // HelpCenterScreen ships its own Scaffold + AppBar (with a back button).
    return HelpCenterScreen(controller: _controller);
  }
}
