import os
import random
from flask import Flask, render_template, request, jsonify
import whisper
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials

app = Flask(__name__)

# Whisper modelini yüklüyoruz
print("Whisper modeli yükleniyor...")
whisper_model = whisper.load_model("base")
print("Whisper modeli hazır!")

# Spotify API Kimlik Bilgileri (Kendi client_id ve client_secret bilgilerini buraya ekleyebilirsin)
os.environ['SPOTIPY_CLIENT_ID'] = 'SENIN_SPOTIFY_CLIENT_ID'
os.environ['SPOTIPY_CLIENT_SECRET'] = 'SENIN_SPOTIFY_CLIENT_SECRET'

sp = spotipy.Spotify(auth_manager=SpotifyClientCredentials())

# Şarkı çeşitliliği için duygu bazlı arama havuzları
duygu_arama_havuzlari = {
    "Sakin / Dengeli": [
        "chill acoustic", "peaceful lofi", "relaxing piano", "ambient instrumental", "cozy vibes"
    ],
    "Pozitif (Mutlu / Enerjik)": [
        "happy pop hits", "upbeat dance", "energetic workout", "feel good tracks", "summer pop"
    ],
    "Negatif (Hüzünlü / Sakin)": [
        "sad acoustic guitar", "melancholy indie", "emotional piano", "deep sorrow songs", "heartbreak pop"
    ]
}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/analiz', methods=['POST'])
def analiz():
    if 'ses_dosyasi' not in request.files:
        return jsonify({'hata': 'Ses dosyası bulunamadı.'})
    
    ses = request.files['ses_dosyasi']
    dosya_yolu = 'temp_audio.wav'
    ses.save(dosya_yolu)
    
    # Whisper ile sesi metne çevirme
    sonuc = whisper_model.transcribe(dosya_yolu, language="tr")
    metin = sonuc['text'].strip()
    
    # Geçici dosyayı temizle
    if os.path.exists(dosya_yolu):
        os.remove(dosya_yolu)
        
    # Basit duygu analizi simülasyonu (Metin içeriğine göre duygu tespiti)
    metin_kucuk = metin.lower()
    if any(kelime in metin_kucuk for kelime in ["mutlu", "harika", "güzel", "enerji", "sevinç"]):
        duygu = "Pozitif (Mutlu / Enerjik)"
    elif any(kelime in metin_kucuk for kelime in ["üzgün", "kötü", "bunalım", "hüzün", "yalnız"]):
        duygu = "Negatif (Hüzünlü / Sakin)"
    else:
        duygu = "Sakin / Dengeli"
        
    # Havuzdan rastgele arama terimi seçerek çeşitlilik sağlama
    arama_terimleri = duygu_arama_havuzlari.get(duygu, ["chill mix"])
    secilen_terim = random.choice(arama_terimleri)
    
    # Spotify'dan 10 şarkı çekme (Limit 10 olarak güncellendi)
    try:
        sp_results = sp.search(q=secilen_terim, limit=10, type='track', market='TR')
        sarkilar = []
        for track in sp_results['tracks']['items']:
            sarkilar.append({
                'ad': track['name'],
                'sanatci': track['artists'][0]['name'],
                'url': track['external_urls']['spotify']
            })
    except Exception as e:
        sarkilar = []

    return jsonify({
        'metin': metin,
        'duygu': duygu,
        'sarkilar': sarkilar
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)