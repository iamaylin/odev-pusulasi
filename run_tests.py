import json
import time
from pathlib import Path
from analyzer import analyze_assignment, TECHNIQUES

SCENARIOS = {
    "S1_Acik_Yonerge": (
        "Python kullanarak bir öğrenci takip uygulaması "
        "geliştiriniz. Öğrenci ekleme, silme ve listeleme "
        "özellikleri bulunmalıdır. Kaynak kodları, proje raporu "
        "ve README.md dosyası GitHub üzerinden teslim edilmelidir. "
        "Son teslim tarihi 28 Aralık 2026, saat 23.59'dur."
    ),

    "S2_Eksik_Bilgiler": (
        "Bir makine öğrenmesi modeli geliştiriniz. "
        "Modelin başarısını değerlendirin ve sonuçları raporlayın."
    ),

    "S3_Karmasik_Yonerge": (
        "En fazla iki kişilik gruplar halinde PostgreSQL "
        "kullanarak bir kütüphane yönetim sistemi geliştiriniz. "
        "En az beş ilişkili tablo, üç SQL sorgusu ve bir ER diyagramı "
        "bulunmalıdır. Web arayüzü isteğe bağlıdır. "
        "SQL dosyası, ER diyagramı ve PDF raporu teslim edilecektir. "
        "Son teslim 25 Aralık 2026 saat 17.00'dir. "
        "Teslim üniversitenin LMS sistemi üzerinden yapılacaktır."
    )
}

results = []
output_path = Path("results/benchmark.json")
output_path.parent.mkdir(exist_ok=True)

for scenario, assignment in SCENARIOS.items():

    for technique in TECHNIQUES:

        print(f"Test ediliyor: {scenario} | {technique}", flush=True)

        start = time.perf_counter()

        try:
            output = analyze_assignment(
                assignment,
                technique,
                reference_date="2026-12-18"
            )
            status = "success"

        except Exception as error:
            output = str(error)
            status = "error"

        duration = round(time.perf_counter() - start, 2)

        results.append({
            "scenario": scenario,
            "technique": technique,
            "reference_date": "2026-12-18",
            "input": assignment,
            "output": output,
            "duration_seconds": duration,
            "status": status
        })

        output_path.write_text(
            json.dumps(results, ensure_ascii=False, indent=2),
            encoding="utf-8"
        )

        print(f"{status} | {duration} saniye", flush=True)

print(f"\nTamamlanan test sayısı: {len(results)}")
print(f"Sonuç dosyası: {output_path}")