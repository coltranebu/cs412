# project/views.py
# Coltrane Margosian. coltrane@bu.edu. 2026-11-26
# This file defines each view used in Tradewinds.

from django.shortcuts import render
from django.views.generic import ListView, DetailView, CreateView, UpdateView,\
DeleteView, TemplateView
from .models import *

# Create your views here.

class MainMenuView(TemplateView):
    """Define a view which displays the main menu."""
    template_name = "project/mainmenu.html"

def demo_view(request):
    """Define a view which displays a model demonstration."""
    template_name = "project/demo.html"
    context = {
        
    }
    return render(request, template_name, context)
