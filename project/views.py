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
import random, math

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
        context['new_log_form'] = NewLog
        return context
    
    def form_valid(self, form):
        """Create log on form submission."""

        log = NewLog(self.request.POST)

        valid_form = super().form_valid(form)
        log.save(commit=False)

        Log.objects.create(
            band = self.object,
            entry_type = "Band",
            crud = "Create",
            name = self.object.name,
            editor = log.instance.editor,
            summary = log.instance.summary
        )

        return valid_form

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
        context['new_log_form'] = NewLog
        return context

    def form_valid(self, form):
        """Create log on form submission."""

        log = NewLog(self.request.POST)

        valid_form = super().form_valid(form)
        log.save(commit=False)

        Log.objects.create(
            band = self.object,
            entry_type = "Band",
            crud = "Update",
            name = self.object.name,
            editor = log.instance.editor,
            summary = log.instance.summary
        )

        return valid_form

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
        context['new_log_form'] = NewLog
        return context

    def form_valid(self, form):
        """Create log on form submission."""

        log = NewLog(self.request.POST)

        valid_form = super().form_valid(form)
        log.save(commit=False)

        Log.objects.create(
            person = self.object,
            entry_type = "Person",
            crud = "Create",
            name = self.object.name,
            editor = log.instance.editor,
            summary = log.instance.summary
        )

        return valid_form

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
        context['new_log_form'] = NewLog
        return context
    
    def form_valid(self, form):
        """Create log on form submission."""

        log = NewLog(self.request.POST)

        valid_form = super().form_valid(form)
        log.save(commit=False)

        Log.objects.create(
            person = self.object,
            entry_type = "Person",
            crud = "Update",
            name = self.object.name,
            editor = log.instance.editor,
            summary = log.instance.summary
        )

        return valid_form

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
        context['new_log_form'] = NewLog
        return context

    def form_valid(self, form):
        """Associate Album with Band on form submission and create Log."""
        pk = self.kwargs['pk']
        band = Band.objects.get(pk=pk)
        # Associate Band with Album
        form.instance.band = band

        log = NewLog(self.request.POST)

        valid_form = super().form_valid(form)
        log.save(commit=False)

        Log.objects.create(
            album = self.object,
            entry_type = "Album",
            crud = "Create",
            name = self.object.name,
            editor = log.instance.editor,
            summary = log.instance.summary
        )

        return valid_form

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
        context['new_log_form'] = NewLog
        return context

    def form_valid(self, form):
        """Associate Album with Person on form submission."""
        pk = self.kwargs['pk']
        solo_artist = Person.objects.get(pk=pk)
        # Associate Person with Album
        form.instance.solo_artist = solo_artist

        log = NewLog(self.request.POST)

        valid_form = super().form_valid(form)
        log.save(commit=False)

        Log.objects.create(
            album = self.object,
            entry_type = "Album",
            crud = "Create",
            name = self.object.name,
            editor = log.instance.editor,
            summary = log.instance.summary
        )

        return valid_form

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
        context['new_log_form'] = NewLog
        return context

    def get_success_url(self):
        """Redirect user to band list after deletion."""
        return reverse('band_list')

    def form_valid(self, form):
        """Create log on form submission."""

        log = NewLog(self.request.POST)

        valid_form = super().form_valid(form)
        log.save(commit=False)

        Log.objects.create(
            entry_type = "Band",
            crud = "Delete",
            name = self.object.name,
            editor = log.instance.editor,
            summary = log.instance.summary
        )

        return valid_form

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
        context['new_log_form'] = NewLog
        return context

    def get_success_url(self):
        """Redirect user to person list after deletion."""
        return reverse('person_list')
    
    def form_valid(self, form):
        """Create log on form submission."""

        log = NewLog(self.request.POST)

        valid_form = super().form_valid(form)
        log.save(commit=False)

        Log.objects.create(
            entry_type = "Person",
            crud = "Delete",
            name = self.object.name,
            editor = log.instance.editor,
            summary = log.instance.summary
        )

        return valid_form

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
        context['new_log_form'] = NewLog
        return context
    
    def form_valid(self, form):
        """Add Band to Membership on form submission."""
        pk = self.kwargs['pk']
        band = Band.objects.get(pk=pk)
        # Associate Band with Membership
        form.instance.band = band

        log = NewLog(self.request.POST)

        valid_form = super().form_valid(form)
        log.save(commit=False)

        Log.objects.create(
            person = self.object.person,
            entry_type = "Person",
            crud = "Update",
            name = self.object.person.name,
            editor = log.instance.editor,
            summary = log.instance.summary
        )

        return valid_form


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
        context['new_log_form'] = NewLog
        return context
    
    def form_valid(self, form):
        """Add Person to Membership on form submission."""
        pk = self.kwargs['pk']
        person = Person.objects.get(pk=pk)
        # Associate Person with Membership
        form.instance.person = person

        log = NewLog(self.request.POST)

        valid_form = super().form_valid(form)
        log.save(commit=False)

        Log.objects.create(
            person = self.object.person,
            entry_type = "Person",
            crud = "Update",
            name = self.object.person.name,
            editor = log.instance.editor,
            summary = log.instance.summary
        )

        return valid_form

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
        context['new_log_form'] = NewLog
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
        albums |= Album.objects.filter(pk__in=Song.objects.filter(name__contains=query).values('album'))
        context['albums'] = albums
        # Add bands to context
        bands = Band.objects.filter(name__contains=query)
        bands |= Band.objects.filter(pk__in=Membership.objects.filter(person__in=Person.objects.filter(name__contains=query)).values('band'))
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

