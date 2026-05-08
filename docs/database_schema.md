# Database Schema Sederhana

## 1. Tabel Users
Tabel ini digunakan untuk menyimpan data akun pengguna.
- `id` (INT, Primary Key, Auto Increment)
- `username` (VARCHAR)
- `email` (VARCHAR, Unique)
- `password` (VARCHAR)
- `avatar_url` (VARCHAR)

## 2. Tabel Produk (Contoh)
Tabel ini menyimpan data produk/item aplikasi.
- `id` (INT, Primary Key)
- `nama_produk` (VARCHAR)
- `harga` (DECIMAL)
- `stok` (INT)