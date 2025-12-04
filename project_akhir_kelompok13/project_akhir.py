users = ["admin", "1234"]

kategori = {
    "banjir": {
        "target": 120_000_000,
        "total": 0,
        "donatur": {}
    },
    "kebakaran": {
        "target": None,
        "total": 0,
        "donatur": {}
    },
    "santunan": {
        "target": 50_000_000,
        "total": 0,
        "donatur": {}
    }
}
pengeluaran = []

def format_rp(n: int):
    return f"Rp {n:,}".replace(",", ".")

def total_semua_kategori():
    return sum(cat["total"] for cat in kategori.values())

def tampil_status_kategori():
    print("\n===== STATUS KATEGORI =====")
    for idx, (nama, data) in enumerate(kategori.items(), start=1):
        target = data["target"]
        total = data["total"]
        if target is None:
            target_str = "Tidak terbatas"
            keterangan = f"total {format_rp(total)}"
        else:
            sisa = target - total
            target_str = format_rp(target)
            if total < target:
                keterangan = f"terkumpul {format_rp(total)} — kurang {format_rp(sisa)}"
            elif total == target:
                keterangan = f"terkumpul {format_rp(total)} — tercapai"
            else:  # total > target
                keterangan = f"terkumpul {format_rp(total)} — terlampaui"
        print(f"{idx}. {nama} -> target: {target_str} | {keterangan}")
    print("===========================\n")

def pilih_kategori(prompt="Pilih kategori (ketik nama atau nomor): "):
    keys = list(kategori.keys())
    for i, k in enumerate(keys, start=1):
        data = kategori[k]
        t = data["target"]
        total = data["total"]

        # --- Bagian status ---
        if t is None:
            status = "Tidak terbatas"
        else:
            if total < t:
                status = f"Belum tercapai (kurang {format_rp(t - total)})"
            elif total == t:
                status = "Tercapai"
            else:
                status = f"Terlampaui ({format_rp(total - t)})"

        # --- Print menu ---
        target_str = "Tidak terbatas" if t is None else format_rp(t)
        print(
            f"{i}. {k} | target: {target_str} | total: {format_rp(total)} | status: {status}"
        )

    pilihan = input(prompt).strip()
    if pilihan.isdigit():
        i = int(pilihan) - 1
        if 0 <= i < len(keys):
            return keys[i]

    low = pilihan.lower()
    for k in keys:
        if k.lower() == low:
            return k

    print("Kategori tidak valid! ikuti sesuai instruksi.")
    return None


def tambah_donasi():
    print("\n=== TAMBAH DONASI ===")
    nama_kat = pilih_kategori()
    if nama_kat is None:
        return
    donatur_dict = kategori[nama_kat]["donatur"]  
    while True:
        pilih_nama = input("apakah anda ingin mencantumkan nama? (y/n): ").lower()
        if pilih_nama == 'y':
            nama_donatur = (input("Masukkan nama donatur: ")).strip()
            if not nama_donatur:
                print("Nama tidak boleh kosong.")
            elif nama_donatur.isdigit():
                print("Nama tidak boleh angka/kode lain.")
            elif any(not c.isalpha() and c != " " for c in nama_donatur):
                print("Nama hanya boleh berisi huruf dan spasi.")
            else:
                break
        elif pilih_nama == 'n':
                existing = [n for n in donatur_dict.keys() if n.startswith("anonim")]
                nomor = len(existing) + 1
                nama_donatur = f"anonim{nomor}"
                print(f"Donatur anonim dicatat sebagai: {nama_donatur}")
                break
        else:
            print("Pilihan tidak valid. harus berupa (y/n)")


    while True:
        try:
            nominal = int(input("Masukkan nominal donasi (angka tanpa titik/koma): "))
            if nominal <= 0:
                print("Nominal harus positif.")
            elif nominal < 500:
                print("Nominal minimal Rp 500.")
            else:
                break
        except ValueError:
            print("Nominal harus angka dan tidak boleh ada tanda baca lainnya.")

    donatur_dict = kategori[nama_kat]["donatur"]
    if nama_donatur in donatur_dict:
        while True:
            ans = input(f"{nama_donatur} sudah pernah donasi di kategori {nama_kat}. Tambah nominal? (y/n): ").lower()
            if ans == 'y':
                donatur_dict[nama_donatur] += nominal
                kategori[nama_kat]["total"] += nominal
                print(f"Donasi ditambahkan. Total {nama_donatur} di {nama_kat}: {format_rp(donatur_dict[nama_donatur])}")
                break
            elif ans == 'n':
                print("Donasi dibatalkan.")
                break
            else:
                print("Pilihan tidak valid. (y/n)")
    else:
        donatur_dict[nama_donatur] = nominal
        kategori[nama_kat]["total"] += nominal
        print(f"Donatur baru ditambahkan: {nama_donatur} -> {format_rp(nominal)} pada kategori {nama_kat}")

    t = kategori[nama_kat]["target"]
    tot = kategori[nama_kat]["total"]
    if t is not None:
        if tot == t:
            print(f"Perhatian: kategori '{nama_kat}' telah tercapai ({format_rp(t)}).")
        elif tot > t:
            print(f"Perhatian: kategori '{nama_kat}' telah terlampaui (target: {format_rp(t)}, terkumpul: {format_rp(tot)}).")

