# Sesli Duygu Analizli Müzik Önerisi Asistanı

Proje Hakkında:
Bu proje; kullanıcıların sesli olarak anlık ruh hallerini (mutlu, hüzünlü, sakin vb.) sesli komutla anlatan, yapay zeka modelleriyle bu sesin analizini yapan ve tespit edilen duyguya en uygun Spotify şarkılarını otomatik olarak listeleyen web tabanlı bir yapay zeka asistanıdır.

Canlı Web Uygulaması Linki: [https://muzik-asistani-8wfokhdqqj7wunh33sa9ov.streamlit.app/](https://muzik-asistani-8wfokhdqqj7wunh33sa9ov.streamlit.app/)

Kullanılan Teknolojiler ve Altyapı:
1. Streamlit: Kullanıcı etkileşimi, ses kaydı alma ve şarkı listeleme arayüzü. Proje Streamlit Cloud üzerinde canlıya alınmıştır.
2. OpenAI Whisper (base modeli): Kullanıcının mikrofondan kaydettiği ses dosyasını Türkçe dil desteğiyle metne dönüştürür.
3. Duygu Analizi: Whisper modelinden gelen metin Türkçe kelime havuzları ve anahtar kelime eşleştirme mantığıyla taranarak duygu sınıflandırılması yapılır.
4. Spotify Web API ve Spotipy: Şarkı önerilerini çekmek için Spotipy kütüphanesi ile Spotify API'ye bağlanılır.
5. FFmpeg: Ses dosyalarının sunucu üzerinde doğru çözülebilmesi ve işlenebilmesi için kullanılan altyapıdır.

API Adresi ve Kimlik Bilgileri Nereden Alındı?
Spotify API (Client ID ve Client Secret) bilgileri Spotify Developer Dashboard ([https://developer.spotify.com/](https://developer.spotify.com/)) adresinden ücretsiz bir hesap oluşturularak alınmıştır. Güvenlik gereği bu bilgiler açık kaynak koda yazılmamış; Streamlit Cloud'un "Secrets" paneli üzerinden yönetilmektedir.

Proje Dosya Yapısı:
- app.py: Ana uygulama, Whisper ses işleme ve Spotify arama mantığını içeren Python betiği.
- requirements.txt: Python kütüphane bağımlılıkları.
- packages.txt: Bulut sunucu tarafında gerekli olan sistem paketleri (ffmpeg).
- index.html: Arayüzün sayfa yapılandırma ve web iskelet dosyası.
- README.md: Projenin tanıtım ve kullanım rehberi.

Terminalden (Yerel Bilgisayarda) Çalıştırma Rehberi:
Projeyi kendi bilgisayarınızda adım adım yerel olarak çalıştırmak için şu adımları izleyebilirsiniz:

1. Gereksinimleri Kontrol Edin:
Bilgisayarınızda Python (3.8 veya üzeri) kurulu olmalıdır. Ses işleme altyapısı için işletim sisteminizde FFmpeg aracının kurulu ve sistem yoluna (PATH) eklenmiş olması gerekir.

2. Proje Klasörüne Gidin:
Terminali (komut istemini) açın ve proje dosyalarınızın bulunduğu klasör dizinine gidin:
cd proje-klasorunun-yolu

3. Gerekli Python Kütüphanelerini Yükleyin:
Terminalde aşağıdaki komutu çalıştırarak gerekli tüm paketleri yükleyin:
pip install streamlit openai-whisper spotipy torch torchaudio

4. Uygulamayı Başlatın:
Kurulumlar tamamlandıktan sonra yerel sunucuyu ayağa kaldırmak için şu komutu yazın:
streamlit run app.py

Bu komut sonrasında tarayıcınız otomatik olarak açılacak ve uygulama http://localhost:8501 adresinde yerel olarak çalışmaya başlayacaktır.
