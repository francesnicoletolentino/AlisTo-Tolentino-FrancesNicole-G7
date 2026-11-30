
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.shortcuts import render, redirect, get_object_or_404

from students.models import StudentProfile
from .forms import SOSAlertForm
from .models import SOSAlert


@login_required
def create_alert(request):
    if request.user.role != 'STUDENT':
        return HttpResponseForbidden(
            'Only students can create SOS alerts.'
        )

    student_profile, created = StudentProfile.objects.get_or_create(
        user=request.user
    )

    if request.method == 'POST':
        form = SOSAlertForm(
            request.POST,
            student_profile=student_profile
        )

        if form.is_valid():
            alert = form.save(commit=False)
            alert.created_by = request.user
            alert.save()

            messages.success(
                request,
                'Your SOS alert has been submitted successfully.'
            )

            return redirect('my_alerts')

    else:
        form = SOSAlertForm(
            student_profile=student_profile
        )

    return render(
        request,
        'alerts/create_alert.html',
        {'form': form}
    )


@login_required
def my_alerts(request):
    if request.user.role != 'STUDENT':
        return HttpResponseForbidden(
            'Only students can access this page.'
        )

    alerts = SOSAlert.objects.filter(
        created_by=request.user
    ).order_by('-created_at')

    return render(
        request,
        'alerts/my_alerts.html',
        {'alerts': alerts}
    )


@login_required
def admin_alerts(request):
    if request.user.role != 'ADMIN':
        return HttpResponseForbidden(
            'Only administrators can access this page.'
        )

    alerts = SOSAlert.objects.select_related(
        'created_by'
    ).order_by('-created_at')

    return render(
        request,
        'alerts/admin_alerts.html',
        {'alerts': alerts}
    )


@login_required
def update_alert_status(request, alert_id):
    if request.user.role != 'ADMIN':
        return HttpResponseForbidden(
            'Only administrators can update SOS alert statuses.'
        )

    if request.method != 'POST':
        return redirect('admin_alerts')

    alert = get_object_or_404(SOSAlert, id=alert_id)
    new_status = request.POST.get('status')

    valid_statuses = [
        status.value for status in SOSAlert.Status
    ]

    if new_status not in valid_statuses:
        messages.error(request, 'Invalid alert status.')
        return redirect('admin_alerts')

    alert.status = new_status
    alert.save(update_fields=['status', 'updated_at'])

    messages.success(
        request,
        f'Alert #{alert.id} status updated to {alert.get_status_display()}.'
    )

    return redirect('admin_alerts')


@login_required
def cancel_alert(request, alert_id):
    if request.user.role != 'STUDENT':
        return HttpResponseForbidden(
            'Only students can cancel their SOS alerts.'
        )

    if request.method != 'POST':
        return redirect('my_alerts')

    alert = get_object_or_404(
        SOSAlert,
        id=alert_id,
        created_by=request.user
    )

    if alert.status != SOSAlert.Status.PENDING:
        messages.error(
            request,
            'Only pending SOS alerts can be cancelled.'
        )
        return redirect('my_alerts')

    alert.status = SOSAlert.Status.CANCELLED
    alert.save(update_fields=['status', 'updated_at'])

    messages.success(
        request,
        f'SOS Alert #{alert.id} has been cancelled.'
    )

    return redirect('my_alerts')
