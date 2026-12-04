kode = input()
pesan = input()

if len(kode) != len(pesan):
    print("Panjang kalimat berbeda, pesan palsu")
else:
    bintang = 0
    pagar = 0

    for i in range(len(kode)):
        if kode[i] == pesan[i]:
            if kode[i] == " ":
                print(" ", end="")
            else:
                print("*", end="")
                bintang += 1
        else:
            print("#", end="")
            pagar += 1
    print()

    print("* =", bintang)
    print("# =", pagar)

    if bintang >= pagar:
        print("Pesan Asli")
    else:
        print("Pesan Palsu")