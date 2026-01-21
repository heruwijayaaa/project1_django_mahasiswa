# ...existing code...
from django import forms
from .models import Mahasiswa

# ✅ Menggunakan ModelForm supaya bisa dipakai untuk tambah & edit data
class MahasiswaForm(forms.ModelForm):
    class Meta:
        model = Mahasiswa
        fields = ['nama', 'npm', 'email', 'no_hp', 'alamat','jurusan', 'matakuliah']  # include selected courses
        widgets = {
            'nama': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Masukkan nama mahasiswa'}),
            'npm': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Masukkan NPM'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Masukkan email mahasiswa'}),
            'no_hp': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Masukkan nomor HP'}),
            'alamat': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Masukkan alamat'}),
            'jurusan': forms.Select(attrs={'class': 'form-select'}),
            'matakuliah': forms.SelectMultiple(attrs={'class': 'form-select', 'size': 6}),
        }
        labels = {
            'nama': 'Nama Lengkap',
            'npm': 'NPM',
            'email': 'Email',
            'no_hp': 'No. HP',  # <--- tambahkan label
            'alamat': 'Alamat',
            'jurusan': 'Jurusan',
        }


from .models import Dosen, Matakuliah


class DosenForm(forms.ModelForm):
    class Meta:
        model = Dosen
        fields = ['nama', 'nidn', 'email', 'no_hp']
        widgets = {
            'nama': forms.TextInput(attrs={'class': 'form-control'}),
            'nidn': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'no_hp': forms.TextInput(attrs={'class': 'form-control'}),
        }


class MatakuliahForm(forms.ModelForm):
    class Meta:
        model = Matakuliah
        fields = ['kode', 'nama', 'sks', 'dosen']
        widgets = {
            'kode': forms.TextInput(attrs={'class': 'form-control'}),
            'nama': forms.TextInput(attrs={'class': 'form-control'}),
            'sks': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'dosen': forms.Select(attrs={'class': 'form-select'}),
        }


class MahasiswaFormWithValidation(forms.ModelForm):
    """Extended form dengan validasi SKS maksimal dan duplikat."""
    MAX_SKS_PER_SEMESTER = 24  # Batasan SKS per semester

    class Meta:
        model = Mahasiswa
        fields = ['nama', 'npm', 'email', 'no_hp', 'alamat', 'jurusan', 'matakuliah']
        widgets = {
            'nama': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Masukkan nama mahasiswa'}),
            'npm': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Masukkan NPM'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Masukkan email mahasiswa'}),
            'no_hp': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Masukkan nomor HP'}),
            'alamat': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Masukkan alamat'}),
            'jurusan': forms.Select(attrs={'class': 'form-select'}),
            'matakuliah': forms.CheckboxSelectMultiple(),
        }
        labels = {
            'nama': 'Nama Lengkap',
            'npm': 'NPM',
            'email': 'Email',
            'no_hp': 'No. HP',
            'alamat': 'Alamat',
            'jurusan': 'Jurusan',
            'matakuliah': 'Pilih Mata Kuliah (Max 24 SKS)',
        }

    def clean_npm(self):
        """Validasi NPM: tidak boleh duplikat."""
        npm = self.cleaned_data.get('npm')
        if npm:
            existing = Mahasiswa.objects.filter(npm=npm)
            if self.instance.pk:
                existing = existing.exclude(pk=self.instance.pk)
            if existing.exists():
                raise forms.ValidationError(f'NPM {npm} sudah terdaftar.')
        return npm

    def clean_matakuliah(self):
        """Validasi Matakuliah: total SKS tidak boleh melebihi 24."""
        matakuliah = self.cleaned_data.get('matakuliah')
        if matakuliah:
            total_sks = sum([mk.sks for mk in matakuliah])
            if total_sks > self.MAX_SKS_PER_SEMESTER:
                raise forms.ValidationError(
                    f'Total SKS tidak boleh melebihi {self.MAX_SKS_PER_SEMESTER}. '
                    f'Anda memilih {total_sks} SKS.'
                )
        return matakuliah
# ...existing code...