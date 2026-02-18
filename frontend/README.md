# Employee Management - Flutter Frontend

A Flutter-based frontend for the Employee Management System using Clean Architecture pattern.

## Features

- User Authentication (Login/Logout)
- Employee Management (CRUD)
- Department Management (CRUD)
- Responsive UI
- State Management with Riverpod
- Clean Architecture Pattern
- Error Handling
- Network requests with Dio

## Project Structure

```
lib/
├── main.dart                    # App entry point
├── core/                        # Core functionality
│   ├── constants/              # App constants
│   ├── theme/                  # App theme and styling
│   ├── network/                # API client and interceptors
│   ├── error/                  # Exceptions and failures
│   └── utils/                  # Utility functions
├── features/                   # Feature modules
│   ├── auth/                   # Authentication feature
│   │   ├── data/              # Data layer (models, datasources, repos)
│   │   ├── domain/            # Domain layer (entities, repos, usecases)
│   │   └── presentation/      # Presentation layer (pages, widgets, providers)
│   ├── employee/              # Employee feature
│   └── department/            # Department feature
├── shared/                     # Shared components
│   ├── widgets/               # Reusable widgets
│   └── providers/             # Shared providers
└── routes/                     # App routing
```

## Getting Started

### Prerequisites

- Flutter SDK 3.0.0 or higher
- Dart 3.0.0 or higher
- Android Studio or Xcode (for running on physical/virtual devices)

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd frontend
```

2. Get dependencies:
```bash
flutter pub get
```

3. Run code generation (if needed):
```bash
flutter pub run build_runner build
```

4. Run the app:
```bash
flutter run
```

## Architecture

The project follows **Clean Architecture** with three main layers:

### Data Layer
- **Models**: JSON serializable data models
- **DataSources**: Remote data sources (API calls)
- **Repositories**: Implementation of domain repositories

### Domain Layer
- **Entities**: Core business objects
- **Repositories**: Abstract repository interfaces
- **UseCases**: Business logic operations

### Presentation Layer
- **Pages**: Full page screens
- **Widgets**: Reusable UI components
- **Providers**: State management with Riverpod

## API Configuration

Update the API base URL in [lib/core/constants/app_constants.dart](lib/core/constants/app_constants.dart):

```dart
static const String apiBaseUrl = 'http://localhost:8000/api/v1';
```

## State Management

The app uses **Riverpod** for state management:

- **StateProvider**: Simple state
- **FutureProvider**: Async operations
- **ChangeNotifierProvider**: Complex state (if needed)

## Running Tests

```bash
flutter test
```

## Building for Production

### Android
```bash
flutter build apk --release
```

### iOS
```bash
flutter build ios --release
```

## Troubleshooting

### Build crashes on older devices
- Update minimum Android/iOS version in `pubspec.yaml`

### API connection issues
- Check backend is running on correct URL
- Verify network connectivity
- Check firewall settings

### State management issues
- Ensure providers are properly defined
- Use Consumer widgets to listen to providers
- Check provider dependencies

## Dependencies

- **flutter_riverpod**: State management
- **dio**: HTTP client for API calls
- **shared_preferences**: Local data storage
- **intl**: Internationalization and date formatting
- **google_fonts**: Custom fonts

## Project Deliverables

- ✅ Authentication UI
- ✅ Employee list and management screens
- ✅ Department management screens
- ✅ Clean architecture structure
- ✅ State management with Riverpod
- ✅ Error handling and validation
- ✅ Responsive design

## License

This project is licensed under the MIT License.
