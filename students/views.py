
from functools import wraps

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.http import HttpResponseForbidden

from .models import StudentProfile
from .forms import StudentProfileForm


def is_admin(user):
    return user.is_authenticated and (
        user.is_superuser or getattr(user, 'role', '') == 'ADMIN'
    )


def admin_required(view_func):
    @login_required
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not is_admin(request.user):
            return HttpResponseForbidden(
                "You are not authorized to access this page."
            )

        return view_func(request, *args, **kwargs)

    return wrapper


@admin_required
def student_list(request):
    search_query = request.GET.get('q', '').strip()

    students = StudentProfile.objects.select_related('user').all()

    if search_query:
        students = students.filter(
            Q(user__username__icontains=search_query) |
            Q(user__first_name__icontains=search_query) |
            Q(user__last_name__icontains=search_query) |
            Q(student_number__icontains=search_query) |
            Q(course__icontains=search_query)
        )

    students = students.order_by(
        'user__last_name',
        'user__first_name'
    )

    return render(request, 'students/student_list.html', {
        'students': students,
        'search_query': search_query,
    })


@admin_required
def student_detail(request, student_id):
    student = get_object_or_404(
        StudentProfile.objects.select_related('user'),
        id=student_id
    )

    return render(request, 'students/student_detail.html', {
        'student': student
    })


@admin_required
def student_update(request, student_id):
    student = get_object_or_404(StudentProfile, id=student_id)

    if request.method == 'POST':
        form = StudentProfileForm(
            request.POST,
            instance=student
        )

        if form.is_valid():
            form.save()
            messages.success(
                request,
                'Student record updated successfully.'
            )
            return redirect('student_list')
    else:
        form = StudentProfileForm(instance=student)

    return render(request, 'students/student_form.html', {
        'form': form,
        'student': student,
        'page_title': 'Edit Student Record',
        'button_text': 'Save Changes',
    })


@admin_required
def student_delete(request, student_id):
    student = get_object_or_404(
        StudentProfile.objects.select_related('user'),
        id=student_id
    )

    if request.method == 'POST':
        student.delete()

        messages.success(
            request,
            'Student profile deleted. The login account was not deleted.'
        )

        return redirect('student_list')

    return render(request, 'students/student_confirm_delete.html', {
        'student': student
    })
