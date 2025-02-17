"""
Kullanıcı adı analiz görevi.
Bu görev, verilen kullanıcı adını çeşitli kriterlere göre analiz eder.
"""

AI_CONFIG = {
    "provider": "gemini",
    "model": "gemini-pro",
    "temperature": 0.3
}

TASK_CONFIG = {
    "name": "username-analyzer",
    "description": "Kullanıcı adlarını analiz eder ve öneriler sunar",
    "prompt": """
    Bu kullanıcı adını detaylı olarak analiz et:
    Kullanıcı Adı: {input_text}

    Analiz kriterleri:
    1. Yapısal Analiz
       - Uzunluk ve karmaşıklık
       - Okunabilirlik
       - Benzersizlik

    2. Anlam ve Referanslar
       - Kelime anlamı
       - Kültürel referanslar
       - Çağrışımlar

    3. Marka Analizi
       - Akılda kalıcılık
       - Profesyonellik
       - Hedef kitleye uygunluk

    4. Yayıncılık Bağlamı
       - Platform uygunluğu
       - Hedef kitle çekiciliği
       - Rakiplerden ayrışma

    5. Öneriler
       - İyileştirme önerileri
       - Alternatif versiyonlar
       - Kullanım tavsiyeleri
    """
}

if __name__ == "__main__":
    print("Bu dosya tr-agent ile çalıştırılmalıdır:")
    print("tr-agent run username_analyzer.py --input 'KullanıcıAdı'") 