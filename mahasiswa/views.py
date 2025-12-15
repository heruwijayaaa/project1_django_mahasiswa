# ket ini untuk mendefinisikan view fungsi CRUD Mahasiswa
from django.shortcuts import render, redirect, get_object_or_404
from .forms import MahasiswaForm
from .models import Mahasiswa
from django.contrib.auth.decorators import login_required

# ✅ Fungsi input (tambah data)
@login_required(login_url='/admin/login/')
def input_mahasiswa(request):
    pesan = ""
    if request.method == 'POST':
        form = MahasiswaForm(request.POST)
        if form.is_valid():
            form.save()  # langsung simpan karena pakai ModelForm
            pesan = "Data mahasiswa berhasil disimpan."
            form = MahasiswaForm()  # reset form setelah simpan
    else:
        form = MahasiswaForm()

    semua_mahasiswa = Mahasiswa.objects.all().order_by('id')
    return render(request, 'mahasiswa/input.html', {
        'form': form,
        'pesan': pesan,
        'semua_mahasiswa': semua_mahasiswa
    })


# ✅ Fungsi hapus data
@login_required(login_url='/admin/login/')
def hapus_mahasiswa(request, id):
    mhs = get_object_or_404(Mahasiswa, id=id)
    mhs.delete()
    return redirect('input_mahasiswa')


# ✅ Fungsi edit data
@login_required(login_url='/admin/login/')
def edit_mahasiswa(request, id):
    mhs = get_object_or_404(Mahasiswa, id=id)

    if request.method == 'POST':
        form = MahasiswaForm(request.POST, instance=mhs)
        if form.is_valid():
            form.save()
            return redirect('input_mahasiswa')
    else:
        form = MahasiswaForm(instance=mhs)

    semua_mahasiswa = Mahasiswa.objects.all().order_by('id')
    return render(request, 'mahasiswa/input.html', {
        'form': form,
        'semua_mahasiswa': semua_mahasiswa,
        'edit_mode': True,      # memberitahu template bahwa ini mode edit
        'mahasiswa_id': id,     # id mahasiswa yang sedang diedit
    })
