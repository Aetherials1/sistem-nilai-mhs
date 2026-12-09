students = [
    ["2531001", "Andi", 80, 75, 88, 14],
    ["2531002", "Siti", 90, 85, 92, 13],
    ["2531003", "Budi", 70, 60, 55, 12],
    ["2531004", "Rina", 85, 78, 80, 9],
    ["2531005", "Dewi", 60, 50, 40, 14],
    ["2531006", "Yoga", 75, 82, 70, 11],
]

grade_names = ["A", "A-", "B+", "B", "B-", "C+", "C", "D", "E"]
grade_limits = [85, 80, 75, 70, 65, 60, 55, 45, 0]
grade_count = [0, 0, 0, 0, 0, 0, 0, 0, 0]


# ini buat validasi input angka biar ga crash kalo user iseng ngetik huruf
def input_number(prompt, min_val, max_val):
    while True:
        text = input(prompt)
        try:
            num = int(text)
        except ValueError:
            print("Harus masukin angka ya, jangan huruf.")
            continue

        if num < min_val or num > max_val:
            print(f"Angkanya harus di antara {min_val} sampai {max_val}.")
            continue

        return num


# ini utk ngecek npm biar pas 7 digit angka dan belum dipake orang lain
def input_npm():
    while True:
        npm = input("Masukkan NPM (7 digit): ").strip()
        if len(npm) != 7 or not npm.isdigit():
            print("NPM harus 7 digit angka.")
            continue

        if find_student(npm) is not None:
            print("NPM udah terdaftar, coba pake yang lain.")
            continue

        return npm


# biar nama ga kosong doang pas diinput
def input_name():
    while True:
        name = input("Masukkan Nama: ").strip()
        if name == "":
            print("Nama ga boleh kosong.")
            continue
        return name


# ini utk hitung nilai akhir sesuai bobot soal (20% tugas, 30% uts, 50% uas)
def calculate_final_score(assignment, midterm, final_exam):
    score = (0.20 * assignment) + (0.30 * midterm) + (0.50 * final_exam)
    return round(score, 2)


# nentuin huruf mutu, cek kehadiran dulu soalnya kalo < 11 auto E
def get_grade(final_score, attendance):
    if attendance < 11:
        return "E"

    if final_score >= grade_limits[0]:
        return grade_names[0]
    elif final_score >= grade_limits[1]:
        return grade_names[1]
    elif final_score >= grade_limits[2]:
        return grade_names[2]
    elif final_score >= grade_limits[3]:
        return grade_names[3]
    elif final_score >= grade_limits[4]:
        return grade_names[4]
    elif final_score >= grade_limits[5]:
        return grade_names[5]
    elif final_score >= grade_limits[6]:
        return grade_names[6]
    elif final_score >= grade_limits[7]:
        return grade_names[7]
    else:
        return grade_names[8]


# cek lulus apa ngulang, minimal C baru lulus
def get_status(grade):
    if grade == "D" or grade == "E":
        return "TIDAK LULUS"
    else:
        return "LULUS"


# nyari data mahasiswa berdasarkan npm, kalo ketemu langsung break
def find_student(npm):
    for s in students:
        if s[0] == npm:
            return s
            break
    return None


# buat ngeprint tabel biar rapi dan sejajar
def print_table(data_list):
    print(f"\n{'NPM':<9} {'Nama':<10} {'Tugas':>5} {'UTS':>5} {'UAS':>5} {'Hadir':>5} {'NA':>7} {'Huruf':<14} {'Ket':<12}")
    print("-" * 80)

    for s in data_list:
        na = calculate_final_score(s[2], s[3], s[4])
        grade = get_grade(na, s[5])
        status = get_status(grade)

        # kalo hadirnya kurang dari 11 tambahin keterangan kehadiran
        if s[5] < 11:
            grade_text = "E (kehadiran)"
        else:
            grade_text = grade

        print(f"{s[0]:<9} {s[1]:<10} {s[2]:>5} {s[3]:>5} {s[4]:>5} {s[5]:>5} {na:>7.2f} {grade_text:<14} {status:<12}")


# nampilin pilihan menu utama
def show_menu():
    print("\n=== SISTEM PENGOLAHAN NILAI MAHASISWA ===")
    print("1. Lihat daftar nilai")
    print("2. Tambah mahasiswa")
    print("3. Ubah nilai mahasiswa")
    print("4. Cari mahasiswa")
    print("5. Statistik kelas")
    print("6. Peringkat 3 besar")
    print("0. Keluar")


# menu 1: liat semua data nilai
def show_all_students():
    if len(students) == 0:
        print("\nData mahasiswa masih kosong.")
        return
    print_table(students)


# menu 2: nambah mahasiswa baru ke list students
def add_student():
    print("\n-- Tambah Mahasiswa --")
    npm = input_npm()
    name = input_name()
    assignment = input_number("Nilai Tugas (0-100): ", 0, 100)
    midterm = input_number("Nilai UTS (0-100): ", 0, 100)
    final_exam = input_number("Nilai UAS (0-100): ", 0, 100)
    attendance = input_number("Jumlah Hadir (0-14): ", 0, 14)

    new_data = [npm, name, assignment, midterm, final_exam, attendance]
    students.append(new_data)
    print(f"\nBerhasil nambahin {name}!")


