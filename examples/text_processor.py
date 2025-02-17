"""Metin işleme örneği - Gemini AI kullanarak analiz ve öneriler."""

import os
import asyncio
from typing import Dict, Any
import sys
import logging

# Proje kök dizinini Python yoluna ekle
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(project_root)

from src.workflow_executor import WorkflowExecutor
from src.ai.task_executor import AITaskExecutor
from src.logging import WorkflowLogger
from src.task_chain import TaskChain, TaskNode, TaskType

# Duplicate log messages'ı engellemek için root logger'ı temizle
logging.getLogger().handlers = []

async def main():
    """Metin işleme iş akışını çalıştır."""
    try:
        # Logger oluştur (chunk desteği ile)
        logger = WorkflowLogger(level=logging.INFO, chunk_size=2000)
        logger.workflow_start("Metin İşleme")
        
        # AI görev çalıştırıcıyı API anahtarı ile başlat
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            logger.error("GEMINI_API_KEY ortam değişkeni ayarlanmamış")
            return
            
        task_executor = AITaskExecutor(
            api_key=api_key,
            logger=logger,
            timeout=60,  # 60 saniye timeout
            max_retries=3  # 3 deneme hakkı
        )
        
        # İş akışını oluştur
        workflow = TaskChain(
            name="metin-isleyici",
            type=TaskType.SEQUENTIAL,
            nodes=[
                TaskNode(
                    name="analiz-et",
                    task_file="tasks/t1.py",
                    input_mapping={"text": "{input}"},
                    output_mapping={"result": "analiz"}
                ),
                TaskNode(
                    name="oneri-uret",
                    task_file="tasks/t2.py",
                    input_mapping={"text": "{analiz}"},
                    output_mapping={"result": "oneriler"}
                ),
                TaskNode(
                    name="rapor-olustur",
                    task_file="tasks/t3.py",
                    input_mapping={
                        "analiz": "{analiz}",
                        "oneriler": "{oneriler}"
                    },
                    output_mapping={
                        "filename": "rapor_dosyasi",
                        "content": "rapor_icerigi"
                    }
                )
            ]
        )
        
        # İş akışı çalıştırıcıyı oluştur
        executor = WorkflowExecutor(task_executor=task_executor, logger=logger)
        
        # Test metni - Türkçe bir örnek
        ornek_metin = """
        Türkiye'nin yazılım sektöründeki gelişimi son yıllarda hız kazandı. 
        Özellikle genç girişimciler, yapay zeka ve blockchain gibi yeni teknolojilere odaklanıyor. 
        Ancak sektörde nitelikli yazılımcı açığı ve eğitim kalitesi gibi sorunlar da mevcut. 
        Devlet ve özel sektör işbirliğiyle bu sorunların çözümü için çeşitli projeler yürütülüyor.
        """
        
        # İş akışını çalıştır
        logger.task_start("Metin Analizi")
        logger.debug("Girdi metni:", ornek_metin)
        
        result = await executor.execute_workflow(
            workflow,
            {"input": ornek_metin},
            verbose=True
        )
        
        if result["success"]:
            logger.task_end("Metin Analizi", True)
            
            # Analiz sonuçlarını görüntüle
            logger.section("ANALİZ SONUÇLARI")
            logger.info(result["context"]["analiz"])
            
            # Önerileri görüntüle
            logger.section("ÖNERİLER")
            logger.info(result["context"]["oneriler"])
            
            # Rapor dosyası hakkında bilgi ver
            logger.section("RAPOR DOSYASI")
            logger.info(f"Rapor oluşturuldu: {result['context']['rapor_dosyasi']}")
            
            logger.workflow_end("Metin İşleme", True)
        else:
            logger.task_end("Metin Analizi", False)
            logger.error(f"İş akışı başarısız oldu: {result.get('error', 'Bilinmeyen hata')}")
            logger.workflow_end("Metin İşleme", False)
            
    except Exception as e:
        logger.critical(f"Beklenmeyen hata: {str(e)}")
        logger.workflow_end("Metin İşleme", False)
        
if __name__ == "__main__":
    asyncio.run(main()) 