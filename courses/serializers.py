from rest_framework import serializers
from .models import Course, CourseApplication
from accounts.models import User


class CourseSerializer(serializers.ModelSerializer):
    teacher = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Course
        fields = ("id", "title", "description", "seats", "teacher", "created_at")


class CourseCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = ("title", "description", "seats")


class CourseApplicationSerializer(serializers.ModelSerializer):
    student = serializers.StringRelatedField(read_only=True)
    course = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = CourseApplication
        fields = ("id", "student", "course", "status", "applied_at")


class ApplyCourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = CourseApplication
        fields = []
