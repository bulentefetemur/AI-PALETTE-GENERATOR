# AI Color Palette Generator

This is the second project in a series aimed at developing my skills in integrating AI APIs (OpenAI) with a practical web interface (Flask).

This application allows a user to enter a text prompt (e.g., "autumn forest," "cyberpunk city"), and in return, the AI generates a 5-color palette based on that theme. The application then dynamically displays these colors.

## Key Features

- **AI Integration:** Uses OpenAI API (specifically `gpt-3.5-turbo-1106`) to generate color palettes.
- **JSON Mode:** Forces the AI to return a response in a strict `json_object` format, making it reliable and easy to parse.
- **Dynamic Frontend:** The interface, built with HTML/CSS/JavaScript, sends the user's prompt to the backend and then dynamically creates and displays the color swatches (<div> elements) based on the AI's response.
- **Backend Processing:** Uses Python (Flask) to handle the fetch request, construct the specific prompt for the AI, and securely return the JSON data.
- **Secure Key Management:** Uses `.env` and `python-dotenv` to keep API keys secure.

## Technologies Used

- **Backend:** Python, Flask
- **Frontend:** HTML, CSS, JavaScript (DOM)
- **API:** OpenAI
- **Security:** python-dotenv

## Installation and Running

_Note: This application runs on port `5001` by default to avoid conflicts with other projects._

1.  Clone this repository:
    ```bash
    git clone [YOUR_REPO_URL_HERE]
    ```
2.  Navigate to the project directory:
    ```bash
    cd AI-PALETTE-GENERATOR
    ```
3.  Install the required libraries:
    ```bash
    pip install -r requirements.txt
    ```
4.  Create a `.env` file in the root directory and add your key:
    ```
    OPENAI_API_KEY="sk-..."
    ```
5.  Run the application:
    ```bash
    python app.py
    ```
6.  Open `http://127.0.0.1:5001/` in your browser.

---

# AI Renk Paleti Oluşturucu

Bu proje, yapay zeka API'lerini (OpenAI) pratik bir web arayüzüyle (Flask) entegre etme becerilerimi geliştirmeyi amaçlayan bir serinin ikinci projesidir.

Bu uygulama, kullanıcının bir metin istemi (örn: "sonbahar ormanı", "cyberpunk şehir") girmesine olanak tanır ve karşılığında yapay zeka bu temaya dayalı 5 renklik bir palet oluşturur. Uygulama daha sonra bu renkleri dinamik olarak görüntüler.

## Temel Özellikler

- **Yapay Zeka Entegrasyonu:** Renk paletleri oluşturmak için OpenAI API'sini (özellikle `gpt-3.5-turbo-1106`) kullanır.
- **JSON Modu:** Yapay zekayı, güvenilir ve kolay ayrıştırılabilir (parse) olması için yanıtını katı bir `json_object` biçiminde döndürmeye zorlar.
- **Dinamik Arayüz (Frontend):** HTML/CSS/JavaScript ile oluşturulan arayüz, kullanıcının istemini arka uca gönderir ve ardından yapay zekanın yanıtına göre renk kutularını (<div> öğeleri) dinamik olarak oluşturur ve görüntüler.
- **Backend İşlemleri:** Gelen 'fetch' isteğini işlemek, yapay zeka için özel istemi (prompt) oluşturmak ve JSON verisini güvenli bir şekilde döndürmek için Python (Flask) kullanır.
- **Güvenli Anahtar Yönetimi:** API anahtarlarını güvende tutmak için `.env` ve `python-dotenv` kullanımı.

## Kullanılan Teknolojiler

- **Backend:** Python, Flask
- **Frontend:** HTML, CSS, JavaScript (DOM)
- **API:** OpenAI
- **Güvenlik:** python-dotenv

## Kurulum ve Çalıştırma

_Not: Bu uygulama, diğer projelerle çakışmayı önlemek için varsayılan olarak `5001` portunda çalışır._

1.  Bu repoyu klonlayın:
    ```bash
    git clone [REPO_URL'Sİ_BURAYA_GELECEK]
    ```
2.  Proje dizinine gidin:
    ```bash
    cd AI-PALETTE-GENERATOR
    ```
3.  Gerekli kütüphaneleri yükleyin:
    ```bash
    pip install -r requirements.txt
    ```
4.  Ana dizinde bir `.env` dosyası oluşturun ve anahtarınızı ekleyin:
    ```
    OPENAI_API_KEY="sk-..."
    ```
5.  Uygulamayı çalıştırın:
    ```bash
    python app.py
    ```
6.  Tarayıcınızda `http://127.0.0.1:5001/` adresini açın.
