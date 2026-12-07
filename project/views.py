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

class DeleteBandView(DeleteView):
    """Define a view which allows the user to delete a Band."""
    model = Band
    template_name = "project/delete_band.html"

    def get_context_data(self, **kwargs):
        """Return the Band specific to a deletion."""
        # Get context dictionary
        context = super().get_context_data()
        # Get primary key of the Band
        pk = self.kwargs['pk']
        # Get Band corresponding to primary key
        band = Band.objects.get(pk=pk)
        context['band'] = band
        return context

    def get_success_url(self):
        """Redirect user to band list after deletion."""
        return reverse('band_list')

class DeletePersonView(DeleteView):
    """Define a view which allows the user to delete a Person."""
    model = Person
    template_name = "project/delete_person.html"

    def get_context_data(self, **kwargs):
        """Return the Person specific to a deletion."""
        # Get context dictionary
        context = super().get_context_data()
        # Get primary key of the Person
        pk = self.kwargs['pk']
        # Get Person corresponding to primary key
        person = Person.objects.get(pk=pk)
        context['person'] = person
        return context

    def get_success_url(self):
        """Redirect user to person list after deletion."""
        return reverse('person_list')

class NewBandMembershipView(CreateView):
    """Define a view which allows the user to create a Membership from a Band."""
    form_class = NewBandMembership
    template_name = "project/new_band_membership.html"

    def get_success_url(self):
        """Direct the user to a Membership's band once it is created."""
        # pk = self.kwargs['pk']
        return reverse('edit_band', kwargs={'pk':self.object.band.pk})

    def get_context_data(self, **kwargs):
        """Return the Membership specific to the CreateView in context."""
        # Get context dictionary
        context = super().get_context_data()
        # Get primary key of the Band
        pk = self.kwargs['pk']
        # Get Band corresponding to primary key
        band = Band.objects.get(pk=pk)
        context['band'] = band
        return context
    
    def form_valid(self, form):
        pk = self.kwargs['pk']
        band = Band.objects.get(pk=pk)
        # Associate Band with Membership
        form.instance.band = band
        # Create Album
        response = super().form_valid(form)

        # MAKE LOG HERE

        return response

class NewPersonMembershipView(CreateView):
    """Define a view which allows the user to create a Membership from a Person."""
    form_class = NewPersonMembership
    template_name = "project/new_person_membership.html"

    def get_success_url(self):
        """Direct the user to a Membership's Person once it is created."""
        # pk = self.kwargs['pk']
        return reverse('edit_person', kwargs={'pk':self.object.person.pk})

    def get_context_data(self, **kwargs):
        """Return the Membership specific to the CreateView in context."""
        # Get context dictionary
        context = super().get_context_data()
        # Get primary key of the Band
        pk = self.kwargs['pk']
        # Get Person corresponding to primary key
        person = Person.objects.get(pk=pk)
        context['person'] = person
        return context
    
    def form_valid(self, form):
        pk = self.kwargs['pk']
        person = Person.objects.get(pk=pk)
        # Associate Person with Membership
        form.instance.person = person
        # Create Album
        response = super().form_valid(form)

        # MAKE LOG HERE

        return response

class DeleteMembershipView(DeleteView):
    """Define a view which allows the user to delete a Membership."""
    model = Membership
    template_name = "project/delete_membership.html"

    def get_context_data(self, **kwargs):
        """Return the Membership specific to a deletion."""
        # Get context dictionary
        context = super().get_context_data()
        # Get primary key of the Membership
        pk = self.kwargs['pk']
        # Get Membership corresponding to primary key
        membership = Membership.objects.get(pk=pk)
        context['membership'] = membership
        return context

    def get_success_url(self):
        """Redirect user to edit band list after deletion."""
        return reverse('edit_band', kwargs={'pk':self.object.band.pk})

class SearchView(ListView):
    """Define a view which displays Bands, People, and Albums relevant to a
    searchquery."""
    template_name = "project/search_results.html"

    def get_context_data(self, **kwargs):
        """Return the Profile specific to the ListView."""
        # Initialize context (with profile)
        context = super().get_context_data()
        # Add query to context
        query = self.request.GET.get('query')
        context['query'] = query
        # Add albums to context
        albums = self.get_queryset()
        context['albums'] = albums
        # Add bands to context
        bands = Band.objects.filter(name__contains=query)
        context['bands'] = bands
        # Add people to context
        people = Person.objects.filter(name__contains=query)
        context['people'] = people
        # Return context
        return context

    def dispatch(self, request, *args, **kwargs):
        """Render search form if no query. Otherwise, display results."""
        # If no query, redirect to form with blank query and profile info
        if (not 'query' in self.request.GET):
            return render(request, \
            context=({'query' : ''}), \
            template_name="project/search.html")
        # If query, fall back on ListView
        else:
            return super().dispatch(request, *args, **kwargs)

    def get_queryset(self):
        """Return the Albums relevant to a query."""
        query = self.request.GET.get('query')
        return Album.objects.filter(name__contains=query)
