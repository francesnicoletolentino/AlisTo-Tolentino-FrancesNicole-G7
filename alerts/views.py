
from functools import wraps

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Q
from django.http import HttpResponseForbidden
from django.views.decorators.http import require_POST

from .models import SOSAlert
from contacts.models import EmergencyContact
from students.models import StudentProfile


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


@login_required
def create_alert(request):
    if request.method == 'POST':
        description = request.POST.get('description', '').strip()
        location = request.POST.get('location', '').strip()
        emergency_contact_id = request.POST.get('emergency_contact')

        if not description:
            messages.error(request, 'Please provide an alert description.')
            return redirect('create_alert')

        emergency_contact = None

        if emergency_contact_id:
            emergency_contact = get_object_or_404(
                EmergencyContact,
                id=emergency_contact_id,
                student__user=request.user
            )

        SOSAlert.objects.create(
            created_by=request.user,
            description=description,
            location=location,
            emergency_contact=emergency_contact
        )

        messages.success(request, 'Your SOS alert has been submitted.')
        return redirect('my_alerts')

    emergency_contacts = EmergencyContact.objects.filter(
        student__user=request.user
    )

    return render(request, 'alerts/create_alert.html', {
        'emergency_contacts': emergency_contacts
    })


@login_required
def my_alerts(request):
    alerts = SOSAlert.objects.filter(
        created_by=request.user
    ).select_related(
        'emergency_contact'
    ).order_by('-created_at')

    return render(request, 'alerts/my_alerts.html', {
        'alerts': alerts
    })


@admin_required
def admin_alerts(request):
    alerts = SOSAlert.objects.select_related(
        'created_by',
        'emergency_contact'
    ).order_by('-created_at')

    return render(request, 'alerts/admin_alerts.html', {
        'alerts': alerts
    })


@admin_required
@require_POST
def update_alert_status(request, alert_id):
    alert = get_object_or_404(SOSAlert, id=alert_id)
    new_status = request.POST.get('status')

    valid_statuses = [
        status for status, label in SOSAlert.Status.choices
    ]

    if new_status in valid_statuses:
        alert.status = new_status
        alert.save()

        messages.success(
            request,
            'SOS alert status updated successfully.'
        )
    else:
        messages.error(request, 'Invalid alert status.')

    return redirect('admin_alerts')


@login_required
@require_POST
def cancel_alert(request, alert_id):
    alert = get_object_or_404(
        SOSAlert,
        id=alert_id,
        created_by=request.user
    )

    if alert.status == SOSAlert.Status.PENDING:
        alert.status = SOSAlert.Status.CANCELLED
        alert.save()

        messages.success(
            request,
            'SOS alert cancelled successfully.'
        )
    else:
        messages.error(
            request,
            'Only pending SOS alerts can be cancelled.'
        )

    return redirect('my_alerts')


@admin_required
def system_reports(request):
    total_students = StudentProfile.objects.count()
    total_contacts = EmergencyContact.objects.count()
    total_alerts = SOSAlert.objects.count()

    alert_status_counts = SOSAlert.objects.values(
        'status'
    ).annotate(
        total=Count('id')
    )

    status_counts = {
        status: 0
        for status, label in SOSAlert.Status.choices
    }

    for item in alert_status_counts:
        status_counts[item['status']] = item['total']

    recent_alerts = SOSAlert.objects.select_related(
        'created_by',
        'emergency_contact'
    ).order_by('-created_at')[:10]

    context = {
        'total_students': total_students,
        'total_contacts': total_contacts,
        'total_alerts': total_alerts,
        'status_counts': status_counts,
        'recent_alerts': recent_alerts,
    }

    return render(request, 'alerts/system_reports.html', context)


@admin_required
def emergency_history(request):
    alerts = SOSAlert.objects.select_related(
        'created_by',
        'emergency_contact'
    ).order_by('-created_at')

    search_query = request.GET.get('q', '').strip()
    selected_status = request.GET.get('status', '').strip()

    if search_query:
        alerts = alerts.filter(
            Q(created_by__username__icontains=search_query) |
            Q(description__icontains=search_query) |
            Q(location__icontains=search_query)
        )

    valid_statuses = [
        status for status, label in SOSAlert.Status.choices
    ]

    if selected_status in valid_statuses:
        alerts = alerts.filter(status=selected_status)
    else:
        selected_status = ''

    context = {
        'alerts': alerts,
        'search_query': search_query,
        'selected_status': selected_status,
        'status_choices': SOSAlert.Status.choices,
    }

    return render(request, 'alerts/emergency_history.html', context)
