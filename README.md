# TR-Agent

TR-Agent, Gemini AI destekli bir görev yürütme ve iş akışı yönetim aracıdır. Metin analizi, özetleme ve rapor oluşturma gibi görevleri otomatikleştirmek için tasarlanmıştır.

## Özellikler

- ✨ Sıralı görev yürütme
- 🤖 Gemini AI entegrasyonu
- 📝 Markdown rapor oluşturma
- 🔄 İş akışı yönetimi
- 🎨 Renkli ve yapılandırılmış loglama
- 🛡️ Hata yönetimi ve yeniden deneme mekanizması

## Kurulum

```bash
# Sanal ortam oluştur
python -m venv venv
source venv/bin/activate  # Linux/Mac
# veya
.\venv\Scripts\activate  # Windows

# Bağımlılıkları yükle
pip install -r requirements.txt
```

## Kullanım

1. Gemini API anahtarını ayarlayın:
```bash
export GEMINI_API_KEY="your-api-key"  # Linux/Mac
# veya
set GEMINI_API_KEY="your-api-key"  # Windows
```

2. Örnek metin işleme:
```bash
python examples/run_processor.py "your-api-key"
```

## Proje Yapısı

```
tr-agent/
├── src/                    # Kaynak kodlar
│   ├── ai/                # AI entegrasyonu
│   ├── utils/             # Yardımcı araçlar
│   └── workflow/          # İş akışı yönetimi
├── tasks/                 # Görev tanımları
├── examples/             # Örnek kullanımlar
├── tests/               # Testler
└── docs/               # Dokümantasyon
```

## Görev Tanımları

Görevler `tasks/` dizininde tanımlanır ve şu yapıyı takip eder:

```python
async def execute(input_data: dict) -> dict:
    """Görevi çalıştır."""
    try:
        # Görev mantığı
        return {
            "success": True,
            "output": {"result": "..."}
        }
    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }
```

## İş Akışı Tanımlama

İş akışları şu şekilde tanımlanır:

```python
workflow = TaskChain(
    name="ornek-is-akisi",
    type=TaskType.SEQUENTIAL,
    nodes=[
        TaskNode(
            name="gorev-1",
            task_file="tasks/t1.py",
            input_mapping={"text": "{input}"},
            output_mapping={"result": "cikti"}
        )
    ]
)
```

## Katkıda Bulunma

1. Bu depoyu fork edin
2. Yeni bir branch oluşturun (`git checkout -b feature/amazing-feature`)
3. Değişikliklerinizi commit edin (`git commit -m 'Add amazing feature'`)
4. Branch'inizi push edin (`git push origin feature/amazing-feature`)
5. Pull Request oluşturun

## Lisans

MIT License - Detaylar için [LICENSE](LICENSE) dosyasına bakın.

## İletişim

- Proje Sahibi - [@your-username](https://github.com/your-username)
- Proje Linki: [https://github.com/your-username/tr-agent](https://github.com/your-username/tr-agent) 