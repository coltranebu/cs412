# project/models.py
# Coltrane Margosian. coltrane@bu.edu. 2026-12-02
# This file defines each model used in WikaWika.

from django.db import models

# Create your models here.

class Person(models.Model):
    """Define a Person class which describes a musician."""
    name = models.TextField(blank=False)
    place_of_origin = models.TextField(blank=True)
    birth_year = models.TextField(blank=True)
    death_year = models.TextField(blank=True)
    bio = models.TextField(blank=True)
    image = models.ImageField(blank=True)

    def __str__(self):
        """Return a string representation of a Person."""
        return f'{self.name}'
    
    def get_bands(self):
        """Return all Bands the Person is a part of."""
        return Band.objects.filter(id__in=(Membership.objects.filter(person=self).values('band')))

    def get_solo_albums(self):
        """Return all solo Albums the Person has made."""
        return Album.objects.filter(solo_artist=self).order_by('year')

    def get_band_albums(self):
        """Return all Albums the Person contributed to in a Band."""
        return Album.objects.filter(band__in=self.get_bands()).order_by('year')

    def get_all_albums(self):
        """Return all Albums the Person has contributed to."""
        solo_albums = Album.objects.filter(solo_artist=self)
        band_albums = Album.objects.filter(band__in=self.get_bands())
        all_albums = solo_albums | band_albums
        return all_albums.order_by('year')

    def get_memberships(self):
        """Return all Memberships of the Person."""
        return Membership.objects.filter(person=self)

class Band(models.Model):
    """Define a Band class which describes a musical group."""
    name = models.TextField(blank=False)
    place_of_origin = models.TextField(blank=True)
    bio = models.TextField(blank=True)
    image = models.ImageField(blank=True)

    def __str__(self):
        """Return a string representation of a Band."""
        return f'{self.name}'

    def get_albums(self):
        """Return all Albums by the Band."""
        return Album.objects.filter(band=self).order_by('year')

    def get_members(self):
        """Return all Persons in the Band."""
        return Person.objects.filter(id__in=(Membership.objects.filter(band=self).values('person')))

    def get_memberships(self):
        """Return all Memberships of the Band."""
        return Membership.objects.filter(band=self)

class Membership(models.Model):
    """Define a Membership class which ties a Person to a Band."""
    person = models.ForeignKey(Person, on_delete=models.CASCADE)
    band = models.ForeignKey(Band, on_delete=models.CASCADE)

    def __str__(self):
        """Return a string representation of a Membership."""
        return f'{self.person} is in {self.band}'

class Album(models.Model):
    """Define an Album class which describes an album, EP, single, etc."""
    name = models.TextField(blank=False)
    release = models.TextField(blank=True)
    album_type = models.TextField(blank=True)
    bio = models.TextField(blank=True)
    year = models.TextField(blank=True)
    genre = models.TextField(blank=True)
    cover = models.ImageField(blank=True)
    band = models.ForeignKey(Band, on_delete=models.CASCADE, null=True, blank=True)
    solo_artist = models.ForeignKey(Person, on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        """Return a string representation of an Album."""
        return f'{self.name}'
    
    def get_songs(self):
        """Return all songs in the Album."""
        return Song.objects.filter(album=self).order_by('track_number')

    def get_artist_name(self):
        """Return the name of the Album's band or solo artist."""
        if self.band:
            return self.band
        elif self.solo_artist:
            return self.solo_artist
        else:
            return "No name"

    def get_contributors(self):
        """Return the names of the solo artist or every band member."""
        if self.solo_artist:
            return self.solo_artist
        elif self.band and not self.band.get_members:
            return self.band
        elif self.band:
            return self.band.get_members
        else:
            return "None"

    def get_recommended_albums(self):
        """Return four random Albums by people who contributed to the
        Album and the bands they are part of."""
        if self.solo_artist:
            album_list = Album.objects.none()
            album_list |= Album.objects.filter(solo_artist=self.solo_artist)
            album_list |= Album.objects.filter(band__in=self.solo_artist.get_bands())
            return album_list.exclude(pk=self.pk).order_by('?')[:4]
        elif self.band and not self.band.get_members:
            return Album.objects.filter(band=self.band).exclude(pk=self.pk).order_by('?')[:4]
        elif self.band:
            album_list = Album.objects.none()
            album_list |= Album.objects.filter(band=self.band)
            album_list |= Album.objects.filter(solo_artist__in=self.band.get_members())
            album_list |= Album.objects.filter(band__in=Membership.objects.filter(person__in=self.band.get_members()).values('band'))
            return album_list.exclude(pk=self.pk).order_by('?')[:4]        

class Song(models.Model):
    """Define a Song class which describes an album track."""
    name = models.TextField(blank=False, null=False)
    duration = models.TextField(blank=True, null=True)
    track_number = models.IntegerField(blank=False, null=False)
    album = models.ForeignKey(Album, on_delete=models.CASCADE)

    def __str__(self):
        """Return a string representation of a Song."""
        return f'{self.name}'

    def get_duration(self):
        """Return the duration of a song. If invalid, return None."""
        split_duration = self.duration.split(":")
        # Only return something if in valid format
        if len(split_duration) == 2 and split_duration[0].isdigit() \
            and split_duration[1].isdigit():
            return int(split_duration[0]) * 60 + int(split_duration[1]) 
        else:
            return None


class Log(models.Model):
    """Define a Log class which describes a change to the database."""
    person = models.ForeignKey(Person, on_delete=models.SET_NULL, null=True, blank=True)
    band = models.ForeignKey(Band, on_delete=models.SET_NULL, null=True, blank=True)
    album = models.ForeignKey(Album, on_delete=models.SET_NULL, null=True, blank=True)
    song = models.ForeignKey(Song, on_delete=models.SET_NULL, null=True, blank=True)
    entry_type = models.TextField(blank=True)
    crud = models.TextField(blank=True)
    name = models.TextField(blank=True)
    editor = models.TextField(blank=True)
    summary = models.TextField(blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        """Return a string representation of a Song."""
        return f'{self.editor} edited {self.entry_type} "{self.name}" at {self.timestamp}: "{self.summary}"'
