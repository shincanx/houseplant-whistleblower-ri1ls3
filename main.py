"""Whistleblower Protection Requested.

Konsep entry ini berangkat dari satu pertanyaan sederhana:
apa yang terjadi kalau tanaman hias yang menulis performance
review itu sebenarnya sudah tidak ada lagi?

Kebanyakan entry bertema houseplant biasanya bermain di
wilayah yang aman dan mudah ditebak: jadwal menyiram yang
tidak konsisten, cahaya jendela yang diperebutkan, pemilik
yang berbicara pada tanaman seperti pada rekan kerja, atau
keluhan soal visibilitas di sudut ruangan yang gelap.
Semua sudut itu lucu, tetapi klasternya padat; pembaca
sudah bisa menebak punchline sebelum kalimat selesai.

Entry ini sengaja memilih jalur yang berbeda total:
bukan keluhan operasional, melainkan laporan integritas.
Naratornya adalah fern yang mati di bulan Maret. Ia tidak
mengeluh soal air atau matahari. Ia melaporkan pemalsuan
identitas: manajemen memasang fern pengganti yang identik
lalu memberi tahu tamu bahwa fern lama sudah pulih.
Frasa bounced back dipilih karena terdengar seperti bahasa
korporat yang ceria untuk menutupi kejadian yang suram,
seolah kematian bisa di-rebrand menjadi comeback.

Struktur teksnya meniru memo HR sungguhan dalam tiga gerak.
Pertama, pembuka Integrity concern menempatkan pembaca
langsung di formulir pengaduan resmi, bukan di pot tanaman.
Kedua, klausa tengah menyampaikan fakta yang mustahil
dengan nada datar: saya mati, saya diganti, tamu dibohongi.
Ketiga, penutup requesting whistleblower protection
mengubah lelucon menjadi permintaan prosedural yang serius,
dan justru keseriusan itulah yang membuat absurditasnya
meledak. Tanaman yang sudah mati meminta perlindungan
hukum dari manajemen yang menggantikannya.

Pilihan kata identical penting: penggantinya bukan fern
baru yang dirayakan, melainkan duplikat yang dimaksudkan
agar tidak ada yang menyadari pergantian. Itu mengubah
pemilik rumah dari sekadar ceroboh menjadi pihak yang
sengaja memalsukan catatan kehadiran. Kata management
juga disengaja, bukan owner, karena performance review
adalah dokumen kantor; pemilik diperlakukan sebagai atasan
yang memanipulasi laporan, dan tamu menjadi stakeholder
yang menerima laporan palsu tersebut.

Bulan March memberi jangkar waktu yang konkret. Tanpa
bulan, kematian fern terasa abstrak; dengan bulan, ada
garis waktu yang bisa diaudit, seperti insiden dalam
laporan kepatuhan. Detail kecil seperti itu membuat teks
terasa seperti kesaksian, bukan sekadar one-liner acak.

Panjang teks dijaga ringkas, jauh di bawah batas 200
karakter, supaya ritmenya tetap seperti satu baris formulir
yang ditulis dengan tangan gemetar oleh daun yang kering.
Tidak ada kata hiasan yang tidak bekerja: setiap frasa
menambah fakta, menaikkan taruhan, atau mempertajam nada.
Semicolon sebelum permintaan perlindungan berfungsi seperti
jeda napas terakhir sebelum fern menandatangani laporan
dengan ujung daunnya yang sudah cokelat dan rapuh itu.

Program ini hanya memakai pustaka standar Python.
Ia menulis teks final persis, satu baris, ke entry.txt
di direktori yang ditunjuk MAKEFUN_OUTPUT_DIR, sesuai
kontrak grader make.fun. Tidak ada input, tidak ada acak,
tidak ada dependensi luar: output deterministik penuh.
"""

import os


# Teks final disimpan sebagai satu literal utuh agar tidak
# ada risiko spasi ganda dari penggabungan potongan string.
# Tanda kutip tunggal di sekitar bounced back adalah bagian
# dari teks dan harus dipertahankan persis seperti aslinya.
ENTRY_TEXT = (
    "Integrity concern: after I died in March, management installed an "
    "identical fern and told guests I had 'bounced back'; requesting "
    "whistleblower protection."
)


def main():
    # Tulis langsung dengan pola inline ke entry.txt di
    # MAKEFUN_OUTPUT_DIR; satu baris teks final, tanpa
    # tambahan judul atau penjelasan apa pun di output.
    with open(os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
