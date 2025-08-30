from django.urls import path
from rest_framework.routers import DefaultRouter

from catalogs.apps import CatalogsConfig
from catalogs.views import (CourseViewSet, LessonCreateApiView,
                            LessonDestroyApiView, LessonListApiView,
                            LessonRetrieveApiView, LessonUpdateApiView,
                            SubscriptionAPIView)


app_name = CatalogsConfig.name


router = DefaultRouter()
router.register("course", CourseViewSet, basename="course")

urlpatterns = [
    path("lessons/", LessonListApiView.as_view(), name="lessons_list"),
    path("lessons/<int:pk>/", LessonRetrieveApiView.as_view(), name="lessons_retrieve"),
    path("lessons/create/", LessonCreateApiView.as_view(), name="lessons_create"),
    path(
        "lessons/<int:pk>/delete/",
        LessonDestroyApiView.as_view(),
        name="lessons_delete",
    ),
    path(
        "lessons/<int:pk>/update/", LessonUpdateApiView.as_view(), name="lessons_update"
    ),
    path("subscribe/", SubscriptionAPIView.as_view(), name="subscribe"),
]+ router.urls