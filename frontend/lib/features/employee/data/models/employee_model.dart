// Employee model
class EmployeeModel {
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

  EmployeeModel({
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

  factory EmployeeModel.fromJson(Map<String, dynamic> json) {
    return EmployeeModel(
      id: json['id'] ?? '',
      firstName: json['first_name'] ?? '',
      lastName: json['last_name'] ?? '',
      email: json['email'] ?? '',
      phone: json['phone'],
      departmentId: json['department_id'] ?? '',
      position: json['position'] ?? '',
      hireDate: DateTime.parse(json['hire_date'] ?? DateTime.now().toString()),
      salary: (json['salary'] ?? 0).toDouble(),
      status: json['status'] ?? 'active',
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'id': id,
      'first_name': firstName,
      'last_name': lastName,
      'email': email,
      'phone': phone,
      'department_id': departmentId,
      'position': position,
      'hire_date': hireDate.toIso8601String(),
      'salary': salary,
      'status': status,
    };
  }
}
