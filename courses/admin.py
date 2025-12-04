from django.contrib import admin
from .models import Course, CourseApplication


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "teacher", "seats", "created_at")
    search_fields = ("title", "teacher__username")


@admin.register(CourseApplication)
class CourseApplicationAdmin(admin.ModelAdmin):
    list_display = ("id", "student", "course", "status", "applied_at")
    list_filter = ("status",)