class UpdateAlbumView(UpdateView):
    """Define a view which allows the user to edit an Album."""
    model = Album
    form_class = EditAlbum
    template_name = "project/edit_album.html"

    def get_success_url(self):
        """Direct the user to an Album once it is edited."""
        # pk = self.kwargs['pk']
        return reverse('album', kwargs={'pk':self.object.pk})

    def get_context_data(self, **kwargs):
        """Return the Album specific to the UpdateView in context."""
        # Get context dictionary
        context = super().get_context_data()
        context['new_log_form'] = NewLog
        return context

    def form_valid(self, form):
        """Create log on form submission."""

        log = NewLog(self.request.POST)

        valid_form = super().form_valid(form)
        log.save(commit=False)

        Log.objects.create(
            album = self.object,
            entry_type = "Album",
            crud = "Update",
            name = self.object.name,
            editor = log.instance.editor,
            summary = log.instance.summary
        )

        return valid_form

class DeleteAlbumView(DeleteView):
    """Define a view which allows the user to delete an Album."""
    model = Album
    template_name = "project/delete_album.html"

    def get_context_data(self, **kwargs):
        """Return the Album specific to a deletion."""
        # Get context dictionary
        context = super().get_context_data()
        # Get primary key of the album
        pk = self.kwargs['pk']
        # Get Album corresponding to primary key
        album = Album.objects.get(pk=pk)
        context['album'] = album
        context['new_log_form'] = NewLog
        return context

    def get_success_url(self):
        """Redirect user to artist after deletion."""
        if self.object.band is None:
            return reverse('person', kwargs={'pk':self.object.solo_artist.pk})
        else:
            return reverse('band', kwargs={'pk':self.object.band.pk})

    def form_valid(self, form):
        """Create log on form submission."""

        log = NewLog(self.request.POST)

        valid_form = super().form_valid(form)
        log.save(commit=False)

        Log.objects.create(
            entry_type = "Album",
            crud = "Delete",
            name = self.object.name,
            editor = log.instance.editor,
            summary = log.instance.summary
        )

        return valid_form

class CreateSongView(CreateView):
    """Define a view which allows the user to create a Song."""
    form_class = NewSong
    template_name = "project/new_song.html"

    def get_success_url(self):
        """Direct the user to the song's album's editing page once it is created."""
        # pk = self.kwargs['pk']
        return reverse('edit_album', kwargs={'pk':self.object.album.pk})

    def get_context_data(self, **kwargs):
        """Return the Song specific to the CreateView in context."""
        # Get context dictionary
        context = super().get_context_data()
        # Get primary key of the album
        pk = self.kwargs['pk']
        # Get Album corresponding to primary key
        album = Album.objects.get(pk=pk)
        context['album'] = album
        context['new_log_form'] = NewLog
        return context

    def form_valid(self, form):
        pk = self.kwargs['pk']
        album = Album.objects.get(pk=pk)
        # Associate Song with Album
        form.instance.album = album
        # Create Album
        response = super().form_valid(form)

        # MAKE LOG HERE

        return response

class UpdateSongView(UpdateView):
    """Define a view which allows the user to edit a Song."""
    model = Song
    form_class = EditSong
    template_name = "project/edit_song.html"

    def get_success_url(self):
        """Direct the user to an Album edit page once it is edited."""
        return reverse('edit_album', kwargs={'pk':self.object.album.pk})

    def get_context_data(self, **kwargs):
        """Return the Song specific to the UpdateView in context."""
        # Get context dictionary
        context = super().get_context_data()
        context['new_log_form'] = NewLog
        return context
    
    def form_valid(self, form):
        """Create log on form submission."""

        log = NewLog(self.request.POST)

        valid_form = super().form_valid(form)
        log.save(commit=False)

        Log.objects.create(
            song = self.object,
            entry_type = "Song",
            crud = "Update",
            name = self.object.name,
            editor = log.instance.editor,
            summary = log.instance.summary
        )

        return valid_form