# menu 3: ubah salah satu komponen nilai mahasiswa
def edit_student():
    if len(students) == 0:
        print("\nData mahasiswa masih kosong.")
        return

    print("\n-- Ubah Nilai Mahasiswa --")
    npm = input("Masukkan NPM yang mau diubah: ").strip()
    s = find_student(npm)

    if s is None:
        print("NPM ga ketemu.")
        return

    print(f"Ketemu: {s[0]} - {s[1]}")
    print("1. Tugas | 2. UTS | 3. UAS | 4. Hadir")
    pilih = input_number("Pilih yang mau diubah (1-4): ", 1, 4)

    if pilih == 1:
        s[2] = input_number("Nilai Tugas baru (0-100): ", 0, 100)
    elif pilih == 2:
        s[3] = input_number("Nilai UTS baru (0-100): ", 0, 100)
    elif pilih == 3:
        s[4] = input_number("Nilai UAS baru (0-100): ", 0, 100)
    else:
        s[5] = input_number("Jumlah Hadir baru (0-14): ", 0, 14)

    print("Nilai berhasil diupdate!")


# menu 4: cari mahasiswa pake npm atau potongan nama (bebas huruf besar/kecil)
def search_student():
    if len(students) == 0:
        print("\nData mahasiswa masih kosong.")
        return

    print("\n-- Cari Mahasiswa --")
    keyword = input("Cari NPM atau Nama: ").strip().lower()
    found_list = []

    for s in students:
        if keyword in s[0].lower() or keyword in s[1].lower():
            found_list.append(s)

    if len(found_list) == 0:
        print("Ga ada data yang cocok.")
    else:
        print_table(found_list)


# menu 5: ngitung rata-rata, nilai tertinggi/terendah, lulus/ga, sama distribusi huruf
def show_statistics():
    total = len(students)
    if total == 0:
        print("\nData masih kosong, belum bisa ngitung statistik.")
        return

    # reset dulu itungannya biar ga numpuk sama hasil sebelumnya
    for i in range(len(grade_count)):
        grade_count[i] = 0

    total_score = 0
    max_score = -1
    max_name = ""
    min_score = 101
    min_name = ""
    lulus = 0
    tidak_lulus = 0

    for s in students:
        na = calculate_final_score(s[2], s[3], s[4])
        grade = get_grade(na, s[5])
        status = get_status(grade)

        total_score += na

        if na > max_score:
            max_score = na
            max_name = s[1]

        if na < min_score:
            min_score = na
            min_name = s[1]

        if status == "LULUS":
            lulus += 1
        else:
            tidak_lulus += 1

        # masukin ke list grade_count sesuai huruf mutunya
        for i in range(len(grade_names)):
            if grade == grade_names[i]:
                grade_count[i] += 1
                break

    avg = total_score / total

    # gabungin huruf mutu yang jumlahnya lebih dari 0 aja
    distribusi = ""
    for i in range(len(grade_names)):
        if grade_count[i] > 0:
            distribusi += f"{grade_names[i]}={grade_count[i]}  "

    print("\n-- Statistik Kelas --")
    print(f"Jumlah mahasiswa : {total}")
    print(f"Rata-rata kelas  : {avg:.2f}")
    print(f"Tertinggi        : {max_name} ({max_score:.2f})")
    print(f"Terendah         : {min_name} ({min_score:.2f})")
    print(f"Lulus            : {lulus}")
    print(f"Tidak lulus      : {tidak_lulus}")
    print(f"Distribusi       : {distribusi.strip()}")


# menu 6: nyari top 3 manual pake loop, ga boleh pake sort() soalnya
def show_top_three():
    print("\nPERINGKAT 3 BESAR")
    if len(students) == 0:
        print("Data mahasiswa masih kosong.")
        return

    picked_npm = []

    for rank in range(1, 4):
        best_student = None
        best_score = -1

        for s in students:
            # yang hadirnya < 11 auto E, jadi skip aja ga ikut peringkat
            if s[5] < 11:
                continue

            # kalo udah masuk peringkat atasnya, skip biar ga dobel
            if s[0] in picked_npm:
                continue

            na = calculate_final_score(s[2], s[3], s[4])
            if na > best_score:
                best_score = na
                best_student = s

        if best_student is None:
            break

        picked_npm.append(best_student[0])
        print(f"{rank}. {best_student[1]:<10} {best_score:.2f}")


# fungsi utama buat jalanin programnya terus-terusan sampe user milih 0
def main():
    while True:
        show_menu()
        menu = input_number("Pilih menu (0-6): ", 0, 6)

        if menu == 1:
            show_all_students()
        elif menu == 2:
            add_student()
        elif menu == 3:
            edit_student()
        elif menu == 4:
            search_student()
        elif menu == 5:
            show_statistics()
        elif menu == 6:
            show_top_three()
        else:
            print("Program selesai, makasih!")
            break

main()