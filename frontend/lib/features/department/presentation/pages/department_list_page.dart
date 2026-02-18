import 'package:flutter/material.dart';

class DepartmentListPage extends StatefulWidget {
  const DepartmentListPage({Key? key}) : super(key: key);

  @override
  State<DepartmentListPage> createState() => _DepartmentListPageState();
}

class _DepartmentListPageState extends State<DepartmentListPage> {
  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Departments')),
      body: ListView.builder(
        itemCount: 0,
        itemBuilder: (context, index) {
          return ListTile(
            title: Text('Department $index'),
          );
        },
      ),
      floatingActionButton: FloatingActionButton(
        onPressed: () {
          // Navigate to create department page
        },
        child: const Icon(Icons.add),
      ),
    );
  }
}
