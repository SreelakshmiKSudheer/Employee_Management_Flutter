// Employee entity
class EmployeeEntity {
  final String id;
  final String firstName;
  final String lastName;
  final String email;
  final String? phone;
  final String departmentId;
  final String position;
  final DateTime hireDate;
  final double salary;
  final String status;

  EmployeeEntity({
    required this.id,
    required this.firstName,
    required this.lastName,
    required this.email,
    this.phone,
    required this.departmentId,
    required this.position,
    required this.hireDate,
    required this.salary,
    required this.status,
  });
}
