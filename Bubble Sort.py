data = input("Masukkan angka (pisahkan dengan spasi): ")
A = list(map(int, data.split()))

n = len(A)
for i in range(n - 1):
    for j in range(n - 1 - i):
        if A[j] > A[j + 1]:
            A[j], A[j + 1] = A[j + 1], A[j]

print("Hasil pengurutan:", A)