import 'package:flutter_riverpod/flutter_riverpod.dart';

// Employee list provider
final employeeListProvider = FutureProvider<List<dynamic>>((ref) async {
  // TODO: Fetch employees from repository
  return [];
});
