import random
import time

# ====== Merge Sort ======
def merge_sort(arr):
    if len(arr) > 1:  # Divide: pecah array menjadi dua
        mid = len(arr) // 2
        L = arr[:mid]
        R = arr[mid:]

        merge_sort(L)  # Conquer kiri: urutkan subarray kiri
        merge_sort(R)  # Conquer kanan: urutkan subarray kanan

        # Combine: gabungkan dua subarray terurut
        i = j = k = 0
        while i < len(L) and j < len(R):
            if L[i] < R[j]:
                arr[k] = L[i]
                i += 1
            else:
                arr[k] = R[j]
                j += 1
            k += 1
        while i < len(L):
            arr[k] = L[i]
            i += 1
            k += 1
        while j < len(R):
            arr[k] = R[j]
            j += 1
            k += 1

# ====== Data Kecil (untuk lihat urutan & contoh Merge Sort) ======
data_kecil = [38, 27, 43, 3, 9, 82, 10]  # 7 elemen
print("Data kecil sebelum Merge Sort:", data_kecil)

start_kecil = time.time()       # Mulai hitung waktu eksekusi data kecil
merge_sort(data_kecil)
end_kecil = time.time()         # Selesai

print("Data kecil setelah Merge Sort:", data_kecil)
print("Waktu eksekusi data kecil:", end_kecil - start_kecil, "detik")
print("===================================")

# ====== Data Besar (untuk analisis performa) ======
data_besar = [random.randint(0, 100000) for _ in range(10000)]  # 10.000 angka acak

start_besar = time.time()         # Mulai hitung waktu eksekusi data besar
merge_sort(data_besar)            # Jalankan Merge Sort
end_besar = time.time()           # Selesai

print("Merge Sort selesai untuk 10.000 angka!")
print("Waktu eksekusi data besar:", end_besar - start_besar, "detik")