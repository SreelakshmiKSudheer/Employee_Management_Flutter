import 'package:flutter_riverpod/flutter_riverpod.dart';

// Auth state provider
final authStateProvider = StateProvider<bool>((ref) => false);

// Auth token provider
final authTokenProvider = StateProvider<String?>((ref) => null);
