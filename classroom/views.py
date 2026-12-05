from django.shortcuts import render


def student_list(request):

    students = [
        {'name': 'Anu', 'grade': 'A', 'passed': True},
        {'name': 'Rahul', 'grade': 'B', 'passed': True},
        {'name': 'Meera', 'grade': 'D', 'passed': False},
        {'name': 'Arun', 'grade': 'A', 'passed': True}
    ]

    return render(request, 'classroom/students.html', {
        'students': students
    })