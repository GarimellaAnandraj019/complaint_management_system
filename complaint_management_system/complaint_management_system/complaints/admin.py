from django.contrib import admin
from .models import Complaint

@admin.register(Complaint)
class ComplaintAdmin(admin.ModelAdmin):
    list_display = ("id", "subject", "user", "category", "status", "created_at")
    list_filter = ("status", "category", "created_at")
    search_fields = ("subject", "description", "user__username")
    list_editable = ("status",)
    readonly_fields = ("user", "created_at", "updated_at")
    fields = ("user", "subject", "category", "description", "status", "admin_response", "created_at", "updated_at")
