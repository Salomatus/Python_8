from rest_framework import serializers
from rest_framework.fields import SerializerMethodField
from rest_framework.serializers import ModelSerializer

from .models import Course, Lesson, Subscription
from .validators import validate_links


class LessonSerializer(serializers.ModelSerializer):
    video_url = serializers.CharField(validators=[validate_links])

    class Meta:
        model = Lesson
        fields = ["id", "title", "picture", "course", "owner", "video_url"]


class CourseSerializer(serializers.ModelSerializer):
    count_of_lessons = serializers.SerializerMethodField()
    info_lessons = LessonSerializer(source="lesson_set", many=True, read_only=True)
    is_subscribed = serializers.SerializerMethodField()
    name = serializers.CharField(validators=[validate_links])

    def get_count_of_lessons(self, obj):
        return obj.lesson_set.count()

    def get_info_lessons(self, obj):
        lessons = obj.lesson_set.all()
        return LessonSerializer(lessons, many=True).data

    def get_is_subscribed(self, obj):
        user = self.context.get("request").user
        if not user.is_authenticated:  # Если пользователь не авторизован
            return False
        return Subscription.objects.filter(user=user, course=obj).exists()

    class Meta:
        model = Course
        fields = (
            "title",
            "description",
            "preview",
            "owner",
            "count_of_lessons",
            "info_lessons",
            "is_subscribed",
            "id",
            "price",
        )


class CourseDetailSerializer(ModelSerializer):
    count_catalog_with_same = SerializerMethodField()

    def get_count_catalog_with_same(self, course):
        return Course.objects.filter(lesson=course.lesson).count()

    lessons = LessonSerializer(many=True, read_only=True, source="lesson_set")
    subscription = SerializerMethodField()

    def get_subscription(self, course):
        user = self.context["request"].user
        return (
            Subscription.objects.all().filter(user=user).filter(course=course).exists()
        )

    class Meta:
        model = Course
        fields = ("title", "description", "count_catalog_with_same","lessons", "subscription","id","price",)


class SubscriptionSerializer(ModelSerializer):
    class Meta:
        model = Subscription
        fields = ("status_of_subscription",)
