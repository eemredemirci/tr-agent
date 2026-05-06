# Görev Tanımlama Rehberi

TR-Agent'da görevler basit Python dosyaları ile tanımlanır. Bu rehber, görev dosyalarının nasıl oluşturulacağını ve yapılandırılacağını açıklar.

## Temel Yapı

Her görev dosyası iki ana bölümden oluşur:

1. API Yapılandırması (`AI_CONFIG`)
2. Görev Tanımı (`TASK_CONFIG`)

### Örnek Görev Dosyası

```python
# API Yapılandırması
AI_CONFIG = {
    "provider": "gemini",
    "api_key": "YOUR_API_KEY",
    "model": "gemini-pro",     # opsiyonel
    "temperature": 0.7,        # opsiyonel
    "max_tokens": 1000         # opsiyonel
}

# Görev Tanımı
TASK_CONFIG = {
    "name": "my-task",
    "description": "Task description",
    "prompt": """
    Your prompt here.
    Input: {input_text}
    """
}
```

## API Yapılandırması

`AI_CONFIG` içinde şu parametreler tanımlanabilir:

| Parametre | Zorunlu | Açıklama |
|-----------|---------|-----------|
| provider | Evet | AI sağlayıcı ("gemini" veya "openai") |
| api_key | Evet | API anahtarı |
| model | Hayır | Model adı (varsayılan: provider'a göre) |
| temperature | Hayır | Yaratıcılık seviyesi (0.0-1.0) |
| max_tokens | Hayır | Maksimum token sayısı |

## Görev Tanımı

`TASK_CONFIG` içinde şu parametreler tanımlanabilir:

| Parametre | Zorunlu | Açıklama |
|-----------|---------|-----------|
| name | Evet | Görevin benzersiz adı |
| description | Evet | Görev açıklaması |
| prompt | Evet | AI'ya gönderilecek talimat |

### Prompt Yazımı

Prompt'ta `{input_text}` değişkeni, çalıştırma sırasında verilecek girdiyi temsil eder:

```python
"prompt": """
Analyze this text: {input_text}

Provide:
1. Main points
2. Sentiment
3. Key takeaways
"""
```

## İyi Uygulama Örnekleri

1. **Açık Talimatlar**
```python
"prompt": """
Analyze this code for security issues:
Code: {input_text}

Please provide:
1. Security vulnerabilities
2. Severity level for each issue
3. Recommended fixes
4. Best practices to follow
"""
```

2. **Yapılandırılmış Çıktı**
```python
"prompt": """
Analyze this product review:
Review: {input_text}

Format your response as:
1. Overall Sentiment: (Positive/Negative/Neutral)
2. Key Points:
   - Point 1
   - Point 2
3. Recommendations:
   - Recommendation 1
   - Recommendation 2
"""
```

3. **Detaylı Analiz**
```python
"prompt": """
Perform a comprehensive analysis of this business idea:
Idea: {input_text}

Analysis Framework:
1. Market Potential
   - Target market size
   - Competition
   - Entry barriers

2. Feasibility
   - Resource requirements
   - Technical challenges
   - Timeline

3. Risks & Mitigation
   - Key risks
   - Mitigation strategies

4. Recommendations
   - Next steps
   - Critical success factors
"""
```

## Hata Ayıklama

1. Verbose mod ile çalıştırma:
```bash
tr-agent run my_task.py --input "test" --verbose
```

2. Yaygın hatalar:
- API anahtarı eksik veya geçersiz
- Prompt'ta `{input_text}` değişkeni unutulmuş
- Geçersiz provider adı
- Dosya formatı hatalı

## İpuçları

1. Prompt'u test edin:
   - Önce küçük örneklerle başlayın
   - Çıktıyı kontrol edin ve gerekirse düzenleyin

2. Yapılandırma:
   - API anahtarını güvenli bir şekilde saklayın
   - Temperature değerini görevin tipine göre ayarlayın
   - Model seçimini ihtiyaca göre yapın

3. Çıktı formatı:
   - Yapılandırılmış çıktı isteyin
   - Adım adım talimatlar verin
   - Örnekler ekleyin 