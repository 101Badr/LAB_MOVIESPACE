from django.contrib.auth import views as auth_views
from django.urls import path

from . import views

urlpatterns = [

    path("profile/", views.profile_view, name="profile"),
    path("", views.home, name="home"),
    path("profile/edit/", views.edit_profile, name="edit_profile"),
    path("reviews/<int:review_id>/edit/", views.edit_review, name="edit_review"),
    path("reviews/<int:review_id>/delete/", views.delete_review, name="delete_review"),
    path("favorites/", views.favorites_view, name="favorites"),
    path("favorites/<int:movie_id>/add/", views.add_favorite, name="add_favorite"),
    path("favorites/<int:movie_id>/remove/", views.remove_favorite, name="remove_favorite"),

    path(
        "register/",
        views.register,
        name="register"
    ),

    path(
        "login/",
        auth_views.LoginView.as_view(
            template_name="main/login.html"
        ),
        name="login"
    ),

    path(
        "logout/",
        auth_views.LogoutView.as_view(),
        name="logout"
    ),
]