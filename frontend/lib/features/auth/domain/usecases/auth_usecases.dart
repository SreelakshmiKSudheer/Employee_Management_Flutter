// Login use case
import '../entities/auth_entity.dart';
import '../repositories/i_auth_repository.dart';

class LoginUseCase {
  final IAuthRepository repository;

  LoginUseCase({required this.repository});

  Future<AuthEntity> call(String username, String password) {
    return repository.login(username, password);
  }
}

// Logout use case
class LogoutUseCase {
  final IAuthRepository repository;

  LogoutUseCase({required this.repository});

  Future<void> call() {
    return repository.logout();
  }
}

// Check login status use case
class CheckLoginStatusUseCase {
  final IAuthRepository repository;

  CheckLoginStatusUseCase({required this.repository});

  Future<bool> call() {
    return repository.isLoggedIn();
  }
}
