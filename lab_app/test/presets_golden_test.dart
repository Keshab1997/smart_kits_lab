import 'package:flutter/material.dart'; // ignore: deprecated_member_use
import 'package:flutter_test/flutter_test.dart';
import 'package:smart_core/smart_core.dart';
import 'package:smart_kits_lab_app/screens/presets_demo.dart';

/// Golden previews: one PNG per preset in LIGHT, pumped from the same
/// [PresetsPreviewPanel] the live playground uses — so a token or typography
/// change in `smart_design_kit` shows up as a pixel diff here.
///
/// Regenerate after an intentional design change:
///
/// ```bash
/// flutter test --update-goldens test/presets_golden_test.dart
/// ```
///
/// NOTE: goldens are font/environment sensitive. They are rendered with the
/// Flutter test environment's Ahem-free default font stack, so a machine with a
/// different engine build (or a CI runner with different fonts) can produce a
/// diff even when nothing changed. If CI reports a rendering diff, the Captain
/// calibrates: regenerate on the CI's pinned Flutter version and commit.
void main() {
  // The preview card contains Bengali label text ("বাংলা" is deliberately not
  // used here) — all copy is Latin so the golden is stable without bundled
  // Bengali fonts, which the test environment does not ship.
  for (final preset in SmartPreset.values) {
    testWidgets('golden: ${preset.name} preset, light', (tester) async {
      tester.view.physicalSize = const Size(900, 700);
      tester.view.devicePixelRatio = 1.0;
      addTearDown(tester.view.reset);

      await tester.pumpWidget(
        MaterialApp(
          debugShowCheckedModeBanner: false,
          home: Scaffold(
            backgroundColor: const Color(0xFFFFFFFF),
            body: Center(
              child: SizedBox(
                width: 420,
                child: PresetsPreviewPanel(
                  preset: preset,
                  brightness: Brightness.light,
                ),
              ),
            ),
          ),
        ),
      );
      await tester.pumpAndSettle();

      expect(
        find.text('SmartTheme.light(preset: ${preset.name})'),
        findsOneWidget,
        reason: '${preset.name} light factory caption',
      );

      await expectLater(
        find.byType(PresetsPreviewPanel),
        matchesGoldenFile('goldens/${preset.name}_light.png'),
      );

      // Unmount so no ticker or controller outlives the test.
      await tester.pumpWidget(const SizedBox.shrink());
    });
  }
}
