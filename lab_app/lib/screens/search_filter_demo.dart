import 'dart:async';

import 'package:flutter/material.dart'; // ignore: deprecated_member_use
import 'package:smart_core/smart_core.dart';

/// Sample row filtered by the search + date-filter chips below.
class DemoItem {
  const DemoItem({
    required this.title,
    required this.category,
    required this.date,
  });

  final String title;
  final String category;
  final DateTime date;
}

/// smart_search_filter_kit demo: debounced search bar plus the date preset
/// filter-chip strip, filtering an in-memory list. Recent searches persist
/// through SharedPreferences (mocked in tests).
class SearchFilterDemoScreen extends StatefulWidget {
  const SearchFilterDemoScreen({super.key});

  @override
  State<SearchFilterDemoScreen> createState() => _SearchFilterDemoScreenState();
}

class _SearchFilterDemoScreenState extends State<SearchFilterDemoScreen> {
  late final SmartSearchFilterController<DemoItem> _controller;

  static final List<DemoItem> _items = <DemoItem>[
    DemoItem(
      title: 'Monthly grocery run',
      category: 'Groceries',
      date: DateTime(2026, 12, 2),
    ),
    DemoItem(
      title: 'Bus pass renewal',
      category: 'Travel',
      date: DateTime(2026, 11, 28),
    ),
    DemoItem(
      title: 'Electricity bill',
      category: 'Bills',
      date: DateTime(2026, 12, 5),
    ),
    DemoItem(
      title: 'Tea stall — daily',
      category: 'Groceries',
      date: DateTime(2026, 12, 7),
    ),
    DemoItem(
      title: 'Metro top-up',
      category: 'Travel',
      date: DateTime(2026, 10, 19),
    ),
    DemoItem(
      title: 'Broadband invoice',
      category: 'Bills',
      date: DateTime(2026, 9, 30),
    ),
  ];

  @override
  void initState() {
    super.initState();
    _controller = SmartSearchFilterController<DemoItem>();
    unawaited(_controller.init());
  }

  @override
  void dispose() {
    _controller.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    return Scaffold(
      appBar: AppBar(title: const Text('Search & filter')),
      body: Column(
        children: <Widget>[
          Padding(
            padding: const EdgeInsets.fromLTRB(16, 16, 16, 0),
            child: SmartSearchBar<DemoItem>(controller: _controller),
          ),
          Padding(
            padding: const EdgeInsets.fromLTRB(16, 12, 16, 0),
            child: SmartDateFilterStrip<DemoItem>(controller: _controller),
          ),
          Expanded(
            child: ListenableBuilder(
              listenable: _controller,
              builder: (BuildContext context, Widget? _) {
                final results = _controller.apply(
                  _items,
                  fieldsOf: (DemoItem item) => <String>[
                    item.title,
                    item.category,
                  ],
                  dateOf: (DemoItem item) => item.date,
                  categoryOf: (DemoItem item) => item.category,
                );
                if (results.isEmpty) {
                  return SmartEmptyStateView.noSearchResults(
                    onClearFilters: _noop,
                  );
                }
                return ListView.builder(
                  padding: const EdgeInsets.only(top: 12, bottom: 24),
                  itemCount: results.length,
                  itemBuilder: (BuildContext context, int index) {
                    final item = results[index];
                    return ListTile(
                      title: Text(item.title),
                      subtitle: Text(item.category),
                      trailing: Text(
                        '${item.date.year}-${item.date.month.toString().padLeft(2, '0')}-'
                        '${item.date.day.toString().padLeft(2, '0')}',
                        style: theme.textTheme.bodySmall,
                      ),
                    );
                  },
                );
              },
            ),
          ),
        ],
      ),
    );
  }
}

void _noop() {}
