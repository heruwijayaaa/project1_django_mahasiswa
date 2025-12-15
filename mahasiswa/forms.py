# ...existing code...
from django import forms
from .models import Mahasiswa

# ✅ Menggunakan ModelForm supaya bisa dipakai untuk tambah & edit data
class MahasiswaForm(forms.ModelForm):
    class Meta:
        model = Mahasiswa
        fields = ['nama', 'npm', 'email', 'no_hp', 'alamat','jurusan']  # <--- tambahkan no_hp
        widgets = {
            'nama': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Masukkan nama mahasiswa'}),
            'npm': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Masukkan NPM'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Masukkan email mahasiswa'}),
            'no_hp': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Masukkan nomor HP'}),
            'alamat': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Masukkan alamat'}),
            'jurusan': forms.Select(attrs={'class': 'form-select'}),
        }
        labels = {
            'nama': 'Nama Lengkap',
            'npm': 'NPM',
            'email': 'Email',
            'no_hp': 'No. HP',  # <--- tambahkan label
            'alamat': 'Alamat',
            'jurusan': 'Jurusan',
        }
# ...existing code...