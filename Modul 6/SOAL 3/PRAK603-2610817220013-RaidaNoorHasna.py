data = input().split()
n1 = int(data[0])
n2 = int(data[1])

if n1 != n2:
    print("Jumlah tidak sama")
else:
    angka = []
    while len(angka) < 2 * n1:
        angka.extend(input().split())

    baris1 = angka[0:n1]
    baris2 = angka[n1:2 * n1]

    for i in range(n1):
        hasil = int(baris1[i]) * int(baris2[i])
        if i > 0:
            print(" ", end="")
        print(hasil, end="")
    print()