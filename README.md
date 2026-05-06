# TR-Agent

TR-Agent, **Gemini** ve **OpenAI** API ile görev çalıştırma, **iş akışı (workflow)** yönetimi ve **genişletilebilir AI araçları** (`~/.tr-agent/tools`) sunan bir Python aracıdır. Metin analizi, özetleme ve çok adımlı görev zincirleri için kullanılır.

## Özellikler

- **İş akışı motoru:** Sıralı, paralel, koşullu ve döngüsel düğümler; bağlam eşlemesi (`input_mapping` / `output_mapping`); kaynak ve zaman aşımı kontrolleri; hata durumunda ayrı handler görevi.
- **LLM entegrasyonu:** Google Gemini (`google-generativeai`) ve OpenAI Python SDK; yapılandırma `~/.tr-agent/config.json` içinde.
- **AIToolRegistry:** `TOOL_CONFIG` ile tanımlı eklenebilir araçlar; kayıtlı araçların açıklamaları modele prompt ile iletilir.
- **Kalıcılık:** İş akışları `~/.tr-agent/workflows` altında JSON olarak saklanabilir.
- Renkli konsol çıktısı, pytest ile test edilen workflow bileşenleri.

## Bilinen sınırlar

- `src/tr_agent.py` içindeki **`run_task`** şu an **TODO**: gerçek model çağrısı yerine **simüle sonuç** dönebilir. Tam görev yürütme için workflow executor ve örnek görev dosyaları ana kullanım yoludur.

## Gereksinimler

- Python 3.8+
- Bağımlılıklar: `requirements.txt` (Gemini için `GEMINI_API_KEY`, OpenAI kullanımı için `openai` paketi ve API anahtarı gerekir.)

## Kurulum

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Geliştirme için paket modunda çalıştırma:

```powershell
pip install -e .
```

## Yapılandırma

`%USERPROFILE%\.tr-agent\config.json` örneği:

```json
{
  "gemini": { "api_key": "YOUR_GEMINI_KEY" },
  "openai": { "api_key": "YOUR_OPENAI_KEY" }
}
```

## Kullanım (özet)

```powershell
# Örnek işlemci
python examples/run_processor.py "YOUR_GEMINI_API_KEY"

# CLI (kurulum sonrası)
tr-agent --help
```

Araçları listelemek / eklemek ve iş akışı çalıştırmak için proje içi CLI komutlarına (`src/tr_agent.py` `main`) bakın.

## Proje yapısı

```
tr-agent/
├── src/
│   ├── ai/              # Gemini client, görev yürütücü
│   ├── ai_tools.py      # AIToolRegistry
│   ├── task_chain.py    # TaskChain, WorkflowEngine
│   ├── workflow_executor.py
│   └── tr_agent.py      # Ana sınıf ve CLI
├── tasks/               # Örnek görev dosyaları (AI_CONFIG, TASK_CONFIG)
├── examples/
├── tests/
└── docs/
```

## Görev dosyası sözleşmesi

Her görev modülü **`AI_CONFIG`** ve **`TASK_CONFIG`** export etmeli; çalıştırıcı async `execute(input_data: dict) -> dict` desenini kullanır.

## İş akışı örneği

```python
from task_chain import TaskChain, TaskNode, TaskType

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

## Testler

```powershell
pytest tests/
```

## Lisans

MIT — ayrıntılar için [LICENSE](LICENSE).

## İletişim

- GitHub: [@eemredemirci](https://github.com/eemredemirci)