class DeleteSongView(DeleteView):
    """Define a view which allows the user to delete a Song."""
    model = Song
    template_name = "project/delete_song.html"

    def get_context_data(self, **kwargs):
        """Return the Song specific to a deletion."""
        # Get context dictionary
        context = super().get_context_data()
        # Get primary key of the album
        pk = self.kwargs['pk']
        # Get Album corresponding to primary key
        song = Song.objects.get(pk=pk)
        context['song'] = song
        context['new_log_form'] = NewLog
        return context

    def get_success_url(self):
        """Redirect user to album edit page after deletion."""
        return reverse('edit_album', kwargs={'pk':self.object.album.pk})

    def form_valid(self, form):
        """Create log on form submission."""

        log = NewLog(self.request.POST)

        valid_form = super().form_valid(form)
        log.save(commit=False)

        Log.objects.create(
            entry_type = "Song",
            crud = "Delete",
            name = self.object.name,
            editor = log.instance.editor,
            summary = log.instance.summary
        )

        return valid_form

class LogsView(ListView):
    """Define a view which displays all Logs in a table."""
    model = Log
    template_name = "project/logs.html"
    context_object_name = "logs"

    def get_queryset(self):
        """Return the logs in reverse order."""
        return Log.objects.all().order_by('-pk')

class StatisticsView(TemplateView):
    """Define a view which displays various statistics regarding the
    database."""

    """
    - Genres most represented
    - Min, max, avg song length
    - Percentage of articles with incomplete information
      - Button to take to random article with incomplete information
    """
    template_name = "project/statistics.html"

    def get_context_data(self, **kwargs):
        """Add statistics as context variables."""
        # Empty, but this is better for scalability.
        context = super().get_context_data()

        # INCOMPLETE ARTICLES
        # Bands with incomplete information
        incomplete_bands = Band.objects.none()
        for band in Band.objects.all():
            if not (band.place_of_origin and band.bio and band.image):
                incomplete_bands |= Band.objects.filter(pk=band.pk)

        # People with incomplete information
        incomplete_people = Person.objects.none()
        for person in Person.objects.all():
            if not (person.place_of_origin and person.birth_year and \
                person.death_year and person.bio and person.image):
                incomplete_people |= Person.objects.filter(pk=person.pk)

        # Albums with incomplete information
        incomplete_albums = Album.objects.none()
        for album in Album.objects.all():
            if not (album.release and album.album_type and album.bio and \
                album.year and album.genre and album.cover):
                incomplete_albums |= Album.objects.filter(pk=album.pk)

        incomplete_bands_percentage = \
            incomplete_bands.count() / Band.objects.all().count()
        incomplete_people_percentage = \
            incomplete_people.count() / Person.objects.all().count()
        incomplete_albums_percentage = \
            incomplete_albums.count() / Album.objects.all().count()

        random_incomplete_band = random.choice(list(incomplete_bands))
        random_incomplete_person = random.choice(list(incomplete_people))
        random_incomplete_album = random.choice(list(incomplete_albums))

        # Add all of the above data to context
        context['total_bands_number'] = Band.objects.all().count()
        context['total_people_number'] = Person.objects.all().count()
        context['total_albums_number'] = Album.objects.all().count()
        context['total_incomplete_bands_number'] = incomplete_bands.count()
        context['total_incomplete_people_number'] = incomplete_people.count()
        context['total_incomplete_albums_number'] = incomplete_albums.count()
        context['incomplete_bands_percentage'] = \
            math.floor(round(incomplete_bands_percentage, 2) * 100)
        context['incomplete_people_percentage'] = \
            math.floor(round(incomplete_people_percentage, 2) * 100)
        context['incomplete_albums_percentage'] = \
            math.floor(round(incomplete_albums_percentage, 2) * 100)
        context['random_incomplete_band'] = random_incomplete_band
        context['random_incomplete_person'] = random_incomplete_person
        context['random_incomplete_album'] = random_incomplete_album

        # SONG DURATIONS
        song_min_duration = None
        song_max_duration = None
        total_song_duration = 0

        # Iterate through each song to determine the above variables
        for song in Song.objects.all():
            if song_min_duration == None or song.get_duration() < \
                song_min_duration.get_duration():
                song_min_duration = song
            if song_max_duration == None or song.get_duration() > \
                song_max_duration.get_duration():
                song_max_duration = song
            total_song_duration += song.get_duration()
        
        # Calculate average song duration
        avg_song_seconds = total_song_duration / \
            Song.objects.exclude(duration__exact="").count()
        avg_song_duration = str(math.floor(avg_song_seconds / 60)) + ":" + \
            (str(math.floor(round((avg_song_seconds % 60), 0))))

        # Add all of the necessary above variables to context
        context['num_duration_songs'] = \
            Song.objects.exclude(duration__exact="").count()
        context['song_min_duration'] = song_min_duration
        context['song_max_duration'] = song_max_duration
        context['avg_song_duration'] = avg_song_duration

        # GENRE STATISTICS
        genre_albums = []
        for album in Album.objects.exclude(genre__exact="").order_by("genre"):
            if not (str(album.genre) + ": " + str(Album.objects.filter(genre=album.genre).count()) + " albums" in genre_albums):
                genre_albums.append(str(album.genre) + ": " + str(Album.objects.filter(genre=album.genre).count()) + " albums")
        context['genre_albums'] = genre_albums

        return context
