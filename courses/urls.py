from django.urls import path
from .views import (
    CourseCreateView,
    CourseListView,
    ApplyCourseView,
    CourseApplicationsView,
    UpdateApplicationStatusView
)

urlpatterns = [
    path("create/", CourseCreateView.as_view(), name="course-create"),
    path("all/", CourseListView.as_view(), name="course-list"),

    path("<int:course_id>/apply/", ApplyCourseView.as_view(), name="course-apply"),

    path("<int:course_id>/applications/", CourseApplicationsView.as_view(), name="course-applications"),

    path("applications/<int:pk>/update/", UpdateApplicationStatusView.as_view(), name="application-update"),
]