def tampilkan_daftar_donatur_kategori():
    print("\n=== DAFTAR DONATUR PER KATEGORI ===")
    k = pilih_kategori()
    if k is None:
        return

    donatur = kategori[k]["donatur"]

    if not donatur:
        print(f"Belum ada donasi pada kategori {k}.")
    else:
        print(f"\n-- Donatur untuk kategori {k} --")
        for nama, nominal in donatur.items():
            print(f"{nama} : {format_rp(nominal)}")
        print(f"Total terkumpul di {k}: {format_rp(kategori[k]['total'])}")

    print(f"\n-- Pengeluaran untuk kategori {k} --")

    ada_pengeluaran = False
    for kat, nama_peng, nominal in pengeluaran:
        if kat == k:
            print(f"{nama_peng} : {format_rp(nominal)}")
            ada_pengeluaran = True

    if not ada_pengeluaran:
        print("Tidak ada pengeluaran untuk kategori ini.")
    else:
        total_peng_kat = sum(nom for kat, _, nom in pengeluaran if kat == k)
        print(f"Total pengeluaran: {format_rp(total_peng_kat)}")

    print("-------------------------------\n")


def total_donasi_dan_pengeluaran():
    total_per_kategori = {nama: data["total"] for nama, data in kategori.items()}
    total_donasi = sum(total_per_kategori.values())
    total_pengeluaran = sum(nom for _, _, nom in pengeluaran)
    print("\n===== TOTAL DONASI & PENGELUARAN =====")
    for nama, total in total_per_kategori.items():
        print(f"{nama:12}: {format_rp(total)}")
    print("-------------------------------------")
    print(f"Total donasi masuk     : {format_rp(total_donasi)}")
    print(f"Total pengeluaran      : {format_rp(total_pengeluaran)}")
    print(f"Saldo saat ini         : {format_rp(total_donasi - total_pengeluaran)}")
    print("======================================\n")

def daftar_pengeluaran():
    if not pengeluaran:
        print("Belum ada pengeluaran tercatat.")
        return
    print("\n===== RIWAYAT PENGELUARAN =====")
    for i, (kat, alasan, nom) in enumerate(pengeluaran, start=1):
        print(f"{i}. [{kat}] {alasan} : {format_rp(nom)}")
    print("================================\n")

def kurangi_donasi():
    print("\n=== KURANGI DONASI (BUAT PENGELUARAN) ===")
    if total_semua_kategori() <= 0:
        print("Tidak ada saldo yang bisa dikurangi.")
        return
    nama_kat = pilih_kategori()
    if nama_kat is None:
        return
    data = kategori[nama_kat]
    if data["total"] <= 0:
        print(f"Tidak ada dana di kategori {nama_kat} untuk dikurangi.")
        return
    alasan = input("Untuk keperluan apa pengurangan dilakukan? ").strip()
    if not alasan:
        print("Alasan tidak boleh kosong.")
        return
    while True:
        try:
            nominal = int(input("Masukkan nominal yang ingin dikurangi: "))
            if nominal <= 0:
                print("Nominal harus positif.")
            elif nominal > data["total"]:
                print("Nominal melebihi total dana di kategori ini.")
            else:
                break
        except ValueError:
            print("Nominal harus angka.")
    data["total"] -= nominal

    pengeluaran.append((nama_kat, alasan, nominal))
    print(f"Pengurangan tercatat: {format_rp(nominal)} dari kategori {nama_kat} untuk '{alasan}'.")

