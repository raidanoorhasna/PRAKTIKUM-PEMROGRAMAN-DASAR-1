#include <stdio.h>

int main() {
    char kode[100], pesan[100];
    int panjang1 = 0, panjang2 = 0;

    scanf(" %[^\n]%*c", kode);
    scanf(" %[^\n]%*c", pesan);

    while (kode[panjang1] != '\0') {
        panjang1++;
    }
    while (pesan[panjang2] != '\0') {
        panjang2++;
    }

    if (panjang1 != panjang2) {
        printf("Panjang kalimat berbeda, pesan palsu\n");
    } else {
        int bintang = 0, pagar = 0;

        for (int i = 0; i < panjang1; i++) {
            if (kode[i] == pesan[i]) {
                if (kode[i] == ' ') {
                    printf(" ");
                } else {
                    printf("*");
                    bintang++;
                }
            } else {
                printf("#");
                pagar++;
            }
        }
        printf("\n");

        printf("* = %d\n", bintang);
        printf("# = %d\n", pagar);

        if (bintang>= pagar) {
            printf("Pesan Asli\n");
        } else {
            printf("Pesan Palsu\n");
        }
    }
    return 0;
}