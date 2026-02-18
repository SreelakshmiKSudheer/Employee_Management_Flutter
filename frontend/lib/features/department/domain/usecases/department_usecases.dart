// Department use cases
import '../entities/department_entity.dart';
import '../repositories/i_department_repository.dart';

class GetDepartmentsUseCase {
  final IDepartmentRepository repository;

  GetDepartmentsUseCase({required this.repository});

  Future<List<DepartmentEntity>> call() {
    return repository.getDepartments();
  }
}

class GetDepartmentUseCase {
  final IDepartmentRepository repository;

  GetDepartmentUseCase({required this.repository});

  Future<DepartmentEntity> call(String id) {
    return repository.getDepartment(id);
  }
}

class CreateDepartmentUseCase {
  final IDepartmentRepository repository;

  CreateDepartmentUseCase({required this.repository});

  Future<DepartmentEntity> call(DepartmentEntity department) {
    return repository.createDepartment(department);
  }
}

class UpdateDepartmentUseCase {
  final IDepartmentRepository repository;

  UpdateDepartmentUseCase({required this.repository});

  Future<DepartmentEntity> call(String id, DepartmentEntity department) {
    return repository.updateDepartment(id, department);
  }
}

class DeleteDepartmentUseCase {
  final IDepartmentRepository repository;

  DeleteDepartmentUseCase({required this.repository});

  Future<void> call(String id) {
    return repository.deleteDepartment(id);
  }
}
