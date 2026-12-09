import os
from flask import Flask, render_template, request, jsonify
from google import genai
import PyPDF2 

app = Flask(__name__)

# API Yapılandırması
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])  # set GEMINI_API_KEY as an environment variable

# 1. PDF'den Metni Çıkaran Fonksiyon (Hata payını azaltmak için metin olarak okuyoruz)
def pdf_to_text(file_path):
    text = ""
    try:
        with open(file_path, "rb") as f:
            reader = PyPDF2.PdfReader(f)
            for page in reader.pages:
                text += page.extract_text()
        return text
    except Exception as e:
        print(f"PDF Okuma Hatası: {e}")
        return ""

# PDF'i sunucu başlarken bir kez oku ve hafızaya (context) al
PDF_NAME = "bap_handbook.pdf"
bap_context = pdf_to_text(PDF_NAME)

if bap_context:
    print("--- dokümanlar başarıyla incelendi---")
else:
    print("--- UYARI: PDF içeriği okunamadı! ---")

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/ask', methods=['POST'])
def ask():
    user_query = request.json.get('message')
    
    try:
        # Gemini ile konuşurken PDF içeriğini 'sistem talimatı' olarak veriyoruz
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            config={
                "system_instruction": (
                    "Sen cana yakın bir Boğaziçi Üniversitesi BAP asistanısın. "
                    f"Sadece bu dökumandaki bilgilerine göre cevap ver: {bap_context}. "
                    "Cevaplarına  nazik bir ifadeyle başla. "
                    "Eğer bilgi burada yoksa, bilmediğini kibarca belirt."
                    "el kitabı ifadesini asla kullanma"
                )
            },
            contents=user_query
        )
        return jsonify({'reply': response.text})

    except Exception as e:
        # Arka planda hatayı gör ama kullanıcıya teknik detay verme
        print(f"API Hatası oluştu: {e}")
        
        # Kullanıcıya gidecek o kibar yönlendirme mesajı
        kibar_hata = (
            "Şu an teknik bir yoğunluk nedeniyle cevap veremiyorum. "
            "Dilerseniz güncel duyurular ve detaylı bilgi için "
            "BAP anasayfasına (bap.boun.edu.tr) göz atabilirsiniz."
        )
        return jsonify({'reply': kibar_hata})

if __name__ == '__main__':
    # Mac AirPlay (port 5000) çakışmasını önlemek için 5001 kullanıyoruz
    app.run(debug=True, port=5001)
