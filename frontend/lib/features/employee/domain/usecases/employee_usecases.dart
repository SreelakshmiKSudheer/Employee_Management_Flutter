// Employee use cases
import '../entities/employee_entity.dart';
import '../repositories/i_employee_repository.dart';

class GetEmployeesUseCase {
  final IEmployeeRepository repository;

  GetEmployeesUseCase({required this.repository});

  Future<List<EmployeeEntity>> call() {
    return repository.getEmployees();
  }
}

class GetEmployeeUseCase {
  final IEmployeeRepository repository;

  GetEmployeeUseCase({required this.repository});

  Future<EmployeeEntity> call(String id) {
    return repository.getEmployee(id);
  }
}

class CreateEmployeeUseCase {
  final IEmployeeRepository repository;

  CreateEmployeeUseCase({required this.repository});

  Future<EmployeeEntity> call(EmployeeEntity employee) {
    return repository.createEmployee(employee);
  }
}

class UpdateEmployeeUseCase {
  final IEmployeeRepository repository;

  UpdateEmployeeUseCase({required this.repository});

  Future<EmployeeEntity> call(String id, EmployeeEntity employee) {
    return repository.updateEmployee(id, employee);
  }
}

class DeleteEmployeeUseCase {
  final IEmployeeRepository repository;

  DeleteEmployeeUseCase({required this.repository});

  Future<void> call(String id) {
    return repository.deleteEmployee(id);
  }
}
