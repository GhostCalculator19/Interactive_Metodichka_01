N, M = 5, 4
print("Введите 5 строк по 4 числа через пробел:")
Z = [list(map(float, input().split())) for i in range(N)]
B = []

for i in range(N):
    s, cnt, neg = 0, 0, False
    for j in range(M):
        if Z[i][j] < 0:
            neg = True
        if Z[i][j] != 0:
            s += Z[i][j]
            cnt += 1
    if neg:
        B.append(s / cnt)

print("Матрица Z:")
for row in Z:
    print("".join(f"{x:8g}" for x in row))
print("Массив B:", [round(x, 3) for x in B])