from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.utils import timezone
from datetime import timedelta
from django.core.paginator import Paginator
from .models import Buku, Peminjaman

def is_admin(user):
    return user.is_staff

def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('admin_buku') if user.is_staff else redirect('daftar_buku')
        messages.error(request, "Username atau password salah.")
    return render(request, 'buku/login.html')

def user_logout(request):
    logout(request)
    return redirect('login')

@login_required
def daftar_buku(request):
    buku_list = Buku.objects.all().order_by('-id')
    paginator = Paginator(buku_list, 12)
    page = request.GET.get('page')
    buku_page = paginator.get_page(page)
    riwayat = Peminjaman.objects.filter(user=request.user).order_by('-tgl_pinjam')
    return render(request, 'buku/daftar_buku.html', {'buku_list': buku_page, 'riwayat': riwayat})

@login_required
def pinjam_buku(request, buku_id):
    buku = get_object_or_404(Buku, id=buku_id)
    if not buku.is_available:
        messages.error(request, "Buku sedang dipinjam.")
        return redirect('daftar_buku')

    if request.method == 'POST':
        nama = request.POST.get('nama') or request.user.username
        nim = request.POST.get('nim')
        tgl_pinjam = timezone.now().date()
        tgl_kembali = tgl_pinjam + timedelta(days=14)
        Peminjaman.objects.create(
            user=request.user,
            buku=buku,
            nama=nama,
            nim=nim,
            tgl_pinjam=tgl_pinjam,
            tgl_kembali=tgl_kembali,
        )
        buku.is_available = False
        buku.save()
        messages.success(request, f"Buku '{buku.judul}' berhasil dipinjam.")
        return redirect('riwayat_user')
    return render(request, 'buku/pinjam_buku.html', {'buku': buku})

@login_required
def riwayat_user(request):
    riwayat = Peminjaman.objects.filter(user=request.user).order_by('-tgl_pinjam')
    return render(request, 'buku/riwayat_user.html', {'riwayat': riwayat})

@login_required
@user_passes_test(is_admin)
def admin_buku(request):
    if request.method == 'POST' and 'upload' in request.POST:
        Buku.objects.create(
            judul=request.POST.get('judul'),
            penulis=request.POST.get('penulis'),
            deskripsi=request.POST.get('deskripsi'),
            penerbit=request.POST.get('penerbit'),
            tahun_terbit=request.POST.get('tahun_terbit') or None,
            gambar=request.FILES.get('gambar'),
            is_available=True
        )
        messages.success(request, "Buku berhasil ditambahkan.")
        return redirect('admin_buku')
    buku_list = Buku.objects.all().order_by('-id')
    peminjaman = Peminjaman.objects.all().order_by('-tgl_pinjam')
    return render(request, 'buku/admin_buku.html', {"buku_list": buku_list, "peminjaman": peminjaman})

@login_required
@user_passes_test(is_admin)
def edit_buku(request, buku_id):
    buku = get_object_or_404(Buku, id=buku_id)
    if request.method == 'POST':
        buku.judul = request.POST.get('judul')
        buku.penulis = request.POST.get('penulis')
        buku.deskripsi = request.POST.get('deskripsi')
        buku.penerbit = request.POST.get('penerbit')
        buku.tahun_terbit = request.POST.get('tahun_terbit') or None
        if 'gambar' in request.FILES:
            buku.gambar = request.FILES['gambar']
        buku.is_available = request.POST.get('is_available') == 'on'
        buku.save()
        messages.success(request, "Data buku berhasil diperbarui.")
        return redirect('admin_buku')
    return render(request, 'buku/edit_buku.html', {'buku': buku})

@login_required
@user_passes_test(is_admin)
def delete_buku(request, buku_id):
    buku = get_object_or_404(Buku, id=buku_id)
    if request.method == 'POST':
        buku.delete()
        messages.success(request, "Buku berhasil dihapus.")
        return redirect('admin_buku')
    return render(request, 'buku/confirm_delete.html', {'buku': buku})

@login_required
@user_passes_test(is_admin)
def kembalikan_buku(request, peminjaman_id):
    peminjaman = get_object_or_404(Peminjaman, id=peminjaman_id)
    buku = peminjaman.buku
    buku.is_available = True
    buku.save()
    peminjaman.dikembalikan = True
    peminjaman.save()
    messages.success(request, f"Buku '{buku.judul}' telah dikembalikan.")
    return redirect('admin_buku')
