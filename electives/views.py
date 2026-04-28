from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from .models import Course, Question, Student
from .forms import TestForm
from .utils import calculate_final_score, check_eligibility


def course_list(request):
    courses = Course.objects.all()
    return render(request, 'electives/course_list.html', {'courses': courses})


def course_detail(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    return render(request, 'electives/course_detail.html', {'course': course})


def take_test(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    questions = Question.objects.filter(course=course)

    if request.method == "POST":
        form = TestForm(questions, request.POST)
        if form.is_valid():
            score = 0
            for q in questions:
                if form.cleaned_data[f"q_{q.id}"] == q.answer:
                    score += 1

            student = Student.objects.first()
            final_score = calculate_final_score(score, student.cgpa)
            eligible = check_eligibility(final_score, course.difficulty)

            return JsonResponse({
                'score': score,
                'final_score': final_score,
                'eligible': eligible
            })

    else:
        form = TestForm(questions)

    return render(request, 'electives/test_page.html', {'form': form, 'course': course})