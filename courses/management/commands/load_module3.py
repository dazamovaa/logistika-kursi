from django.core.management.base import BaseCommand
from courses.models import Section, Lesson

MODULE = {
    "order": 3,
    "title_uz": "Treyler Turlari, Vazn va O'lchamlar",
    "title_ru": "Типы трейлеров, вес и размеры",
    "title_en": "Trailer Types, Weight & Dimensions",
    "desc_uz": "Trailer types, weighage, weight distribution by axles, load securement, DIMS va US o'lchov birliklari",
    "desc_ru": "Типы трейлеров, развесовка, распределение веса по осям, крепление груза, размеры и единицы измерения",
    "desc_en": "Trailer types, weighage, axle weight distribution, load securement, dimensions and US measurement units",
    "lessons": [
        {
            "order": 1,
            "title_uz": "Trailer Turlari (Trailer Types)",
            "title_ru": "Типы трейлеров",
            "title_en": "Trailer Types",
            "desc_uz": "AQShda ishlatiladigan asosiy trailer turlari va ularning xususiyatlari",
            "desc_ru": "Основные типы трейлеров в США и их характеристики",
            "desc_en": "Main trailer types used in the US and their characteristics",
            "content_uz": """TRAILER TURLARI (TRAILER TYPES)

AQSh logistikasida dispatcher sifatida ishlash uchun barcha trailer turlarini bilish juda muhim. Har bir trailer turi ma'lum yuklarni tashish uchun mo'ljallangan.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
1. DRY VAN (Quruq Van)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Eng keng tarqalgan trailer turi. Yopiq, to'rtburchak shaklidagi metal quti.

O'lchamlari:
• Uzunligi: 48 yoki 53 fut
• Kengligi: 8 fut 6 dyuym (102 dyuym)
• Balandligi: 13 fut 6 dyuym (162 dyuym)
• Ichki balandligi: 110 dyuym (9 fut 2 dyuym)

Yuklab olish imkoniyati:
• Maksimal yuk: 44,000 – 45,000 lb
• Palletlar: 26 ta standard (48"x40") pallet

Qanday yuklarni tashiydi:
Oziq-ovqat (quruq), kiyim-kechak, elektronika, maishiy texnika, qog'oz mahsulotlari, mebel va boshqa quruq yuk.

Xususiyatlari:
• Orqadan yuklanadi (rear door)
• Ba'zilarida yon eshik bor (side door)
• Temperaturaga sezgir bo'lmagan yuklarga mos

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
2. REEFER (Refrigerated Trailer)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Muzlatgichli yopiq trailer. Dry van ga o'xshash, lekin temperatura boshqarish tizimi bor.

O'lchamlari:
• Uzunligi: 48 yoki 53 fut
• Kengligi: 98–100 dyuym (devorlar qalinligi bois torroq)
• Ichki balandligi: 105 dyuym

Temperatura diapazoni: -20°F dan +70°F gacha (-29°C dan +21°C gacha)

Qanday yuklarni tashiydi:
Muzlatilgan oziq-ovqat, go'sht, sut mahsulotlari, sabzavot va mevalar, dori-darmon, kimyoviy moddalar.

Muhim tushunchalar:
• CONTINUOUS RUN — muzlatgich doim ishlaydi
• CYCLE SENTRY — yuk muzlamagan, faqat ma'lum darajada ushlab turadi
• Pre-cool — yuklab olishdan oldin treyler ichini sovitish

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
3. FLATBED (Tekis Platforma)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Devorlari va tomi yo'q ochiq platforma. Yuqoridan yoki yon tomondan yuklanadi.

O'lchamlari:
• Uzunligi: 48 yoki 53 fut
• Kengligi: 8 fut 6 dyuym (max)
• Platforma balandligi: yerdan 5 fut (60 dyuym)
• Maksimal yuk balandligi: 8 fut 6 dyuym (umumiy 13'6")

Yuklab olish imkoniyati:
• Maksimal yuk: 48,000 lb gacha

Qanday yuklarni tashiydi:
Yog'ochlar, po'lat quvurlar, metal konstruksiyalar, qurilish materiallari, traktor va texnika, beton elementlar.

Xususiyatlari:
• Yuk TARPED bo'lishi kerak (brezent bilan yopiladi)
• Straps va chains bilan mahkamlanadi
• Crane yoki forklift bilan yuklanadi

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
4. STEP DECK (Drop Deck)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Ikki darajali platforma. Oldki qismi baland, orqa qismi past.

O'lchamlari:
• Umumiy uzunlik: 48–53 fut
• Yuqori dek: 10–11 fut
• Quyi dek: 37–40 fut
• Quyi dek balandligi: yerdan 3 fut 6 dyuym

Afzalligi:
Flatbedga nisbatan balandroq yuklarni tashish mumkin (13'6" dan baland).
Quyi dek: 10 fut gacha balandlikdagi yuk
Yuqori dek: 8'6" gacha balandlikdagi yuk

Qanday yuklarni tashiydi:
Traktorlar, kombaylar, katta mashinalar, qurilish uskunalari.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
5. RGN — REMOVABLE GOOSENECK (Lowboy)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Eng past platforma. Oldki qismi (gooseneck) ajraladi — yuk olddan yuklanadi.

O'lchamlari:
• Platforma balandligi: yerdan 18–24 dyuym (eng past)
• Uzunlik: 29–30 fut asosiy dek
• Kengaytma bilan: 60–80 fut gacha

Maksimal yuk: 40,000–80,000 lb (permit bilan undan ham ko'p)

Qanday yuklarni tashiydi:
Buldozerlar, ekskavatorlar, kranlar, sanoat uskunalari, transformatorlar, katta og'ir texnika.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
6. TANKER (Sistern)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Suyuq va kukun holatidagi yuklarni tashish uchun.

Turlari:
• Liquid tanker — benzin, yonilg'i, kimyoviy suyuqliklar
• Food grade tanker — sut, sharbat, yog'
• Dry bulk tanker — tsement, un, donalar

Hajmi: 5,000–11,600 gallon

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
7. CONESTOGA (Rolling Tarp System)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Flatbed ning yopiq varianti. Brezent akordeon kabi yig'ilib-yoyiladi.

Afzalligi: Yukni yomg'irdan himoya qiladi, ammo har tomondan yuklanish mumkin.
Qanday yuklarni tashiydi: Metall mahsulotlar, po'lat rulon, maxsus yuklarni.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
8. CAR HAULER (Auto Transport)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Avtomobillarni tashish uchun maxsus trailer.
• 2 qavat — 8–10 ta avtomobil
• Open yoki enclosed (berkitilgan) turlari bor

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
XULOSA: DISPATCHER UCHUN MUHIM
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Dispatcher sifatida yukni tavsifiga qarab to'g'ri trailer turini tanlash kerak:

Quruq yopiq yuk → Dry Van
Muzlatilgan yuk → Reefer
Og'ir platforma yuki → Flatbed
Baland texnika → Step Deck
Juda og'ir va past texnika → RGN/Lowboy
Suyuq yuk → Tanker""",

            "content_ru": """ТИПЫ ТРЕЙЛЕРОВ (TRAILER TYPES)

Как диспетчер в американской логистике, вы должны знать все типы трейлеров. Каждый тип предназначен для определённых грузов.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
1. DRY VAN (Закрытый фургон)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Самый распространённый тип трейлера. Закрытый металлический кузов.

Размеры:
• Длина: 48 или 53 фута
• Ширина: 8 футов 6 дюймов (102 дюйма)
• Высота: 13 футов 6 дюймов (162 дюйма)
• Внутренняя высота: 110 дюймов

Грузоподъёмность: 44,000–45,000 фунтов
Паллеты: 26 стандартных паллет (48"x40")

Что перевозит: Сухие продукты питания, одежда, электроника, мебель, бытовая техника.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
2. REEFER (Рефрижератор)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Закрытый трейлер с системой регулирования температуры.

Диапазон температур: от -20°F до +70°F (от -29°C до +21°C)
Что перевозит: Замороженные продукты, мясо, молочные продукты, фрукты, овощи, лекарства.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
3. FLATBED (Платформа)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Открытая платформа без стен и крыши.

Что перевозит: Лесоматериалы, стальные трубы, строительные материалы, тракторы.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
4. STEP DECK / DROP DECK
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Двухуровневая платформа. Нижняя палуба ниже, чем у стандартного флэтбеда.
Используется для высоких грузов, которые не помещаются на обычный флэтбед.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
5. RGN — REMOVABLE GOOSENECK (Lowboy)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Самая низкая платформа. «Гусиная шея» снимается для загрузки спереди.
Что перевозит: Бульдозеры, экскаваторы, краны, тяжёлое промышленное оборудование.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
6. TANKER (Цистерна)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Для перевозки жидкостей и сыпучих грузов.
Виды: Топливный, пищевой (молоко, сок), сухой сыпучий (цемент, мука).""",

            "content_en": """TRAILER TYPES

As a dispatcher in US logistics, knowing all trailer types is essential. Each type is designed for specific cargo.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
1. DRY VAN
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Most common trailer type. Enclosed metal box.

Dimensions:
• Length: 48 or 53 feet
• Width: 8 ft 6 in (102 inches)
• Height: 13 ft 6 in (162 inches)
• Interior height: 110 inches

Payload: 44,000–45,000 lbs | Pallets: 26 standard (48"x40")
Freight: Dry goods, clothing, electronics, appliances, furniture.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
2. REEFER (Refrigerated)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Temperature-controlled enclosed trailer.
Range: -20°F to +70°F | Freight: Frozen food, meat, dairy, produce, pharmaceuticals.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
3. FLATBED
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Open platform, no walls or roof. Load from top or sides.
Freight: Lumber, steel, construction materials, machinery.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
4. STEP DECK / DROP DECK
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Two-level platform. Lower deck allows taller freight than standard flatbed.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
5. RGN — REMOVABLE GOOSENECK (Lowboy)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Lowest platform trailer. Gooseneck detaches for drive-on loading.
Freight: Bulldozers, excavators, cranes, heavy industrial equipment.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
6. TANKER
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
For liquid and bulk dry cargo.
Types: Fuel, food-grade (milk, juice), dry bulk (cement, flour).""",
        },

        {
            "order": 2,
            "title_uz": "Weighage — Yuk Vazni Tushunchalari",
            "title_ru": "Weighage — Понятия веса груза",
            "title_en": "Weighage — Truck Weight Concepts",
            "desc_uz": "GVWR, tare weight, payload va federal vazn chegaralari",
            "desc_ru": "GVWR, собственный вес, полезная нагрузка и федеральные ограничения веса",
            "desc_en": "GVWR, tare weight, payload and federal weight limits",
            "content_uz": """WEIGHAGE — YUK VAZNI TUSHUNCHALARI

AQShda yuk mashinasi yo'lda harakatlanishi uchun federal va shtat vazn qoidalariga rioya qilishi shart. Bu dispatcher uchun muhim — noto'g'ri vazn = jarima + yuk qaytarilishi.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
ASOSIY TUSHUNCHALAR
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

GVWR — Gross Vehicle Weight Rating
Ishlab chiqaruvchi tomonidan belgilangan maksimal umumiy vazn chegarasi. Bu raqam mashina hujjatlarida yozilgan. Oshib ketsa — xavfli va noqonuniy.

GVW — Gross Vehicle Weight
Haqiqiy umumiy vazn: kabina + trailer + yuk.
GVW = Tare Weight + Cargo Weight

Tare Weight (Bo'sh vazn)
Mashina va trailerning yuksiz vazni.
• Odatdagi truck + dry van: 30,000–35,000 lb
• Truck + reefer: 33,000–36,000 lb (muzlatgich og'irroq)
• Truck + flatbed: 28,000–32,000 lb

Payload (Yuk ko'tarish qobiliyati)
Trailerga yuklash mumkin bo'lgan maksimal yuk vazni.
Payload = 80,000 lb (federal limit) – Tare Weight

Misol: Tare weight = 34,000 lb bo'lsa:
Payload = 80,000 – 34,000 = 46,000 lb

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
FEDERAL VAZN CHEGARALARI (Federal Weight Limits)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

AQSh federal qonuniga ko'ra (Interstate highway):

Umumiy vazn (Gross Weight): 80,000 lb maksimum
Steer axle (old o'q): 12,000 lb maksimum
Drive axles (tandem — orqa juft o'q): 34,000 lb maksimum
Trailer axles (tandem — trailer juft o'qi): 34,000 lb maksimum

Jami: 12,000 + 34,000 + 34,000 = 80,000 lb ✓

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
OVERWEIGHT PERMIT
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
80,000 lb dan og'ir yuklarni tashish uchun PERMIT kerak.
• State permit — har bir shtat alohida permit talab qiladi
• Superload — juda og'ir yuk (200,000 lb+) — maxsus escort kerak
• Permit narxi: $15–$500+ (shtatga qarab)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
WEIGH STATION (Vazn nazorat stantsiyasi)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Highway bo'ylab joylashgan nazorat punktlari. Har bir truck o'tishi shart.
• OPEN — to'xtash majburiy
• CLOSED — o'tish mumkin
• PrePass — elektron tizim, yuridik sertifikatlangan trucklar sekinlashmasdan o'tadi

Agar vazn oshib ketgan bo'lsa:
Jarima: $100–$16,000+ (oshib ketgan vaznga qarab)
Yuk qaytarilishi yoki yukni tushirish talab qilinishi mumkin.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
DISPATCHER UCHUN AMALIY MASLAHAT
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Yukni broker yoki shipper bilan kelishganda DOIMO so'rang:
1. Total weight (umumiy vazn) — lb da
2. Commodity (yuk nomi) — nima tashilayapti
3. DIMS (o'lchamlar) — uzunlik × kenglik × balandlik

Agar yuk 44,000 lb dan oshsa — driver tare weightini tekshiring.
Agar 46,000–47,000 lb bo'lsa — ehtiyot bo'ling, tare weightga bog'liq.""",

            "content_en": """WEIGHAGE — TRUCK WEIGHT CONCEPTS

Understanding weight is critical for dispatchers. Overweight loads = fines, rejected freight, and liability.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
KEY TERMS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

GVWR — Gross Vehicle Weight Rating
Maximum weight set by manufacturer (on vehicle documents). Never exceed it.

GVW — Gross Vehicle Weight
Actual total weight: truck + trailer + cargo.

Tare Weight — Empty Weight
Weight of truck + trailer without cargo.
• Truck + dry van: 30,000–35,000 lb
• Truck + reefer: 33,000–36,000 lb
• Truck + flatbed: 28,000–32,000 lb

Payload — How much freight you can load
Payload = 80,000 lb – Tare Weight
Example: 80,000 – 34,000 = 46,000 lb payload

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
FEDERAL WEIGHT LIMITS (Interstate)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Gross Weight: 80,000 lb max
Steer axle: 12,000 lb max
Drive axles (tandem): 34,000 lb max
Trailer axles (tandem): 34,000 lb max

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
OVERWEIGHT PERMITS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Loads over 80,000 lb require a permit per state.
Fines for overweight: $100–$16,000+ depending on how much over.""",
        },

        {
            "order": 3,
            "title_uz": "Weight Distribution by Axles",
            "title_ru": "Распределение веса по осям",
            "title_en": "Weight Distribution by Axles",
            "desc_uz": "O'qlar bo'yicha vazn taqsimlash, sliding 5th wheel va tandem axles",
            "desc_ru": "Распределение нагрузки по осям, скользящая 5-я сцепка и тандемные оси",
            "desc_en": "Axle weight distribution, sliding 5th wheel and tandem axles",
            "content_uz": """WEIGHT DISTRIBUTION BY AXLES

Vazn nafaqat umumiy chegaraga rioya qilishi, balki har bir o'q bo'yicha ham to'g'ri taqsimlanishi kerak. Bu eng muhim bilimlardan biri.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
TRUCK TUZILISHI VA O'QLARI
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Standard 18-wheeler (semi-truck) tuzilishi:
• 2 old g'ildirak (steer axle) — 1 o'q
• 4 orqa g'ildirak kabina (drive axles) — 2 o'q (tandem)
• 4 orqa g'ildirak trailer (trailer axles) — 2 o'q (tandem)
Jami: 5 o'q, 18 g'ildirak

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
HAR BIR O'Q CHEGARASI
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

STEER AXLE (Old o'q):
Maksimum: 12,000 lb
Ba'zi shtatlarda: 13,000–14,600 lb (permit bilan)
Bu o'qqa yuk ko'p yuklanmaydi — kabina og'irligi asosiy.

DRIVE AXLES — tandem (Kabina orqa o'qlari):
Maksimum (ikkalasi birga): 34,000 lb
Har biri alohida: ~17,000 lb
Bu o'qlarga yuk oldingi qismda joylashganda ko'proq tushadi.

TRAILER AXLES — tandem (Trailer orqa o'qlari):
Maksimum (ikkalasi birga): 34,000 lb
Har biri alohida: ~17,000 lb
Yuk trailer orqasida joylashganda bu o'qlarga ko'proq tushadi.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
MUVOZANAT MUAMMOSI VA YECHIMI
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Muammo: Yuk trailerda noto'g'ri joylashtirilsa, ba'zi o'qlarga haddan tashqari vazn tushishi mumkin.

MISOL:
Jami yuk: 44,000 lb
Yuk hammasi oldda joylashtirilgan bo'lsa → Drive axles: 38,000 lb (OSHIB KETDI!)
Yuk to'g'ri taqsimlansa → Drive axles: 32,000 lb, Trailer axles: 30,000 lb ✓

Yechim 1 — YUKNI QAYTA JOYLASHTIRISH (Re-stacking)
Og'ir yuklarni markazga joylashtirish.
Engilroq yukni oldi va orqasiga qo'yish.

Yechim 2 — SLIDING 5TH WHEEL (Siljuvchi 5-g'ildirak)
Truck kabinasidagi 5th wheel (ulanish nuqtasi) oldinga-orqaga siljishi mumkin.

5th wheel OLDINGA siljirilsa:
→ Drive axleslarga kam, steer axlega ko'proq vazn tushadi
→ Trailer axleslarga ko'proq vazn tushadi

5th wheel ORQAGA siljirilsa:
→ Drive axleslarga ko'proq, trailer axleslarga kam vazn tushadi

Yechim 3 — SLIDING TANDEM AXLES (Trailerdagi siljuvchi o'qlar)
Trailer ostidagi tandem o'qlar ham oldinga-orqaga siljishi mumkin.

Tandem OLDINGA surilsa:
→ Drive axleslarga ko'proq, trailer axleslarga kam vazn tushadi

Tandem ORQAGA surilsa:
→ Drive axleslarga kam, trailer axleslarga ko'proq vazn tushadi

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
SCALE TICKET — Tarozi chiptasi
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Weigh station yoki CAT scale dan keyin driver scale ticket oladi.
Unda yoziladi:
• Steer: 11,800 lb ✓
• Drives: 33,600 lb ✓
• Trailer: 32,200 lb ✓
• Gross: 77,600 lb ✓

Agar biror o'q chegaradan oshsa — driver qayta yuk joylashtirishdan oldin harakatlana olmaydi.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
BRIDGE FORMULA (Ko'prik formulasi)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Federal qonun bo'yicha o'qlar orasidagi masofa va vazn o'rtasida munosabat bor.
Ko'priklarga zarar bermaslik uchun o'qlar orasidagi masofa qanchalik katta bo'lsa, shuncha ko'p vazn ruxsat etiladi.
Bu formulani dispatcher bilishi shart emas, lekin "bridge law" degan tushunchani bilish kerak.""",

            "content_en": """WEIGHT DISTRIBUTION BY AXLES

Proper weight distribution across axles is as important as total weight. Each axle has its own legal limit.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
AXLE LIMITS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Steer axle: 12,000 lb max
Drive axles (tandem): 34,000 lb max combined
Trailer axles (tandem): 34,000 lb max combined
Gross: 80,000 lb max

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
ADJUSTMENT METHODS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Sliding 5th Wheel — moves forward/backward on the truck
• Forward → less weight on drives, more on trailer axles
• Backward → more weight on drives, less on trailer axles

Sliding Tandem Axles — moves forward/backward on the trailer
• Forward → more weight on drives, less on trailer axles
• Backward → less weight on drives, more on trailer axles

Restacking — physically moving cargo on the trailer to redistribute weight.""",
        },

        {
            "order": 4,
            "title_uz": "Load Securement — Yukni Mahkamlash",
            "title_ru": "Load Securement — Крепление груза",
            "title_en": "Load Securement",
            "desc_uz": "DOT qoidalari, tie-down usullari, strap va chain hisoblash",
            "desc_ru": "Правила DOT, методы крепления, расчёт ремней и цепей",
            "desc_en": "DOT regulations, tie-down methods, strap and chain calculations",
            "content_uz": """LOAD SECUREMENT — YUKNI MAHKAMLASH

AQShda yuk mahkamlash DOT (Department of Transportation) va FMCSA (Federal Motor Carrier Safety Administration) tomonidan tartibga solinadi. Yaxshi mahkamlanmagan yuk — yo'l halokatiga olib keladi va driverga katta jarima.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
ASOSIY TUSHUNCHALAR
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

WLL — Working Load Limit
Har bir mahkamlash vositasining maksimal ruxsat etilgan yuklanma qobiliyati.
Strap yoki chain paketida yozilgan bo'ladi.

Aggregate WLL (Umumiy WLL)
Barcha tie-downlarning WLL yig'indisi ½ yuk vaznidan kam bo'lmasligi kerak.

Misol: 20,000 lb yuk uchun
Kerakli Aggregate WLL = 20,000 ÷ 2 = 10,000 lb
Agar har bir strap WLL = 3,333 lb bo'lsa → minimum 3 ta strap kerak

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
MAHKAMLASH VOSITALARI
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

1. STRAPS (Kamarlar)
Polyester materialdan yasalgan. Flatbed yuklari uchun eng keng tarqalgan.

Turlari:
• 2-inch strap — WLL: 3,333 lb (eng keng tarqalgan)
• 4-inch strap — WLL: 5,400 lb
• Ratchet strap — vintli mexanizm bilan taranglanadi
• Cam buckle strap — kichikroq yuklar uchun

Qoidalar:
• Strap yirtilgan, kesik yoki 6 mm dan ko'p yeyilgan bo'lsa — ISHLATILMAYDI
• Har 10 futdan bir ta strap (uzun yuklarda)

2. CHAINS (Zanjirlar)
Og'ir va o'tkir qirrali yuklar uchun. Po'lat zanjir.

• 3/8-inch chain — WLL: 6,600 lb
• 1/2-inch chain — WLL: 11,300 lb
• Chain + binder (taranglagich) bilan ishlatiladi

Binder turlari:
• Ratchet binder — vintli, sekin lekin aniq
• Lever binder — tutqichli, tez lekin ehtiyotkorlik kerak

3. EDGE PROTECTORS (Qirra himoyalari)
Strap keskin qirra ustidan o'tganda — qirra himoyasi qo'yiladi.
Strapni yirtilishdan saqlaydi.

4. BLOCKING & BRACING
Yuk siljishini oldini olish uchun yog'och yoki rezina bloklardan foydalanish.
Blokirovka: yuk atrofiga qo'yiladi — oldinga-orqaga siljishni to'xtatadi.
Krepaj: yuk ustiga zanjir yoki strap bilan.

5. TARPING (Brezent bilan yopish)
Flatbed yuklari yomg'ir, chang va yo'l toshlari ta'siridan himoya qilinishi shart.
Brezent turi: lumber tarp, smoke tarp, machinery tarp.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
DOT QOIDALARI — NECHA TA TIE-DOWN KERAK?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Qoida 1: Har 10 fut yuk uzunligi uchun 1 ta tie-down
Qoida 2: Birinchi 10 futga 1 ta
Qoida 3: Keyin har qo'shimcha 10 futga 1 ta

Qo'shimcha qoidalar yuk vazniga qarab:
• 0–5 fut uzunlik, 500 lb dan kam → 1 ta tie-down
• 0–5 fut uzunlik, 500 lb+ → 2 ta tie-down
• 5–10 fut uzunlik → 2 ta tie-down
• Har qo'shimcha 10 fut → 1 ta qo'shimcha

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
YUK TURIGA QARAB MAXSUS QOIDALAR
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

LOG (Yog'och) mahkamlash:
• Rear bulkhead yoki head board bo'lishi shart
• Har bir yog'och alohida strap bilan mahkamlanmaydi — jami stack

METAL COIL (Po'lat rulon):
• Eye horizontal yoki eye vertical holatda turishi farq qiladi
• Eye vertical: oldinga-orqaga siljishi xavfi — 3 ta chain min
• Eye horizontal: yon tomonga siljishi xavfi — bosh va orqa bloklash

PIPE (Quvur):
• Har 2 ta pipe uchun 1 ta tie-down (kichik quvurlar)
• Rack yoki scaffold bilan mahkamlanadi

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
DISPATCHER UCHUN MUHIM
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Dispatcher load mahkamlashni to'g'ridan-to'g'ri bajarmas, lekin:
• Driver flatbed load olib ketishdan oldin load securement tekshirilganini tasdiqlashi kerak
• Yuk noto'g'ri mahkamlangan bo'lsa — halokatda carrier ham javobgar
• Shipper yuk xususiyatlarini (special securement requirements) aytishi shart""",

            "content_en": """LOAD SECUREMENT

DOT and FMCSA regulate how cargo must be secured. Improperly secured loads cause accidents and result in heavy fines.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
KEY CONCEPTS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

WLL — Working Load Limit
Maximum load capacity of each tie-down device (printed on strap/chain).

Aggregate WLL Rule
Total WLL of all tie-downs must be at least ½ of cargo weight.
Example: 20,000 lb load → need minimum 10,000 lb total WLL

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
TIE-DOWN DEVICES
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
• 2-inch ratchet strap: WLL 3,333 lb (most common)
• 3/8-inch chain: WLL 6,600 lb
• 1/2-inch chain: WLL 11,300 lb
• Edge protectors: prevent strap damage on sharp edges
• Blocking & bracing: wood/rubber blocks to prevent shifting
• Tarps: protect flatbed loads from weather

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
NUMBER OF TIE-DOWNS REQUIRED
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
• 0–5 ft, under 500 lb: 1 tie-down
• 0–5 ft, 500 lb+: 2 tie-downs
• 5–10 ft: 2 tie-downs
• Each additional 10 ft: 1 more tie-down""",
        },

        {
            "order": 5,
            "title_uz": "DIMS — O'lchamlar (Feet va Inches)",
            "title_ru": "DIMS — Размеры (футы и дюймы)",
            "title_en": "DIMS — Dimensions (Feet & Inches)",
            "desc_uz": "Freight o'lchamlarini o'qish, standart trailerlar o'lchamlari va oversize qoidalari",
            "desc_ru": "Чтение размеров груза, стандартные размеры трейлеров и правила негабарита",
            "desc_en": "Reading freight dimensions, standard trailer dimensions and oversize rules",
            "content_uz": """DIMS — O'LCHAMLAR (DIMENSIONS)

Dispatcher sifatida yuk o'lchamlarini to'g'ri o'qish va tushunish kerak. AQShda o'lchamlar FUTS va DYUYM da beriladi.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
ASOSIY O'LCHOV BIRLIKLARI
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

INCH (Dyuym) — "
1 inch = 2.54 sm
12 inch = 1 foot
Belgilanishi: 36" = o'ttiz olti dyuym

FOOT (Fut) — '
1 foot = 30.48 sm = 12 inch
Belgilanishi: 53' = ellik uch fut

O'qish usullari:
• 13'6" = 13 fut 6 dyuym = 13×12 + 6 = 162 dyuym
• 8'6" = 8 fut 6 dyuym = 8×12 + 6 = 102 dyuym
• 48"x40" = 48 dyuym × 40 dyuym (pallet o'lchami)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
STANDARD TRAILER O'LCHAMLARI
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

53-FUTLIK DRY VAN (eng keng tarqalgan):
Uzunligi (Length): 53 fut (636 dyuym)
Kengligi (Width): 8 fut 6 dyuym = 102 dyuym
Balandligi (Height): 13 fut 6 dyuym = 162 dyuym
Ichki uzunligi: 52 fut 6 dyuym
Ichki kengligi: 98–100 dyuym
Ichki balandligi: 108–110 dyuym

48-FUTLIK DRY VAN:
Uzunligi: 48 fut
Kengligi: 8 fut 6 dyuym
(Katta shaharlarda, portlarda ko'proq ishlatiladi)

53-FUTLIK FLATBED:
Uzunligi: 53 fut
Kengligi: 8 fut 6 dyuym
Platforma balandligi: 5 fut (60 dyuym)
Maks yuk balandligi (max cargo height): 8 fut 6 dyuym
Umumiy balandlik: 13 fut 6 dyuym

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
DIMS QANDAY YOZILADI?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Yuk o'lchamlari odatda: Uzunlik × Kenglik × Balandlik

Misol: "Freight DIMS: 48" x 48" x 60""
= 48 dyuym uzun × 48 dyuym keng × 60 dyuym baland
= 4 fut × 4 fut × 5 fut

Yoki: "DIMS: 20'L x 8'W x 10'H"
= 20 fut uzun × 8 fut keng × 10 fut baland

L = Length (uzunlik)
W = Width (kenglik)
H = Height (balandlik)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
OVERSIZE (O'ta katta o'lchamlar)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Qachon OVERSIZE hisoblanadi?

Kenglik bo'yicha:
• 8 fut 6 dyuymdan (102") kengroq → OVERSIZE

Balandlik bo'yicha:
• 13 fut 6 dyuymdan (162") balandroq → OVERSIZE

Uzunlik bo'yicha:
• 53 futdan uzun → OVERSIZE
• Ba'zi shtatlarda 65–75 fut gacha ruxsat

Og'irlik bo'yicha:
• 80,000 lb dan og'ir → OVERWEIGHT (permit kerak)

OVERSIZE yuk talablari:
• PERMIT — har bir shtat alohida
• PILOT CAR (escort) — ba'zi holatlarda
• TRAVEL RESTRICTIONS — kechasi yoki dam olish kunlari harakatlanish mumkin emas
• WIDE LOAD banner — trailerga yopishtiriladi

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PALLET HISOBLASH
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Standard pallet: 48" × 40" (4 fut × 3.33 fut)
53-futlik dry van ichiga:
• 2 qator × 13 pallet = 26 ta pallet (standart yuklash)

CUBE OUT vs WEIGHT OUT:
• Weight out: vazn chegarasiga yetildi, lekin joy bor
• Cube out: joy to'ldi, lekin vazn chegarasiga yetilmadi

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
DISPATCHER UCHUN AMALIY MISOL
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Broker aytdi: "Load DIMS: 48' x 8'6" x 10', weight 42,000 lbs"

Tahlil:
Uzunlik: 48 fut → trailer ichiga sig'adi (53 fut trailer)
Kenglik: 8'6" → STANDARD, oversize emas
Balandlik: 10 fut → trailerga sig'maydi (max 13'6"), lekin bu ichki balandlik 9'2"...

Hisoblash:
Flatbed platforma: 5 fut (60 dyuym)
Yuk: 10 fut (120 dyuym)
Jami: 15 fut → OVERSIZE! (13'6" dan baland)

→ Bu yuk Flatbed yoki Step Deck kerak + permit!""",

            "content_en": """DIMS — DIMENSIONS (Feet & Inches)

As a dispatcher, you must read and understand freight dimensions quickly.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
BASIC UNITS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
1 inch (") = 2.54 cm
1 foot (') = 12 inches = 30.48 cm
Reading: 13'6" = 13 feet 6 inches = 162 inches

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
STANDARD TRAILER DIMENSIONS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
53' Dry Van: 53' L × 8'6" W × 13'6" H
Interior: 52'6" L × 98-100" W × 108-110" H
Pallets: 26 standard (48"×40") pallets

53' Flatbed: 53' L × 8'6" W
Deck height: 5' (60") off ground
Max cargo height: 8'6" → Total height: 13'6"

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
OVERSIZE THRESHOLDS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Width > 8'6" (102") → Oversize
Height > 13'6" (162") → Oversize
Length > 53' → Oversize
Weight > 80,000 lb → Overweight

All oversize loads require permits per state.""",
        },

        {
            "order": 6,
            "title_uz": "US O'lchov Birliklari: Pound, Mile, Inch",
            "title_ru": "Единицы измерения США: фунт, миля, дюйм",
            "title_en": "US Measurement Units: Pound, Mile, Inch",
            "desc_uz": "AQSh o'lchov tizimi, konversiyalar va dispatcher uchun amaliy misollar",
            "desc_ru": "Система мер США, конверсии и практические примеры для диспетчера",
            "desc_en": "US measurement system, conversions and practical examples for dispatchers",
            "content_uz": """US O'LCHOV BIRLIKLARI

AQSh metrik tizimdan farqli — Imperial System ishlatadi. Dispatcher sifatida bu birliklarni tez va to'g'ri tushunish kerak.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
VAZN BIRLIKLARI
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

POUND (lb — funt)
AQSh yuk vaznining asosiy birligi.
1 lb = 0.4536 kg
1 kg = 2.2046 lb

Tez hisoblash:
lb → kg: lb × 0.45 (yoki lb ÷ 2.2)
kg → lb: kg × 2.2 (yoki kg ÷ 0.45)

Amaliy misollar:
10,000 lb = 4,536 kg ≈ 4.5 tonna
44,000 lb = 19,958 kg ≈ 20 tonna
80,000 lb = 36,287 kg ≈ 36 tonna

SHORT TON (Qisqa tonna)
1 short ton = 2,000 lb = 907 kg
(Metrik tonna = 1,000 kg = 2,205 lb)

Muhim: AQShda "ton" deganda SHORT TON nazarda tutiladi!
80,000 lb = 40 short ton (lekin 36 metrik tonna)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
MASOFA BIRLIKLARI
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

MILE (Milya)
AQShda masofa birligining asosiy o'lchovi.
1 mile = 1.609 km
1 km = 0.621 mile

Tez hisoblash:
miles → km: miles × 1.6
km → miles: km × 0.62 (yoki km ÷ 1.6)

Amaliy misollar:
100 miles = 161 km
500 miles = 805 km
1,000 miles = 1,609 km

Los Angeles → New York: 2,790 miles ≈ 4,490 km
Chicago → Miami: 1,380 miles ≈ 2,220 km

DISPATCHER UCHUN MILES HISOBLASH:
Yuk narxi ko'p hollarda miles ga qarab belgilanadi.
• "Rate per mile" — har bir milya uchun to'lov
• 1,000 miles, rate $2.50/mile → $2,500 load

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
UZUNLIK BIRLIKLARI
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

INCH (Dyuym) — "
1 inch = 2.54 sm
1 foot = 12 inch = 30.48 sm
1 yard = 3 foot = 36 inch = 91.44 sm

Tez hisoblash:
inches → sm: inches × 2.54
sm → inches: sm ÷ 2.54

Amaliy misollar:
48" = 121.9 sm ≈ 122 sm (pallet kengligi)
40" = 101.6 sm ≈ 102 sm (pallet uzunligi)
102" = 259 sm = 8.5 fut (trailer kengligi)

FOOT (Fut) — '
1 foot = 30.48 sm = 0.3048 m
Tez hisoblash: feet × 0.3 = metr (taxminiy)

Amaliy misollar:
53 fut = 16.15 m (trailer uzunligi)
13.5 fut = 4.11 m (trailer balandligi)
8.5 fut = 2.59 m (trailer kengligi)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
TEMPERATURA BIRLIKLARI
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

FAHRENHEIT (°F) — AQSh da ishlatiladi
0°C = 32°F (muzlash nuqtasi)
100°C = 212°F (qaynash nuqtasi)
-20°C = -4°F (chuqur muzlash)

Konversiya formulasi:
°C → °F: (°C × 9/5) + 32
°F → °C: (°F – 32) × 5/9

Tez hisoblash (taxminiy):
°C → °F: °C × 2 + 30
°F → °C: (°F – 30) ÷ 2

Reefer temperaturalari:
• Frozen: -20°F dan -10°F (-29°C dan -23°C)
• Refrigerated: 33°F dan 36°F (0.5°C dan 2.2°C)
• Produce: 34°F dan 50°F (1°C dan 10°C)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
YOQILG'I — GALLON
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
1 gallon = 3.785 litr
Truck tanki: 150–300 gallon (570–1,135 litr)
Yoqilg'i sarfi: 6–8 mpg (miles per gallon)
= 1.6–2.1 km/litr = 47–63 litr/100 km

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
TEZLIK BIRLIKLARI
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
MPH — Miles Per Hour (soatiga milya)
1 mph = 1.609 km/h

Avtomobil tezliklari:
55 mph = 88.5 km/h
65 mph = 104.6 km/h
75 mph = 120.7 km/h

Truck cheklovlari:
• Federal: 60–65 mph (ko'p shtatlarda)
• California: 55 mph (truck uchun)
• Texas: 75–80 mph gacha

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
TEZKOR KONVERSIYA JADVALI
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

VAZN:
1 lb ≈ 0.45 kg
1 kg ≈ 2.2 lb
1 short ton = 2,000 lb ≈ 907 kg

MASOFA:
1 mile ≈ 1.6 km
1 km ≈ 0.62 mile
1 foot ≈ 30 sm
1 inch ≈ 2.5 sm

TEMPERATURA:
32°F = 0°C
0°F = -18°C
-20°F = -29°C

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
DISPATCHER UCHUN KUNDALIK MISOLLAR
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Broker: "Load: 44,000 lbs, LA to Chicago, 2,015 miles, rate $3.20/mile"
Dispatcher hisoblaydi:
• Vazn: 44,000 lb ÷ 2.2 = 20,000 kg ✓ (sig'adi)
• Masofa: 2,015 miles × 1.6 = 3,224 km
• Narx: 2,015 × $3.20 = $6,448 jami

Reefer broker: "Temp: 34°F–36°F, keep frozen"
Dispatcher tushunadi:
• 34°F = 1°C — bu MUZLASH emas, sovutish!
• "Keep frozen" va "34°F" bir-biriga zid → clarify qilish kerak!""",

            "content_en": """US MEASUREMENT UNITS: POUND, MILE, INCH

The US uses Imperial System (not metric). As a dispatcher, you must convert these units quickly.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
WEIGHT
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
1 lb = 0.4536 kg | 1 kg = 2.205 lb
1 short ton = 2,000 lb = 907 kg

Quick: lbs ÷ 2.2 = kg | kg × 2.2 = lbs

Common: 44,000 lb ≈ 20 metric tons | 80,000 lb ≈ 36 metric tons

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
DISTANCE
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
1 mile = 1.609 km | 1 km = 0.621 mile
Quick: miles × 1.6 = km

Common routes:
LA → NYC: 2,790 miles = 4,490 km
Chicago → Miami: 1,380 miles = 2,220 km

Rate per mile: 1,000 miles × $2.50/mile = $2,500

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
LENGTH
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
1 inch = 2.54 cm | 1 foot = 12 inches = 30.48 cm
53 ft = 16.15 m | 13.5 ft = 4.11 m | 8.5 ft = 2.59 m

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
TEMPERATURE
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
°F → °C: (°F – 32) × 5/9
32°F = 0°C | 0°F = -18°C | -20°F = -29°C

Reefer temps: Frozen = -20°F to -10°F | Refrigerated = 33°F–36°F""",
        },
    ],
}


