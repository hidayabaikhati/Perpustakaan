from django.core.management.base import BaseCommand
from buku.models import Buku

class Command(BaseCommand):
    help = "Tambah 30 buku otomatis"

    def handle(self, *args, **kwargs):
        for i in range(1, 31):
            Buku.objects.create(
                judul=f"Buku {i}",
                penulis="Penulis A",
                deskripsi="Deskripsi singkat buku",
                penerbit="Penerbit XYZ",
                tahun_terbit=2020 + (i % 5),
                gambar=f"buku/{i}.jpg"
            )
        self.stdout.write(self.style.SUCCESS("✔ 30 buku berhasil ditambahkan"))
