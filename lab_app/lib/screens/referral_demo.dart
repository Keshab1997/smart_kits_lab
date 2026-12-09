import 'package:flutter/material.dart'; // ignore: deprecated_member_use
import 'package:smart_core/smart_core.dart';

/// smart_referral_kit demo, wired to the real kit: a [ReferralStore] owns the
/// stable per-user code, [buildInviteLink] + [InviteLinkParser] round-trip it
/// through a link, and the kit's own [InviteCodeField] + [ReferralStatusCard]
/// render the input and the attribution lifecycle.
///
/// Fully offline: pure string assembly plus `shared_preferences` inside the
/// kit — the screen never touches a platform channel directly. Every colour
/// comes from the lab theme — no hardcoded literals.
class ReferralDemoScreen extends StatefulWidget {
  const ReferralDemoScreen({super.key});

  @override
  State<ReferralDemoScreen> createState() => _ReferralDemoScreenState();
}

class _ReferralDemoScreenState extends State<ReferralDemoScreen> {
  final ReferralStore _store = ReferralStore(storageKey: 'lab_referral');
  late Future<_ReferralSnapshot> _snapshot;

  static const _linkBase = 'https://example.com';

  @override
  void initState() {
    super.initState();
    _snapshot = _load();
  }

  Future<_ReferralSnapshot> _load() async {
    final code = await _store.ensureMyCode();
    final status = await _store.status;
    final inviter = await _store.inviterCode;
    final link = buildInviteLink(code, base: _linkBase);
    final parsed = InviteLinkParser.parse(link);
    return _ReferralSnapshot(
      code: code,
      link: link,
      parsedSource: parsed?.source ?? 'invalid',
      status: status,
      inviter: inviter,
    );
  }

  void _refresh() {
    if (!mounted) return;
    setState(() {
      _snapshot = _load();
    });
  }

  Future<void> _simulateInvite() async {
    await _store.recordInviter(InviteCode.generate().value, source: 'demo');
    _refresh();
  }

  Future<void> _markConverted() async {
    await _store.markConverted();
    _refresh();
  }

  Future<void> _claimFieldCode(InviteCode code) async {
    await _store.recordInviter(code.value, source: 'field');
    _refresh();
  }

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    return Scaffold(
      appBar: AppBar(title: const Text('Referral Demo')),
      body: FutureBuilder<_ReferralSnapshot>(
        future: _snapshot,
        builder: (BuildContext context, AsyncSnapshot<_ReferralSnapshot> snap) {
          final data = snap.data;
          if (data == null) {
            return const Center(child: CircularProgressIndicator());
          }
          return ListView(
            padding: const EdgeInsets.all(16),
            children: <Widget>[
              const SmartSectionTitle(
                title: 'Your invite code',
                subtitle: 'Stable per user · owned by ReferralStore',
              ),
              Card(
                child: Padding(
                  padding: const EdgeInsets.all(16),
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: <Widget>[
                      Text(
                        data.code,
                        style: theme.textTheme.headlineSmall?.copyWith(
                          fontWeight: FontWeight.w600,
                          letterSpacing: 8,
                        ),
                      ),
                      const SizedBox(height: 8),
                      Text(
                        data.link,
                        maxLines: 1,
                        overflow: TextOverflow.ellipsis,
                        style: theme.textTheme.bodySmall?.copyWith(
                          color: theme.colorScheme.onSurfaceVariant,
                        ),
                      ),
                    ],
                  ),
                ),
              ),
              const SizedBox(height: 24),
              const SmartSectionTitle(
                title: 'Round trip',
                subtitle: 'Parsed back from the link',
              ),
              Row(
                children: <Widget>[
                  SmartBadge(data.parsedSource),
                  const SizedBox(width: 8),
                  Expanded(
                    child: Text(
                      'link → ${data.parsedSource} → ${data.code}',
                      maxLines: 1,
                      overflow: TextOverflow.ellipsis,
                      style: theme.textTheme.bodyMedium,
                    ),
                  ),
                ],
              ),
              const SizedBox(height: 24),
              const SmartSectionTitle(
                title: 'Have a code?',
                subtitle: 'Checksum-validated · submit claims it',
              ),
              InviteCodeField(onSubmit: _claimFieldCode),
              const SizedBox(height: 24),
              const SmartSectionTitle(
                title: 'Attribution',
                subtitle: 'Lifecycle in the store',
              ),
              ReferralStatusCard(
                status: data.status,
                inviterCode: data.inviter,
              ),
              const SizedBox(height: 16),
              Row(
                children: <Widget>[
                  Expanded(
                    child: FilledButton.tonal(
                      onPressed: _simulateInvite,
                      child: const Text('Simulate invite'),
                    ),
                  ),
                  const SizedBox(width: 12),
                  Expanded(
                    child: FilledButton(
                      onPressed: _markConverted,
                      child: const Text('Mark converted'),
                    ),
                  ),
                ],
              ),
            ],
          );
        },
      ),
    );
  }
}

/// One consistent read of the store plus the link round-trip.
class _ReferralSnapshot {
  const _ReferralSnapshot({
    required this.code,
    required this.link,
    required this.parsedSource,
    required this.status,
    this.inviter,
  });

  final String code;
  final String link;
  final String parsedSource;
  final ReferralStatus status;
  final String? inviter;
}
