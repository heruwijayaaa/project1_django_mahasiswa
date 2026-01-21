from django.db import models

class Mahasiswa(models.Model):
    JURUSAN_CHOICES = [
        ('Teknik Informatika', 'Teknik Informatika'),
        ('Sistem Informasi', 'Sistem Informasi'),
        ('Teknik Komputer', 'Teknik Komputer'),
        ('Manajemen Informatika', 'Manajemen Informatika'),
        ('Teknologi Informasi', 'Teknologi Informasi'),
    ]

    nama = models.CharField(max_length=100)
    npm = models.CharField(max_length=20)
    email = models.EmailField()
    no_hp = models.CharField(max_length=20, blank=True, null=True)
    alamat = models.CharField(max_length=255, blank=True, null=True)
    jurusan = models.CharField(max_length=100, choices=JURUSAN_CHOICES, blank=True, null=True)  # <--- ubah ini

    def __str__(self):
        return f"{self.nama} ({self.npm})"


class Dosen(models.Model):
    """Model sederhana untuk Dosen."""
    nama = models.CharField(max_length=100)
    nidn = models.CharField(max_length=30, unique=True)
    email = models.EmailField(blank=True, null=True)
    no_hp = models.CharField(max_length=20, blank=True, null=True)

    def __str__(self):
        return f"{self.nama} ({self.nidn})"


class Matakuliah(models.Model):
    """Model sederhana untuk Mata Kuliah."""
    kode = models.CharField(max_length=20, unique=True)
    nama = models.CharField(max_length=200)
    sks = models.PositiveSmallIntegerField(default=3)
    dosen = models.ForeignKey(Dosen, on_delete=models.SET_NULL, null=True, blank=True, related_name='matakuliah')

    def __str__(self):
        return f"{self.kode} - {self.nama}"


# Relasi: Mahasiswa dapat memilih banyak Matakuliah
Mahasiswa.add_to_class('matakuliah', models.ManyToManyField(Matakuliah, blank=True, related_name='mahasiswa'))