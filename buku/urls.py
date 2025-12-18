from django.urls import path
from . import views

urlpatterns = [
    path('', views.user_login, name='login'),
    path('login/', views.user_login, name='login_alias'),
    path('logout/', views.user_logout, name='logout'),
    path('home/', views.daftar_buku, name='home'),
    path('daftar-buku/', views.daftar_buku, name='daftar_buku'),
    path('pinjam/<int:buku_id>/', views.pinjam_buku, name='pinjam'),
    path('riwayat-saya/', views.riwayat_user, name='riwayat_user'),
    
    # Admin Buku
    path('dashboard-admin/buku/', views.admin_buku, name='admin_buku'),
    path('dashboard-admin/buku/edit/<int:buku_id>/', views.edit_buku, name='edit_buku'),
    path('dashboard-admin/buku/hapus/<int:buku_id>/', views.delete_buku, name='delete_buku'),
    path('dashboard-admin/peminjaman/kembalikan/<int:peminjaman_id>/', views.kembalikan_buku, name='kembalikan_buku'),
]
