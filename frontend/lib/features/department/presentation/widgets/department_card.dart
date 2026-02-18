import 'package:flutter/material.dart';

class DepartmentCard extends StatelessWidget {
  final String name;
  final String? description;

  const DepartmentCard({
    Key? key,
    required this.name,
    this.description,
  }) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return Card(
      margin: const EdgeInsets.all(8.0),
      child: ListTile(
        title: Text(name),
        subtitle: description != null ? Text(description!) : null,
      ),
    );
  }
}