def hapus_donatur():
    print("\n=== HAPUS DONATUR ===")
    nama_kat = pilih_kategori()
    if nama_kat is None:
        return
    donatur = kategori[nama_kat]["donatur"]
    if not donatur:
        print("Tidak ada donatur di kategori ini.")
        return
    nama = input("Masukkan nama donatur yang ingin dihapus: ").strip()
    if nama not in donatur:
        print("Nama donatur tidak ditemukan di kategori ini.")
        return
    while True:
        konf = input(f"Yakin ingin menghapus {nama} dari kategori {nama_kat}? (y/n): ").lower()
        if konf == 'y':
            amount = donatur.pop(name := nama)
            kategori[nama_kat]["total"] -= amount
            print(f"Donatur {name} dihapus. Jumlah {format_rp(amount)} dikurangi dari total kategori.")
            break
        elif konf == 'n':
            print("Penghapusan dibatalkan.")
            break
        else:
            print("Pilihan tidak valid. harus berupa (y/n)")

def edit_nominal_donatur():
    print("\n=== EDIT NOMINAL DONATUR ===")
    nama_kat = pilih_kategori()
    if nama_kat is None:
        return
    donatur = kategori[nama_kat]["donatur"]
    if not donatur:
        print("Tidak ada donatur di kategori ini.")
        return
    nama = input("Masukkan nama donatur yang ingin diedit: ").strip()
    if nama not in donatur:
        print("Nama tidak ditemukan.")
        return

    print("1. Tambah nominal")
    print("2. Kurangi nominal")
    pilihan = input("Pilih (1/2): ").strip()
    try:
        if pilihan == "1":
            tambahan = int(input("Masukkan nominal tambahan: "))
            if tambahan <= 0:
                print("Nominal harus positif.")
                return
            donatur[nama] += tambahan
            kategori[nama_kat]["total"] += tambahan
            print(f"Total donasi {nama} di {nama_kat} sekarang: {format_rp(donatur[nama])}")
        elif pilihan == "2":
            pengurangan = int(input("Masukkan nominal pengurangan: "))
            if pengurangan <= 0:
                print("Nominal harus positif.")
                return
            if pengurangan > donatur[nama]:
                print("Pengurangan melebihi kontribusi donatur. Batalkan.")
                return
            donatur[nama] -= pengurangan
            kategori[nama_kat]["total"] -= pengurangan
            print(f"Total donasi {nama} di {nama_kat} sekarang: {format_rp(donatur[nama])}")

        else:
            print("Pilihan tidak valid.")
    except ValueError:
        print("Nominal harus angka!")

def login():
    print("\n=== LOGIN PENERIMA ===")
    u = input("Username: ")
    p = input("Password: ")
    if u == users[0] and p == users[1]:
        print("Login berhasil!")
        return True
    else:
        print("Username atau password salah!")
        return False

def ganti_akun():
    print("\n=== UBAH AKUN ===")
    u = input("Masukkan username lama: ")
    p = input("Masukkan password lama: ")
    if u == users[0] and p == users[1]:
        while True:
            new_user = input("Masukkan username baru: ")
            new_pass = input("Masukkan password baru: ")
            jum_pass = len(new_pass)
            if not new_user or not new_pass:
                print("Username dan password baru tidak boleh kosong!")
            elif new_user == users[0] and new_pass == users[1]:
                print("Username dan password baru tidak boleh sama dengan yang lama!")
            elif jum_pass < 4:
                print("Password baru minimal 4 karakter!")
            else:
                users[0] = new_user
                users[1] = new_pass
                print("Akun berhasil diubah!")
                return
    else:
        print("Username atau password lama salah!")

