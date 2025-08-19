# Student Management System

A comprehensive Python-based student management system with a console-based interface for managing student profiles, grades, and academic records.

## Features

### 🎓 Core Functionality

- **Add Students**: Add new students with complete profile information
- **Display Students**: View all students or select specific columns to display
- **Remove Students**: Delete student profiles using various search criteria
- **Edit Students**: Modify existing student information
- **Search Students**: Search through student profiles using any field
- **Best Scores**: Find top performers in specific subjects and overall averages

### 📊 Student Information

Each student profile includes:

- **Personal Info**: Name, Family, Age, Gender
- **Academic Info**: Student Code, Class, Status (Active/Deactive)
- **Contact Info**: National Code, Phone Number
- **Grades**: PHP, Python, Java scores (0-100)
- **Additional**: Description field for notes

### 🔍 Search & Filter Options

- Search by Code, National Code, Student Code, or Phone Number
- Display all columns or select specific ones
- Find best scores in individual subjects (PHP, Python, Java)
- Calculate and display top average scores

## Installation & Usage

### Prerequisites

- Python 3.x
- No additional dependencies required (uses only built-in modules)

### Running the Application

```bash
python studentproject.py
```

### How to Use

1. Run the program
2. Select from the main menu options (1-7 or A-Q)
3. Follow the on-screen prompts for each operation
4. Use "Q" or "7" to quit the application

## Menu Options

| Option | Description      |
| ------ | ---------------- |
| 1 / A  | Add new student  |
| 2 / D  | Display students |
| 3 / R  | Remove student   |
| 4 / E  | Edit student     |
| 5 / S  | Search students  |
| 6 / B  | Best scores      |
| 7 / Q  | Quit             |

## Data Structure

Students are stored as lists with the following structure:

```python
[code, name, family, age, gender, national_code, student_code, phone, class, status, php_score, python_score, java_score, description]
```

### Sample Data

The system comes pre-loaded with 10 sample students for testing purposes.

## Features in Detail

### Add Student

- Generates unique random student codes
- Validates all input data
- Prevents duplicate entries (national code, student code, phone)
- Age validation (18-120 years)
- Score validation (0-100 range)

### Display Students

- Option to display all columns or select specific ones
- Formatted output with clear separation
- Row numbering for easy reference

### Remove Students

- Search by multiple criteria
- Confirmation before deletion
- Clear display of student to be removed

### Edit Students

- Comprehensive editing of all student fields
- Validation of new data
- Duplicate checking for unique fields

### Search Functionality

- Search across all student fields
- Case-insensitive search
- Multiple results display

### Best Scores

- Find top performers in individual subjects
- Calculate overall average scores
- Display student names with scores

## Error Handling

The system includes comprehensive error handling:

- Input validation for all fields
- Duplicate entry prevention
- Clear error messages
- Graceful handling of invalid inputs

## Technical Details

### Built-in Modules Used

- `os`: For screen clearing (`system("cls")`)
- `random`: For generating unique student codes
- `time`: For display delays (`sleep()`)

### Data Persistence

- Currently stores data in memory (resets on program restart)
- Easy to extend for file-based or database storage

## Future Enhancements

Potential improvements for the system:

- File-based data persistence
- Database integration
- GUI interface
- Export functionality (CSV, Excel)
- Advanced reporting features
- User authentication
- Backup and restore functionality

## Contributing

Feel free to contribute to this project by:

- Reporting bugs
- Suggesting new features
- Improving code quality
- Adding documentation

## License

This project is open source and available under the MIT License.

---

**Note**: This is a console-based application designed for educational purposes and demonstrates Python programming concepts including data structures, user input handling, and basic CRUD operations.
