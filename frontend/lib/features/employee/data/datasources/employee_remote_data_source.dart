// Employee remote data source
abstract class EmployeeRemoteDataSource {
  Future<List<Map<String, dynamic>>> getEmployees();
  Future<Map<String, dynamic>> getEmployee(String id);
  Future<Map<String, dynamic>> createEmployee(Map<String, dynamic> data);
  Future<Map<String, dynamic>> updateEmployee(String id, Map<String, dynamic> data);
  Future<void> deleteEmployee(String id);
}
