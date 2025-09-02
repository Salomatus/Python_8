from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from catalogs.models import Course, Lesson
from users.models import User


class CatalogTest(APITestCase):
    def setUp(self):
        self.user = User.objects.create(email="admin@example.com")
        self.course = Course.objects.create(title="", description="")
        self.lesson = Lesson.objects.create(title="", description="", owner=self.user)
        self.client.force_authenticate(self.user)

    def test_course_retrieve(self):
        url = reverse("catalogs:course-detail", args=(self.course.pk,))
        response = self.client.get(url)
        data = response.json()
        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK,
        )
        self.assertEqual(
            data.get("title"),
            self.course.title,
        )

    def test_course_create(self):
        url = reverse("catalogs:course-list")
        data = {
            "title": "",
        }

        response = self.client.post(url, data)
        self.assertEqual(
            response.status_code,
            status.HTTP_201_CREATED,
        )

        self.assertEqual(Course.objects.all().count(), 1)

    def test_course_update(self):
        url = reverse("catalogs:course-detail", args=(self.course.pk,))
        data = {
            "title": "",
        }
        response = self.client.patch(url, data)
        data = response.json()
        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK,
        )
        self.assertEqual(data.get("title"), "")

    def test_course_delete(self):
        url = reverse("catalogs: course-detail", args=(self.lesson.pk,))
        response = self.client.delete(url)
        self.assertEqual(
            response.status_code,
            status.HTTP_204_NO_CONTENT,
        )
        self.assertEqual(Course.objects.all().count(), 0)

    def test_course_list(self):
        url = reverse("catalogs:course-list", args=(self.course.pk,))
        response = self.client.get(url)
        print(response.json())
        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK,
        )
