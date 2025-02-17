"""Metin analiz görevi."""

import asyncio
import os
import google.generativeai as genai

AI_CONFIG = {
    "provider": "gemini",
    "model": "gemini-pro",
    "temperature": 0.5
}

TASK_CONFIG = {
    "name": "metin-analizi",
    "description": "Verilen metni analiz eder ve önemli noktaları çıkarır",
    "prompt": """Aşağıdaki metni detaylı bir şekilde analiz et:

{text}

Lütfen şu başlıklar altında analiz yap:
1. Ana Konular ve Temalar
2. Önemli Noktalar
3. Potansiyel Etkiler
4. İleri Analiz Gereken Alanlar

Yanıtını yapılandırılmış ve Türkçe olarak ver."""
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