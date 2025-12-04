from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .models import Course, CourseApplication
from .serializers import (
    CourseSerializer,
    CourseCreateSerializer,
    CourseApplicationSerializer,
    ApplyCourseSerializer
)
from .permissions import IsTeacher, IsStudent

class CourseCreateView(generics.CreateAPIView):
    serializer_class = CourseCreateSerializer
    permission_classes = [IsAuthenticated, IsTeacher]

    def perform_create(self, serializer):
        serializer.save(teacher=self.request.user)


class CourseListView(generics.ListAPIView):
    queryset = Course.objects.all().order_by("-created_at")
    serializer_class = CourseSerializer
    permission_classes = [IsAuthenticated]


class ApplyCourseView(generics.CreateAPIView):
    serializer_class = ApplyCourseSerializer
    permission_classes = [IsAuthenticated, IsStudent]

    def perform_create(self, serializer):
        CourseApplication.objects.create(
            student=self.request.user,
            course=Course.objects.get(id=self.kwargs['course_id'])
        )


class CourseApplicationsView(generics.ListAPIView):
    serializer_class = CourseApplicationSerializer
    permission_classes = [IsAuthenticated, IsTeacher]

    def get_queryset(self):
        course_id = self.kwargs['course_id']
        return CourseApplication.objects.filter(course__id=course_id, course__teacher=self.request.user)
    

class UpdateApplicationStatusView(generics.UpdateAPIView):
    serializer_class = CourseApplicationSerializer
    permission_classes = [IsAuthenticated, IsTeacher]
    queryset = CourseApplication.objects.all()

    def patch(self, request, *args, **kwargs):
        application = self.get_object()

        if application.course.teacher != request.user:
            return Response({"detail": "Not allowed"}, status=403)

        status_value = request.data.get("status")

        if status_value not in ["approved", "rejected"]:
            return Response({"detail": "Invalid status"}, status=400)

        application.status = status_value
        application.save()

        return Response({"detail": f"Application {status_value}"})
