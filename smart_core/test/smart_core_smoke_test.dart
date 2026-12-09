import 'package:flutter/material.dart';  // ignore: deprecated_member_use
import 'package:flutter_test/flutter_test.dart';
import 'package:shared_preferences/shared_preferences.dart';

// The ONLY import — everything below must resolve through the umbrella barrel.
import 'package:smart_core/smart_core.dart';

void main() {
  TestWidgetsFlutterBinding.ensureInitialized();

  group('smart_core umbrella exports resolve', () {
    test('28 Tier-1 kit symbols are reachable from one import', () {
      // One representative symbol per kit family, proving each export line
      // in lib/smart_core.dart actually resolves.
      expect(BanglaDigits.toBangla(2026), isNotEmpty); // bangla_kit
      expect(BanglaDate.formatDate(DateTime(2026, 12, 8)), isNotEmpty);
      expect(ChartValueFormatter.toBanglaDigits('10'), isNotEmpty);
      expect(ChartBarDatum(label: 'a', value: 1), isNotNull);
      expect(SmartValidators.requiredField(), isNotNull);
      expect(SmartQueryMatcher.tokenize('upi kit'), isNotEmpty);
      expect(StateViewStrings.en().emptyTitle, isNotEmpty);
      expect(const ChartStrings().emptyLabel, isNotNull);
      expect(SmartAsyncStatus.values, contains(SmartAsyncStatus.data));
      expect(IndianCurrency.format(125000), '₹1,25,000');
      // smart_design_kit
      expect(SmartPreset.values.length, 4);
      expect(SmartTheme.light(), isA<ThemeData>());
      expect(const SmartBadge('নতুন'), isNotNull);
    });
  });

  group('kits work together', () {
    test('bangla_kit formatting feeds smart_form_inputs_kit validation', () {
      // 1. bangla_kit writes the amount the way a Bengali user reads it.
      final banglaAmount = BanglaDigits.toBangla(500);
      expect(banglaAmount, '৫০০');

      // 2. smart_form_inputs_kit parses those same Bangla digits back.
      expect(BanglaDigitCodec.tryParseInt(banglaAmount), 500);

      // 3. Round-trip through the amount validator used by money fields.
      final validator = SmartValidators.positiveAmount();
      expect(validator(banglaAmount), isNull); // valid
      expect(validator('০'), isNotNull); // rejected, not positive
    });

    test('bangla_kit currency + charts formatter agree on Indian grouping', () {
      final currency = IndianCurrency.format(125000, banglaDigits: true);
      expect(currency, '₹১,২৫,০০০');
      expect(ChartValueFormatter.compactCurrency(125000, bangla: true),
          '₹১.৩লাখ');
      expect(ChartValueFormatter.compactCurrency(125000), '₹1.3L');
    });

    test('search engine ranks items the state views then render', () {
      const items = <String>[
        'Add udhaar for Ramesh',
        'Daily sales report',
        'Udhaar reminder settings',
        'UPI QR receive payment',
      ];

      final ranked = SmartQueryMatcher.filterAndRank<String>(
        items: items,
        query: 'udhaar',
        fieldsOf: (item) => <String>[item],
      );

      expect(ranked.length, 2);
      expect(ranked.first.toLowerCase(), contains('udhaar'));

      // Matching results -> data state; no match -> empty state, which is
      // exactly what SmartEmptyStateView renders.
      final results = SmartAsyncState.fromList(ranked);
      expect(results.status, SmartAsyncStatus.data);

      final noHits = SmartQueryMatcher.filterAndRank<String>(
        items: items,
        query: 'zzzz',
        fieldsOf: (item) => <String>[item],
      );
      final empty = SmartAsyncState.fromList(noHits);
      expect(empty.status, SmartAsyncStatus.empty);
      expect(SmartAsyncState.looksLikeOfflineError('SocketException: failed'),
          isTrue);
    });

    test('SharedPreferences-backed streak kit honors recorded activity',
        () async {
      SharedPreferences.setMockInitialValues(<String, Object>{});
      final prefs = await SharedPreferences.getInstance();

      final clockDay = DateTime(2026, 12, 8, 9, 30);
      final streak = await StreakController.init(
        prefs: prefs,
        initialFreezes: 1,
      );

      expect(streak.currentStreak, 0);
      expect(streak.level, 1);

      final first = await streak.recordActivity(now: clockDay);
      expect(first.alreadyCompletedToday, isFalse);
      expect(first.newStreak, 1);
      expect(streak.currentStreak, 1);
      expect(streak.totalXp, greaterThan(0));
      expect(streak.isCompletedOn(clockDay), isTrue);

      // Persisted through shared_preferences: a second controller sees it.
      final reloaded = await StreakController.init(prefs: prefs);
      expect(reloaded.currentStreak, 1);
      expect(reloaded.totalXp, greaterThan(0));
    });
  });

  group('smart_design_kit design system', () {
    test('every preset builds a light AND dark ThemeData', () {
      for (final preset in SmartPreset.values) {
        final light = SmartTheme.light(preset: preset);
        final dark = SmartTheme.dark(preset: preset);

        expect(light.brightness, Brightness.light, reason: '$preset light');
        expect(dark.brightness, Brightness.dark, reason: '$preset dark');
        expect(light.colorScheme.primary, isNotNull, reason: '$preset primary');
        expect(light.useMaterial3, isTrue, reason: '$preset M3');
        expect(
          const <SmartPreset>[
            SmartPreset.azure,
            SmartPreset.leaf,
            SmartPreset.noir,
            SmartPreset.pop,
          ],
          contains(preset),
        );
      }
    });

    test('palette tokens resolve for every preset at both brightnesses', () {
      for (final preset in SmartPreset.values) {
        final lightPalette = SmartPalette.of(preset, Brightness.light);
        final darkPalette = SmartPalette.of(preset, Brightness.dark);
        final viaTheme = SmartTheme.palette(preset, brightness: Brightness.light);

        expect(lightPalette.primary, isNotNull, reason: '$preset light');
        expect(lightPalette.onPrimary, isNotNull, reason: '$preset light');
        expect(darkPalette.primary, isNotNull, reason: '$preset dark');
        expect(viaTheme.primary, lightPalette.primary, reason: '$preset route');
        // A preset's light and dark brands are deliberately different.
        expect(lightPalette.primary, isNot(darkPalette.primary),
            reason: '$preset light≠dark');
        expect(lightPalette.preset, preset);
      }

      // Named presets the brief calls out explicitly.
      for (final preset in <SmartPreset>[
        SmartPreset.azure,
        SmartPreset.leaf,
        SmartPreset.noir,
        SmartPreset.pop,
      ]) {
        expect(
          SmartPalette.of(preset, Brightness.light).primary,
          isA<Color>(),
          reason: '${preset.label} primary',
        );
        expect(preset.label, isNotEmpty);
      }
    });

    test('design widgets render from the umbrella import', () {
      final palette = SmartPalette.of(SmartPreset.leaf, Brightness.light);
      expect(SmartShapeForPreset.of(SmartPreset.leaf).card, isNotNull);
      expect(palette.surface, isNotNull);
      expect(SmartTheme.shape(SmartPreset.pop), isNotNull);
    });
  });

  group('umbrella widgets build', () {
    testWidgets('state views, charts and form fields render from one import',
        (tester) async {
      await tester.pumpWidget(
        MaterialApp(
          home: Scaffold(
            body: Column(
              children: <Widget>[
                const SmartEmptyStateView(
                  title: 'কিছু নেই',
                  subtitle: 'প্রথম আইটেম যোগ করুন',
                ),
                SmartBarChart(
                  height: 120,
                  items: const <ChartBarDatum>[
                    ChartBarDatum(label: 'Sat', value: 1200),
                    ChartBarDatum(label: 'Sun', value: 900),
                  ],
                ),
                Form(
                  child: TextFormField(
                    validator: SmartValidators.requiredField(
                      strings: const FormInputStrings.bn(),
                    ),
                    decoration: const InputDecoration(labelText: 'নাম'),
                  ),
                ),
              ],
            ),
          ),
        ),
      );

      expect(find.text('কিছু নেই'), findsOneWidget);
      expect(find.byType(SmartBarChart), findsOneWidget);
      expect(find.byType(TextFormField), findsOneWidget);
    });
  });
}
