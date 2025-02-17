"""Metin işleme örneğini çalıştıran wrapper script."""

import os
import sys
import asyncio
import warnings
import logging
import atexit
import signal
import time
import threading
import grpc
import google.generativeai as genai
from contextlib import contextmanager

# Debug loglaması için özel logger oluştur
debug_logger = logging.getLogger('grpc_debug')
debug_logger.setLevel(logging.DEBUG)
handler = logging.StreamHandler()
handler.setFormatter(logging.Formatter('%(asctime)s - %(levelname)s - %(message)s'))
debug_logger.addHandler(handler)

# gRPC ve ABSL uyarılarını bastır
warnings.filterwarnings('ignore', category=UserWarning, module='absl')
warnings.filterwarnings('ignore', category=RuntimeWarning, module='absl')
os.environ['GRPC_ENABLE_FORK_SUPPORT'] = '0'
os.environ['GRPC_PYTHON_LOG_LEVEL'] = 'error'

# ABSL logging'i devre dışı bırak
logging.getLogger('absl').setLevel(logging.ERROR)

class GeminiClientManager:
    """Gemini API istemci yöneticisi."""
    
    def __init__(self, api_key):
        self.api_key = api_key
        self._model = None
        self._initialized = False
        
    def initialize(self):
        """API istemcisini başlat."""
        if not self._initialized:
            debug_logger.debug("Gemini API istemcisi başlatılıyor...")
            genai.configure(api_key=self.api_key)
            self._model = genai.GenerativeModel('gemini-pro')
            self._initialized = True
            
    def shutdown(self):
        """API istemcisini kapat."""
        if self._initialized:
            debug_logger.debug("Gemini API istemcisi kapatılıyor...")
            # Model referansını temizle
            self._model = None
            self._initialized = False
            debug_logger.debug("Gemini API istemcisi kapatıldı")

def set_environment():
    """Çalışma ortamını hazırla."""
    os.environ['GEMINI_API_KEY'] = sys.argv[1] if len(sys.argv) > 1 else None
    
    # gRPC ayarları
    os.environ['GRPC_DNS_RESOLVER'] = 'native'  # DNS çözümleme sorunlarını önle
    os.environ['GRPC_TRACE'] = 'none'  # Debug trace'i kapat
    os.environ['GRPC_VERBOSITY'] = 'error'  # Sadece hataları göster

@contextmanager
def gemini_client(api_key):
    """Gemini API istemcisi için context manager."""
    client = GeminiClientManager(api_key)
    try:
        client.initialize()
        yield client
    finally:
        client.shutdown()

async def run_main(api_key):
    """Ana programı çalıştır."""
    set_environment()
    with gemini_client(api_key):
        from text_processor import main
        await main()

def cleanup():
    """Program sonlanırken kaynakları temizle."""
    try:
        debug_logger.debug("Cleanup başlatılıyor...")
        
        # Thread'lerin kapanması için kısa bir süre bekle
        time.sleep(0.1)
        
        # Bekleyen tüm thread'leri temizle
        for thread in threading.enumerate():
            if thread is not threading.current_thread():
                try:
                    thread.join(timeout=0.1)
                except Exception:
                    pass
                    
        debug_logger.debug("Cleanup tamamlandı")
        
    except Exception as e:
        debug_logger.error(f"Cleanup hatası: {e}")

# Cleanup fonksiyonunu kaydet
atexit.register(cleanup)

# Sinyal yakalayıcıları ekle
def signal_handler(signum, frame):
    debug_logger.debug(f"Sinyal alındı: {signum}")
    cleanup()
    sys.exit(0)

for sig in (signal.SIGTERM, signal.SIGINT):
    signal.signal(sig, signal_handler)

# Text processor'ı çalıştır
if __name__ == "__main__":
    if len(sys.argv) > 1:
        api_key = sys.argv[1]
        try:
            asyncio.run(run_main(api_key))
        except KeyboardInterrupt:
            debug_logger.info("Program kullanıcı tarafından durduruldu")
        except Exception as e:
            debug_logger.error(f"Program hatası: {e}")
    else:
        print("API anahtarı gerekli!") 