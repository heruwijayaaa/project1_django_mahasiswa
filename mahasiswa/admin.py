from django.contrib import admin
from .models import Mahasiswa, Dosen, Matakuliah


@admin.register(Mahasiswa)
class MahasiswaAdmin(admin.ModelAdmin):
    """Admin customization for Mahasiswa model."""
    list_display = ('id', 'nama', 'npm', 'email', 'jurusan', 'no_hp')
    search_fields = ('nama', 'npm', 'email', 'jurusan')
    list_filter = ('jurusan',)
    ordering = ('id',)
    filter_horizontal = ('matakuliah',)


@admin.register(Dosen)
class DosenAdmin(admin.ModelAdmin):
    list_display = ('id', 'nama', 'nidn', 'email')
    search_fields = ('nama', 'nidn')


@admin.register(Matakuliah)
class MatakuliahAdmin(admin.ModelAdmin):
    list_display = ('id', 'kode', 'nama', 'sks', 'dosen')
    search_fields = ('kode', 'nama')
    list_filter = ('sks',)
