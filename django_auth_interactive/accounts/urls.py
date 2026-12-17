from django.urls import path
from django.contrib.auth.views import LogoutView
from .views import home, register_view, dashboard, SiteLoginView

urlpatterns = [
    path("", home, name="home"),
    path("register/", register_view, name="register"),
    path("login/", SiteLoginView.as_view(), name="login"),
    path("dashboard/", dashboard, name="dashboard"),
    path("logout/", LogoutView.as_view(), name="logout"),
]
