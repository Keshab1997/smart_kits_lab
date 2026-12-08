import 'package:flutter/material.dart'; // ignore: deprecated_member_use
import 'package:smart_core/smart_core.dart';

/// smart_pdf_export_kit demo: a PDF export card wired to a local ledger
/// report. The button renders but is never pressed by the offline smoke
/// test — exporting itself is pure Dart and needs no network.
class PdfExportDemoScreen extends StatelessWidget {
  const PdfExportDemoScreen({super.key});

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    return Scaffold(
      appBar: AppBar(title: const Text('PDF export')),
      body: ListView(
        padding: const EdgeInsets.all(16),
        children: <Widget>[
          Text('Ledger report', style: theme.textTheme.titleMedium),
          const SizedBox(height: 4),
          Text(
            'Renders an A4 ledger PDF in memory with Bangla-safe fonts. '
            'The button below is not pressed by the smoke test.',
            style: theme.textTheme.bodySmall?.copyWith(
              color: theme.colorScheme.onSurfaceVariant,
            ),
          ),
          const SizedBox(height: 16),
          PdfExportButton(
            fileName: 'lab_ledger_demo.pdf',
            buildPdfBytes: () => SmartPdfExporter.buildLedgerReport(
              const PdfLedgerReportSpec(
                title: 'Smart Kits Lab — Ledger',
                subtitle: 'Offline demo export',
                appName: 'Smart Kits Lab',
                headers: <String>['Date', 'Detail', 'Amount'],
                rows: <List<String>>[
                  <String>['2026-12-01', 'Tea stall', '₹120.00'],
                  <String>['2026-12-02', 'Bus pass', '₹450.00'],
                  <String>['2026-12-03', 'Groceries', '₹1,240.00'],
                ],
                summaryMetrics: <PdfSummaryMetric>[
                  PdfSummaryMetric(label: 'Rows', value: '3'),
                  PdfSummaryMetric(label: 'Total', value: '₹1,810.00'),
                ],
              ),
            ),
            onExported: (bytes, fileName) async {
              // Demo sink: bytes stay in memory, nothing is uploaded.
            },
          ),
        ],
      ),
    );
  }
}
