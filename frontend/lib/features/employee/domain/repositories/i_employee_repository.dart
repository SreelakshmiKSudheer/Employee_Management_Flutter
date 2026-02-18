// Employee domain repository
import '../entities/employee_entity.dart';

abstract class IEmployeeRepository {
  Future<List<EmployeeEntity>> getEmployees();
  Future<EmployeeEntity> getEmployee(String id);
  Future<EmployeeEntity> createEmployee(EmployeeEntity employee);
  Future<EmployeeEntity> updateEmployee(String id, EmployeeEntity employee);
  Future<void> deleteEmployee(String id);
}
