# -*- coding: utf-8 -*-
# «Axborot tizimlarini loyihalash» darsligi sozlamalari (sozla.py yaratgan, temalar.py asosida; qo‘lda tahrirlash mumkin)
PREFIKS = 'atl'
PROG = 'atl'
LOGO = 'AT'
KICKER = 'Axborot tizimlarini loyihalash'
CHIP = '<span class="chip">:ik-olcham: <b>UML va loyiha</b> · konstruktorlar</span>'
RANG = '#0B1B33'
TEMA_STANDART = 'dark'
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Condensed:wght@500;700&family=IBM+Plex+Sans:wght@400;600&family=IBM+Plex+Mono:wght@400;600&display=swap" rel="stylesheet">'
HERO_MATN = 'Talablar, UML diagrammalar, ma’lumotlar modeli va arxitektura — axborot tizimini g‘oyadan loyihagacha konstruktorlar va real keyslar bilan chizib chiqasiz.'
TAVSIF = 'Axborot tizimlarini loyihalashni UML konstruktorlari va real keyslar bilan o‘rgatuvchi darslik.'
XUSUSIYATLAR = [
    (':ik-oyin:', 'Interaktiv tajriba', 'Har bir darsda simulyator va vidjetlar: sinab ko‘rib, o‘zgartirib o‘rganasiz.'),
    (':ik-tekshir:', 'Darhol tekshiruv', 'Testlar va topshiriqlar natijasi shu zahoti ko‘rinadi, xatolar tushuntiriladi.'),
    (':ik-tez:', 'Qisqa va aniq', 'Mavzu kichik bloklarga bo‘lingan: hayotiy misol, tushuntirish, mashq.'),
    (':ik-royxat:', 'Fan dasturiga mos', 'Dars nomlari va rejalari tasdiqlangan fan dasturidan so‘zma-so‘z.'),
    (':ik-yuborish:', 'Vazifa topshirish', 'Natijani rasmga olib, Discord’dagi dars postiga yuborasiz.'),
]
MODULLAR = [
    ('Ma’ruza darslari', [('m', i) for i in range(1, 16)]),
    ('Amaliy mashg‘ulotlar', [('a', i) for i in range(1, 22)]),
]
USLUB = 'Arxitektor chizmasi — ko‘k blueprint'
MASKOT = ''  # emojisiz: maskot tema.css da SVG maska
