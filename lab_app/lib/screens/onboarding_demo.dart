import 'package:flutter/material.dart'; // ignore: deprecated_member_use
import 'package:smart_core/smart_core.dart';

/// smart_onboarding_kit demo: a full-screen walkthrough with the live
/// EN/বাংলা toggle. The "Get Started"/"Skip" actions are rendered but not
/// exercised by the offline smoke test.
class OnboardingDemoScreen extends StatelessWidget {
  const OnboardingDemoScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Onboarding')),
      body: SmartOnboardingFlow(
        appVersion: '1.0.0',
        slides: const <OnboardingSlide>[
          OnboardingSlide(
            icon: Icons.explore_rounded,
            titleEn: 'Discover the kits',
            bodyEn: 'Every Tier-1 kit of the Smart Kits family, wired '
                'together behind a single umbrella import.',
            titleBn: 'কিটগুলো দেখুন',
            bodyBn: 'স্মার্ট কিট পরিবারের প্রতিটি টিয়ার-১ কিট একটি '
                'ইমপোর্টের পেছনে যুক্ত।',
          ),
          OnboardingSlide(
            icon: Icons.offline_bolt_rounded,
            titleEn: 'Works offline',
            bodyEn: 'Demos run fully offline — no network calls, no platform '
                'channels, just local widgets.',
            titleBn: 'অফলাইনে চলে',
            bodyBn: 'সব ডেমো সম্পূর্ণ অফলাইনে চলে — কোনো নেটওয়ার্ক নয়, '
                'শুধু লোকাল উইজেট।',
          ),
          OnboardingSlide(
            icon: Icons.flag_rounded,
            titleEn: 'Ready to build',
            bodyEn: 'Copy a demo screen into your app and ship it in minutes.',
            titleBn: 'তৈরি থাকুন',
            bodyBn: 'একটি ডেমো স্ক্রিন কপি করে মিনিটের মধ্যে অ্যাপ ছাড়ুন।',
          ),
        ],
        onCompleted: (_) {
          ScaffoldMessenger.of(context).showSnackBar(
            const SnackBar(content: Text('Onboarding complete!')),
          );
        },
      ),
    );
  }
}
