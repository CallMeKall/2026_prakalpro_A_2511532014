daftar_kelas = input("Daftar kelas: ").split() 
kelas = set(daftar_kelas)
pengumpul = set(input("Daftar pengumpul: ").split())

mengumpulkan = len(pengumpul)
set_belum = kelas - pengumpul
jumlah_belum = len(set_belum)

print(f"Submitted: {mengumpulkan} students")
print(f"Not submitted: {jumlah_belum} students")

for nomor in daftar_kelas:
    if nomor not in pengumpul:
        print(nomor)
