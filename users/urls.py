from django.urls import include, path
from rest_framework.permissions import AllowAny
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import (TokenObtainPairView,
                                            TokenRefreshView)

from users.views import (PaymentCreateAPIView, UserCreateAPIView,
                         UserDestroyAPIView, UserListAPIView,
                         UserRetrieveAPIView, UserUpdateAPIView)

from .apps import UsersConfig
from .views import PaymentViewSet

app_name = UsersConfig.name


router = DefaultRouter()
router.register(r"payment", PaymentViewSet, basename="payment")


urlpatterns = [
    path("", include(router.urls)),
    path("register/", UserCreateAPIView.as_view(), name="register"),
    path(
        "login/",
        TokenObtainPairView.as_view(permission_classes=(AllowAny,)),
        name="login",
    ),
    path(
        "token/refresh/",
        TokenRefreshView.as_view(permission_classes=(AllowAny,)),
        name="token_refresh",
    ),
    path("list/", UserListAPIView.as_view(), name="users_list"),
    path("view/<int:pk>/", UserRetrieveAPIView.as_view(), name="users_detail"),
    path("update/<int:pk>/", UserUpdateAPIView.as_view(), name="users_update"),
    path("delete/<int:pk>/", UserDestroyAPIView.as_view(), name="users_delete"),
    path(
        "payment/",
        PaymentViewSet.as_view({"payment_type": "date", "paid_course": "paid_lesson"}),
        name="payment",
    ),
    path('pay/course/<int:course_id>/', PaymentCreateAPIView.as_view(), name='pay_course')
]

urlpatterns += router.urls
