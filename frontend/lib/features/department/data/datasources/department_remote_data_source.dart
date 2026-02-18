// Department remote data source
abstract class DepartmentRemoteDataSource {
  Future<List<Map<String, dynamic>>> getDepartments();
  Future<Map<String, dynamic>> getDepartment(String id);
  Future<Map<String, dynamic>> createDepartment(Map<String, dynamic> data);
  Future<Map<String, dynamic>> updateDepartment(String id, Map<String, dynamic> data);
  Future<void> deleteDepartment(String id);
}
