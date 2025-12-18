from django.contrib import admin
from .models import Buku, Peminjaman

@admin.register(Buku)
class BukuAdmin(admin.ModelAdmin):
    list_display = ('judul', 'penulis', 'penerbit', 'tahun_terbit', 'is_available')
    list_filter = ('is_available', 'tahun_terbit')
    search_fields = ('judul', 'penulis', 'penerbit')
    list_per_page = 20


@admin.register(Peminjaman)
class PeminjamanAdmin(admin.ModelAdmin):
    list_display = ('nama', 'nim', 'buku', 'tgl_pinjam', 'tgl_kembali', 'user')
    list_filter = ('tgl_pinjam', 'tgl_kembali')
    search_fields = ('nama', 'nim', 'buku__judul')
