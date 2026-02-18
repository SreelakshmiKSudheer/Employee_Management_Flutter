// Department model
class DepartmentModel {
  final String id;
  final String name;
  final String? description;
  final String? managerId;

  DepartmentModel({
    required this.id,
    required this.name,
    this.description,
    this.managerId,
  });

  factory DepartmentModel.fromJson(Map<String, dynamic> json) {
    return DepartmentModel(
      id: json['id'] ?? '',
      name: json['name'] ?? '',
      description: json['description'],
      managerId: json['manager_id'],
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'id': id,
      'name': name,
      'description': description,
      'manager_id': managerId,
    };
  }
}
