#include <iostream>
#include <string>
using namespace std;

// Structure for Student Record
struct Student {
    string name;
    int id;
    float grades[5];
    float gpa;
    bool registered;
};

// Function to calculate GPA
float calculateGPA(float grades[], int size) {
    float total = 0;

    for (int i = 0; i < size; i++) {
        total += grades[i];
    }

    return total / size;
}

int main() {
    Student s;

    // Create Student Record
    cout << "Enter Student Name: ";
    getline(cin, s.name);

    cout << "Enter Student ID: ";
    cin >> s.id;

    cout << "Enter Grades for 5 Courses:" << endl;
    for (int i = 0; i < 5; i++) {
        cout << "Course " << i + 1 << ": ";
        cin >> s.grades[i];
    }

    // Calculate GPA
    s.gpa = calculateGPA(s.grades, 5);

    // Registration Status
    if (s.gpa >= 50)
        s.registered = true;
    else
        s.registered = false;

    // Display Results
    cout << "\n----- STUDENT RECORD -----" << endl;
    cout << "Name: " << s.name << endl;
    cout << "ID: " << s.id << endl;

    cout << "Grades: ";
    for (int i = 0; i < 5; i++) {
        cout << s.grades[i] << " ";
    }

    cout << "\nGPA: " << s.gpa << endl;

    if (s.registered)
        cout << "Registration Status: Registered" << endl;
    else
        cout << "Registration Status: Not Registered" << endl;

    return 0;
}