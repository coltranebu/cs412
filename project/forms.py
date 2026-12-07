# project/forms.py
# Coltrane Margosian. coltrane@bu.edu. 2026-12-05
# This file defines the forms present in WikaWika.

from django import forms
from .models import *

class NewBand(forms.ModelForm):
    """Define a class which creates a form to create a Band."""
    class Meta:
        """Define a class containing the meta aspects of NewBand."""
        model = Band
        fields = ['name','place_of_origin','bio','image']

class EditBand(forms.ModelForm):
    """Define a class which creates a form to edit a Band."""
    class Meta:
        """Define a class containing the meta aspects of EditBand."""
        model = Band
        fields = ['name','place_of_origin','bio','image']

class NewPerson(forms.ModelForm):
    """Define a class which creates a form to create a Person."""
    class Meta:
        """Define a class containing the meta aspects of NewPerson."""
        model = Person
        fields = ['name','place_of_origin','birth_year','death_year','bio','image']

class EditPerson(forms.ModelForm):
    """Define a class which creates a form to edit a Person."""
    class Meta:
        """Define a class containing the meta aspects of EditPerson."""
        model = Person
        fields = ['name','place_of_origin','birth_year','death_year','bio','image']

class NewAlbum(forms.ModelForm):
    """Define a class which creates a form to create a Album."""
    class Meta:
        """Define a class containing the meta aspects of Newalbum."""
        model = Album
        fields = ['name','release','album_type','bio','year','genre','cover']

class NewBandMembership(forms.ModelForm):
    """Define a class which creates a form to create a Membership from a Band."""
    class Meta:
        """Define a class containing the meta aspects of NewBandMembership."""
        model = Membership
        fields = ['person']

class NewPersonMembership(forms.ModelForm):
    """Define a class which creates a form to create a Membership from a Person."""
    class Meta:
        """Define a class containing the meta aspects of NewPersonMembership."""
        model = Membership
        fields = ['band']
