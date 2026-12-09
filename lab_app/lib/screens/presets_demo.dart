import 'package:flutter/material.dart'; // ignore: deprecated_member_use
import 'package:smart_core/smart_core.dart';

/// smart_design_kit demo: all four design presets (`azure`, `leaf`, `noir`,
/// `pop`) side by side, each rendered through its own
/// `Theme(data: SmartTheme.light(preset: …))` wrapper so the kit's tokens —
/// palette, shapes, type and widgets — are exercised exactly as an app would
/// use them.
///
/// Both `SmartTheme.light()` and `SmartTheme.dark()` factories are shown per
/// preset: a light mini card with a palette swatch row, a `SmartBadge`, a
/// `SmartStatTile` and a `SmartSectionTitle`, followed by a dark strip.
///
/// Everything here comes from `package:smart_core/smart_core.dart` — the lab
/// never imports `smart_design_kit` directly, which is the point of the screen.
/// Fully offline: no fonts, images or network.
class PresetsDemoScreen extends StatelessWidget {
  const PresetsDemoScreen({super.key});

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    return Scaffold(
      appBar: AppBar(title: const Text('Design presets')),
      body: ListView(
        padding: const EdgeInsets.fromLTRB(16, 16, 16, 32),
        children: <Widget>[
          Text(
            'Four Material 3 design presets from smart_design_kit, delivered '
            'through the smart_core umbrella. Every card below is built only '
            'from token-driven kit widgets.',
            style: theme.textTheme.bodyMedium?.copyWith(
              color: theme.colorScheme.onSurfaceVariant,
            ),
          ),
          const SizedBox(height: 20),
          for (final preset in SmartPreset.values) ...<Widget>[
            _PresetSection(preset: preset),
            const SizedBox(height: 28),
          ],
        ],
      ),
    );
  }
}

/// One preset: section heading + light mini card + dark strip.
class _PresetSection extends StatelessWidget {
  const _PresetSection({required this.preset});

  final SmartPreset preset;

  /// The section heading the smoke test looks for ("Azure", "Leaf", …).
  String get _title => '${preset.label} preset';

  @override
  Widget build(BuildContext context) {
    final lightPalette = SmartPalette.of(preset, Brightness.light);
    final darkPalette = SmartPalette.of(preset, Brightness.dark);

    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: <Widget>[
        // ---- light card, rendered under this preset's own light theme -----
        Theme(
          data: SmartTheme.light(preset: preset),
          child: Builder(
            builder: (lightContext) {
              final tokens = Theme.of(lightContext).colorScheme;
              return Card(
                elevation: 0,
                color: tokens.surface,
                shape: RoundedRectangleBorder(
                  borderRadius: BorderRadius.circular(20),
                  side: BorderSide(color: tokens.outlineVariant),
                ),
                child: Padding(
                  padding: const EdgeInsets.all(16),
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: <Widget>[
                      SmartSectionTitle(
                        title: _title,
                        subtitle: 'Light · SmartTheme.light(preset: '
                            '${preset.name})',
                        icon: Icons.palette_outlined,
                        trailing: SmartBadge(preset.label),
                      ),
                      const SizedBox(height: 4),
                      _PaletteSwatches(palette: lightPalette),
                      const SizedBox(height: 16),
                      SmartStatTile(
                        label: 'Primary brand',
                        value: _hex(lightPalette.primary),
                        caption: 'extracted from the preset palette',
                        icon: Icons.circle,
                        tone: SmartStatTone.primary,
                      ),
                      const SizedBox(height: 12),
                      Row(
                        children: <Widget>[
                          const SmartBadge('New'),
                          const SizedBox(width: 8),
                          const SmartBadge('Pro',
                              tone: SmartBadgeTone.secondary),
                          const SizedBox(width: 8),
                          SmartBadge(
                            preset.label,
                            tone: SmartBadgeTone.neutral,
                            size: SmartBadgeSize.small,
                          ),
                        ],
                      ),
                    ],
                  ),
                ),
              );
            },
          ),
        ),
        const SizedBox(height: 10),
        // ---- dark strip, rendered under this preset's dark theme ----------
        Theme(
          data: SmartTheme.dark(preset: preset),
          child: Builder(
            builder: (darkContext) {
              final darkTheme = Theme.of(darkContext);
              return Container(
                padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 12),
                decoration: BoxDecoration(
                  color: darkTheme.colorScheme.surface,
                  borderRadius: BorderRadius.circular(14),
                  border: Border.all(color: darkTheme.colorScheme.outlineVariant),
                ),
                child: Row(
                  children: <Widget>[
                    Icon(Icons.dark_mode_outlined,
                        size: 18, color: darkTheme.colorScheme.onSurfaceVariant),
                    const SizedBox(width: 10),
                    Expanded(
                      child: Text(
                        '${preset.name} · dark · '
                        'SmartTheme.dark(preset: ${preset.name})',
                        style: darkTheme.textTheme.bodySmall?.copyWith(
                          color: darkTheme.colorScheme.onSurfaceVariant,
                        ),
                      ),
                    ),
                    _SwatchDot(color: darkPalette.primary),
                    const SizedBox(width: 6),
                    _SwatchDot(color: darkPalette.surface),
                  ],
                ),
              );
            },
          ),
        ),
      ],
    );
  }

  static String _hex(Color color) {
    // `value` is the stable 32-bit ARGB accessor across Flutter versions.
    final argb = color.toARGB32();
    return '#${(argb & 0xFFFFFF).toRadixString(16).padLeft(6, '0').toUpperCase()}';
  }

}

/// A row of palette swatches pulled straight from `SmartPalette`.
class _PaletteSwatches extends StatelessWidget {
  const _PaletteSwatches({required this.palette});

  final SmartPalette palette;

  @override
  Widget build(BuildContext context) {
    final swatches = <Color>[
      palette.primary,
      palette.secondary,
      palette.tertiary,
      palette.primaryContainer,
      palette.surfaceContainerHigh,
      palette.surface,
      palette.outline,
    ];
    return Row(
      children: <Widget>[
        for (final color in swatches) ...<Widget>[
          _SwatchDot(color: color),
          const SizedBox(width: 6),
        ],
      ],
    );
  }
}

/// One rounded colour chip — plain Containers, so it renders identically in
/// tests and on device.
class _SwatchDot extends StatelessWidget {
  const _SwatchDot({required this.color});

  final Color color;

  @override
  Widget build(BuildContext context) {
    return Container(
      width: 22,
      height: 22,
      decoration: BoxDecoration(
        color: color,
        borderRadius: BorderRadius.circular(6),
        border: Border.all(color: Theme.of(context).colorScheme.outlineVariant),
      ),
    );
  }
}
