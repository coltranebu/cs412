# project/urls.py
# Coltrane Margosian. coltrane@bu.edu. 2026-12-02
# This file defines which WikaWika URLs point to which views.

from django.urls import path
from .views import *

urlpatterns = [
    path('', AlbumListView.as_view(), name="index"),
    path('albums', AlbumListView.as_view(), name="album_list"),
    path('bands', BandListView.as_view(), name="band_list"),
    path('people', PersonListView.as_view(), name="person_list"),
    path('album/<int:pk>', AlbumDetailView.as_view(), name="album"),
    path('band/<int:pk>', BandDetailView.as_view(), name="band"),
    path('person/<int:pk>', PersonDetailView.as_view(), name="person"),
    path('new_band', CreateBandView.as_view(), name="new_band"),
    path('band/<int:pk>/edit', UpdateBandView.as_view(), name="edit_band"),
    path('new_person', CreatePersonView.as_view(), name="new_person"),
    path('person/<int:pk>/edit', UpdatePersonView.as_view(), name="edit_person"),
    path('band/<int:pk>/new_album', NewBandAlbumView.as_view(), name="new_band_album"),
    path('person/<int:pk>/new_album', NewPersonAlbumView.as_view(), name="new_person_album"),
    path('band/<int:pk>/delete', DeleteBandView.as_view(), name="delete_band"),
    path('person/<int:pk>/delete', DeletePersonView.as_view(), name="delete_person"),
    path('band/<int:pk>/add_member', NewBandMembershipView.as_view(), name="new_band_membership"),
    path('person/<int:pk>/add_band', NewPersonMembershipView.as_view(), name="new_person_membership"),
    path('membership/<int:pk>/delete', DeleteMembershipView.as_view(), name="delete_membership"),
    path('album/<int:pk>/edit', UpdateAlbumView.as_view(), name="edit_album"),
    path('album/<int:pk>/delete', DeleteAlbumView.as_view(), name="delete_album"),
    path('album/<int:pk>/edit/new_song', CreateSongView.as_view(), name="new_song"),
    path('song/<int:pk>/edit', UpdateSongView.as_view(), name="edit_song"),
    path('song/<int:pk>/delete', DeleteSongView.as_view(), name="delete_song"),
    path('search', SearchView.as_view(), name="search"),
    path('logs', LogsView.as_view(), name="logs"),
    path('statistics', StatisticsView.as_view(), name="statistics"),
]
