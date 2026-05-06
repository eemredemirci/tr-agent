# API Yapılandırma Rehberi

TR-Agent, Gemini ve OpenAI API'lerini destekler. Bu rehber, API'lerin nasıl yapılandırılacağını ve kullanılacağını açıklar.

## API Anahtarları

### Gemini API

1. [Google AI Studio](https://makersuite.google.com/app/apikey)'ya gidin
2. API anahtarı oluşturun
3. Anahtarı güvenli bir şekilde saklayın

### OpenAI API

1. [OpenAI Platform](https://platform.openai.com/api-keys)'a gidin
2. API anahtarı oluşturun
3. Anahtarı güvenli bir şekilde saklayın

## Yapılandırma Dosyası

API anahtarlarını güvenli bir şekilde saklamak için `~/.tr-agent/config.json` dosyasını kullanabilirsiniz:

```json
{
    "gemini": {
        "api_key": "YOUR_GEMINI_API_KEY"
    },
    "openai": {
        "api_key": "YOUR_OPENAI_API_KEY"
    }
}
```

## Görev Dosyasında API Yapılandırması

Her görev dosyasında `AI_CONFIG` bölümünde API yapılandırması yapılır:

```python
AI_CONFIG = {
    "provider": "gemini",           # veya "openai"
    "api_key": "YOUR_API_KEY",      # veya config.json'dan
    "model": "gemini-pro",          # opsiyonel
    "temperature": 0.7,             # opsiyonel
    "max_tokens": 1000              # opsiyonel
}
```

## Desteklenen Modeller

### Gemini

| Model | Açıklama | Varsayılan |
|-------|----------|------------|
| gemini-pro | Genel amaçlı model | ✓ |
| gemini-pro-vision | Görüntü analizi | |

### OpenAI

| Model | Açıklama | Varsayılan |
|-------|----------|------------|
| gpt-4 | En gelişmiş model | |
| gpt-3.5-turbo | Hızlı ve ekonomik | ✓ |

## Model Parametreleri

### Temperature

- Aralık: 0.0 - 1.0
- Varsayılan: 0.7
- Düşük değerler (0.0-0.3): Tutarlı, odaklanmış çıktılar
- Orta değerler (0.3-0.7): Dengeli yaratıcılık
- Yüksek değerler (0.7-1.0): Daha yaratıcı, çeşitli çıktılar

### Max Tokens

- Çıktının maksimum uzunluğu
- Varsayılan: Model limitine göre değişir
- Yüksek değerler daha uzun çıktılar sağlar
- Düşük değerler işlem süresini azaltır

## Hata Ayıklama

1. API Hataları:
```bash
tr-agent run my_task.py --verbose
```

2. Yaygın Sorunlar:
- Geçersiz API anahtarı
- Rate limit aşımı
- Model adı hatalı
- Parametre değerleri geçersiz

## İyi Uygulamalar

1. API Anahtarları:
   - Anahtarları kod içinde saklamayın
   - config.json kullanın
   - Anahtarları düzenli olarak yenileyin

2. Model Seçimi:
   - Görevin karmaşıklığına göre model seçin
   - Maliyet/performans dengesini gözetin
   - Test ederek en uygun modeli bulun

3. Parametre Optimizasyonu:
   - Temperature'ı görevin tipine göre ayarlayın
   - Max tokens'ı ihtiyaca göre sınırlayın
   - Verbose mod ile parametreleri test edin

## Örnek Yapılandırmalar

1. Analiz Görevi:
```python
AI_CONFIG = {
    "provider": "gemini",
    "model": "gemini-pro",
    "temperature": 0.3,  # Tutarlı analiz için düşük
    "max_tokens": 2000   # Detaylı analiz için yüksek
}
```

2. Yaratıcı Görev:
```python
AI_CONFIG = {
    "provider": "openai",
    "model": "gpt-4",
    "temperature": 0.8,  # Yaratıcılık için yüksek
    "max_tokens": 1000
}
```

3. Hızlı Yanıt:
```python
AI_CONFIG = {
    "provider": "openai",
    "model": "gpt-3.5-turbo",
    "temperature": 0.5,
    "max_tokens": 500    # Kısa yanıtlar için düşük
}
``` 