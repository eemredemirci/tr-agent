"""Önerileri oluşturan görev."""

import asyncio
import os
import google.generativeai as genai

AI_CONFIG = {
    "provider": "gemini",
    "model": "gemini-pro",
    "temperature": 0.7
}

TASK_CONFIG = {
    "name": "öneri-üretici",
    "description": "Analiz sonuçlarından öneriler üretir",
    "prompt": """Aşağıdaki analiz sonuçlarına dayanarak öneriler üret:

Analiz: {text}

Lütfen şu başlıklar altında öneriler sun:
1. Temel Bulgular
2. Eylem Önerileri
3. Öncelik Seviyeleri
4. Uygulama Takvimi
5. Beklenen Sonuçlar

Yanıtını yapılandırılmış ve Türkçe olarak ver. Her başlık altında somut ve uygulanabilir öneriler sun."""
}

async def execute(input_data: dict) -> dict:
    """Görevi verilen girdi ile çalıştır."""
    try:
        # Girdiyi doğrula
        if "text" not in input_data:
            return {
                "success": False,
                "error": "Gerekli girdi eksik: text"
            }
            
        # Gemini'yi yapılandır
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            return {
                "success": False,
                "error": "GEMINI_API_KEY ortam değişkeni ayarlanmamış"
            }
            
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel(AI_CONFIG["model"])
            
        # Promptu formatla
        prompt = TASK_CONFIG["prompt"].format(text=input_data["text"])
        
        # Gemini'den yanıt al
        response = model.generate_content(prompt)
        
        if not response:
            return {
                "success": False,
                "error": "Gemini yanıt vermedi"
            }
            
        return {
            "success": True,
            "output": {
                "result": response.text
            }
        }
        
    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        } 