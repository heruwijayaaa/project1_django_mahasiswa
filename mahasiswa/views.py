# ket ini untuk mendefinisikan view fungsi CRUD Mahasiswa
from django.shortcuts import render, redirect, get_object_or_404
from .forms import MahasiswaForm, DosenForm, MatakuliahForm, MahasiswaFormWithValidation
from .models import Mahasiswa, Dosen, Matakuliah
from django.contrib.auth.decorators import login_required
from django.db.models import Prefetch
from django.contrib.auth import logout
from django.http import HttpResponse
from io import BytesIO
import openpyxl
from openpyxl.utils import get_column_letter

# ✅ Fungsi home - Overview data akademik
@login_required(login_url='/admin/login/')
def home(request):
    """Halaman home menampilkan overview semua mahasiswa, matakuliah, dan dosen."""
    # Prefetch untuk optimasi query
    mahasiswa_list = Mahasiswa.objects.prefetch_related(
        Prefetch('matakuliah', Matakuliah.objects.select_related('dosen'))
    ).order_by('id')
    
    data_overview = []
    for mhs in mahasiswa_list:
        matakuliah_items = mhs.matakuliah.all()
        total_sks = sum([mk.sks for mk in matakuliah_items])
        dosen_list = list(set([mk.dosen.nama if mk.dosen else '-' for mk in matakuliah_items]))
        
        data_overview.append({
            'mahasiswa': mhs,
            'npm': mhs.npm,
            'jurusan': mhs.jurusan or '-',
            'matakuliah': matakuliah_items,
            'total_sks': total_sks,
            'dosen': ', '.join(dosen_list) if dosen_list and dosen_list != ['-'] else '-',
        })
    
    context = {
        'data_overview': data_overview,
        'total_mahasiswa': mahasiswa_list.count(),
        'total_dosen': Dosen.objects.count(),
        'total_matakuliah': Matakuliah.objects.count(),
        'menu': 'home',
    }
    return render(request, 'mahasiswa/home.html', context)


# ✅ Fungsi input (tambah data)
@login_required(login_url='/admin/login/')
def input_mahasiswa(request):
    pesan = ""
    if request.method == 'POST':
        form = MahasiswaFormWithValidation(request.POST)
        if form.is_valid():
            form.save()  # langsung simpan karena pakai ModelForm
            pesan = "Data mahasiswa berhasil disimpan."
            form = MahasiswaFormWithValidation()  # reset form setelah simpan
    else:
        form = MahasiswaFormWithValidation()

    semua_mahasiswa = Mahasiswa.objects.all().prefetch_related('matakuliah').order_by('id')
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
        form = MahasiswaFormWithValidation(request.POST, instance=mhs)
        if form.is_valid():
            form.save()
            return redirect('input_mahasiswa')
    else:
        form = MahasiswaFormWithValidation(instance=mhs)

    semua_mahasiswa = Mahasiswa.objects.all().order_by('id')
    return render(request, 'mahasiswa/input.html', {
        'form': form,
        'semua_mahasiswa': semua_mahasiswa,
        'menu': 'mahasiswa'
    })


@login_required(login_url='/admin/login/')
def input_dosen(request):
    pesan = ""
    if request.method == 'POST':
        form = DosenForm(request.POST)
        if form.is_valid():
            form.save()
            pesan = 'Data dosen berhasil disimpan.'
            form = DosenForm()
    else:
        form = DosenForm()

    semua_dosen = Dosen.objects.all().order_by('id')
    return render(request, 'mahasiswa/dosen.html', {
        'pesan': pesan,
        'form': form,
        'semua_dosen': semua_dosen,
        'menu': 'dosen'
    })


@login_required(login_url='/admin/login/')
def input_matakuliah(request):
    pesan = ""
    if request.method == 'POST':
        form = MatakuliahForm(request.POST)
        if form.is_valid():
            form.save()
            pesan = 'Data matakuliah berhasil disimpan.'
            form = MatakuliahForm()
    else:
        form = MatakuliahForm()

    semua_matakuliah = Matakuliah.objects.all().order_by('kode')
    return render(request, 'mahasiswa/matakuliah.html', {
        'pesan': pesan,
        'form': form,
        'semua_matakuliah': semua_matakuliah,
        'menu': 'matkul'
    })


@login_required(login_url='/admin/login/')
def hapus_dosen(request, id):
    d = get_object_or_404(Dosen, id=id)
    d.delete()
    return redirect('input_dosen')


@login_required(login_url='/admin/login/')
def edit_dosen(request, id):
    d = get_object_or_404(Dosen, id=id)
    if request.method == 'POST':
        form = DosenForm(request.POST, instance=d)
        if form.is_valid():
            form.save()
            return redirect('input_dosen')
    else:
        form = DosenForm(instance=d)

    semua_dosen = Dosen.objects.all().order_by('id')
    return render(request, 'mahasiswa/dosen.html', {
        'form': form,
        'semua_dosen': semua_dosen,
        'menu': 'dosen'
    })


@login_required(login_url='/admin/login/')
def hapus_matakuliah(request, id):
    m = get_object_or_404(Matakuliah, id=id)
    m.delete()
    return redirect('input_matakuliah')


