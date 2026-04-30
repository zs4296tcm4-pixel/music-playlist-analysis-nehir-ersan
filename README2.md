# Music Playlist Analysis System

Bu uygulama, bir müzik çalma listesindeki verileri analiz etmek ve yönetmek için Python diliyle geliştirilmiştir. Veriler, liste içerisinde sözlükler (list of dictionaries) yapısıyla dinamik olarak işlenmektedir.

## 🚀 Proje Amacı
Bu çalışma, Python'da metot (fonksiyon) kullanımı, veri yapıları yönetimi ve temel algoritma mantığını (sıralama, filtreleme) pekiştirmek amacıyla hazırlanmıştır.

## 🛠 Kullanılan Methodlar

### Temel Fonksiyonlar
*   *create_sample_playlist()*: Sistem için 7 adet örnek şarkı içeren başlangıç verisini oluşturur.
*   *get_total_duration(songs)*: Tüm listenin toplam süresini hesaplar.
*   *get_most_played_song(songs)*: En çok dinlenen (popüler) şarkıyı tespit eder.
*   *get_average_duration(songs)*: Şarkıların süre ortalamasını bulur.
*   *print_playlist(songs)*: Çalma listesini tablo formatında, düzenli bir şekilde ekrana yazdırır.

### Bonus Özellikler
*   *get_longest_song(songs)*: Süresi en uzun olan şarkıyı bulur.
*   *filter_by_artist(songs, sanatci_adi)*: İsmi girilen sanatçıya ait şarkıları filtreleyerek listeler.
*   *sort_by_plays(songs): Şarkıları dinlenme sayılarına göre **Bubble Sort* algoritması ile büyükten küçüğe sıralar.
*   *print_statistics(songs)*: Tüm analiz sonuçlarını özet bir rapor halinde sunar.

## 💻 Çalıştırma
Projeyi çalıştırmak için aşağıdaki komutu terminale yazmanız yeterlidir:
```bash
python main.py
