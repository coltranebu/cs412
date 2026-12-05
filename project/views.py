# project/views.py
# Coltrane Margosian. coltrane@bu.edu. 2026-12-02
# This file defines each view used in WikaWika

from django.shortcuts import render
from django.urls import reverse
from django.http import HttpResponse
from django.views.generic import ListView, DetailView, CreateView, UpdateView,\
DeleteView, TemplateView
from .models import *
from .forms import *

# Create your views here.

class AlbumListView(ListView):
    """Define a view which displays all albums in a grid."""
    model = Album
    template_name = "project/album_list.html"
    context_object_name = "albums"

class BandListView(ListView):
    """Define a view which displays all bands in a grid."""
    model = Band
    template_name = "project/band_list.html"
    context_object_name = "bands"

class PersonListView(ListView):
    """Define a view which displays all people in a grid."""
    model = Person
    template_name = "project/person_list.html"
    context_object_name = "people"

class AlbumDetailView(DetailView):
    """Define a view which displays the details of any one Album."""
    model = Album
    template_name = "project/album.html"
    context_object_name = "album"

class BandDetailView(DetailView):
    """Define a view which displays the details of any one Band."""
    model = Band
    template_name = "project/band.html"
    context_object_name = "band"

class PersonDetailView(DetailView):
    """Define a view which displays the details of any one Person."""
    model = Person
    template_name = "project/person.html"
    context_object_name = "person"

class CreateBandView(CreateView):
    """Define a view which allows the user to create a Band."""
    form_class = NewBand
    template_name = "project/new_band.html"

    def get_success_url(self):
        """Direct the user to a Band once it is created."""
        # pk = self.kwargs['pk']
        return reverse('band', kwargs={'pk':self.object.pk})

    def get_context_data(self, **kwargs):
        """Return the Band specific to the CreateView in context."""
        # Get context dictionary
        context = super().get_context_data()
        return context

class UpdateBandView(UpdateView):
    """Define a view which allows the user to edit a Band."""
    model = Band
    form_class = EditBand
    template_name = "project/edit_band.html"

    def get_success_url(self):
        """Direct the user to a Band once it is edited."""
        # pk = self.kwargs['pk']
        return reverse('band', kwargs={'pk':self.object.pk})

    def get_context_data(self, **kwargs):
        """Return the Band specific to the UpdateView in context."""
        # Get context dictionary
        context = super().get_context_data()
        return context

class CreatePersonView(CreateView):
    """Define a view which allows the user to create a Person."""
    form_class = NewPerson
    template_name = "project/new_person.html"

    def get_success_url(self):
        """Direct the user to a Person once it is created."""
        # pk = self.kwargs['pk']
        return reverse('person', kwargs={'pk':self.object.pk})

    def get_context_data(self, **kwargs):
        """Return the Person specific to the CreateView in context."""
        # Get context dictionary
        context = super().get_context_data()
        return context

class UpdatePersonView(UpdateView):
    """Define a view which allows the user to edit a Person."""
    model = Person
    form_class = EditPerson
    template_name = "project/edit_person.html"

    def get_success_url(self):
        """Direct the user to a Person once it is edited."""
        # pk = self.kwargs['pk']
        return reverse('person', kwargs={'pk':self.object.pk})

    def get_context_data(self, **kwargs):
        """Return the Person specific to the UpdateView in context."""
        # Get context dictionary
        context = super().get_context_data()
        return context

class NewBandAlbumView(CreateView):
    """Define a view which allows the user to create an Album."""
    form_class = NewAlbum
    template_name = "project/new_band_album.html"

    def get_success_url(self):
        """Direct the user to an Album once it is created."""
        return reverse('album', kwargs={'pk':self.object.pk})

    def get_context_data(self, **kwargs):
        """Return the Band specific to the CreateView in context."""
        # Get context dictionary
        context = super().get_context_data()
        pk = self.kwargs['pk']
        context['band'] = Band.objects.get(pk=pk)
        return context

    def form_valid(self, form):
        pk = self.kwargs['pk']
        band = Band.objects.get(pk=pk)
        # Associate Band with Album
        form.instance.band = band
        # Create Album
        response = super().form_valid(form)

        # MAKE LOG HERE

        return response

class NewPersonAlbumView(CreateView):
    """Define a view which allows the user to create an Album."""
    form_class = NewAlbum
    template_name = "project/new_person_album.html"

    def get_success_url(self):
        """Direct the user to an Album once it is created."""
        return reverse('album', kwargs={'pk':self.object.pk})

    def get_context_data(self, **kwargs):
        """Return the Person specific to the CreateView in context."""
        # Get context dictionary
        context = super().get_context_data()
        pk = self.kwargs['pk']
        context['person'] = Person.objects.get(pk=pk)
        return context

    def form_valid(self, form):
        pk = self.kwargs['pk']
        solo_artist = Person.objects.get(pk=pk)
        # Associate Person with Album
        form.instance.solo_artist = solo_artist
        # Create Album
        response = super().form_valid(form)

        # MAKE LOG HERE

        return response