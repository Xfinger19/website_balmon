from django.urls import path
from . import views

urlpatterns = [
    path("izin-amatir-radio/", views.amatirRadio, name="layanan-izin-amatir-radio"),
    path("izin-stasiun-radio/", views.stasiunRadio, name="layanan-izin-stasiun-radio"),
    path("ujian-negara-amatir/", views.ujianNegara, name="layanan-ujian-negara-amatir"),
    path("layanan-pengaduan/", views.layananPengaduan, name="layanan-pengaduan"),
    path("SERENA/", views.serena, name="layanan-serena"),
    path("SIRANI/", views.sirani, name="layanan-sirani"),
]