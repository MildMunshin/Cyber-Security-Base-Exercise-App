"""
URL configuration for mysite project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path
from polls import views
from django.contrib.auth.views import LoginView, LogoutView
from polls.forms import CustomLoginForm

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.homePageView, name="home"),

    # VULNERABLE VERSION:
    path("login/", LoginView.as_view(template_name="login.html"), name="login"),

    # FIXED VERSION:
    # path(
    #     "login/",
    #     LoginView.as_view(
    #         template_name="login.html",
    #         authentication_form=CustomLoginForm
    #     ),
    #     name="login"
    # ),

    path("logout/", LogoutView.as_view(next_page="/"), name="logout"),
    path("thread/<int:thread_id>/", views.threadDetailView, name="thread_detail"),
    path("add_thread/", views.add_thread, name="add_thread"),
    path(
        "thread/<int:thread_id>/edit/",
        views.edit_thread,
        name="edit_thread"
    ),
    path("search/", views.search_threads, name="search_threads"),
]