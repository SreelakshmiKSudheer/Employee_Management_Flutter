// App constants
class AppConstants {
  static const String appName = 'Employee Management';
  static const String apiBaseUrl = 'http://localhost:8000/api/v1';
  
  // Network timeouts
  static const int connectTimeout = 30000; // 30 seconds
  static const int receiveTimeout = 30000; // 30 seconds
  
  // API endpoints
  static const String loginEndpoint = '/auth/login';
  static const String logoutEndpoint = '/auth/logout';
  static const String employeesEndpoint = '/employees';
  static const String departmentsEndpoint = '/departments';
  
  // Storage keys
  static const String tokenKey = 'access_token';
  static const String userKey = 'user';
}
