# 🎙️ Sesli Duygu Analizli Müzik Önerisi Asistanı

## 📌 Proje Hakkında
Bu proje; kullanıcıların sesli olarak anlık ruh hallerini (mutlu, hüzünlü, sakin vb.) sesli komutla anlatan, yapay zekâ modelleriyle bu sesin analizini yapan ve tespit edilen duyguya en uygun Spotify şarkılarını otomatik olarak listeleyen web tabanlı bir yapay zekâ asistanıdır.

🔗 **Canlı Web Uygulaması Linki:** [https://muzik-asistani-8wfokhdqqj7wunh33sa9ov.streamlit.app/](https://muzik-asistani-8wfokhdqqj7wunh33sa9ov.streamlit.app/)

---

## 🛠️ Adım Adım Ne Yapıldı ve Hangi Teknolojiler Kullanıldı?

1. **Arayüz ve Dağıtım (Streamlit):**
   * Kullanıcı etkileşimi, ses kaydı alma ve şarkı listeleme ekranları **Streamlit** kütüphanesi ile tasarlanmıştır. Proje, **Streamlit Cloud** üzerinde bulut tabanlı olarak canlıya alınmıştır.

2. **Ses Analizi ve Konuşmayı Metne Dönüştürme (OpenAI Whisper):**
   * Kullanıcının mikrofondan kaydettiği ses dosyası, **OpenAI Whisper (`base` modeli)** kullanılarak Türkçe dil desteğiyle metne dönüştürülmüştür.

3. **Duygu Analizi (Sentiment Analysis):**
   * Whisper modelinden gelen metin Türkçeye uyarlanmış kelime havuzları ve anahtar kelime eşleştirme mantığıyla taranarak kullanıcının ruh hali (Pozitif, Negatif, Sakin) sınıflandırılmıştır.

4. **Müzik Entegrasyonu (Spotify Web API & Spotipy):**
   * Şarkı önerilerini çekmek için **Spotify Developer** platformu kullanılmıştır. Python tarafında **Spotipy** kütüphanesi ile Spotify API'ye bağlanılarak analiz edilen duyguya karşılık gelen arama terimleriyle şarkılar çekilmiştir.

5. **Ses İşleme Altyapısı (FFmpeg):**
   * Ses dosyalarının sunucu üzerinde doğru çözülebilmesi ve işlenebilmesi için **FFmpeg** ve ilgili sistem paketleri sisteme entegre edilmiştir.

---

## 🔑 API Adresi ve Kimlik Bilgileri Nereden Alındı?

* **Spotify API (Client ID ve Client Secret):**
  * Bu bilgiler [Spotify Developer Dashboard](https://developer.spotify.com/) adresinden ücretsiz bir hesap oluşturularak bir uygulama (`App`) tanımlandığı andan itibaren elde edilmiştir. 
  * Güvenlik (Security) gereği bu kimlik bilgileri açık kaynak koduna yazılmamış; canlı sistemde Streamlit Cloud'un **"Secrets"** paneli üzerinden güvenli bir şekilde projeye tanımlanmıştır.

---

## 📁 Proje Dosya Yapısı

Projenin deponuzdaki (GitHub) temel dosya dağılımı şu şekildedir:
* `app.py`: Ana uygulama, Whisper ses işleme ve Spotify arama mantığını içeren Python betiği.
* `requirements.txt`: Python kütüphane bağımlılıkları (`streamlit`, `openai-whisper`, `spotipy`, `torch`, `torchaudio`).
* `packages.txt`: Bulut sunucu tarafında gerekli olan sistem paketleri (`ffmpeg`, vb.).
* `index.html`: Arayüzün sayfa yapılandırma ve web iskelet dosyası.
* `README.md`: Projenin tanıtım ve kullanım rehberi.

---

## 💻 Terminalden (Yerel Bilgisayarda) Çalıştırma Rehberi

Projeyi kendi bilgisayarınızda adım adım yerel olarak çalıştırmak için şu adımları izleyebilirsiniz:

1. **Gereksinimleri Kontrol Edin:**
   * Bilgisayarınızda **Python** (3.8 veya üzeri) kurulu olmalıdır.
   * Ses işleme altyapısı için işletim sisteminizde **FFmpeg** aracının kurulu ve sistem yoluna (PATH) eklenmiş olması gerekir.

2. **Proje Klasörüne Gidin:**
   Terminali (komut istemini) açın ve proje dosyalarınızın bulunduğu klasör dizinine gidin:
   ```bash
   cd proje-klasorunun-yolu
   Gerekli Python Kütüphanelerini Yükleyin:
Terminalde aşağıdaki komutu çalıştırarak gerekli tüm paketleri yükleyin:
  *pip install streamlit openai-whisper spotipy torch torchaudio
Kurulumlar tamamlandıktan sonra yerel sunucuyu ayağa kaldırmak için şu komutu yazın:
  *streamlit run app.py