def tambah_kategori_baru():
    print("\n=== TAMBAH KATEGORI BARU ===")
    while True:
        nama = input("Masukkan nama kategori baru (idealnya tanpa spasi): ").strip().lower()
        if not nama:
            print("Nama katagori tidak boleh kosong.")
        elif nama.isdigit():
            print("Nama tidak boleh angka/kode lain.")
        elif any(not c.isalpha() and c != " " for c in nama):
            print("Nama hanya boleh berisi huruf dan spasi.")
        elif nama in kategori:
            print("Kategori sudah ada.silahkan masukkan nama katagori lain.")
        else:
            t = input("Apakah kategori ini punya target? (y/n): ").lower()
            if t == 'y':
                try:
                    target = int(input("Masukkan target (angka): "))
                    if target <= 0:
                        print("Target harus positif.")
                        continue
                    break
                except ValueError:
                    print("Target harus angka.tanpa titik/koma dan tanda baca lainnya.")
            elif t == 'n':
                target = None
                break
            else:
                print("Pilihan tidak valid.")
    kategori[nama] = {"target": target, "total": 0, "donatur": {}}
    print(f"Kategori '{nama}' berhasil ditambahkan.")

def hapus_kategori():
    print("\n=== HAPUS KATEGORI ===")
    nama_kat = pilih_kategori("Pilih kategori yang ingin dihapus (nama/nomor): ")
    if nama_kat is None:
        return
    while True:
        konf = input(f"Yakin ingin menghapus kategori '{nama_kat}' beserta semua data donatur & totalnya? (y/n): ").lower()
        if konf == 'y':
            kategori.pop(nama_kat)
            print(f"Kategori '{nama_kat}' dihapus.")
            break
        elif konf == 'n':
            print("Penghapusan dibatalkan.")
            break
        else:
            print("Pilihan tidak valid. harus berupa(y/n)")

def menu_donatur():
    while True:
        print("""
===== MENU DONATUR =====
1. Tambah Donasi
2. Tampilkan Daftar Donatur per Kategori
3. Lihat Status Kategori
4. Keluar
""")
        pilih = input("Pilih menu: ").strip()
        if pilih == '1':
            tambah_donasi()
        elif pilih == '2':
            tampilkan_daftar_donatur_kategori()
        elif pilih == '3':
            tampil_status_kategori()
        elif pilih == '4':
            print("Kembali ke menu utama.")
            break
        else:
            print("Pilihan tidak valid.masukkan nomer yang sesuai. tanpa spasi dan tanda baca lainnya.")

def menu_penerima():
    if not login():
        return
    while True:
        print("""
===== MENU PENERIMA =====
1. Tambah Donasi (via penerima)
2. Kurangi Donasi (buat pengeluaran)
3. Tampilkan Daftar Donatur per Kategori
4. Total Donasi dan Pengeluaran
5. Daftar Pengeluaran
6. Hapus Donatur
7. Edit Nominal Donatur
8. Tambah Kategori Baru
9. Hapus Kategori
10. ubah username dan sandi Akun
11. Keluar
""")
        pilih = input("Pilih menu: ").strip()
        if pilih == '1':
            tambah_donasi()
        elif pilih == '2':
            kurangi_donasi()
        elif pilih == '3':
            tampilkan_daftar_donatur_kategori()
        elif pilih == '4':
            total_donasi_dan_pengeluaran()
        elif pilih == '5':
            daftar_pengeluaran()
        elif pilih == '6':
            hapus_donatur()
        elif pilih == '7':
            edit_nominal_donatur()
        elif pilih == '8':
            tambah_kategori_baru()
        elif pilih == '9':
            hapus_kategori()
        elif pilih == '10':
            ganti_akun()
        elif pilih == '11':
            print("Kembali ke menu utama.")
            break
        else:
            print("Pilihan tidak valid.masukkan nomer yang sesuai. tanpa spasi dan tanda baca lainnya.")

while True:
    print("=== PROGRAM DONASI ONLINE ===")
    print("""
MASUKKAN SIAPA ANDA
1. Donatur
2. Penerima
3. Lihat Status Kategori
4. Keluar
""")
    pengguna = input("Pilih menu (1/2/3/4): ").strip()
    if pengguna == '1':
        menu_donatur()
    elif pengguna == '2':
        menu_penerima()
    elif pengguna == '3':
        tampil_status_kategori()
    elif pengguna == '4':
        print("Program selesai. Terima kasih.")
        break
    else:
        print("Pilihan tidak valid.masukkan nomer yang sesuai. tanpa spasi dan tanda baca lainnya.")