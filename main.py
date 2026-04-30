playlist = []

def create_sample_playlist():

    global playlist
    playlist = [
        {"isim": "Shape of You", "sanatci": "Ed Sheeran", "sure": 3.53, "dinlenme": 2500},
        {"isim": "Blinding Lights", "sanatci": "The Weeknd", "sure": 3.20, "dinlenme": 3200},
        {"isim": "Someone You Loved", "sanatci": "Lewis Capaldi", "sure": 3.05, "dinlenme": 1800},
        {"isim": "Bad Habits", "sanatci": "Ed Sheeran", "sure": 3.51, "dinlenme": 2100},
        {"isim": "Dance Monkey", "sanatci": "Tones and I", "sure": 3.29, "dinlenme": 2900},
        {"isim": "Levitating", "sanatci": "Dua Lipa", "sure": 3.23, "dinlenme": 2700},
        {"isim": "Watermelon Sugar", "sanatci": "Harry Styles", "sure": 2.54, "dinlenme": 2300}
    ]
    print("✅ Örnek playlist oluşturuldu! (7 şarkı eklendi)")


def get_total_duration(songs):
    """
    Tüm şarkıların toplam süresini dakikada hesaplar
    Parametre: songs (şarkı listesi)
    Dönüş: toplam süre (dakika)
    """
    toplam_sure = 0
    for sarki in songs:
        toplam_sure += sarki["sure"]
    return round(toplam_sure, 2)


def get_most_played_song(songs):
    """
    En çok dinlenen şarkıyı bulur
    Parametre: songs (şarkı listesi)
    Dönüş: en çok dinlenen şarkı sözlüğü
    """
    en_cok_dinlenen = songs[0]
    max_dinlenme = songs[0]["dinlenme"]

    for sarki in songs:
        if sarki["dinlenme"] > max_dinlenme:
            max_dinlenme = sarki["dinlenme"]
            en_cok_dinlenen = sarki

    return en_cok_dinlenen


def get_average_duration(songs):
    """
    Şarkıların ortalama süresini hesaplar
    Parametre: songs (şarkı listesi)
    Dönüş: ortalama süre (dakika)
    """
    if len(songs) == 0:
        return 0

    toplam_sure = get_total_duration(songs)
    ortalama = toplam_sure / len(songs)
    return round(ortalama, 2)


def print_playlist(songs):
    """
    Playlisti düzenli şekilde yazdırır
    Parametre: songs (şarkı listesi)
    """
    print("\n🎵 MÜZİK PLAYLISTİ 🎵")
    print("=" * 70)
    print(f"{'Sıra':<4} {'Şarkı Adı':<20} {'Sanatçı':<15} {'Süre':<6} {'Dinlenme':<8}")
    print("-" * 70)

    for index, sarki in enumerate(songs, 1):
        print(f"{index:<4} {sarki['isim']:<20} {sarki['sanatci']:<15} "
              f"{sarki['sure']:<6.2f} {sarki['dinlenme']:<8,}")




def get_longest_song(songs):
    if not songs:
        return None

    en_uzun = songs[0]
    max_sure = songs[0]["sure"]

    for sarki in songs:
        if sarki["sure"] > max_sure:
            max_sure = sarki["sure"]
            en_uzun = sarki

    return en_uzun


def filter_by_artist(songs, sanatci_adi):
    """
    BONUS: Belirli sanatçıya göre filtreleme yapar
    Parametre: songs (şarkı listesi), sanatci_adi (aranan sanatçı)
    Dönüş: filtrelenmiş şarkı listesi
    """
    filtrelenmis = []
    for sarki in songs:
        if sanatci_adi.lower() in sarki["sanatci"].lower():
            filtrelenmis.append(sarki)
    return filtrelenmis


def sort_by_plays(songs):
    """
    BONUS: Dinlenme sayısına göre sıralama yapar (azalan)
    Parametre: songs (şarkı listesi)
    Dönüş: sıralanmış liste
    """
    # Bubble sort algoritması (öğrenme amaçlı)
    siralanmis = songs.copy()
    n = len(siralanmis)

    for i in range(n):
        for j in range(0, n - i - 1):
            if siralanmis[j]["dinlenme"] < siralanmis[j + 1]["dinlenme"]:
                # Şarkıları yer değiştir
                siralanmis[j], siralanmis[j + 1] = siralanmis[j + 1], siralanmis[j]

    return siralanmis


def print_statistics(songs):
    """
    Tüm istatistikleri tek seferde yazdırır
    Parametre: songs (şarkı listesi)
    """
    print("\n📊 PLAYLIST İSTATİSTİKLERİ 📊")
    print("=" * 50)
    print(f"📈 Toplam Şarkı Sayısı: {len(songs)}")
    print(f"⏱️  Toplam Süre: {get_total_duration(songs)} dakika")
    print(f"📊 Ortalama Süre: {get_average_duration(songs)} dakika")

    en_cok = get_most_played_song(songs)
    print(f"🔥 En Çok Dinlenen: {en_cok['isim']} ({en_cok['dinlenme']:,} dinlenme)")

    en_uzun = get_longest_song(songs)
    print(f"⏳ En Uzun Şarkı: {en_uzun['isim']} ({en_uzun['sure']:.2f} dk)")


def main():
    """
    Ana fonksiyon - Tüm methodları çalıştırır
    """
    print("🎶 MUSIC PLAYLIST ANALYSIS SYSTEM 🎶")
    print("Bilgisayar Programcılığı 1. Sınıf Ödevi")
    print("-" * 50)

    create_sample_playlist()

    print_playlist(playlist)

    print_statistics(playlist)

    print("\n🎯 DİNLENMEYE GÖRE SIRA (AZALAN):")
    siralanmis = sort_by_plays(playlist)
    print_playlist(siralanmis[:3])  # İlk 3'ü göster

    print("\n🎤 ED SHEERAN ŞARKILARI:")
    ed_songs = filter_by_artist(playlist, "Ed Sheeran")
    print_playlist(ed_songs)

    print("\n✅ Tüm analizler tamamlandı!")
    print("Teşekkürler! 👨‍💻")



if __name__ == "__main__":
    main()