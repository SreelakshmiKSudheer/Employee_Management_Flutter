// Department entity
class DepartmentEntity {
  final String id;
  final String name;
  final String? description;
  final String? managerId;

  DepartmentEntity({
    required this.id,
    required this.name,
    this.description,
    this.managerId,
  });
}
