# at-loyihalash — QA jurnali

## Tekshiruv usullari (2026-11-28)
- Avtomatik brauzer sinovi (`sinov_brauzer.py`): har sahifa headless Chrome'da ochildi, har vidjet yechim bilan sinaldi (JS xatolar, test natijalari).
- DOM sinovi (390 px va 1280 px): konsol xatolari, buzuq rasm, target'siz tashqi havola, gorizontal toshish, © va profil havolasi.
- Statik sinov: h2 sarlavhalar fan dasturi rejasi bilan aynan mos, emoji yo‘q, Mustaqil ish bandi `kurs.py` dan aynan.
- `tekshir.py`: barcha Python/SQL yechimlari testlardan o‘tadi.
- Mazmun tekshiruvi: har bir dars to‘liq o‘qildi (fakt, test kalitlari, imlo) — agentlar topdi, men tasdiqlab tuzatdim.

## Umumiy tuzatishlar
- Mobil ekranda yuqori panel toshishi — dvigatelda tuzatildi (asos.css, dvigatel egasi).
- `data-sub="Lugʻat"` (U+02BB) → `Lug‘at` (U+2018) barcha darslarda.
- `<table>` lar `.table-wrap` ichiga olindi (telefonda gorizontal aylantirish).
- Checklist (`ul.checklist`) telefonda toshishi — dvigatel egasiga yuborildi.

## Tuzatilgan nuqsonlar
- a20: hook mantiqiy xatosi «7 yoshliga» → «5 yoshliga» (`yosh < 6` xatosi).
- a13: «supurkalit» → «superkalit»; a07: «Moslashuvchanlik (compatibility)» → «Moslik».
- a21: havola 19-amaliyot → 14-amaliyot (CHECK/UNIQUE); «eksper» → «ekspert».
- Imlo/grammatika: a04, a07, a08, a09 (ssenariy), a11, a15, a19 (in’eksiya), m01; YoʻlChipta → Yo‘lChipta.
- Qoldirildi (izoh): a12 va a11 dagi sequence nomlari farqi, kuzatuvchanlik/izlanuvchanlik atamalari — mazmun buzilmaydi, keyingi tahrirda bir xillashtirish mumkin.
## Brauzer: 36/36 sahifa JS xatosiz.
