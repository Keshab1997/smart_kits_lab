import 'package:flutter/material.dart'; // ignore: deprecated_member_use
import 'package:flutter_test/flutter_test.dart';
import 'package:smart_core/smart_core.dart';
import 'package:smart_kits_lab_app/main.dart';

void main() {
  testWidgets('analytics demo pumps sessions, funnel and event timeline',
      (WidgetTester tester) async {
    tester.view.physicalSize = const Size(1080, 2400);
    tester.view.devicePixelRatio = 1.0;
    addTearDown(tester.view.reset);

    await tester.pumpWidget(const LabApp());
    await tester.pump();

    await tester.tap(find.text('Analytics Demo'));
    await tester.pump();
    await tester.pump(const Duration(milliseconds: 350));
    await tester.pump(const Duration(milliseconds: 250));

    expect(find.byType(SmartBarChart), findsOneWidget);
    expect(find.byType(SmartStatTile), findsWidgets);
    expect(find.byType(SmartSectionTitle), findsWidgets);
    expect(find.text('Event timeline'), findsOneWidget);
    expect(find.text('checkout_started'), findsOneWidget);

    await tester.pumpWidget(const SizedBox.shrink());
  });

  testWidgets('referral demo pumps invite flow and ledger mock',
      (WidgetTester tester) async {
    tester.view.physicalSize = const Size(1080, 2400);
    tester.view.devicePixelRatio = 1.0;
    addTearDown(tester.view.reset);

    await tester.pumpWidget(const LabApp());
    await tester.pump();

    await tester.tap(find.text('Referral Demo'));
    await tester.pump();
    await tester.pump(const Duration(milliseconds: 350));
    await tester.pump(const Duration(milliseconds: 250));

    expect(find.text('QR7K2M9XA'), findsOneWidget);
    expect(find.text('Invite flow'), findsOneWidget);
    expect(find.text('Referral ledger'), findsOneWidget);
    expect(find.byType(SmartStatTile), findsWidgets);
    expect(find.text('Ananya S.'), findsOneWidget);

    await tester.pumpWidget(const SizedBox.shrink());
  });
}
