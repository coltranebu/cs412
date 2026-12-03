# project/views.py
# Coltrane Margosian. coltrane@bu.edu. 2026-12-02
# This file defines each view used in WikaWika

from django.shortcuts import render
from django.views.generic import ListView, DetailView, CreateView, UpdateView,\
DeleteView, TemplateView
from .models import *

# Create your views here.

class AlbumListView(ListView):
    """Define a view which displays all albums in a grid."""
    model = Album
    template_name = "project/album_list.html"
    context_object_name = "albums"
