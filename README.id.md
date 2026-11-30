# Dashboard Penjualan & Stok Apotek

**Proyek Power BI end-to-end yang mengubah tiga tahun transaksi apotek menjadi wawasan penjualan dan persediaan.**
349 ribu faktur · omzet Rp 12,6 miliar · 2.972 produk terjual · 2023–2025

[English version](README.md)

![Dashboard Stok & Pengadaan di tablet](images/mockups/tablet_stock_procurement.png)

## Ringkasan

Apotek mencatat penjualan dan mutasi stok di log transaksi yang terpisah, sehingga sulit melihat tren omzet, produk yang paling penting, jam tersibuk, dan obat laku yang hampir habis. Proyek ini menggabungkan keduanya dalam satu **skema bintang (star schema)** dan menampilkannya dalam dashboard interaktif empat halaman.

Saya membangun model data, menulis measure DAX, merancang laporan, dan memeriksa setiap angka utama terhadap data mentah.

## Halaman dashboard

| Halaman | Fokus |
|---|---|
| 1. Executive Overview | KPI omzet, tren bulanan dengan tahun sebelumnya dan rata-rata bergerak, kategori, produk teratas, metode pembayaran |
| 2. Produk & Pareto | Pareto produk teratas, pabrik, matriks kategori × tahun dengan YoY / CAGR, unit vs omzet |
| 3. Pola Waktu & Operasional | Jam puncak, porsi akhir pekan, shift, kasir, matriks hari × jam |
| 4. Stok & Pengadaan | Stok masuk vs keluar, jenis transaksi, supplier teratas, obat dengan sisa hari stok terendah |

## Sorotan data

- Omzet **Rp 12,6 miliar**: Rp 4,44 M (2023), Rp 4,00 M (2024, −10,0%), Rp 4,16 M (2025, +4,0%).
- **698 dari 2.972 produk (±23%) menghasilkan 80% omzet.**
- Omzet memuncak pukul **19:00**, Minggu paling ramai (57.826 faktur), akhir pekan 30,8% omzet.
- Dari obat yang laku minimal 1 unit per hari, **38 tercatat berstok 0** di akhir 2025.
- Net movement stok −994 ribu unit, dan **86% berasal dari koreksi stokopname**.

## Cara menjalankan

Butuh **Power BI Desktop** (Windows). Jika diminta, aktifkan opsi Power BI Project (.pbip), TMDL, dan PBIR di *File → Options → Preview features*.

1. Clone atau unduh repositori ini.
2. Pilih data: `data/sample` (hanya Q4 2025, ±8 MB) atau data lengkap `apotek-data-full.zip` dari halaman [Releases](../../releases).
3. Buka `powerbi/Apotek.pbip`.
4. *Home → Transform data → Edit parameters*, isi `BasePath` dengan folder berisi empat file CSV, lalu OK.
5. Klik **Refresh**.
6. Opsional: *View → Themes → Browse for themes* lalu pilih `powerbi/theme_apotek.json`.

Dengan data sampel, visual YoY sebagian besar kosong karena tidak ada tahun pembanding.

## Dokumentasi

Dokumentasi rinci (dalam bahasa Inggris): [panduan dashboard](docs/dashboard_guide.md) · [model data](docs/data_model.md) · [kamus data](docs/data_dictionary.md) · [measure](docs/measures.md) · [kualitas data](docs/data_quality.md)

## Catatan kualitas data

- 22,4% omzet berasal dari produk tanpa kategori, sehingga analisis kategori bersifat indikatif.
- Unit terjual di tabel penjualan dan buku stok berbeda 2,3% karena satuan berbeda (satuan jual vs satuan terkecil). Selisihnya sudah direkonsiliasi penuh.
- Data uji dikeluarkan, dan semua angka utama bisa dihitung ulang dengan `scripts/validate_data.py`.

## Lisensi dan penulis

Kode, model, dan dokumentasi memakai [MIT License](LICENSE). Dataset memiliki ketentuan sendiri, lihat [data/README.md](data/README.md).

**Silmy Kaffa Anggita**
