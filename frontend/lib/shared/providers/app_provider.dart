import 'package:flutter_riverpod/flutter_riverpod.dart';

// Global app state provider
final appStateProvider = StateProvider<bool>((ref) => false);

// Global loading provider
final loadingProvider = StateProvider<bool>((ref) => false);
