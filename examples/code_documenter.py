"""
Kod dokümantasyon görevi.
Bu görev, verilen kodu analiz eder ve detaylı dokümantasyon oluşturur.
"""

AI_CONFIG = {
    "provider": "gemini",
    "model": "gemini-pro",
    "temperature": 0.3
}

TASK_CONFIG = {
    "name": "code-documenter",
    "description": "Kod dokümantasyonu oluşturur",
    "prompt": """
    Bu kod için dokümantasyon oluştur:
    
    Kod: {input_text}

    Dokümantasyon kriterleri:
    1. Genel Bakış
       - Kodun amacı
       - Ana işlevler
       - Kullanım senaryoları

    2. Teknik Detaylar
       - Fonksiyon açıklamaları
       - Parametre detayları
       - Dönüş değerleri

    3. Örnekler
       - Kullanım örnekleri
       - Örnek çıktılar
       - Edge cases

    4. Notlar
       - Önemli noktalar
       - Kısıtlamalar
       - Bağımlılıklar

    Lütfen dokümantasyonu aşağıdaki formatta oluştur:
    
    # [Modül/Sınıf/Fonksiyon Adı]
    
    ## Genel Bakış
    
    [Genel açıklama - kodun amacı ve kullanımı]
    
    ### Özellikler
    - [Özellik 1]
    - [Özellik 2]
    ...
    
    ### Kullanım Senaryoları
    1. [Senaryo 1]
    2. [Senaryo 2]
    ...
    
    ## API Referansı
    
    ### [Fonksiyon/Metod Adı]
    
    ```python
    [Fonksiyon imzası]
    ```
    
    [Fonksiyon açıklaması]
    
    #### Parametreler
    - `[parametre1]` ([tip]): [Açıklama]
    - `[parametre2]` ([tip]): [Açıklama]
    ...
    
    #### Dönüş Değeri
    - [Tip]: [Açıklama]
    
    #### Örnekler
    
    ```python
    # Örnek 1: [Başlık]
    [Kod örneği]
    
    # Çıktı:
    [Beklenen çıktı]
    ```
    
    ```python
    # Örnek 2: [Başlık]
    [Kod örneği]
    
    # Çıktı:
    [Beklenen çıktı]
    ```
    
    ### Özel Durumlar
    
    #### Edge Cases
    1. [Durum 1]
    - Girdi: [Örnek]
    - Beklenen davranış: [Açıklama]
    
    2. [Durum 2]
    - Girdi: [Örnek]
    - Beklenen davranış: [Açıklama]
    
    #### Hata Durumları
    - [Hata 1]: [Açıklama ve çözüm]
    - [Hata 2]: [Açıklama ve çözüm]
    
    ## Bağımlılıklar
    
    ### Gerekli Paketler
    - [Paket 1] (>= [versiyon])
    - [Paket 2] (>= [versiyon])
    ...
    
    ### Sistem Gereksinimleri
    - [Gereksinim 1]
    - [Gereksinim 2]
    ...
    
    ## Notlar ve Kısıtlamalar
    
    ### Önemli Notlar
    - [Not 1]
    - [Not 2]
    ...
    
    ### Kısıtlamalar
    - [Kısıtlama 1]
    - [Kısıtlama 2]
    ...
    
    ## Versiyon Geçmişi
    
    ### [Versiyon Numarası] - [Tarih]
    - [Değişiklik 1]
    - [Değişiklik 2]
    ...
    """
}

if __name__ == "__main__":
    print("Bu dosya tr-agent ile çalıştırılmalıdır:")
    print("tr-agent run code_documenter.py --input \"$(cat myfunction.py)\"") 