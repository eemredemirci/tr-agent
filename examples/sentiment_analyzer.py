"""
Duygu analizi görevi.
Bu görev, verilen metni duygu analizi açısından değerlendirir.
"""

AI_CONFIG = {
    "provider": "gemini",
    "model": "gemini-pro",
    "temperature": 0.4
}

TASK_CONFIG = {
    "name": "sentiment-analyzer",
    "description": "Metin duygu analizi yapar",
    "prompt": """
    Bu metni duygu analizi açısından değerlendir:
    
    Metin: {input_text}

    Analiz kriterleri:
    1. Genel Duygu
       - Pozitif/Negatif/Nötr
       - Duygu yoğunluğu (1-10)
       - Güven seviyesi

    2. Duygusal Bileşenler
       - Temel duygular
       - Alt duygular
       - Duygu geçişleri

    3. Bağlamsal Analiz
       - Anahtar ifadeler
       - Ton ve üslup
       - Örtülü anlamlar

    4. Öneriler
       - İletişim tavsiyeleri
       - Ton düzenlemeleri
       - Alternatif ifadeler

    Lütfen analizi aşağıdaki formatta yap:
    
    ## Duygu Analizi Raporu
    
    ### 1. Genel Değerlendirme
    - **Temel Duygu**: [Pozitif/Negatif/Nötr]
    - **Yoğunluk**: [1-10]
    - **Güven Seviyesi**: [%]
    
    ### 2. Duygusal Detaylar
    - **Temel Duygular**:
      - [Duygu 1]: [Yoğunluk]
      - [Duygu 2]: [Yoğunluk]
      ...
    
    - **Alt Duygular**:
      - [Alt duygu 1]
      - [Alt duygu 2]
      ...
    
    ### 3. Bağlamsal İnceleme
    - **Anahtar İfadeler**:
      - "[İfade 1]": [Duygu etkisi]
      - "[İfade 2]": [Duygu etkisi]
      ...
    
    - **Ton Analizi**:
      - Üslup: [Resmi/Samimi/vb.]
      - Tutum: [Açıklama]
    
    ### 4. İyileştirme Önerileri
    1. [Öneri 1]
    2. [Öneri 2]
    ...
    
    ### 5. Alternatif İfadeler
    Orijinal: "[Orijinal ifade]"
    Alternatifler:
    1. "[Alternatif 1]" - [Beklenen etki]
    2. "[Alternatif 2]" - [Beklenen etki]
    """
}

if __name__ == "__main__":
    print("Bu dosya tr-agent ile çalıştırılmalıdır:")
    print("tr-agent run sentiment_analyzer.py --input \"Ürün beklentilerimi karşıladı\"") 