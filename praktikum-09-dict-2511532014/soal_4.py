daftar_kelas = input().split()          # Tetap simpan sebagai list agar urutan terjaga
kelas = set(daftar_kelas)               # Ubah ke set khusus untuk operasi himpunan
pengumpul = set(input().split())

mengumpulkan = len(pengumpul)
set_belum = kelas - pengumpul
jumlah_belum = len(set_belum)

print(f"Submitted: {mengumpulkan} students")
print(f"Not submitted: {jumlah_belum} students")

for nomor in daftar_kelas:              # Telusuri dari list (bukan set) agar urut dari depan
    if nomor not in pengumpul:
        print(nomor)
