n = int(input())

print("Matriks A")
data_a = []
while len(data_a) < n * n:
    data_a.extend(input().split())

print("Matriks B")
data_b = []
while len(data_b) < n * n:
    data_b.extend(input().split())

A = []
B = []
for i in range(n):
    baris_a = []
    baris_b = []
    for j in range(n):
        baris_a.append(int(data_a[i * n + j]))
        baris_b.append(int(data_b[i * n + j]))
    A.append(baris_a)
    B.append(baris_b)

print("Matriks AXB")
for i in range(n):
    for j in range(n):
        hasil = 0
        for k in range(n):
            hasil = hasil + A[i][k] * B[k][j]
        if j > 0:
            print(" ", end="") 
        print(hasil, end="")
    print()