import 'package:flutter_riverpod/flutter_riverpod.dart';

// Department list provider
final departmentListProvider = FutureProvider<List<dynamic>>((ref) async {
  // TODO: Fetch departments from repository
  return [];
});
