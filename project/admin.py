# project/admin.py
# Coltrane Margosian. coltrane@bu.edu. 2026-12-02
# This file adds all models to the admin page.

from django.contrib import admin

# Register your models here.
from .models import Person, Band, Membership, Album, Song, Log
admin.site.register(Person)
admin.site.register(Band)
admin.site.register(Membership)
admin.site.register(Album)
admin.site.register(Song)
admin.site.register(Log)
