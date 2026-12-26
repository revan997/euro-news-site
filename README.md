# Euro Today — euro-news.eu.cc

Situs berita Eropa statis dengan update otomatis. Tidak butuh server/backend/cron:
headline diambil langsung di browser pengunjung dari RSS publik, jadi selalu segar
setiap hari tanpa biaya hosting.

## Fitur
- Headline live dari 5 sumber: Euronews, BBC Europe, The Guardian, DW Europe, Politico Europe
  (via proxy CORS publik allorigins → fallback corsproxy.io)
- Auto-refresh tiap 30 menit + tombol Refresh manual, dedupe judul, urut terbaru
- Hero top story + 4 berita teratas, ticker headline berjalan
- Kategori otomatis: Politics, Economy, Climate, Culture, Sport, Technology
  (klasifikasi kata kunci dari judul+ringkasan)
- Search headline + filter per sumber + load more
- Jam live London/Paris/Berlin/Athens, tanggal hari ini
- Cuaca live 6 ibu kota Eropa (Open-Meteo, gratis tanpa API key), refresh tiap jam
- Dark/light mode tersimpan di localStorage
- SEO: title/description/OG/JSON-LD, robots.txt, sitemap.xml, privacy + terms
- Ruang iklan ditandai `#adSlot` di bawah konten (banner/native saja)

## Kejujuran fitur
- Isi artikel TIDAK disalin: hanya judul + ringkasan RSS, klik membuka publisher asli.
- Bila semua feed gagal dimuat, situs menampilkan pesan error + tombol refresh,
  bukan berita karangan.
- Traffic tinggi tidak dijanjikan: perlu indexing Search Console, halaman SEO
  turunan, dan promosi.

## Deploy (GitHub Pages + GNAME)
1. Buat repo GitHub baru, upload semua file di folder ini.
2. Settings → Pages → deploy dari branch utama.
3. Custom domain: `euro-news.eu.cc` (file CNAME dibuat otomatis oleh GitHub,
   atau tambahkan manual berisi `euro-news.eu.cc`).
4. Di GNAME DNS euro-news.eu.cc tambahkan:
   - A `@` → 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153
   - CNAME `www` → `<username>.github.io`
5. Tunggu propagasi, aktifkan Enforce HTTPS di GitHub Pages.
6. Pasang GA4 + submit sitemap ke Google Search Console.
7. Iklan: ganti isi `#adSlot` dengan unit Monetag/Adsterra banner/native
   di bawah konten saja (tanpa popup/push/popunder).

## Catatan
- Domain euro-news.eu.cc terdaftar di GNAME 27 Dec 2026, kedaluwarsa 27 Dec 2027 ($0 voucher).
- Brand "Euro Today" dipakai agar tidak bentrok merek Euronews.
