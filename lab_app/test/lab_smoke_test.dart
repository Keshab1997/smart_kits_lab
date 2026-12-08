import 'package:flutter/material.dart'; // ignore: deprecated_member_use
import 'package:flutter_test/flutter_test.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:smart_core/smart_core.dart';
import 'package:smart_kits_lab_app/home.dart';
import 'package:smart_kits_lab_app/main.dart';
import 'package:smart_kits_lab_app/screens/search_filter_demo.dart';

void main() {
  testWidgets('lab smoke: home cards + every demo screen offline',
      (WidgetTester tester) async {
    // SharedPreferences-backed screens read mock storage — no channels, no
    // network, fully offline.
    SharedPreferences.setMockInitialValues(<String, Object>{});

    // Tall portrait surface so all 13 home cards are onstage at once.
    tester.view.physicalSize = const Size(1080, 2400);
    tester.view.devicePixelRatio = 1.0;
    addTearDown(tester.view.reset);

    await tester.pumpWidget(const LabApp());
    await tester.pump();

    // Home: exactly one card per registered demo, with title + kit subtitle.
    expect(find.byType(Card), findsNWidgets(kLabDemos.length));
    for (final demo in kLabDemos) {
      expect(
        find.text(demo.title),
        findsOneWidget,
        reason: '${demo.title} card title',
      );
      expect(
        find.text(demo.kit),
        findsOneWidget,
        reason: '${demo.title} card subtitle',
      );
    }

    // Open every demo screen from its card and assert key kit widgets.

    await _open(tester, 'Onboarding');
    expect(find.byType(SmartOnboardingFlow), findsOneWidget);
    await _back(tester);

    await _open(tester, 'Help & FAQ');
    expect(find.byType(HelpCenterScreen), findsOneWidget);
    await _back(tester);

    await _open(tester, 'State views');
    expect(find.byType(SmartSkeletonList), findsOneWidget);
    expect(find.byType(SmartEmptyStateView), findsOneWidget);
    expect(find.byType(SmartErrorRetryView), findsOneWidget);
    await _back(tester);

    await _open(tester, 'Search & filter');
    expect(find.byType(SmartSearchBar<DemoItem>), findsOneWidget);
    expect(find.byType(SmartDateFilterStrip<DemoItem>), findsOneWidget);
    await _back(tester);

    await _open(tester, 'Form inputs');
    expect(find.byType(SmartAmountField), findsOneWidget);
    expect(find.byType(SmartPhoneField), findsOneWidget);
    await _back(tester);

    await _open(tester, 'Charts & stats');
    expect(find.byType(SmartBarChart), findsOneWidget);
    expect(find.byType(SmartDonutChart), findsOneWidget);
    expect(find.byType(SmartProgressRing), findsOneWidget);
    await _back(tester);

    await _open(tester, 'Streaks & XP');
    expect(find.byType(StreakBannerCard), findsOneWidget);
    expect(find.byType(StreakCompactChip), findsOneWidget);
    await _back(tester);

    await _open(tester, 'Bangla digits');
    expect(find.byType(BanglaLanguageSwitch), findsOneWidget);
    expect(find.byType(IndianCurrencyText), findsOneWidget);
    expect(find.byType(BanglaDeadlineChip), findsOneWidget);
    await _back(tester);

    await _open(tester, 'PDF export');
    expect(find.byType(PdfExportButton), findsOneWidget);
    await _back(tester);

    await _open(tester, 'Share card');
    expect(find.byType(SmartShareCardCanvas), findsOneWidget);
    expect(find.byType(ScoreShareCard), findsOneWidget);
    await _back(tester);

    await _open(tester, 'UPI QR');
    expect(find.byType(UpiPaymentCard), findsOneWidget);
    expect(find.byType(UpiQrMatrixView), findsWidgets);
    await _back(tester);

    await _open(tester, 'Consent sheet');
    expect(find.byType(DomainDisclaimerBanner), findsWidgets);
    expect(find.byType(LegalSettingsSection), findsOneWidget);
    await _back(tester);

    await _open(tester, 'PIN lock');
    expect(find.byType(AppLockSettingsTile), findsOneWidget);
    await _back(tester);

    // Unmount everything so no controller or ticker outlives the test.
    await tester.pumpWidget(const SizedBox.shrink());
  });
}

/// Taps the home card named [title] and lets the push transition finish.
Future<void> _open(WidgetTester tester, String title) async {
  await tester.tap(find.text(title));
  await tester.pump();
  await tester.pump(const Duration(milliseconds: 350));
  await tester.pump(const Duration(milliseconds: 250));
}

/// Taps the AppBar back button and lets the pop transition finish.
Future<void> _back(WidgetTester tester) async {
  final back = find.byType(BackButton);
  expect(back, findsOneWidget, reason: 'pushed screen must show a back button');
  await tester.tap(back);
  await tester.pump();
  await tester.pump(const Duration(milliseconds: 350));
  await tester.pump(const Duration(milliseconds: 250));
}
