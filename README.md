# Sesli Duygu Analizli Müzik Önerisi Asistanı

Proje Hakkında:
Bu proje; kullanıcıların sesli olarak anlık ruh hallerini (mutlu, hüzünlü, sakin vb.) sesli komutla anlatan, yapay zeka modelleriyle bu sesin analizini yapan ve tespit edilen duyguya en uygun Spotify şarkılarını otomatik olarak listeleyen web tabanlı bir yapay zeka asistanıdır.

Canlı Web Uygulaması Linki: https://muzik-asistani-8wfokhdqqj7wunh33sa9ov.streamlit.app/

Kullanılan Teknolojiler ve Altyapı:
1. Streamlit: Kullanıcı etkileşimi, ses kaydı alma ve şarkı listeleme arayüzü. Proje Streamlit Cloud üzerinde canlıya alınmıştır.
2. OpenAI Whisper (base modeli): Kullanıcının mikrofondan kaydettiği ses dosyasını Türkçe dil desteğiyle metne dönüştürür.
3. Duygu Analizi: Whisper modelinden gelen metin Türkçe kelime havuzları ve anahtar kelime eşleştirme mantığıyla taranarak duygu sınıflandırılması yapılır.
4. Spotify Web API ve Spotipy: Şarkı önerilerini çekmek için Spotipy kütüphanesi ile Spotify API'ye bağlanılır.
5. FFmpeg: Ses dosyalarının sunucu üzerinde doğru çözülebilmesi ve işlenebilmesi için kullanılan altyapıdır.

Spotify API ve Kimlik Bilgileri Hakkında:
- Canlı Uygulamayı Kullananlar İçin: Canlı web sitesi üzerinden projeyi test eden veya kullanan ziyaretçilerin kendi Spotify API anahtarlarını almasına gerek yoktur. Sistem arka planda bulut sunucunun güvenli kimlik bilgilerini kullanır.
- Projeyi Yerelde Çalıştıranlar İçin: Projeyi kendi bilgisayarında (localhost) geliştirmek veya çalıştırmak isteyenlerin Spotify Developer Dashboard (https://developer.spotify.com/) üzerinden ücretsiz bir hesap açıp kendi Client ID ve Client Secret bilgilerini alması gereklidir.
- Güvenlik: API anahtarları güvenlik gereği kaynak kodunda açıkça saklanmaz; canlı sistemde Streamlit Cloud'un "Secrets" paneli aracılığıyla güvenli bir şekilde yönetilir.

Proje Dosya Yapısı:
- app.py: Ana uygulama, Whisper ses işleme ve Spotify arama mantığını içeren Python betiği.
- requirements.txt: Python kütüphane bağımlılıkları.
- packages.txt: Bulut sunucu tarafında gerekli olan sistem paketleri (ffmpeg).
- index.html: Arayüzün sayfa yapılandırma ve web iskelet dosyası.
- README.md: Projenin tanıtım ve kullanım rehberi.

Terminalden (Yerel Bilgisayarda) Çalıştırma ve API Ekleme Rehberi:
Projeyi kendi bilgisayarınızda adım adım yerel olarak çalıştırmak için şu adımları izleyebilirsiniz:

1. Gereksinimleri Kontrol Edin:
Bilgisayarınızda Python (3.8 veya üzeri) kurulu olmalıdır. Ses işleme altyapısı için işletim sisteminizde FFmpeg aracının kurulu ve sistem yoluna (PATH) eklenmiş olması gerekir.

2. Proje Klasörüne Gidin:
Terminali (komut istemini) açın ve proje dosyalarınızın bulunduğu klasör dizinine gidin:
cd proje-klasorunun-yolu

3. Gerekli Python Kütüphanelerini Yükleyin:
Terminalde aşağıdaki komutu çalıştırarak gerekli tüm paketleri yükleyin:

pip install streamlit openai-whisper spotipy torch torchaudio

4. Spotify API Anahtarlarını Projeye Ekleyin (İki Yöntemden Birini Seçin):
- Yöntem A (Önerilen - Streamlit Secrets Dosyası ile): Proje klasörünün içine ".streamlit" adında bir klasör oluşturun ve içine "secrets.toml" isimli bir dosya açıp şu satırları kendi bilgilerinizle doldurarak kaydedin:
SPOTIPY_CLIENT_ID = "buraya_kendi_client_id_bilginizi_yazin"
SPOTIPY_CLIENT_SECRET = "buraya_kendi_client_secret_bilginizi_yazin"

- Yöntem B (Doğrudan Kod İçine Yazarak): app.py dosyasını açın, 22-27. satırlar arasındaki try/except bloğunda bulunan client_id ve client_secret değişkenlerinin karşısına kendi Spotify anahtarlarınızı doğrudan tırnak içinde yazın.

5. Uygulamayı Başlatın:
Kurulumlar ve API ayarları tamamlandıktan sonra yerel sunucuyu ayağa kaldırmak için terminale şu komutu yazın:
streamlit run app.py

Bu komut sonrasında tarayıcınız genellikle otomatik olarak açılacaktır. Eğer tarayıcı otomatik açılmazsa, terminalde ekranda beliren "Local URL" adresini (genellikle http://localhost:8501 veya http://127.0.0.1:8501) kopyalayıp tarayıcınızın adres çubuğuna manuel olarak yapıştırarak uygulamaya erişebilirsiniz.
