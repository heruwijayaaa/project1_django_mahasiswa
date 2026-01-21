from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('input/', views.input_mahasiswa, name='input_mahasiswa'),
    path('dosen/', views.input_dosen, name='input_dosen'),
    path('hapus/<int:id>/', views.hapus_mahasiswa, name='hapus_mahasiswa'),
    path('edit/<int:id>/', views.edit_mahasiswa, name='edit_mahasiswa'),
    path('dosen/hapus/<int:id>/', views.hapus_dosen, name='hapus_dosen'),
    path('dosen/edit/<int:id>/', views.edit_dosen, name='edit_dosen'),
    path('matakuliah/', views.input_matakuliah, name='input_matakuliah'),
    path('matakuliah/hapus/<int:id>/', views.hapus_matakuliah, name='hapus_matakuliah'),
    path('matakuliah/edit/<int:id>/', views.edit_matakuliah, name='edit_matakuliah'),
    path('export/overview/xlsx/', views.export_overview_xlsx, name='export_overview_xlsx'),
    path('export/dosen/xlsx/', views.export_dosen_xlsx, name='export_dosen_xlsx'),
    path('export/matakuliah/xlsx/', views.export_matakuliah_xlsx, name='export_matakuliah_xlsx'),
    path('export/mahasiswa/xlsx/', views.export_mahasiswa_xlsx, name='export_mahasiswa_xlsx'),
]
