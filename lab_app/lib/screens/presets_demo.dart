import 'package:flutter/material.dart'; // ignore: deprecated_member_use
import 'package:smart_core/smart_core.dart';

/// smart_design_kit **live playground**: pick any of the four presets
/// (`azure`, `leaf`, `noir`, `pop`) and toggle light/dark — the preview panel
/// re-themes instantly, because every token is resolved from the selected
/// `SmartPreset` + `Brightness` through `SmartTheme`.
///
/// Everything here comes from `package:smart_core/smart_core.dart` — the lab
/// never imports `smart_design_kit` directly, which is the point of the screen.
/// Fully offline: no fonts, images or network.
class PresetsDemoScreen extends StatefulWidget {
  const PresetsDemoScreen({super.key});

  /// Stable key for the live preview panel (the golden test pumps this).
  static const Key previewKey = Key('design-preview-panel');

  /// Key on the caption that names the active factory.
  static const Key captionKey = Key('design-preview-caption');

  /// Key on the palette swatch row.
  static const Key swatchesKey = Key('design-preview-swatches');

  @override
  State<PresetsDemoScreen> createState() => _PresetsDemoScreenState();
}

class _PresetsDemoScreenState extends State<PresetsDemoScreen> {
  SmartPreset _preset = SmartPreset.azure;
  Brightness _brightness = Brightness.light;

  bool get _isDark => _brightness == Brightness.dark;

  void _selectPreset(SmartPreset preset) {
    if (preset == _preset) return;
    setState(() => _preset = preset);
  }

  void _toggleBrightness() {
    setState(() {
      _brightness = _isDark ? Brightness.light : Brightness.dark;
    });
  }

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    return Scaffold(
      appBar: AppBar(
        title: const Text('Design presets'),
        actions: <Widget>[
          IconButton(
            tooltip: _isDark ? 'Switch to light' : 'Switch to dark',
            onPressed: _toggleBrightness,
            icon: Icon(_isDark ? Icons.light_mode_outlined : Icons.dark_mode_outlined),
          ),
        ],
      ),
      body: ListView(
        padding: const EdgeInsets.fromLTRB(16, 16, 16, 32),
        children: <Widget>[
          Text(
            'Live playground — all four Material 3 presets from '
            'smart_design_kit, delivered through the smart_core umbrella. '
            'Pick a preset and toggle light/dark: the panel below re-themes '
            'instantly.',
            style: theme.textTheme.bodyMedium?.copyWith(
              color: theme.colorScheme.onSurfaceVariant,
            ),
          ),
          const SizedBox(height: 16),
          _PresetSelector(
            selected: _preset,
            onSelected: _selectPreset,
          ),
          const SizedBox(height: 16),
          Align(
            alignment: Alignment.centerLeft,
            child: FilledButton.tonalIcon(
              onPressed: _toggleBrightness,
              icon: Icon(
                _isDark ? Icons.light_mode_outlined : Icons.dark_mode_outlined,
                size: 18,
              ),
              label: Text(_isDark ? 'Dark preview' : 'Light preview'),
            ),
          ),
          const SizedBox(height: 20),
          PresetsPreviewPanel(
            key: PresetsDemoScreen.previewKey,
            preset: _preset,
            brightness: _brightness,
          ),
        ],
      ),
    );
  }
}

/// Chip row of the four presets. Public so tests (and the golden test) can
/// drive it directly.
class _PresetSelector extends StatelessWidget {
  const _PresetSelector({required this.selected, required this.onSelected});

  final SmartPreset selected;
  final ValueChanged<SmartPreset> onSelected;

  @override
  Widget build(BuildContext context) {
    return Wrap(
      spacing: 8,
      runSpacing: 8,
      children: <Widget>[
        for (final preset in SmartPreset.values)
          ChoiceChip(
            label: Text(preset.label),
            selected: preset == selected,
            onSelected: (_) => onSelected(preset),
          ),
      ],
    );
  }
}

/// The re-themeable preview panel: `Theme(data: SmartTheme.<factory>(preset: p))`
/// wrapping a palette swatch row, a `SmartBadge` trio, a `SmartStatTile` and a
/// `SmartSectionTitle`, plus a caption naming the active factory.
///
/// Public and state-injected (`preset` + `brightness`) so the golden test can
/// pump a single preset/brightness combination without screen chrome.
class PresetsPreviewPanel extends StatelessWidget {
  const PresetsPreviewPanel({
    super.key,
    required this.preset,
    required this.brightness,
  });

  final SmartPreset preset;
  final Brightness brightness;

  bool get _isDark => brightness == Brightness.dark;

  /// e.g. `SmartTheme.light(preset: azure)` — the factory actually in use.
  String get caption => 'SmartTheme.${_isDark ? 'dark' : 'light'}(preset: ${preset.name})';

  @override
  Widget build(BuildContext context) {
    final lighter = _isDark
        ? SmartTheme.dark(preset: preset)
        : SmartTheme.light(preset: preset);
    final palette = SmartPalette.of(preset, brightness);

    return Theme(
      data: lighter,
      child: Builder(
        builder: (themed) {
          final scheme = Theme.of(themed).colorScheme;
          return Card(
            elevation: 0,
            color: scheme.surface,
            shape: RoundedRectangleBorder(
              borderRadius: BorderRadius.circular(20),
              side: BorderSide(color: scheme.outlineVariant),
            ),
            child: Padding(
              padding: const EdgeInsets.all(16),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.stretch,
                children: <Widget>[
                  SmartSectionTitle(
                    title: '${preset.label} preset',
                    subtitle: '${_isDark ? 'Dark' : 'Light'} · '
                        '${preset.preferredBrightness == brightness ? 'preferred' : 'inverted'}',
                    icon: Icons.palette_outlined,
                  ),
                  const SizedBox(height: 4),
                  PaletteSwatchRow(
                    key: PresetsDemoScreen.swatchesKey,
                    palette: palette,
                  ),
                  const SizedBox(height: 16),
                  SmartStatTile(
                    label: 'Primary brand',
                    value: _hex(palette.primary),
                    caption: 'palette token',
                    icon: Icons.circle,
                  ),
                  const SizedBox(height: 12),
                  const Wrap(
                    spacing: 8,
                    runSpacing: 8,
                    children: <Widget>[
                      SmartBadge('New'),
                      SmartBadge('Pro', tone: SmartBadgeTone.secondary),
                      SmartBadge('Live', tone: SmartBadgeTone.tertiary),
                    ],
                  ),
                  const SizedBox(height: 14),
                  Text(
                    caption,
                    key: PresetsDemoScreen.captionKey,
                    style: Theme.of(themed).textTheme.bodySmall?.copyWith(
                          color: scheme.onSurfaceVariant,
                        ),
                  ),
                ],
              ),
            ),
          );
        },
      ),
    );
  }

  static String _hex(Color color) {
    // `toARGB32()` is the stable 32-bit ARGB accessor across Flutter versions.
    final argb = color.toARGB32();
    return '#${(argb & 0xFFFFFF).toRadixString(16).padLeft(6, '0').toUpperCase()}';
  }
}

/// Row of palette swatches pulled straight from `SmartPalette`.
class PaletteSwatchRow extends StatelessWidget {
  const PaletteSwatchRow({super.key, required this.palette});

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
/// tests, goldens and on device.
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
