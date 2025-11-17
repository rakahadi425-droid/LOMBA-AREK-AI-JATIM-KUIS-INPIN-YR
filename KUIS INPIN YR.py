import random
import time
import os

# ============================================================
#   DATA KOTA
# ============================================================
cities = [
    {"city": "Jakarta", "clue1": "Kota Metropolitan terbesar di Indonesia", "province": "DKI Jakarta"},
    {"city": "Surabaya", "clue1": "Kota Pahlawan", "province": "Jawa Timur"},
    {"city": "Bandung", "clue1": "Kota Kembang", "province": "Jawa Barat"},
    {"city": "Medan", "clue1": "Kota Melayu Deli", "province": "Sumatera Utara"},
    {"city": "Makassar", "clue1": "Kota Daeng", "province": "Sulawesi Selatan"},
    {"city": "Yogyakarta", "clue1": "Kota Pelajar", "province": "DI Yogyakarta"},
    {"city": "Denpasar", "clue1": "Kota Pariwisata internasional", "province": "Bali"},
    {"city": "Semarang", "clue1": "Kota Lumpia", "province": "Jawa Tengah"},
    {"city": "Palembang", "clue1": "Kota Pempek", "province": "Sumatera Selatan"},
    {"city": "Balikpapan", "clue1": "Kota Minyak", "province": "Kalimantan Timur"},
    {"city": "Banjarmasin", "clue1": "Kota Seribu Sungai", "province": "Kalimantan Selatan"},
    {"city": "Pontianak", "clue1": "Kota Khatulistiwa", "province": "Kalimantan Barat"},
    {"city": "Pekanbaru", "clue1": "Kota Bertuah", "province": "Riau"},
    {"city": "Padang", "clue1": "Kota Rendang", "province": "Sumatera Barat"},
    {"city": "Malang", "clue1": "Kota Apel", "province": "Jawa Timur"},
    {"city": "Manado", "clue1": "Kota Tinutuan", "province": "Sulawesi Utara"},
    {"city": "Kupang", "clue1": "Kota Karang", "province": "Nusa Tenggara Timur"},
    {"city": "Mataram", "clue1": "Gerbang Wisata Lombok", "province": "Nusa Tenggara Barat"},
    {"city": "Jayapura", "clue1": "Kota Port Numbay", "province": "Papua"},
    {"city": "Ambon", "clue1": "Kota Musik", "province": "Maluku"},
    {"city": "Ternate", "clue1": "Kota Rempah", "province": "Maluku Utara"},
    {"city": "Samarinda", "clue1": "Kota Tepian", "province": "Kalimantan Timur"},
    {"city": "Bogor", "clue1": "Kota Hujan", "province": "Jawa Barat"},
    {"city": "Solo", "clue1": "Kota Budaya", "province": "Jawa Tengah"},
    {"city": "Batu", "clue1": "Kota Wisata", "province": "Jawa Timur"},
    {"city": "Cirebon", "clue1": "Kota Udang", "province": "Jawa Barat"},
    {"city": "Tasikmalaya", "clue1": "Kota Santri", "province": "Jawa Barat"},
    {"city": "Tegal", "clue1": "Kota Bahari", "province": "Jawa Tengah"},
    {"city": "Purwokerto", "clue1": "Kota Satria", "province": "Jawa Tengah"},
    {"city": "Magelang", "clue1": "Kota Sejuta Bunga", "province": "Jawa Tengah"},
    {"city": "Jambi", "clue1": "Kota Bertuah Melayu", "province": "Jambi"},
    {"city": "Bengkulu", "clue1": "Kota Rafflesia", "province": "Bengkulu"},
    {"city": "Bandar Lampung", "clue1": "Gerbang Sumatera", "province": "Lampung"},
    {"city": "Serang", "clue1": "Kota Debus", "province": "Banten"},
    {"city": "Depok", "clue1": "Kota Belimbing", "province": "Jawa Barat"},
    {"city": "Sukabumi", "clue1": "Kota Dagdag", "province": "Jawa Barat"},
    {"city": "Gorontalo", "clue1": "Kota Serambi Madinah", "province": "Gorontalo"},
    {"city": "Kendari", "clue1": "Kota Lulo", "province": "Sulawesi Tenggara"},
    {"city": "Banda Aceh", "clue1": "Kota Serambi Mekah", "province": "Aceh"},
    {"city": "Lhokseumawe", "clue1": "Kota Petro Dollar", "province": "Aceh"},
    {"city": "Tarakan", "clue1": "Kota Paguntaka", "province": "Kalimantan Utara"},
    {"city": "Bitung", "clue1": "Kota Cakalang", "province": "Sulawesi Utara"},
    {"city": "Palu", "clue1": "Kota Teluk", "province": "Sulawesi Tengah"},
    {"city": "Bau-Bau", "clue1": "Kota Seribu Benteng", "province": "Sulawesi Tenggara"},
    {"city": "Parepare", "clue1": "Kota Cinta", "province": "Sulawesi Selatan"},
    {"city": "Singaraja", "clue1": "Kota Pendidikan Bali", "province": "Bali"},
    {"city": "Probolinggo", "clue1": "Kota Anggur dan Mangga", "province": "Jawa Timur"},
    {"city": "Kediri", "clue1": "Kota Tahu", "province": "Jawa Timur"},
    {"city": "Jember", "clue1": "Kota Karnaval", "province": "Jawa Timur"}
]