class Command(BaseCommand):
    help = "3-modul: Trailer Types, Weight & Dimensions yuklamoq"

    def handle(self, *args, **kwargs):
        section, created = Section.objects.update_or_create(
            order=MODULE["order"],
            defaults={
                "title_uz": MODULE["title_uz"],
                "title_ru": MODULE["title_ru"],
                "title_en": MODULE["title_en"],
                "description_uz": MODULE["desc_uz"],
                "description_ru": MODULE["desc_ru"],
                "description_en": MODULE["desc_en"],
            },
        )
        action = "Yaratildi" if created else "Yangilandi"
        self.stdout.write(f"{action}: {section.title_uz}")

        for lesson_data in MODULE["lessons"]:
            lesson, lc = Lesson.objects.update_or_create(
                section=section,
                order=lesson_data["order"],
                defaults={
                    "title_uz": lesson_data["title_uz"],
                    "title_ru": lesson_data["title_ru"],
                    "title_en": lesson_data["title_en"],
                    "description_uz": lesson_data["desc_uz"],
                    "description_ru": lesson_data["desc_ru"],
                    "description_en": lesson_data["desc_en"],
                    "content_uz": lesson_data["content_uz"],
                    "content_en": lesson_data["content_en"],
                    "content_ru": lesson_data.get("content_ru", ""),
                },
            )
            la = "+" if lc else "~"
            self.stdout.write(f"  {la} Dars {lesson_data['order']}: {lesson.title_uz}")

        self.stdout.write(self.style.SUCCESS("3-modul muvaffaqiyatli yuklandi!"))
