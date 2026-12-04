n = int(input())

data = []
while len(data) < n:
    data.extend(input().split())

for i in range(n):
    zetsu = int(data[i])
    hasil = zetsu * (i + 1)
    if i > 0:
        print(" ", end="")
    print(hasil, end="")
print()