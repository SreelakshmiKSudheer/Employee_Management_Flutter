// Auth entity
class AuthEntity {
  final String id;
  final String username;
  final String email;
  final bool isActive;

  AuthEntity({
    required this.id,
    required this.username,
    required this.email,
    required this.isActive,
  });
}
