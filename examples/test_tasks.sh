#!/bin/bash

# Test için örnek dosyalar oluştur
echo "def calculate_sum(a: int, b: int) -> int:
    '''Calculates sum of two numbers'''
    return a + b" > test_function.py

echo "This is a test content for SEO optimization.
It contains multiple paragraphs and some keywords.

The main topic is artificial intelligence and machine learning.
We discuss various applications and use cases.

This content needs to be optimized for search engines
to improve visibility and ranking." > test_content.txt

# Görevleri test et
echo "1. Kullanıcı Adı Analizi Testi"
tr-agent run username_analyzer.py --input "TechMaster2024"

echo -e "\n2. Kod Güvenlik Analizi Testi"
tr-agent run code_security.py --input "$(cat test_function.py)"

echo -e "\n3. Duygu Analizi Testi"
tr-agent run sentiment_analyzer.py --input "Bu ürün gerçekten harika! Tüm beklentilerimi karşıladı ve kullanımı çok kolay."

echo -e "\n4. SEO Optimizasyon Testi"
tr-agent run seo_optimizer.py --input "$(cat test_content.txt)"

echo -e "\n5. Kod Dokümantasyon Testi"
tr-agent run code_documenter.py --input "$(cat test_function.py)"

# Test dosyalarını temizle
rm test_function.py test_content.txt 