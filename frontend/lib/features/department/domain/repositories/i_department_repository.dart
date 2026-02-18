// Department domain repository
import '../entities/department_entity.dart';

abstract class IDepartmentRepository {
  Future<List<DepartmentEntity>> getDepartments();
  Future<DepartmentEntity> getDepartment(String id);
  Future<DepartmentEntity> createDepartment(DepartmentEntity department);
  Future<DepartmentEntity> updateDepartment(String id, DepartmentEntity department);
  Future<void> deleteDepartment(String id);
}
