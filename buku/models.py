from django.db import models
from django.contrib.auth.models import User

class Buku(models.Model):
    judul = models.CharField(max_length=200)
    penulis = models.CharField(max_length=100)
    deskripsi = models.TextField(blank=True, null=True)
    penerbit = models.CharField(max_length=100, blank=True, null=True)
    tahun_terbit = models.IntegerField(blank=True, null=True)
    gambar = models.ImageField(upload_to='buku/', blank=True, null=True)
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return self.judul


class Peminjaman(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    buku = models.ForeignKey(Buku, on_delete=models.CASCADE)
    nama = models.CharField(max_length=100)
    nim = models.CharField(max_length=20)
    tgl_pinjam = models.DateField()
    tgl_kembali = models.DateField()
    dikembalikan = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.nama} - {self.buku.judul}"
