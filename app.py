import os
from flask import Flask, request, jsonify, render_template
from openai import OpenAI
from dotenv import load_dotenv

# .env dosyasındaki değişkenleri yükle
load_dotenv()

# Flask uygulamasını başlat
app = Flask(__name__)

# OpenAI istemcisini başlat
client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY")
)

# Ana sayfa (/) isteği gelince index.html'i göster
@app.route('/')
def index():
    return render_template('index.html')

# /palette adresine POST isteği gelince çalış
@app.route('/palette', methods=['POST'])
def generate_palette():
    try:
        # Kullanıcıdan gelen JSON verisini al
        data = request.json
        prompt_text = data.get('prompt')

        if not prompt_text:
            return jsonify({'error': 'Açıklama metni gönderilmedi.'}), 400

        # OpenAI API'ına istek at
        chat_completion = client.chat.completions.create(
            # ÖNEMLİ: GPT-3.5-Turbo'nun JSON Modunu kullanıyoruz
            model="gpt-3.5-turbo-1106", # Bu model JSON modu için daha iyidir
            response_format={ "type": "json_object" }, # JSON olarak cevap vermeye zorla
            messages=[
                {
                    "role": "system",
                    "content": """
                    Sen, kullanıcının verdiği temaya göre 5 renkten oluşan bir renk paleti 
                    üreten bir uzmansın. 
                    Cevabın SADECE ve SADECE şu JSON formatında olmalı: 
                    {"palette": ["#XXXXXX", "#XXXXXX", "#XXXXXX", "#XXXXXX", "#XXXXXX"]}
                    Asla açıklama yapma veya başka bir metin ekleme.
                    """
                },
                {
                    "role": "user",
                    "content": f"Bana '{prompt_text}' teması için bir renk paleti oluştur."
                }
            ]
        )
        
        # Gelen cevap bir JSON string'idir, onu parse etmemiz (çözmemiz) gerekir.
        # client.chat.completions.create kullandığımız için cevap zaten parse edilmiş gelir:
        response_content = chat_completion.choices[0].message.content
        
        # Gelen JSON string'ini direkt olarak frontend'e (tarayıcıya) geri yolla
        # Flask, string yerine bir Python dict/list gönderirsek onu otomatik JSON'a çevirir
        # Bu yüzden response_content'i (ki bu bir string'dir) tekrar jsonify etmeliyiz.
        # DAHA İYİ YÖNTEM: Gelen JSON string'ini önce Python dict'ine çevir
        import json
        palette_data = json.loads(response_content) # String'i dict'e çevir
        
        # Şimdi bu dict'i tarayıcıya yolla
        return jsonify(palette_data) # {"palette": ["#...", ...]}

    except Exception as e:
        print(f"Hata oluştu: {e}")
        return jsonify({'error': str(e)}), 500

# Uygulamayı çalıştır
if __name__ == '__main__':
    app.run(debug=True, port=5001) # ÖNEMLİ: Çakışmasın diye port 5001