# project/urls.py
# Coltrane Margosian. coltrane@bu.edu. 2026-12-02
# This file defines which URLs point to which views.

from django.urls import path
from .views import *

urlpatterns = [
    path('', AlbumListView.as_view(), name="index"),
    path('albums', AlbumListView.as_view(), name="album_list"),
    path('bands', BandListView.as_view(), name="band_list"),
    path('people', PersonListView.as_view(), name="person_list"),
]
