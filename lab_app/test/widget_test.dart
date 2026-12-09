import 'package:flutter/material.dart'; // ignore: deprecated_member_use
import 'package:flutter_test/flutter_test.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:smart_core/smart_core.dart';
import 'package:smart_kits_lab_app/main.dart';

/// Opens the home card [title] and lets the push transition finish.
Future<void> _openDemo(WidgetTester tester, String title) async {
  await tester.pumpWidget(const LabApp());
  await tester.pump();
  await tester.tap(find.text(title));
  await tester.pump();
  await tester.pump(const Duration(milliseconds: 350));
  await tester.pump(const Duration(milliseconds: 250));
}

void main() {
  setUp(() {
    // Both screens are offline: analytics keeps everything in memory and the
    // referral store writes through SharedPreferences' mock.
    SharedPreferences.setMockInitialValues(<String, Object>{});
  });

  testWidgets('analytics demo drives the real kit client, funnel and log',
      (WidgetTester tester) async {
    tester.view.physicalSize = const Size(1080, 2400);
    tester.view.devicePixelRatio = 1.0;
    addTearDown(tester.view.reset);

    await _openDemo(tester, 'Analytics Demo');

    // Layout: the kit's own widgets, fed by a real AnalyticsClient.
    expect(find.byType(SmartBarChart), findsOneWidget);
    expect(find.byType(SmartStatTile), findsWidgets);
    expect(find.byType(SmartSectionTitle), findsWidgets);
    expect(find.byType(EventLogList), findsOneWidget);

    // Deterministic seed: entered twice, completed once → 50% conversion.
    expect(find.text('50%'), findsOneWidget);

    // The stored stream is the source of truth, so the seeded events show up.
    expect(find.text('checkout_started'), findsOneWidget);
    expect(find.text('funnel_enter'), findsWidgets);

    // Tapping logs through the kit, and the log widget re-renders.
    await tester.tap(find.text('Log demo event'));
    await tester.pump();
    expect(find.text('demo_tap'), findsOneWidget);

    await tester.pumpWidget(const SizedBox.shrink());
  });

  testWidgets('referral demo round-trips a real invite link and lifecycle',
      (WidgetTester tester) async {
    tester.view.physicalSize = const Size(1080, 2400);
    tester.view.devicePixelRatio = 1.0;
    addTearDown(tester.view.reset);

    await _openDemo(tester, 'Referral Demo');

    expect(find.byType(InviteCodeField), findsOneWidget);
    expect(find.byType(ReferralStatusCard), findsOneWidget);

    // Fresh mock store: a code exists, nothing is attributed yet.
    expect(find.text('No referral yet'), findsOneWidget);
    expect(find.textContaining('/invite/'), findsOneWidget);

    // The code on screen is a checksum-valid one issued by the store.
    final codeText = tester
        .widgetList<Text>(find.byType(Text))
        .map((Text t) => t.data)
        .whereType<String>()
        .firstWhere((String d) => InviteCode.tryParse(d) != null);
    expect(InviteCode.tryParse(codeText), isNotNull);

    // Lifecycle: invite recorded → pending, then converted.
    await tester.tap(find.text('Simulate invite'));
    // The store write + reload is async — settle until the spinner clears.
    await tester.pumpAndSettle();
    expect(find.text('Referral pending'), findsOneWidget);
    expect(find.textContaining('Invited by'), findsOneWidget);

    await tester.tap(find.text('Mark converted'));
    await tester.pumpAndSettle();
    expect(find.text('Referral converted'), findsOneWidget);

    await tester.pumpWidget(const SizedBox.shrink());
  });
}
