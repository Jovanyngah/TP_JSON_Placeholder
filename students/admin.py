from django.contrib import admin
from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "date_of_birth", "sexe")
    search_fields = ("name",)
    list_filter = ("sexe",)
