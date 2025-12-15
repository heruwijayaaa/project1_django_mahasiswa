from django.contrib import admin
from .models import Mahasiswa


@admin.register(Mahasiswa)
class MahasiswaAdmin(admin.ModelAdmin):
    """Admin customization for Mahasiswa model."""
    list_display = ('id', 'nama', 'npm', 'email', 'jurusan', 'no_hp')
    search_fields = ('nama', 'npm', 'email', 'jurusan')
    list_filter = ('jurusan',)
    ordering = ('id',)
