"""
Kod inceleme görevi.
Bu görev, verilen kodu analiz eder ve detaylı bir inceleme raporu sunar.
"""

AI_CONFIG = {
    "provider": "gemini",
    "model": "gemini-pro",
    "temperature": 0.3
}

TASK_CONFIG = {
    "name": "code-review",
    "description": "Python kodunu analiz eder ve detaylı bir inceleme raporu sunar",
    "tools": ["code_analyzer"],  # Kullanılacak araçlar
    "prompt": """
    Bu Python kodunu analiz et ve detaylı bir inceleme raporu hazırla:
    
    Kod: {input_text}
    
    Lütfen şu adımları takip et:
    
    1. Önce code_analyzer aracını kullanarak kodun metriklerini hesapla:
       - Karmaşıklık (cyclomatic ve cognitive)
       - Satır sayıları
       - Fonksiyon ve sınıf bilgileri
    
    2. Metrikleri değerlendir:
       - Karmaşıklık seviyeleri kabul edilebilir mi?
       - Kod uzunluğu makul mü?
       - Fonksiyon ve sınıf yapılandırması uygun mu?
    
    3. İyileştirme önerileri sun:
       - Karmaşıklığı azaltma
       - Okunabilirliği artırma
       - Kod organizasyonu
       - Best practices
    
    4. Genel değerlendirme yap:
       - Kodun güçlü yönleri
       - Zayıf yönleri
       - Bakım yapılabilirlik
       - Ölçeklenebilirlik
    
    Lütfen raporunu aşağıdaki formatta hazırla:
    
    ## Kod İnceleme Raporu
    
    ### 1. Metrik Analizi
    [code_analyzer sonuçlarını kullanarak metrikleri listele ve açıkla]
    
    ### 2. Metrik Değerlendirmesi
    [Metriklerin kabul edilebilirliğini değerlendir]
    
    ### 3. İyileştirme Önerileri
    [Önerileri maddeler halinde listele ve örneklerle destekle]
    
    ### 4. Genel Değerlendirme
    [Kodun genel kalitesi hakkında değerlendirme]
    
    ### 5. Eylem Maddeleri
    [Öncelikli olarak yapılması gereken değişiklikleri listele]
    """
}

if __name__ == "__main__":
    print("Bu dosya tr-agent ile çalıştırılmalıdır:")
    print('tr-agent run code_review.py --input "$(cat mycode.py)"') 