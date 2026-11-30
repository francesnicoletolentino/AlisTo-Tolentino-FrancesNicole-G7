
from django.contrib import admin
from .models import SOSAlert


@admin.register(SOSAlert)
class SOSAlertAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'created_by',
        'status',
        'created_at',
    )

    list_filter = ('status', 'created_at')

    search_fields = (
        'created_by__username',
        'description',
        'location',
    )

    readonly_fields = ('created_at', 'updated_at')
