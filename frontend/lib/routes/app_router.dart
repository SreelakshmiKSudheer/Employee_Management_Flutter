import 'package:flutter/material.dart';
import '../features/auth/presentation/pages/login_page.dart';
import '../features/employee/presentation/pages/employee_list_page.dart';
import '../features/department/presentation/pages/department_list_page.dart';

class AppRouter {
  static const String login = '/login';
  static const String employees = '/employees';
  static const String departments = '/departments';

  static Route<dynamic> generateRoute(RouteSettings settings) {
    switch (settings.name) {
      case login:
        return MaterialPageRoute(builder: (_) => const LoginPage());
      case employees:
        return MaterialPageRoute(builder: (_) => const EmployeeListPage());
      case departments:
        return MaterialPageRoute(builder: (_) => const DepartmentListPage());
      default:
        return MaterialPageRoute(
          builder: (_) => Scaffold(
            appBar: AppBar(title: const Text('Unknown Route')),
            body: Center(
              child: Text('No route defined for ${settings.name}'),
            ),
          ),
        );
    }
  }

  static void navigateTo(BuildContext context, String routeName) {
    Navigator.pushNamed(context, routeName);
  }

  static void navigateReplaceTo(BuildContext context, String routeName) {
    Navigator.pushReplacementNamed(context, routeName);
  }
}
