# Ödev Pusulası

Yapay zekâ destekli akademik ödev analiz asistanı — Prompt Engineering dönem projesi

**Hazırlayan:** Aylin Topuz  
**Üniversite:** İstanbul Üniversitesi-Cerrahpaşa  
**Ders:** Prompt Engineering  
**Ders sorumlusu:** Doç. Dr. M. Erdem İsenkul

## Problem ve amaç

Öğrenciler, uzun veya eksik ödev yönergelerindeki gereksinimleri, teslim koşullarını ve belirsizlikleri gözden kaçırabilir. Ödev Pusulası, bir yönergeyi analiz ederek öğrencinin kendi çalışmasını planlamasına ve teslim öncesi kontrol yapmasına yardımcı olur. Uygulama ödevi öğrenci yerine çözmeyi değil, yönergenin anlaşılmasını hedefler.

## Özellikler

- Türkçe ödev yönergesi analizi ve sekiz prompt yaklaşımı arasında seçim.
- Gereksinimler, teslim dosyaları, tarih/yöntem, çalışma planı ve belirsizliklerin çıkarılması.
- Structured Output modunda yedi alanlı JSON, işaretlenebilir kontrol listesi ve ham JSON görünümü.
- Analiz sonucunun TXT veya JSON olarak indirilmesi.
- Ollama aracılığıyla yerel Qwen2.5 7B modeli; harici ücretli API anahtarı gerektirmez.

## Mimari

```text
Streamlit (app.py)
        ↓
Analiz motoru (analyzer.py) ← prompts/*.txt
        ↓
Model bağlantısı (llm.py)
        ↓
Ollama HTTP Chat API → Qwen2.5 7B
```

Sistem promptu ve kullanıcı mesajı ayrı iletilir. Prompt Chaining, önce optimize edilmiş promptla analiz yapar, ardından orijinal yönerge ve ilk cevabı bir kalite kontrol promptuna verir. Structured Output modlarında aynı JSON şeması kullanılır.

## Kurulum ve çalıştırma

Python 3.12, Git ve Ollama gereklidir. Geliştirme ortamı: Apple Silicon macOS, 24 GB RAM, Python 3.12.16. Proje kökünde aşağıdaki komutları çalıştırın:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Ollama çalışmıyorsa ayrı bir terminalde:

```bash
ollama serve
```

Ardından proje terminalinde:

```bash
ollama pull qwen2.5:7b
python -m streamlit run app.py
```

Tarayıcıda http://localhost:8501 adresini açın. Ollama bağlantısı `llm.py` içinde `http://localhost:11434/api/chat` olarak tanımlıdır.

## Kullanılan prompt yaklaşımı

| Yaklaşım | Dosya | Amaç |
|---|---|---|
| Zero-shot | zero_shot.txt | Örneksiz temel analiz |
| Role Prompting | role_prompt.txt | Akademik danışman rolü |
| Few-shot (tek örnekli) | few_shot.txt | Örnekle çıktı yapısı |
| Optimize Edilmiş Prompt | optimized.txt | Başlıklar, kısıtlar, kontrol listesi |
| Optimize Edilmiş Prompt V2 | optimized_v2.txt | Daha katı talimatlar, eksik bilgi örneği |
| Structured Output | structured.txt | JSON şeması |
| Structured Output V2 | structured_v2.txt | Tarihsiz plan ve eksik bilgi örneği |
| Prompt Chaining | chain_review.txt | İkinci model çağrısı ile inceleme |

## Deneyler ve sonuçlar

Üç sentetik yönerge (açık, eksik bilgili, karmaşık), 18 Aralık 2026 referans tarihi, temperature=0.2 ve seed=42 kullanılmıştır. İlk deneyler 18 kayıt, iki optimizasyon denemesi ise toplam altı ek kayıt üretmiştir.

| Yaklaşım | Test sayısı | Ortalama süre (sn) |
|---|---:|---:|
| Zero-shot | 3 | 13.34 |
| Role Prompting | 3 | 20.86 |
| Few-shot | 3 | 30.27 |
| Optimize Edilmiş Prompt | 3 | 15.86 |
| Optimize Edilmiş Prompt V2 | 3 | 13.46 |
| Structured Output | 3 | 14.73 |
| Structured Output V2 | 3 | 5.80 |
| Prompt Chaining | 3 | 39.69 |

24 testin tümü teknik olarak sonuç üretmiştir. Bu, tüm yanıtların doğru olduğu anlamına gelmez. Özellikle eksik teslim bilgilerinin uydurulması, grup sınırının atlanması ve geç teslim planları gözlemlenmiştir. Structured Output varsayılan seçilmiştir: teslim bilgilerini üç senaryoda da doğru korumuş ve yapılandırılmış arayüzü desteklemiştir; yine de tüm gereksinimleri eksiksiz çıkaramamıştır.

- [Temel deney kayıtları](results/benchmark.json)
- [Optimize V2 kayıtları](results/optimization_v2.json)
- [Structured V2 kayıtları](results/structured_v2_results.json)
- [Proje raporu (PDF)](docs/Odev_Pusulasi_Proje_Raporu.pdf)

### Testleri yeniden çalıştırma

**Not:** Güncel `run_tests.py` sekiz yaklaşımı çalıştırır ve mevcut benchmark dosyasını yeniden yazar. Tarihsel sonuçları korumak için çalıştırmadan önce `results/` klasörünün bir kopyasını alın. Ollama'nın çalışması gerekir.

```bash
python run_tests.py
python retest.py
python retest_structured.py
```

## Arayüz

![Ödev Pusulası arayüzü](docs/screenshouts/final_interface.png)

![Structured Output örnek sonucu](docs/screenshouts/structured_output_test.png)

Diğer ekran görüntüleri `docs/screenshouts/` klasöründedir.

## Sınırlılıklar

Bu çalışma tek model, üç senaryo ve her kombinasyon için tek ölçümle sınırlıdır. Model, eksik bilgileri uydurabilir ve tarih hatası yapabilir. Çıktılar orijinal yönerge ile doğrulanmalıdır. Gelecekte tarih ve kaynak doğrulama, daha geniş senaryo seti ve farklı LLM karşılaştırması eklenebilir.

## Kaynaklar

- [Ollama — Qwen2.5](https://ollama.com/library/qwen2.5)
- [Ollama Chat API](https://docs.ollama.com/api/chat)
- [Streamlit belgeleri](https://docs.streamlit.io/)
- [Python belgeleri](https://docs.python.org/3.12/)
- [Prompt Engineering Guide](https://www.promptingguide.ai/)
