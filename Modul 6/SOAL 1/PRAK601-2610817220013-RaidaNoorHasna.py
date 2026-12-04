data = input().split()
baris = int(data[0])
kolom = int(data[1])

angka = []
while len(angka) < baris * kolom:
    angka.extend(input().split())

matriks = []
for i in range(baris):
    isi_baris = []
    for j in range(kolom):
        isi_baris.append(int(angka[i * kolom + j]))
    matriks.append(isi_baris)

for i in range(baris):
    for j in range(kolom):
        if j > 0:
            print(" ", end="")
        print(matriks[i][j], end="")
    print()
