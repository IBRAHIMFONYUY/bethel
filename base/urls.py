from django.urls import path
from .views import (index, create_student, create_user, login_user, logout_user)

urlpatterns = [
    path('', index, name='home'),
    path("create-acount/", create_user, name="create-user"),
    path("add-student/", create_student, name="create-student"),
    path("login/", login_user, name="login"),
    path("logout/", logout_user, name="logout")
]
