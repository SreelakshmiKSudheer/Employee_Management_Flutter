import 'package:flutter/material.dart';

class EmployeeCard extends StatelessWidget {
  final String name;
  final String email;
  final String position;

  const EmployeeCard({
    Key? key,
    required this.name,
    required this.email,
    required this.position,
  }) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return Card(
      margin: const EdgeInsets.all(8.0),
      child: ListTile(
        title: Text(name),
        subtitle: Text('$position\n$email'),
        isThreeLine: true,
      ),
    );
  }
}
