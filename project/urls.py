# project/urls.py
# Coltrane Margosian. coltrane@bu.edu. 2026-11-26
# This file defines which URLs point to which views.

from django.urls import path
from .views import *
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', MainMenuView.as_view(), name="main_menu_view"),
    path('demo', DemoView.as_view(), name="demo_view"),
]
