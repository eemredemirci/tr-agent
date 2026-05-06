# Örnek Görevler

Bu rehber, TR-Agent ile kullanabileceğiniz örnek görevleri ve bunların nasıl uygulanacağını açıklar.

## 1. Kullanıcı Adı Analizi

```python
# username_analyzer.py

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
```

Kullanım:
```bash
tr-agent run username_analyzer.py --input "GameMaster123"
```

## 2. Kod Güvenlik Analizi

```python
# code_security.py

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
    """
}
```

Kullanım:
```bash
tr-agent run code_security.py --input "$(cat mycode.py)"
```

## 3. Duygu Analizi

```python
# sentiment_analyzer.py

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
    """
}
```

Kullanım:
```bash
tr-agent run sentiment_analyzer.py --input "Ürün beklentilerimi karşıladı"
```

## 4. SEO Optimizasyonu

```python
# seo_optimizer.py

AI_CONFIG = {
    "provider": "openai",
    "model": "gpt-3.5-turbo",
    "temperature": 0.5
}

TASK_CONFIG = {
    "name": "seo-optimizer",
    "description": "İçerik SEO optimizasyonu yapar",
    "prompt": """
    Bu içeriği SEO açısından optimize et:
    
    İçerik: {input_text}

    Optimizasyon kriterleri:
    1. Anahtar Kelime Analizi
       - Ana anahtar kelimeler
       - İlgili kelimeler
       - Kelime yoğunluğu

    2. İçerik Yapısı
       - Başlık önerileri (H1, H2, H3)
       - Paragraf düzeni
       - Meta açıklamalar

    3. SEO İyileştirmeleri
       - İçerik uzunluğu
       - Okunabilirlik
       - İç/dış bağlantılar

    4. Öneriler
       - İyileştirme tavsiyeleri
       - En iyi uygulamalar
       - Rekabet analizi
    """
}
```

Kullanım:
```bash
tr-agent run seo_optimizer.py --input "$(cat content.txt)"
```

## 5. Kod Dokümantasyonu

```python
# code_documenter.py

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
    """
}
```

Kullanım:
```bash
tr-agent run code_documenter.py --input "$(cat myfunction.py)"
```

## İpuçları

1. Görev Oluşturma:
   - Açık ve net talimatlar verin
   - Analiz kriterlerini detaylandırın
   - Çıktı formatını belirleyin

2. Model Seçimi:
   - Analiz için düşük temperature
   - Yaratıcı görevler için yüksek temperature
   - Karmaşık görevler için güçlü modeller

3. Çıktı Optimizasyonu:
   - Yapılandırılmış format kullanın
   - Önemli noktaları vurgulayın
   - Actionable öneriler sunun 