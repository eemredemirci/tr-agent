"""
Kod güvenlik analizi görevi.
Bu görev, verilen kodu güvenlik açısından analiz eder ve öneriler sunar.
"""

AI_CONFIG = {
    "provider": "openai",
    "model": "gpt-4",
    "temperature": 0.2
}

TASK_CONFIG = {
    "name": "code-security",
    "description": "Kod güvenlik analizi yapar ve öneriler sunar",
    "prompt": """
    Bu kodu güvenlik açısından analiz et:
    
    Kod: {input_text}

    Analiz kriterleri:
    1. Güvenlik Açıkları
       - Kritik zafiyetler
       - Potansiyel riskler
       - OWASP Top 10 kontrolleri

    2. Risk Seviyeleri
       - Her zafiyet için risk seviyesi
       - Etki analizi
       - Aciliyet durumu

    3. Düzeltme Önerileri
       - Her zafiyet için çözüm
       - Kod örnekleri
       - En iyi uygulamalar

    4. Güvenlik Tavsiyeleri
       - Genel öneriler
       - Proaktif önlemler
       - Güvenlik standartları

    Lütfen analizi aşağıdaki formatta yap:
    
    ## Güvenlik Analizi Raporu
    
    ### 1. Tespit Edilen Zafiyetler
    [Her zafiyet için]
    - **Zafiyet**: [Zafiyet adı]
    - **Risk Seviyesi**: [Düşük/Orta/Yüksek/Kritik]
    - **Açıklama**: [Detaylı açıklama]
    - **Etki**: [Potansiyel etkiler]
    
    ### 2. Düzeltme Önerileri
    [Her zafiyet için]
    - **Zafiyet**: [Zafiyet adı]
    - **Çözüm**: [Detaylı çözüm]
    ```python
    # Örnek düzeltilmiş kod
    [Kod örneği]
    ```
    
    ### 3. Genel Öneriler
    - [Öneriler listesi]
    
    ### 4. Güvenlik Kontrol Listesi
    - [ ] [Kontrol maddesi 1]
    - [ ] [Kontrol maddesi 2]
    ...
    """
}

if __name__ == "__main__":
    print("Bu dosya tr-agent ile çalıştırılmalıdır:")
    print("tr-agent run code_security.py --input \"$(cat mycode.py)\"") 