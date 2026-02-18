// Auth domain repository
import '../entities/auth_entity.dart';

abstract class IAuthRepository {
  Future<AuthEntity> login(String username, String password);
  Future<void> logout();
  Future<bool> isLoggedIn();
}
