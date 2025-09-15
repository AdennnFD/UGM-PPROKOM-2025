# Data 5 siswa
nama1 = input("Masukkan nama siswa 1: ")
nilai1 = int(input("Masukkan nilai " + nama1 + ": "))

nama2 = input("Masukkan nama siswa 2: ")
nilai2 = int(input("Masukkan nilai " + nama2 + ": "))

nama3 = input("Masukkan nama siswa 3: ")
nilai3 = int(input("Masukkan nilai " + nama3 + ": "))

nama4 = input("Masukkan nama siswa 4: ")
nilai4 = int(input("Masukkan nilai " + nama4 + ": "))

nama5 = input("Masukkan nama siswa 5: ")
nilai5 = int(input("Masukkan nilai " + nama5 + ": "))
print()
print("Data kelulusan siswa")
if nilai1 >= 70:
    print(nama1, "Lulus Ujian")
elif nilai1 < 70:
    print(nama1, "Tidak Lulus Ujian")
else:
    print("Input nilai tidak valid")

if nilai2 >= 70:
    print(nama2, "Lulus Ujian")
elif nilai2 < 70:
    print(nama2, "Tidak Lulus Ujian")
else:
    print("Input nilai tidak valid")

if nilai3 >= 70:
    print(nama3, "Lulus Ujian")
elif nilai3 < 70:
    print(nama3, "Tidak Lulus Ujian")
else:
    print("Input nilai tidak valid")

if nilai4 >= 70:
    print(nama4, "Lulus Ujian")
elif nilai4 < 70:
    print(nama4, "Tidak Lulus Ujian")
else:
    print("Input nilai tidak valid")

if nilai5 >= 70:
    print(nama5, "Lulus Ujian")
elif nilai5 < 70:
    print(nama5, "Tidak Lulus Ujian")
else:
    print("Input nilai tidak valid")