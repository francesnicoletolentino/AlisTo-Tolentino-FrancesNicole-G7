
from django.urls import path
from . import views

urlpatterns = [
    path('create/', views.create_alert, name='create_alert'),
    path('my-alerts/', views.my_alerts, name='my_alerts'),

    path(
        'my-alerts/<int:alert_id>/cancel/',
        views.cancel_alert,
        name='cancel_alert'
    ),

    path('admin-alerts/', views.admin_alerts, name='admin_alerts'),

    path(
        'admin-alerts/<int:alert_id>/update/',
        views.update_alert_status,
        name='update_alert_status'
    ),

    path(
        'system-reports/',
        views.system_reports,
        name='system_reports'
    ),
    
    path(
    'emergency-history/',
    views.emergency_history,
    name='emergency_history'
    ),
]
