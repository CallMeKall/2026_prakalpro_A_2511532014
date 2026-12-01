n = int(input("Jumlah setoran: "))
setoran = {}

for _ in range(n):
    bagian = input("Setoran (nama nominal): ").split()
    nama = bagian[0]
    nominal = int(bagian[1])

    if nama in setoran:
        setoran[nama] += nominal
    else:
        setoran[nama] = nominal

print()
top_nama = ""
top_nominal = -1
total_kas = 0

for nama, total in setoran.items():
    print(f"{nama}: {total}")
    total_kas += total

    if total > top_nominal:
        top_nominal = total
        top_nama = nama

print(f"Total cash: {total_kas}")
print(f"Top contributor: {top_nama} ({top_nominal})")