@login_required(login_url='/admin/login/')
def edit_matakuliah(request, id):
    m = get_object_or_404(Matakuliah, id=id)
    if request.method == 'POST':
        form = MatakuliahForm(request.POST, instance=m)
        if form.is_valid():
            form.save()
            return redirect('input_matakuliah')
    else:
        form = MatakuliahForm(instance=m)

    semua_matakuliah = Matakuliah.objects.all().order_by('kode')
    return render(request, 'mahasiswa/matakuliah.html', {
        'form': form,
        'semua_matakuliah': semua_matakuliah,
        'menu': 'matkul'
    })


# ✅ Fungsi logout
def logout_view(request):
    logout(request)
    return redirect('/admin/login/')


@login_required(login_url='/admin/login/')
def export_overview_xlsx(request):
    """Export dashboard overview as XLSX."""
    mahasiswa_list = Mahasiswa.objects.prefetch_related('matakuliah').order_by('id')

    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = 'Overview Mahasiswa'

    headers = ['Nama', 'NPM', 'Jurusan', 'Matakuliah (kode - nama (sks))', 'Dosen Pengajar', 'Total SKS']
    ws.append(headers)

    for m in mahasiswa_list:
        mks = list(m.matakuliah.all())
        total_sks = sum([mk.sks for mk in mks])
        mk_texts = [f"{mk.kode} - {mk.nama} ({mk.sks} SKS)" for mk in mks]
        dosen_list = list({mk.dosen.nama for mk in mks if mk.dosen})
        row = [
            m.nama,
            m.npm,
            m.jurusan or '-',
            ' | '.join(mk_texts) if mk_texts else '-',
            ', '.join(dosen_list) if dosen_list else '-',
            total_sks
        ]
        ws.append(row)

    # Auto-width columns
    for i, column_cells in enumerate(ws.columns, 1):
        length = max((len(str(cell.value)) for cell in column_cells), default=0)
        ws.column_dimensions[get_column_letter(i)].width = min(max(length + 2, 10), 60)

    output = BytesIO()
    wb.save(output)
    output.seek(0)

    response = HttpResponse(output.read(), content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename=overview_mahasiswa.xlsx'
    return response


@login_required(login_url='/admin/login/')
def export_dosen_xlsx(request):
    """Export data dosen as XLSX."""
    dosen_list = Dosen.objects.all().order_by('id')

    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = 'Data Dosen'

    headers = ['Nama', 'NIDN', 'Email', 'No HP']
    ws.append(headers)

    for d in dosen_list:
        row = [
            d.nama,
            d.nidn,
            d.email or '-',
            d.no_hp or '-'
        ]
        ws.append(row)

    # Auto-width columns
    for i, column_cells in enumerate(ws.columns, 1):
        length = max((len(str(cell.value)) for cell in column_cells), default=0)
        ws.column_dimensions[get_column_letter(i)].width = min(max(length + 2, 10), 60)

    output = BytesIO()
    wb.save(output)
    output.seek(0)

    response = HttpResponse(output.read(), content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename=data_dosen.xlsx'
    return response


@login_required(login_url='/admin/login/')
def export_matakuliah_xlsx(request):
    """Export data matakuliah as XLSX."""
    matakuliah_list = Matakuliah.objects.select_related('dosen').order_by('kode')

    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = 'Data Matakuliah'

    headers = ['Kode', 'Nama', 'SKS', 'Dosen Pengajar']
    ws.append(headers)

    for mk in matakuliah_list:
        row = [
            mk.kode,
            mk.nama,
            mk.sks,
            mk.dosen.nama if mk.dosen else '-'
        ]
        ws.append(row)

    # Auto-width columns
    for i, column_cells in enumerate(ws.columns, 1):
        length = max((len(str(cell.value)) for cell in column_cells), default=0)
        ws.column_dimensions[get_column_letter(i)].width = min(max(length + 2, 10), 60)

    output = BytesIO()
    wb.save(output)
    output.seek(0)

    response = HttpResponse(output.read(), content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename=data_matakuliah.xlsx'
    return response


@login_required(login_url='/admin/login/')
def export_mahasiswa_xlsx(request):
    """Export data mahasiswa as XLSX."""
    mahasiswa_list = Mahasiswa.objects.prefetch_related('matakuliah').order_by('id')

    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = 'Data Mahasiswa'

    headers = ['Nama', 'NPM', 'Email', 'No HP', 'Alamat', 'Jurusan', 'Matakuliah (kode - nama)', 'Total SKS']
    ws.append(headers)

    for m in mahasiswa_list:
        mks = list(m.matakuliah.all())
        total_sks = sum([mk.sks for mk in mks])
        mk_texts = [f"{mk.kode} - {mk.nama}" for mk in mks]
        row = [
            m.nama,
            m.npm,
            m.email,
            m.no_hp or '-',
            m.alamat or '-',
            m.jurusan or '-',
            ' | '.join(mk_texts) if mk_texts else '-',
            total_sks
        ]
        ws.append(row)

    # Auto-width columns
    for i, column_cells in enumerate(ws.columns, 1):
        length = max((len(str(cell.value)) for cell in column_cells), default=0)
        ws.column_dimensions[get_column_letter(i)].width = min(max(length + 2, 10), 60)

    output = BytesIO()
    wb.save(output)
    output.seek(0)

    response = HttpResponse(output.read(), content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename=data_mahasiswa.xlsx'
    return response