# ============================================================
#   DATA NEGARA
# ============================================================
countries = [
    {"country": "Indonesia", "clue1": "Nasi Goreng", "continent": "Asia"},
    {"country": "Japan", "clue1": "Sushi", "continent": "Asia"},
    {"country": "China", "clue1": "Peking Duck", "continent": "Asia"},
    {"country": "India", "clue1": "Curry", "continent": "Asia"},
    {"country": "Thailand", "clue1": "Pad Thai", "continent": "Asia"},
    {"country": "South Korea", "clue1": "Kimchi", "continent": "Asia"},
    {"country": "Saudi Arabia", "clue1": "Kabsa", "continent": "Asia"},
    {"country": "Italy", "clue1": "Pizza", "continent": "Eropa"},
    {"country": "France", "clue1": "Croissant", "continent": "Eropa"},
    {"country": "Spain", "clue1": "Paella", "continent": "Eropa"},
    {"country": "Germany", "clue1": "Bratwurst", "continent": "Eropa"},
    {"country": "Turkey", "clue1": "Kebab", "continent": "Eropa/Asia"},
    {"country": "Russia", "clue1": "Borscht", "continent": "Eropa/Asia"},
    {"country": "United Kingdom", "clue1": "Fish and Chips", "continent": "Eropa"},
    {"country": "United States", "clue1": "Burger", "continent": "Amerika Utara"},
    {"country": "Mexico", "clue1": "Taco", "continent": "Amerika Utara"},
    {"country": "Canada", "clue1": "Poutine", "continent": "Amerika Utara"},
    {"country": "Brazil", "clue1": "Feijoada", "continent": "Amerika Selatan"},
    {"country": "Argentina", "clue1": "Asado", "continent": "Amerika Selatan"},
    {"country": "Chile", "clue1": "Empanada", "continent": "Amerika Selatan"},
    {"country": "Egypt", "clue1": "Koshari", "continent": "Afrika"},
    {"country": "South Africa", "clue1": "Biltong", "continent": "Afrika"},
    {"country": "Morocco", "clue1": "Couscous", "continent": "Afrika"},
    {"country": "Ethiopia", "clue1": "Injera", "continent": "Afrika"},
    {"country": "Australia", "clue1": "Meat Pie", "continent": "Australia"},
    {"country": "New Zealand", "clue1": "Hangi", "continent": "Australia/Oceania"},
]


# ============================================================
#   HIGH SCORE HANDLING
# ============================================================
def load_highscore():
    if not os.path.isfile("highscore.txt"):
        return 0
    with open("highscore.txt", "r") as f:
        try:
            return int(f.read().strip())
        except:
            return 0


def save_highscore(score):
    with open("highscore.txt", "w") as f:
        f.write(str(score))


# ============================================================
#   GAME ENGINE (kota & negara digabung)
# ============================================================
def play_game(data_list, mode_name, level):
    print(f"\n=== MODE {mode_name.upper()} ({level.upper()}) ===")

    # Setting difficulty
    if level == "easy":
        lives = 5
        allow_second_clue = True
    elif level == "normal":
        lives = 3
        allow_second_clue = True
    else:  # hard
        lives = 1
        allow_second_clue = False

    score = 0

    highscore = load_highscore()
    print(f"High Score Saat Ini: {highscore}\n")

    while lives > 0:
        data = random.choice(data_list)

        if mode_name == "Kota":
            answer_true = data["city"].lower()
            clue1 = data["clue1"]
            clue2 = data["province"]
        else:
            answer_true = data["country"].lower()
            clue1 = data["clue1"]
            clue2 = data["continent"]

        print(f"Clue 1: {clue1}")
        user = input("Jawaban kamu: ").strip().lower()

        if user == answer_true:
            print("Benar! +10 poin\n")
            score += 10
            continue

        if allow_second_clue:
            print(f"Clue 2: {clue2}")
            user2 = input("Jawaban kamu: ").strip().lower()

            if user2 == answer_true:
                print("Benar! +5 poin\n")
                score += 5
                continue

        lives -= 1
        score -= 5
        print(f"Salah! -5 poin. Jawaban benar: {answer_true.title()}")
        print(f"Sisa nyawa: {lives}\n")

    print("\n=== GAME OVER ===")
    print(f"Skor akhir: {score}")

    if score > highscore:
        print("🎉 Selamat! Kamu mencetak High Score baru!")
        save_highscore(score)
    else:
        print("Coba lagi untuk mengalahkan High Score!")

    print("==========================================\n")


# ============================================================
#   MAIN MENU
# ============================================================
def main():
    while True:
          # Meminta nama pengguna
        player = input("Masukkan nama kamu: ").strip()
        if not player:
            player = "Pemain"
        print(f"\nSelamat datang, {player}!\n")
        print("=== GAME TEBAK NAMA ===")
        print("1. Tebak Kota di Indonesia (Clue: Nama Julukan dan Nama Provinsi)")
        print("2. Tebak Negara (Clue: Nama Makanan Khas dan Nama Benua)")
        print("0. Keluar")

        mode = input("Pilih mode: ")

        if mode == "0":
            print("Terima kasih sudah bermain!")
            break
        elif mode not in ["1", "2"]:
            print("Pilihan tidak valid!")
            continue

        print("\nPilih Tingkat Kesulitan")
        print("1. Easy")
        print("2. Normal")
        print("3. Hard")

        diff_choice = input("Pilih (1/2/3): ")

        level_map = {"1": "easy", "2": "normal", "3": "hard"}

        if diff_choice not in level_map:
            print("Pilihan salah, kembali ke menu...\n")
            continue

        level = level_map[diff_choice]

        if mode == "1":
            play_game(cities, "Kota", level)
        else:
            play_game(countries, "Negara", level)


if __name__ == "__main__":
    main()

