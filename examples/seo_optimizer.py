"""
SEO optimizasyon görevi.
Bu görev, verilen içeriği SEO açısından optimize eder.
"""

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

    Lütfen analizi aşağıdaki formatta yap:
    
    ## SEO Optimizasyon Raporu
    
    ### 1. Anahtar Kelime Analizi
    - **Ana Anahtar Kelimeler**:
      - [Kelime 1]: [Yoğunluk]
      - [Kelime 2]: [Yoğunluk]
      ...
    
    - **İlgili Kelimeler**:
      - [Kelime grubu 1]
      - [Kelime grubu 2]
      ...
    
    ### 2. İçerik Yapılandırması
    #### Başlık Önerileri
    - **H1**: [Önerilen ana başlık]
    - **H2**:
      - [Alt başlık 1]
      - [Alt başlık 2]
      ...
    - **H3**:
      - [Alt başlık 1.1]
      - [Alt başlık 1.2]
      ...
    
    #### Meta Açıklama
    ```
    [Önerilen meta açıklama - 150-160 karakter]
    ```
    
    ### 3. İçerik Optimizasyonu
    - **Mevcut Durum**:
      - Uzunluk: [Kelime sayısı]
      - Okunabilirlik: [Skor]
      - Paragraf sayısı: [Sayı]
    
    - **Önerilen İyileştirmeler**:
      1. [İyileştirme 1]
      2. [İyileştirme 2]
      ...
    
    ### 4. Bağlantı Önerileri
    - **İç Bağlantılar**:
      - [Öneri 1]: [Açıklama]
      - [Öneri 2]: [Açıklama]
      ...
    
    - **Dış Bağlantılar**:
      - [Öneri 1]: [Açıklama]
      - [Öneri 2]: [Açıklama]
      ...
    
    ### 5. Rekabet Analizi
    - **Rakip İçerikler**:
      1. [Rakip 1]: [Güçlü yönleri]
      2. [Rakip 2]: [Güçlü yönleri]
      ...
    
    - **Farklılaşma Önerileri**:
      1. [Öneri 1]
      2. [Öneri 2]
      ...
    
    ### 6. Eylem Planı
    1. [Acil yapılması gerekenler]
    2. [Orta vadeli iyileştirmeler]
    3. [Uzun vadeli stratejiler]
    """
}

if __name__ == "__main__":
    print("Bu dosya tr-agent ile çalıştırılmalıdır:")
    print("tr-agent run seo_optimizer.py --input \"$(cat content.txt)\"") 