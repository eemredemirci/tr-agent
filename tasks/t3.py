"""Markdown rapor oluşturan görev."""

import os
from datetime import datetime

TASK_CONFIG = {
    "name": "rapor-oluşturucu",
    "description": "Analiz ve önerileri markdown formatında rapora dönüştürür"
}

async def execute(input_data: dict) -> dict:
    """Görevi verilen girdi ile çalıştır."""
    try:
        # Girdileri doğrula
        required_inputs = ["analiz", "oneriler"]
        for input_name in required_inputs:
            if input_name not in input_data:
                return {
                    "success": False,
                    "error": f"Gerekli girdi eksik: {input_name}"
                }
            
        # Rapor içeriğini oluştur
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        content = f"""# Metin Analiz Raporu
Oluşturulma Tarihi: {datetime.now().strftime("%d.%m.%Y %H:%M:%S")}

## Analiz Sonuçları
{input_data["analiz"]}

## Öneriler
{input_data["oneriler"]}

---
*Bu rapor otomatik olarak oluşturulmuştur.*
"""
        
        # Rapor dosyasını kaydet
        filename = f"rapor_{timestamp}.md"
        reports_dir = "raporlar"
        
        # Raporlar dizini yoksa oluştur
        if not os.path.exists(reports_dir):
            os.makedirs(reports_dir)
            
        file_path = os.path.join(reports_dir, filename)
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(content)
            
        return {
            "success": True,
            "output": {
                "filename": file_path,
                "content": content
            }
        }
        
    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        } 