from django.core.management.base import BaseCommand
from courses.models import Section, Lesson

COURSE = [
    {
        "order": 1,
        "title_uz": "Amerika Logistikasiga Kirish",
        "title_ru": "Введение в логистику США",
        "title_en": "Introduction to US Logistics",
        "desc_uz": "AQShda logistika tizimining tarixi, hajmi va asosiy tushunchalar",
        "desc_ru": "История, масштабы и основные понятия логистической системы США",
        "desc_en": "History, scale and key concepts of the US logistics system",
        "lessons": [
            {
                "order": 1,
                "title_uz": "AQSh Logistika Tizimiga Umumiy Ko'rinish",
                "title_ru": "Обзор логистической системы США",
                "title_en": "Overview of the US Logistics System",
                "desc_uz": "AQSh logistikasining ko'lami, iqtisodiyotdagi o'rni va asosiy ko'rsatkichlar",
                "desc_ru": "Масштаб логистики США, роль в экономике и ключевые показатели",
                "desc_en": "Scale of US logistics, its role in the economy and key indicators",
                "content_uz": """AQSh LOGISTIKA TIZIMI — UMUMIY KO'RINISH

Amerika Qo'shma Shtatlari dunyodagi eng yirik logistika bozorlaridan biridir.

ASOSIY KO'RSATKICHLAR
AQSh logistika sektori yillik 2.3 trillion dollar hajmida. Bu mamlakat YaIM ning taxminan 10% ini tashkil etadi. Tarmoqda 8 milliondan ortiq kishi ishlaydi. Har yili 10 milliard tonnadan ortiq yuk tashiladi.

LOGISTIKANING TA'RIFI
Logistika — tovarlarni ishlab chiqarish nuqtasidan iste'mol nuqtasiga samarali va tejamkor tarzda yetkazib berish jarayonidir. Bu jarayonga quyidagilar kiradi:
- Tashish (Transportation)
- Saqlash (Warehousing)
- Inventarizatsiya boshqaruvi (Inventory Management)
- Buyurtmalarni bajarish (Order Fulfillment)
- Qaytarishlar boshqaruvi (Reverse Logistics)

AQShDA LOGISTIKANING TARIXI
1800-yillar: Temir yo'l qurilishi — mamlakatni birlashtirdi
1900-yillar: Avtomobil yo'llari tarmog'i — Interstate Highway System
1950-yillar: Konteyner tashishning ixtiro qilinishi (Malcolm McLean)
1970-yillar: Just-in-Time (JIT) tizimining joriy etilishi
1990-yillar: Internet va elektron tijorat
2000-yillar: Amazon effekti — bir kunlik yetkazib berish

MUHIM TUSHUNCHA
AQSh logistikasini tushunmasdan turib xalqaro savdoni tushunib bo'lmaydi, chunki Amerika dunyoning eng yirik import va eksport qiluvchi davlatlaridan biridir.""",
                "content_ru": """ЛОГИСТИЧЕСКАЯ СИСТЕМА США — ОБЩИЙ ОБЗОР

Соединённые Штаты Америки являются одним из крупнейших логистических рынков мира.

КЛЮЧЕВЫЕ ПОКАЗАТЕЛИ
Логистический сектор США составляет 2,3 триллиона долларов в год. Это около 10% ВВП страны. В отрасли занято более 8 миллионов человек. Ежегодно перевозится более 10 миллиардов тонн грузов.

ОПРЕДЕЛЕНИЕ ЛОГИСТИКИ
Логистика — это процесс эффективной и экономичной доставки товаров от точки производства до точки потребления. Этот процесс включает:
- Транспортировку (Transportation)
- Складирование (Warehousing)
- Управление запасами (Inventory Management)
- Выполнение заказов (Order Fulfillment)
- Обратную логистику (Reverse Logistics)

ИСТОРИЯ ЛОГИСТИКИ В США
1800-е: Строительство железных дорог — объединение страны
1900-е: Сеть автомобильных дорог — Interstate Highway System
1950-е: Изобретение контейнерных перевозок (Малькольм Маклин)
1970-е: Внедрение системы Just-in-Time (JIT)
1990-е: Интернет и электронная торговля
2000-е: Эффект Amazon — доставка в один день

ВАЖНАЯ КОНЦЕПЦИЯ
Невозможно понять международную торговлю, не понимая логистику США, поскольку Америка является одним из крупнейших импортёров и экспортёров мира.""",
                "content_en": """US LOGISTICS SYSTEM — GENERAL OVERVIEW

The United States of America is one of the largest logistics markets in the world.

KEY INDICATORS
The US logistics sector generates $2.3 trillion annually. This represents approximately 10% of the country's GDP. Over 8 million people work in the industry. More than 10 billion tons of freight are transported annually.

DEFINITION OF LOGISTICS
Logistics is the process of efficiently and cost-effectively delivering goods from the point of production to the point of consumption. This process includes:
- Transportation
- Warehousing
- Inventory Management
- Order Fulfillment
- Reverse Logistics

HISTORY OF LOGISTICS IN THE USA
1800s: Railroad construction — unifying the country
1900s: Road network — Interstate Highway System
1950s: Invention of containerized shipping (Malcolm McLean)
1970s: Introduction of Just-in-Time (JIT) system
1990s: Internet and e-commerce
2000s: The Amazon effect — same-day delivery

KEY CONCEPT
It is impossible to understand international trade without understanding US logistics, as America is one of the world's largest importers and exporters.""",
            },
            {
                "order": 2,
                "title_uz": "Ta'minot Zanjiri Boshqaruvi (SCM) Asoslari",
                "title_ru": "Основы управления цепочками поставок (SCM)",
                "title_en": "Supply Chain Management (SCM) Fundamentals",
                "desc_uz": "SCM nima, uning komponentlari va AQShdagi eng yaxshi amaliyotlar",
                "desc_ru": "Что такое SCM, его компоненты и лучшие практики в США",
                "desc_en": "What is SCM, its components and best practices in the US",
                "content_uz": """TA'MINOT ZANJIRI BOSHQARUVI (SCM)

Ta'minot zanjiri — xom ashyodan tortib yakuniy iste'molchigacha bo'lgan barcha jarayonlarning majmui.

SCM NING ASOSIY QISMLARI

1. ETKAZIB BERUVCHILAR (Suppliers)
Xom ashyo va materiallarni yetkazib beruvchilar. AQShda ko'plab kompaniyalar Xitoy, Meksika va Kanadadagi etkazib beruvchilar bilan ishlaydi.

2. ISHLAB CHIQARUVCHILAR (Manufacturers)
Materiallarni tayyor mahsulotga aylantiradi. AQShda asosiy ishlab chiqarish markazlari: Ohio, Michigan, Texas, California.

3. DISTRIBYUTORLAR (Distributors)
Mahsulotlarni ulgurji savdo orqali tarqatadi.

4. CHAKANA SOTUVCHILAR (Retailers)
Yakuniy iste'molchilarga sotadi: Walmart, Amazon, Target, Costco.

5. ISTE'MOLCHILAR (Consumers)
Zanjirning oxirgi bo'g'ini.

AQShDA SCM YAXSHI AMALIYOTLARI
Walmart — CPFR (Collaborative Planning, Forecasting, and Replenishment) tizimi
Apple — minimal inventar, global manbalardan foydalanish
Amazon — robotlashtirilgan omborlar, 2-soatlik yetkazib berish
Toyota — Lean Manufacturing va Just-in-Time

ZAMONAVIY TENDENTSIYALAR
Nearshoring: Ishlab chiqarishni Meksikaga ko'chirish
Reshoring: Ishlab chiqarishni AQShga qaytarish
Digitalizatsiya: IoT, AI, Blockchain texnologiyalari""",
                "content_ru": """УПРАВЛЕНИЕ ЦЕПОЧКАМИ ПОСТАВОК (SCM)

Цепочка поставок — это совокупность всех процессов от сырья до конечного потребителя.

ОСНОВНЫЕ КОМПОНЕНТЫ SCM

1. ПОСТАВЩИКИ (Suppliers)
Поставщики сырья и материалов. Многие американские компании работают с поставщиками из Китая, Мексики и Канады.

2. ПРОИЗВОДИТЕЛИ (Manufacturers)
Превращают материалы в готовую продукцию. Основные производственные центры США: Огайо, Мичиган, Техас, Калифорния.

3. ДИСТРИБЬЮТОРЫ (Distributors)
Распределяют продукцию через оптовую торговлю.

4. РОЗНИЧНЫЕ ПРОДАВЦЫ (Retailers)
Продают конечным потребителям: Walmart, Amazon, Target, Costco.

5. ПОТРЕБИТЕЛИ (Consumers)
Последнее звено цепочки.

ЛУЧШИЕ ПРАКТИКИ SCM В США
Walmart — система CPFR (совместное планирование, прогнозирование и пополнение)
Apple — минимальные запасы, глобальный сорсинг
Amazon — роботизированные склады, доставка за 2 часа
Toyota — бережливое производство и Just-in-Time

СОВРЕМЕННЫЕ ТЕНДЕНЦИИ
Nearshoring: перенос производства в Мексику
Reshoring: возврат производства в США
Цифровизация: IoT, AI, технологии блокчейн""",
                "content_en": """SUPPLY CHAIN MANAGEMENT (SCM)

A supply chain is the totality of all processes from raw materials to the end consumer.

KEY COMPONENTS OF SCM

1. SUPPLIERS
Providers of raw materials and components. Many US companies work with suppliers from China, Mexico, and Canada.

2. MANUFACTURERS
Transform materials into finished products. Major US manufacturing centers: Ohio, Michigan, Texas, California.

3. DISTRIBUTORS
Distribute products through wholesale trade.

4. RETAILERS
Sell to end consumers: Walmart, Amazon, Target, Costco.

5. CONSUMERS
The final link in the chain.

BEST PRACTICES IN US SCM
Walmart — CPFR (Collaborative Planning, Forecasting, and Replenishment)
Apple — minimal inventory, global sourcing
Amazon — robotic warehouses, 2-hour delivery
Toyota — Lean Manufacturing and Just-in-Time

MODERN TRENDS
Nearshoring: moving production to Mexico
Reshoring: bringing production back to the US
Digitalization: IoT, AI, Blockchain technologies""",
            },
        ],
    },
    {
        "order": 2,
        "title_uz": "AQSh Transport Tizimlari",
        "title_ru": "Транспортные системы США",
        "title_en": "US Transportation Systems",
        "desc_uz": "Avtomobil, temir yo'l, havo va dengiz transporti — AQSh infratuzilmasi",
        "desc_ru": "Автомобильный, железнодорожный, воздушный и морской транспорт США",
        "desc_en": "Road, rail, air and sea transport — US infrastructure",
        "lessons": [
            {
                "order": 1,
                "title_uz": "Avtomobil Transporti va Trucking Sanoati",
                "title_ru": "Автомобильный транспорт и индустрия грузоперевозок",
                "title_en": "Road Transport and the Trucking Industry",
                "desc_uz": "AQShda yuk mashinasi sanoati, yo'l tarmog'i va asosiy operatorlar",
                "desc_ru": "Индустрия грузовых автомобилей, дорожная сеть и ключевые операторы США",
                "desc_en": "The trucking industry, road network and key operators in the US",
                "content_uz": """AVTOMOBIL TRANSPORTI VA TRUCKING SANOATI

AQShda tashiladigan barcha yukning 70% dan ortig'i avtomobil transporti orqali amalga oshiriladi.

INTERSTATE HIGHWAY SYSTEM
1956-yilda Prezident Eisenhower tomonidan tashkil etilgan. Umumiy uzunligi 78,000 km dan ortiq. Bu dunyodagi eng yirik tezkor yo'l tarmog'i.

MUHIM AVTOMOBIL YO'LLARI
I-95: Sharqiy qirg'oq bo'ylab (Maine → Miami)
I-10: Janubiy yo'l (Los Angeles → Jacksonville, Florida)
I-40: O'rta yo'l (Los Angeles → Wilmington, NC)
I-80: Shimoliy yo'l (San Francisco → New York)

TRUCKING SANOATI TURLARI

Full Truckload (FTL)
Butun mashina bir mijozga. Tezroq va arzonroq katta yuklarda.

Less Than Truckload (LTL)
Bir nechta mijozning yuki bitta mashinada. Kichik yuklarda tejamkor.

Flatbed Trucking
Ochiq platformali mashinalar. Qurulish materiallari, uskunalar uchun.

Refrigerated (Reefer)
Sovutgichli mashinalar. Oziq-ovqat va farmatsevtika uchun.

YIRIK TRUCKING KOMPANIYALARI
J.B. Hunt Transport — AQShdagi eng yirik kompaniyalardan biri
Werner Enterprises
Schneider National
Swift Transportation (now Knight-Swift)
UPS Freight

QOIDALAR VA LITSENZIYALAR
Commercial Driver's License (CDL) — majburiy
DOT Number — Federal raqam
Hours of Service (HOS) — haydovchi dam olish qoidalari: 11 soat haydash, 10 soat dam olish""",
                "content_ru": """АВТОМОБИЛЬНЫЙ ТРАНСПОРТ И ИНДУСТРИЯ ГРУЗОПЕРЕВОЗОК

Более 70% всех грузов в США перевозится автомобильным транспортом.

СИСТЕМА МЕЖШТАТНЫХ АВТОМАГИСТРАЛЕЙ
Создана в 1956 году президентом Эйзенхауэром. Общая протяжённость более 78 000 км. Крупнейшая скоростная дорожная сеть в мире.

ВАЖНЫЕ АВТОМОБИЛЬНЫЕ ДОРОГИ
I-95: Вдоль восточного побережья (Мэн → Майами)
I-10: Южный маршрут (Лос-Анджелес → Джексонвилл, Флорида)
I-40: Центральный маршрут (Лос-Анджелес → Уилмингтон, СК)
I-80: Северный маршрут (Сан-Франциско → Нью-Йорк)

ВИДЫ ГРУЗОВЫХ ПЕРЕВОЗОК

Full Truckload (FTL)
Весь грузовик для одного клиента. Быстрее и дешевле для крупных грузов.

Less Than Truckload (LTL)
Грузы нескольких клиентов в одном грузовике. Экономично для малых грузов.

Flatbed Trucking
Грузовики с открытой платформой. Для строительных материалов и оборудования.

Refrigerated (Reefer)
Рефрижераторные грузовики. Для продуктов питания и фармацевтики.

КРУПНЫЕ ТРАНСПОРТНЫЕ КОМПАНИИ
J.B. Hunt Transport
Werner Enterprises
Schneider National
Swift Transportation (ныне Knight-Swift)
UPS Freight

ПРАВИЛА И ЛИЦЕНЗИИ
Commercial Driver's License (CDL) — обязательно
DOT Number — федеральный номер
Hours of Service (HOS) — правила отдыха водителя: 11 часов вождения, 10 часов отдыха""",
                "content_en": """ROAD TRANSPORT AND THE TRUCKING INDUSTRY

More than 70% of all freight in the US is transported by road.

INTERSTATE HIGHWAY SYSTEM
Created in 1956 by President Eisenhower. Total length over 78,000 km. The largest expressway network in the world.

MAJOR HIGHWAYS
I-95: Along the East Coast (Maine → Miami)
I-10: Southern route (Los Angeles → Jacksonville, Florida)
I-40: Central route (Los Angeles → Wilmington, NC)
I-80: Northern route (San Francisco → New York)

TYPES OF TRUCKING

Full Truckload (FTL)
Entire truck for one customer. Faster and cheaper for large shipments.

Less Than Truckload (LTL)
Multiple customers' cargo in one truck. Economical for small shipments.

Flatbed Trucking
Open-platform trucks. For construction materials and equipment.

Refrigerated (Reefer)
Refrigerated trucks. For food and pharmaceuticals.

MAJOR TRUCKING COMPANIES
J.B. Hunt Transport
Werner Enterprises
Schneider National
Swift Transportation (now Knight-Swift)
UPS Freight

RULES AND LICENSES
Commercial Driver's License (CDL) — mandatory
DOT Number — Federal number
Hours of Service (HOS) — driver rest rules: 11 hours driving, 10 hours rest""",
            },
            {
                "order": 2,
                "title_uz": "Temir Yo'l va Intermodal Tashish",
                "title_ru": "Железнодорожные и интермодальные перевозки",
                "title_en": "Rail and Intermodal Freight",
                "desc_uz": "AQSh temir yo'l tarmog'i, konteyner tashish va intermodal logistika",
                "desc_ru": "Железнодорожная сеть США, контейнерные перевозки и интермодальная логистика",
                "desc_en": "US rail network, container shipping and intermodal logistics",
                "content_uz": """TEMIR YO'L VA INTERMODAL TASHISH

AQSh temir yo'l tarmog'i yuk tashishda dunyoda birinchi o'rinda turadi.

ASOSIY KO'RSATKICHLAR
Umumiy uzunligi: 225,000 km (dunyodagi eng uzun)
Yillik yuk hajmi: 2.5 trillion tonna-mil
Iqtisodiy hissa: yiliga $80 mlrd

YIRIK TEMIR YO'L KOMPANIYALARI (Class I Railroads)
BNSF Railway — Berkshire Hathaway ga tegishli, G'arbiy AQSh
Union Pacific — G'arbiy va Markaziy AQSh
CSX Transportation — Sharqiy AQSh
Norfolk Southern — Sharqiy AQSh
Canadian National (CN) — Shimoliy AQSh va Kanada
Canadian Pacific Kansas City (CPKC) — Kanada va Meksika

TEMIR YO'L TASHILADIGAN ASOSIY YUKLАР
Ko'mir (Coal) — elektrostansiyalar uchun
Donlar (Grain) — bug'doy, makkajo'xori, soya
Neft mahsulotlari (Petroleum)
Kimyo mahsulotlari (Chemicals)
Avtomobillar (Automobiles)
Konteynerlar (Intermodal containers)

INTERMODAL TASHISH
Bir nechta transport turi kombinatsiyasi:
Dengiz gemi → Temir yo'l → Yuk mashinasi

AFZALLIKLARI
Yoqilg'i tejash: temir yo'l truckga nisbatan 4x tejamkor
Ekologik toza: CO₂ emissiyasi 75% kam
Katta hajmli yuklarga ideal

DOUBLE STACK TEXNOLOGIYASI
Konteynerlarni ikki qavatli qilib joylash. AQShda keng qo'llaniladi. Samaradorlikni 2 baravar oshiradi.""",
                "content_ru": """ЖЕЛЕЗНОДОРОЖНЫЕ И ИНТЕРМОДАЛЬНЫЕ ПЕРЕВОЗКИ

Железнодорожная сеть США занимает первое место в мире по грузовым перевозкам.

КЛЮЧЕВЫЕ ПОКАЗАТЕЛИ
Общая протяжённость: 225 000 км (самая длинная в мире)
Годовой объём грузов: 2,5 триллиона тонно-миль
Экономический вклад: $80 млрд в год

КРУПНЫЕ ЖЕЛЕЗНОДОРОЖНЫЕ КОМПАНИИ (Class I Railroads)
BNSF Railway — принадлежит Berkshire Hathaway, запад США
Union Pacific — западный и центральный США
CSX Transportation — восточный США
Norfolk Southern — восточный США
Canadian National (CN) — север США и Канада
Canadian Pacific Kansas City (CPKC) — Канада и Мексика

ОСНОВНЫЕ ГРУЗЫ
Уголь — для электростанций
Зерновые — пшеница, кукуруза, соя
Нефтепродукты
Химикаты
Автомобили
Контейнеры (интермодальные)

ИНТЕРМОДАЛЬНЫЕ ПЕРЕВОЗКИ
Комбинация нескольких видов транспорта:
Морское судно → Железная дорога → Грузовик

ПРЕИМУЩЕСТВА
Экономия топлива: железная дорога в 4 раза эффективнее грузовика
Экологичность: выбросы CO₂ на 75% меньше
Идеально для крупных грузов

ТЕХНОЛОГИЯ DOUBLE STACK
Размещение контейнеров в два яруса. Широко используется в США. Повышает эффективность в 2 раза.""",
                "content_en": """RAIL AND INTERMODAL FREIGHT

The US rail network ranks first in the world for freight transportation.

KEY INDICATORS
Total length: 225,000 km (the longest in the world)
Annual freight volume: 2.5 trillion ton-miles
Economic contribution: $80 billion per year

MAJOR RAILROAD COMPANIES (Class I Railroads)
BNSF Railway — owned by Berkshire Hathaway, Western US
Union Pacific — Western and Central US
CSX Transportation — Eastern US
Norfolk Southern — Eastern US
Canadian National (CN) — Northern US and Canada
Canadian Pacific Kansas City (CPKC) — Canada and Mexico

MAIN FREIGHT TYPES
Coal — for power plants
Grains — wheat, corn, soybeans
Petroleum products
Chemicals
Automobiles
Containers (intermodal)

INTERMODAL SHIPPING
Combination of multiple transport modes:
Ocean vessel → Rail → Truck

ADVANTAGES
Fuel savings: rail is 4x more fuel-efficient than trucking
Eco-friendly: 75% less CO₂ emissions
Ideal for large-volume shipments

DOUBLE STACK TECHNOLOGY
Stacking containers two levels high. Widely used in the US. Doubles efficiency.""",
            },
            {
                "order": 3,
                "title_uz": "Dengiz Portlari va Kemalar",
                "title_ru": "Морские порты и судоходство",
                "title_en": "Seaports and Maritime Shipping",
                "desc_uz": "AQShning asosiy portlari, konteyner terminallari va dengiz yo'llari",
                "desc_ru": "Основные порты США, контейнерные терминалы и морские маршруты",
                "desc_en": "Major US ports, container terminals and sea routes",
                "content_uz": """DENGIZ PORTLARI VA KEMALAR

AQShda import va eksportning 70% i dengiz orqali amalga oshiriladi.

ASOSIY PORTLAR

G'ARBIY QIRG'OQ (Asia — AQSh)
Port of Los Angeles — AQShning eng band porti
Port of Long Beach — LA bilan birgalikda San Pedro Bay complex
Port of Seattle/Tacoma — Shimoli-g'arbiy qirg'oq
Port of Oakland — Shimoliy Kaliforniya

SHARQIY QIRG'OQ (Yevropa — AQSh)
Port of New York & New Jersey — Sharqiy qirg'oqning eng yirik porti
Port of Savannah (Georgia) — tez o'sib borayotgan port
Port of Baltimore — Markaziy Atlantika
Port of Charleston (SC)

MEKSIKA KO'RFAZI
Port of Houston — neft va kimyo yuklari
Port of New Orleans — donlar va umumiy yuklар

KONTEYNER TURLARI
20-fut konteyner (TEU): 1 TEU = standart o'lchov
40-fut konteyner (FEU): 2 TEU = katta hajmli
Refrigerated (Reefer): sovutgichli
Open Top: yuqori qismi ochiq (katta uskunalar)
Flat Rack: tekis platforma

SHIPPING LINIYALARI
Maersk (Daniya) — dunyodagi eng yirik
MSC (Shveytsariya)
COSCO (Xitoy)
CMA CGM (Fransiya)
Evergreen (Tayvan)

PANAMA KANALI TA'SIRI
2016-yilda kengaytirilgan Panama kanali AQSh logistikasini tubdan o'zgartirdi. Endi Osiyo-Atlantika yo'nalishi ochildi.""",
                "content_ru": """МОРСКИЕ ПОРТЫ И СУДОХОДСТВО

70% импорта и экспорта США осуществляется морским путём.

ОСНОВНЫЕ ПОРТЫ

ЗАПАДНОЕ ПОБЕРЕЖЬЕ (Азия — США)
Port of Los Angeles — самый загруженный порт США
Port of Long Beach — вместе с LA образует комплекс San Pedro Bay
Port of Seattle/Tacoma — северо-западное побережье
Port of Oakland — Северная Калифорния

ВОСТОЧНОЕ ПОБЕРЕЖЬЕ (Европа — США)
Port of New York & New Jersey — крупнейший порт восточного побережья
Port of Savannah (Джорджия) — быстрорастущий порт
Port of Baltimore — центральная Атлантика
Port of Charleston (SC)

МЕКСИКАНСКИЙ ЗАЛИВ
Port of Houston — нефть и химические грузы
Port of New Orleans — зерновые и генеральные грузы

ТИПЫ КОНТЕЙНЕРОВ
20-футовый контейнер (TEU): 1 TEU = стандартная единица измерения
40-футовый контейнер (FEU): 2 TEU = большой объём
Refrigerated (Reefer): рефрижераторный
Open Top: открытый верх (крупное оборудование)
Flat Rack: плоская платформа

СУДОХОДНЫЕ ЛИНИИ
Maersk (Дания) — крупнейшая в мире
MSC (Швейцария)
COSCO (Китай)
CMA CGM (Франция)
Evergreen (Тайвань)

ВЛИЯНИЕ ПАНАМСКОГО КАНАЛА
Расширение Панамского канала в 2016 году коренным образом изменило логистику США. Открылся маршрут Азия-Атлантика.""",
                "content_en": """SEAPORTS AND MARITIME SHIPPING

70% of US imports and exports move by sea.

MAJOR PORTS

WEST COAST (Asia — US)
Port of Los Angeles — the busiest port in the US
Port of Long Beach — forms the San Pedro Bay complex with LA
Port of Seattle/Tacoma — Pacific Northwest
Port of Oakland — Northern California

EAST COAST (Europe — US)
Port of New York & New Jersey — largest East Coast port
Port of Savannah (Georgia) — fastest-growing port
Port of Baltimore — Central Atlantic
Port of Charleston (SC)

GULF COAST
Port of Houston — oil and chemical cargo
Port of New Orleans — grain and general cargo

CONTAINER TYPES
20-foot container (TEU): 1 TEU = standard unit of measurement
40-foot container (FEU): 2 TEU = large volume
Refrigerated (Reefer): temperature-controlled
Open Top: open top (large equipment)
Flat Rack: flat platform

SHIPPING LINES
Maersk (Denmark) — world's largest
MSC (Switzerland)
COSCO (China)
CMA CGM (France)
Evergreen (Taiwan)

IMPACT OF THE PANAMA CANAL
The 2016 expansion of the Panama Canal fundamentally changed US logistics. The Asia-Atlantic route was opened.""",
            },
        ],
    },
    {
        "order": 3,
        "title_uz": "Omborlar va Taqsimlash Markazlari",
        "title_ru": "Склады и распределительные центры",
        "title_en": "Warehousing and Distribution Centers",
        "desc_uz": "Zamonaviy ombor tizimlari, avtomatlashtirish va AQShdagi asosiy hub'lar",
        "desc_ru": "Современные складские системы, автоматизация и основные хабы США",
        "desc_en": "Modern warehouse systems, automation and key hubs in the US",
        "lessons": [
            {
                "order": 1,
                "title_uz": "Ombor Turlari va Joylashuvi",
                "title_ru": "Типы складов и их расположение",
                "title_en": "Warehouse Types and Locations",
                "desc_uz": "Xususiy, umumiy, sovutgichli omborlar va strategik joylashuv",
                "desc_ru": "Частные, общественные, холодильные склады и стратегическое расположение",
                "desc_en": "Private, public, refrigerated warehouses and strategic location",
                "content_uz": """OMBOR TURLARI VA JOYLASHUVI

AQShda 1 mlrd kvadrat metrdan ortiq ombor maydoni mavjud.

OMBOR TURLARI

1. XUSUSIY OMBORLAR (Private Warehouses)
Kompaniya o'z maqsadlari uchun ishlatadi.
Misol: Amazon Fulfillment Centers, Walmart Distribution Centers.
Afzallik: to'liq nazorat, maxsuslashtirish mumkin.

2. UMUMIY OMBORLAR (Public Warehouses)
Ijaraga beriladigan makon. Kichik va o'rta biznes uchun qulay.
Misol: Prologis, CBRE omborlari.

3. SOVUTGICHLI OMBORLAR (Cold Storage)
Harorat -25°C gacha ushlab turiladi.
Oziq-ovqat, farmatsevtika, gullar uchun.
Yirik operatorlar: Americold, United States Cold Storage.

4. BOJXONA OMBORLARI (Bonded Warehouses)
Bojxona rasmiylashtirilgunga qadar tovarlar saqlanadi.
Import tovarlar uchun muhim.

5. CROSS-DOCKING MARKAZLARI
Tovarlar omborga kirib, deyarli saqlanmay, tezda chiqadi.
Walmart, Target bu usuldan faol foydalanadi.

AQShDA ASOSIY LOGISTIKA HUBLARI
Los Angeles / Inland Empire (Kaliforniya) — Osiyo importi
Chicago (Illinois) — Markaziy Amerika
Dallas / Fort Worth (Texas) — Janubiy hub
Atlanta (Georgia) — Janubi-sharq
Memphis (Tennessee) — FedEx markazi
Louisville (Kentucky) — UPS markazi
Lehigh Valley (Pennsylvania) — Nyu-York bozori

OMBOR TANLASH MEZONLARI
Bozorga yaqinlik
Transport infratuzilmasi
Mehnat bozori
Yer narxi va soliqlar
Iqlim sharoiti""",
                "content_ru": """ТИПЫ СКЛАДОВ И ИХ РАСПОЛОЖЕНИЕ

В США имеется более 1 млрд квадратных метров складских площадей.

ТИПЫ СКЛАДОВ

1. ЧАСТНЫЕ СКЛАДЫ (Private Warehouses)
Используются компанией для собственных нужд.
Примеры: Amazon Fulfillment Centers, Walmart Distribution Centers.
Преимущество: полный контроль, возможность специализации.

2. ОБЩЕСТВЕННЫЕ СКЛАДЫ (Public Warehouses)
Арендуемые площади. Удобны для малого и среднего бизнеса.
Примеры: склады Prologis, CBRE.

3. ХОЛОДИЛЬНЫЕ СКЛАДЫ (Cold Storage)
Температура поддерживается до -25°C.
Для продуктов питания, фармацевтики, цветов.
Крупные операторы: Americold, United States Cold Storage.

4. ТАМОЖЕННЫЕ СКЛАДЫ (Bonded Warehouses)
Товары хранятся до завершения таможенного оформления.
Важны для импортируемых товаров.

5. КРОСС-ДОКИНГ ЦЕНТРЫ
Товары поступают на склад и почти без хранения быстро отправляются дальше.
Walmart, Target активно используют этот метод.

ОСНОВНЫЕ ЛОГИСТИЧЕСКИЕ ХАБЫ США
Лос-Анджелес / Inland Empire (Калифорния) — импорт из Азии
Чикаго (Иллинойс) — центральная Америка
Даллас / Форт-Уэрт (Техас) — южный хаб
Атланта (Джорджия) — юго-восток
Мемфис (Теннесси) — центр FedEx
Луисвилл (Кентукки) — центр UPS
Долина Лихай (Пенсильвания) — рынок Нью-Йорка

КРИТЕРИИ ВЫБОРА СКЛАДА
Близость к рынкам сбыта
Транспортная инфраструктура
Рынок труда
Стоимость земли и налоги
Климатические условия""",
                "content_en": """WAREHOUSE TYPES AND LOCATIONS

The US has over 1 billion square meters of warehouse space.

WAREHOUSE TYPES

1. PRIVATE WAREHOUSES
Used by a company for its own purposes.
Examples: Amazon Fulfillment Centers, Walmart Distribution Centers.
Advantage: full control, can be customized.

2. PUBLIC WAREHOUSES
Rentable space. Convenient for small and medium businesses.
Examples: Prologis, CBRE warehouses.

3. COLD STORAGE WAREHOUSES
Temperature maintained down to -25°C.
For food, pharmaceuticals, flowers.
Major operators: Americold, United States Cold Storage.

4. BONDED WAREHOUSES
Goods are stored until customs clearance is completed.
Important for imported goods.

5. CROSS-DOCKING CENTERS
Goods enter the warehouse and are quickly dispatched with minimal storage.
Walmart, Target actively use this method.

MAJOR US LOGISTICS HUBS
Los Angeles / Inland Empire (California) — Asian imports
Chicago (Illinois) — Central America
Dallas / Fort Worth (Texas) — Southern hub
Atlanta (Georgia) — Southeast
Memphis (Tennessee) — FedEx hub
Louisville (Kentucky) — UPS hub
Lehigh Valley (Pennsylvania) — New York market

WAREHOUSE SELECTION CRITERIA
Proximity to markets
Transportation infrastructure
Labor market
Land prices and taxes
Climate conditions""",
            },
            {
                "order": 2,
                "title_uz": "Amazon va Elektron Tijorat Logistikasi",
                "title_ru": "Amazon и логистика электронной торговли",
                "title_en": "Amazon and E-Commerce Logistics",
                "desc_uz": "Amazon FBA, Fulfillment Center tizimi va e-commerce logistikasi inqilobi",
                "desc_ru": "Amazon FBA, система Fulfillment Centers и революция в e-commerce логистике",
                "desc_en": "Amazon FBA, Fulfillment Center system and the e-commerce logistics revolution",
                "content_uz": """AMAZON VA ELEKTRON TIJORAT LOGISTIKASI

Amazon AQSh logistikasini tubdan o'zgartirdi va yangi standartlar o'rnatdi.

AMAZON LOGISTICS TIZIMI

FULFILLMENT CENTERS (FC)
AQShda 200 dan ortiq fulfillment center. Har biri 90,000 m² dan ortiq maydon. 1000+ robot ishlaydi (Kiva/Amazon Robotics). 24/7 rejimida faoliyat yuritadi.

AMAZON'S DELIVERY NETWORK
Amazon Air: 100 dan ortiq kargo samolyoti
Amazon Freight: trucking xizmati
Amazon Flex: shaxsiy avtomobil egalari orqali yetkazib berish
Amazon Last Mile: o'z kuryerlik tizimi
Amazon Lockers: 7/11, Whole Foods kabi joylarda yig'ib olish punktlari

AMAZON FBA (Fulfillment by Amazon)
Sotuvchilar mahsulotlarini Amazon omboriga yuboradi. Amazon saqlash, qadoqlash, yetkazib berishni o'z zimmasiga oladi. Qaytarishlarni ham Amazon hal qiladi.

AMAZON PRIME EFFEKTI
2-kunlik yetkazib berish → 1-kunlik → Bir necha soatlik. Bu butun e-commerce industriyasiga standart bo'ldi. Raqiblar ham tezlashtirilgan yetkazib berishga o'tishga majbur bo'ldi.

E-COMMERCE LOGISTIKA RAQAMLARI
AQShda yillik e-commerce hajmi: $1+ trillion
Yetkazib berish xarajati savdoning 15-25% ini tashkil etadi
Qaytarishlar ulushi: 20-30% (kiyim-kechak sohasida 40% gacha)

RAQIBLAR
Walmart+ (2-kunlik yetkazib berish)
Target (same-day delivery)
Shopify (independent merchants)
Instacart (oziq-ovqat)""",
                "content_ru": """AMAZON И ЛОГИСТИКА ЭЛЕКТРОННОЙ ТОРГОВЛИ

Amazon коренным образом изменил логистику США и установил новые стандарты.

ЛОГИСТИЧЕСКАЯ СИСТЕМА AMAZON

FULFILLMENT CENTERS (FC)
Более 200 центров выполнения заказов в США. Каждый занимает более 90 000 м². Работают более 1000 роботов (Kiva/Amazon Robotics). Работают в режиме 24/7.

СЕТЬ ДОСТАВКИ AMAZON
Amazon Air: более 100 грузовых самолётов
Amazon Freight: услуги грузоперевозок
Amazon Flex: доставка через владельцев личных автомобилей
Amazon Last Mile: собственная курьерская служба
Amazon Lockers: пункты самовывоза в 7/11, Whole Foods и др.

AMAZON FBA (Fulfillment by Amazon)
Продавцы отправляют товары на склад Amazon. Amazon берёт на себя хранение, упаковку, доставку. Amazon также обрабатывает возвраты.

ЭФФЕКТ AMAZON PRIME
2-дневная доставка → 1-дневная → Несколько часов. Это стало стандартом для всей e-commerce индустрии. Конкуренты также были вынуждены перейти на ускоренную доставку.

ПОКАЗАТЕЛИ E-COMMERCE ЛОГИСТИКИ
Годовой объём e-commerce в США: $1+ триллион
Стоимость доставки составляет 15-25% от продаж
Доля возвратов: 20-30% (в сегменте одежды до 40%)

КОНКУРЕНТЫ
Walmart+ (2-дневная доставка)
Target (доставка в тот же день)
Shopify (независимые продавцы)
Instacart (продукты питания)""",
                "content_en": """AMAZON AND E-COMMERCE LOGISTICS

Amazon has fundamentally transformed US logistics and set new standards.

AMAZON'S LOGISTICS SYSTEM

FULFILLMENT CENTERS (FC)
Over 200 fulfillment centers in the US. Each covers over 90,000 m². 1,000+ robots operate (Kiva/Amazon Robotics). Operates 24/7.

AMAZON'S DELIVERY NETWORK
Amazon Air: 100+ cargo aircraft
Amazon Freight: trucking services
Amazon Flex: delivery through personal vehicle owners
Amazon Last Mile: proprietary courier system
Amazon Lockers: pick-up points at 7/11, Whole Foods, etc.

AMAZON FBA (Fulfillment by Amazon)
Sellers send products to Amazon's warehouse. Amazon handles storage, packaging, delivery. Amazon also handles returns.

THE AMAZON PRIME EFFECT
2-day delivery → 1-day → A few hours. This became the standard for the entire e-commerce industry. Competitors were also forced to adopt expedited delivery.

E-COMMERCE LOGISTICS FIGURES
Annual US e-commerce volume: $1+ trillion
Delivery costs represent 15-25% of sales
Return rate: 20-30% (up to 40% in clothing)

COMPETITORS
Walmart+ (2-day delivery)
Target (same-day delivery)
Shopify (independent merchants)
Instacart (groceries)""",
            },
        ],
    },
    {
        "order": 4,
        "title_uz": "Bojxona va Xalqaro Savdo",
        "title_ru": "Таможня и международная торговля",
        "title_en": "Customs and International Trade",
        "desc_uz": "AQShga import va eksport qoidalari, bojxona rasmiylashtiruvi va savdo shartnomalari",
        "desc_ru": "Правила импорта и экспорта в США, таможенное оформление и торговые соглашения",
        "desc_en": "US import and export regulations, customs clearance and trade agreements",
        "lessons": [
            {
                "order": 1,
                "title_uz": "CBP va Import Jarayoni",
                "title_ru": "CBP и процесс импорта",
                "title_en": "CBP and the Import Process",
                "desc_uz": "U.S. Customs and Border Protection (CBP) va tovarlarni AQShga olib kirish tartibi",
                "desc_ru": "U.S. Customs and Border Protection (CBP) и порядок ввоза товаров в США",
                "desc_en": "U.S. Customs and Border Protection (CBP) and the procedure for importing goods into the US",
                "content_uz": """CBP VA IMPORT JARAYONI

U.S. Customs and Border Protection (CBP) — AQShga kiruvchi barcha tovarlarni nazorat qiladigan federal idora.

CBP NING VAZIFALARI
Bojxona solig'ini (tariff) yig'ish
Taqiqlangan tovarlarni ushlab qolish
Xavfsizlik va sanitar nazorat
Savdo qoidalariga rioya etilishini ta'minlash

IMPORT JARAYONI (STEP BY STEP)

1. YETKAZIB BERISH OLDIN
Yuk kelishidan 24 soat oldin manifest yuboriladi (ISF — Importer Security Filing). Broker tayinlanadi.

2. YETKAZIB BERISH PAYTIDA
Gemi portga keladi. CBP hujjatlarni tekshiradi. Risk baholash asosida fizik tekshiruv yoki yo'q.

3. BOJXONA RASMIYLASHTIRUVI
Entry Summary (CBP Form 7501) to'ldiriladi. Tovarlar tasniflanadi (HTS Code). Bojxona solig'i hisoblanadi va to'lanadi.

4. TOVARLAR CHIQARILADI
Bond yoki to'lov taqdim etilgach, tovarlar chiqariladi.

MUHIM HUJJATLAR
Bill of Lading (B/L) — tashish hujjati
Commercial Invoice — tijorat faktura
Packing List — o'rash ro'yxati
Certificate of Origin — kelib chiqish sertifikati
ISF (10+2) — xavfsizlik ma'lumotlari

HTS KODI (Harmonized Tariff Schedule)
Har bir tovar uchun 10 xonali kod. Misol: 6109.10.0010 — paxta futbolka. Bu kod bojxona solig'i stavkasini belgilaydi.

CUSTOMS BROKER
Litsenziyalangan professional. CBP bilan o'zaro aloqada bo'ladi. Import jarayonini osonlashtiradi. Majburiy emas, lekin katta kompaniyalar uchun zarur.""",
                "content_ru": """CBP И ПРОЦЕСС ИМПОРТА

U.S. Customs and Border Protection (CBP) — федеральный орган, контролирующий все товары, въезжающие в США.

ФУНКЦИИ CBP
Сбор таможенных пошлин (tariff)
Задержание запрещённых товаров
Контроль безопасности и санитарный контроль
Обеспечение соблюдения торговых правил

ПРОЦЕСС ИМПОРТА (ПОШАГОВО)

1. ДО ПРИБЫТИЯ
За 24 часа до прибытия груза подаётся манифест (ISF — Importer Security Filing). Назначается брокер.

2. ПРИ ПРИБЫТИИ
Судно прибывает в порт. CBP проверяет документы. Физический досмотр или его отсутствие на основе оценки риска.

3. ТАМОЖЕННОЕ ОФОРМЛЕНИЕ
Заполняется Entry Summary (CBP Form 7501). Товары классифицируются (HTS Code). Рассчитывается и уплачивается таможенная пошлина.

4. ВЫПУСК ТОВАРОВ
После предоставления облигации или оплаты товары выпускаются.

ВАЖНЫЕ ДОКУМЕНТЫ
Bill of Lading (B/L) — транспортный документ
Commercial Invoice — коммерческий счёт
Packing List — упаковочный лист
Certificate of Origin — сертификат происхождения
ISF (10+2) — сведения безопасности

КОД HTS (Harmonized Tariff Schedule)
10-значный код для каждого товара. Пример: 6109.10.0010 — хлопковая футболка. Этот код определяет ставку таможенной пошлины.

ТАМОЖЕННЫЙ БРОКЕР
Лицензированный специалист. Взаимодействует с CBP. Упрощает процесс импорта. Не обязателен, но необходим для крупных компаний.""",
                "content_en": """CBP AND THE IMPORT PROCESS

U.S. Customs and Border Protection (CBP) — the federal agency that controls all goods entering the United States.

CBP FUNCTIONS
Collecting customs duties (tariffs)
Detaining prohibited goods
Security and sanitary control
Ensuring compliance with trade rules

IMPORT PROCESS (STEP BY STEP)

1. BEFORE ARRIVAL
ISF (Importer Security Filing) is submitted 24 hours before cargo arrives. A broker is appointed.

2. UPON ARRIVAL
Ship arrives at port. CBP reviews documents. Physical inspection or waiver based on risk assessment.

3. CUSTOMS CLEARANCE
Entry Summary (CBP Form 7501) is completed. Goods are classified (HTS Code). Customs duty is calculated and paid.

4. GOODS RELEASED
After bond or payment is provided, goods are released.

IMPORTANT DOCUMENTS
Bill of Lading (B/L) — shipping document
Commercial Invoice
Packing List
Certificate of Origin
ISF (10+2) — security information

HTS CODE (Harmonized Tariff Schedule)
10-digit code for each product. Example: 6109.10.0010 — cotton T-shirt. This code determines the customs duty rate.

CUSTOMS BROKER
Licensed professional. Interacts with CBP. Simplifies the import process. Not mandatory, but essential for large companies.""",
            },
            {
                "order": 2,
                "title_uz": "Savdo Shartnomalari: USMCA, va Boshqalar",
                "title_ru": "Торговые соглашения: USMCA и другие",
                "title_en": "Trade Agreements: USMCA and Others",
                "desc_uz": "USMCA (NAFTA o'rniga), AQShning savdo sheriklarі va bojxona imtiyozlari",
                "desc_ru": "USMCA (замена NAFTA), торговые партнёры США и таможенные льготы",
                "desc_en": "USMCA (replacing NAFTA), US trade partners and customs preferences",
                "content_uz": """SAVDO SHARTNOMALARI: USMCA VA BOSHQALAR

Savdo shartnomalari bojxona soliqlari va savdo sharoitlarini belgilaydi.

USMCA (United States-Mexico-Canada Agreement)
2020-yilda NAFTA o'rniga keldi. Shimoliy Amerika erkin savdo hududi. AQSh savdosining 30% ini qoplaydi.

USMCA ASOSIY SHARTLARI
Avtomobil sanoati: 75% qismlari Shimoliy Amerikadan bo'lishi kerak (NAFTA da 62.5%)
Mehnat: Meksika ishchilari soatiga $16 dan kam bo'lmasin
Raqamli savdo: yangi qoidalar joriy etildi
Fermerchilik: kanadalik sut bozoriga kirish

USMCA AFZALLIKLARI
Meksika va Kanada tovarlariga nol yoki past tarif
De minimis chegara: $800 gacha posylka bojsiz (eng yuqori dunyo bo'yicha)

BOSHQA MUHIM SAVDO SHARTNOMALARI
KORUS — AQSh-Janubiy Koreya (2012)
FTA with Israel — AQSh-Isroil
DR-CAFTA — AQSh va Markaziy Amerika
GSP (Generalized System of Preferences) — rivojlanayotgan mamlakatlar uchun imtiyozlar

AQShNING ASOSIY SAVDO SHERIKLARI
1. Meksika — $798 mlrd
2. Kanada — $773 mlrd
3. Xitoy — $575 mlrd
4. Germaniya — $228 mlrd
5. Yaponiya — $218 mlrd

SAVDO URUSHI VA TARIFLAR
2018-yilda Trump-era Xitoy tariflari (25%)
Elektron texnika, paxta, soya mahsulotlariga ta'sir
Biden davri — asosan saqlab qolindi
Biden-era yangi tariflar: elektromobil, quyosh panellari""",
                "content_ru": """ТОРГОВЫЕ СОГЛАШЕНИЯ: USMCA И ДРУГИЕ

Торговые соглашения определяют таможенные пошлины и условия торговли.

USMCA (Соглашение США-Мексика-Канада)
Заменило NAFTA в 2020 году. Зона свободной торговли Северной Америки. Охватывает 30% торговли США.

ОСНОВНЫЕ УСЛОВИЯ USMCA
Автомобильная промышленность: 75% компонентов должны производиться в Северной Америке (в NAFTA — 62,5%)
Труд: мексиканские рабочие должны получать не менее $16 в час
Цифровая торговля: введены новые правила
Сельское хозяйство: доступ на канадский молочный рынок

ПРЕИМУЩЕСТВА USMCA
Нулевые или низкие тарифы на товары из Мексики и Канады
Порог de minimis: посылки до $800 — без пошлин (самый высокий в мире)

ДРУГИЕ ВАЖНЫЕ ТОРГОВЫЕ СОГЛАШЕНИЯ
KORUS — США-Южная Корея (2012)
FTA с Израилем
DR-CAFTA — США и Центральная Америка
GSP (Генеральная система преференций) — льготы для развивающихся стран

ОСНОВНЫЕ ТОРГОВЫЕ ПАРТНЁРЫ США
1. Мексика — $798 млрд
2. Канада — $773 млрд
3. Китай — $575 млрд
4. Германия — $228 млрд
5. Япония — $218 млрд

ТОРГОВАЯ ВОЙНА И ТАРИФЫ
Тарифы эпохи Трампа на Китай (25%) в 2018 году
Влияние на электронику, хлопок, соевые продукты
Эпоха Байдена — в основном сохранены
Новые тарифы Байдена: электромобили, солнечные панели""",
                "content_en": """TRADE AGREEMENTS: USMCA AND OTHERS

Trade agreements define customs duties and trading conditions.

USMCA (United States-Mexico-Canada Agreement)
Replaced NAFTA in 2020. North American free trade zone. Covers 30% of US trade.

KEY USMCA CONDITIONS
Automotive: 75% of components must come from North America (vs 62.5% under NAFTA)
Labor: Mexican workers must earn at least $16/hour
Digital trade: new rules introduced
Agriculture: access to the Canadian dairy market

USMCA ADVANTAGES
Zero or low tariffs on goods from Mexico and Canada
De minimis threshold: packages up to $800 duty-free (highest in the world)

OTHER IMPORTANT TRADE AGREEMENTS
KORUS — US-South Korea (2012)
FTA with Israel
DR-CAFTA — US and Central America
GSP (Generalized System of Preferences) — preferences for developing countries

MAJOR US TRADING PARTNERS
1. Mexico — $798 billion
2. Canada — $773 billion
3. China — $575 billion
4. Germany — $228 billion
5. Japan — $218 billion

TRADE WAR AND TARIFFS
Trump-era China tariffs (25%) in 2018
Impact on electronics, cotton, soy products
Biden era — mostly maintained
Biden-era new tariffs: EVs, solar panels""",
            },
        ],
    },
    {
        "order": 5,
        "title_uz": "Logistika Texnologiyalari",
        "title_ru": "Технологии в логистике",
        "title_en": "Logistics Technologies",
        "desc_uz": "TMS, WMS, ERP tizimlar, IoT, AI va zamonaviy logistika texnologiyalari",
        "desc_ru": "TMS, WMS, ERP системы, IoT, ИИ и современные технологии логистики",
        "desc_en": "TMS, WMS, ERP systems, IoT, AI and modern logistics technologies",
        "lessons": [
            {
                "order": 1,
                "title_uz": "TMS, WMS va ERP Tizimlari",
                "title_ru": "Системы TMS, WMS и ERP",
                "title_en": "TMS, WMS and ERP Systems",
                "desc_uz": "Logistikadagi asosiy dasturiy ta'minot tizimlari va ularning vazifalari",
                "desc_ru": "Основные программные системы в логистике и их функции",
                "desc_en": "Key software systems in logistics and their functions",
                "content_uz": """TMS, WMS VA ERP TIZIMLARI

Zamonaviy logistika dasturiy ta'minotsiz ishlamaydi.

TMS — TRANSPORTATION MANAGEMENT SYSTEM
Tashish jarayonini boshqaradi.

ASOSIY FUNKSIYALAR
Marshrut rejalashtirish (Route Optimization)
Tashuvchi tanlash va narxini solishtirish
Yuk kuzatuvi (Freight Tracking)
Hujjatlarni avtomatlashtirish
Xarajatlar tahlili

YETAKCHI TMS DASTURLARI
Oracle Transportation Management (OTM)
SAP Transportation Management
MercuryGate
JDA (Blue Yonder)
Descartes

WMS — WAREHOUSE MANAGEMENT SYSTEM
Ombor ichidagi operatsiyalarni boshqaradi.

ASOSIY FUNKSIYALAR
Inventar boshqaruvi (real-time)
Buyurtma bajarish (Order Picking)
Qabul qilish va jo'natish (Receiving & Shipping)
Joylashuvni optimallashtirish (Slotting)
Mehnat boshqaruvi (Labor Management)

YETAKCHI WMS DASTURLARI
Manhattan Associates
Blue Yonder (JDA)
SAP Extended Warehouse Management
Oracle WMS
Korber (HighJump)

ERP — ENTERPRISE RESOURCE PLANNING
Butun kompaniyani bir tizimda boshqaradi.

LOGISTIKAGA OID MODULLAR
Inventar boshqaruvi
Xarid (Procurement)
Sotish va buyurtmalar
Moliya va hisobvaraq
Ishlab chiqarish rejalashtirish

YETAKCHI ERP TIZIMLARI
SAP S/4HANA — korporativ bozor lideri
Oracle ERP Cloud
Microsoft Dynamics 365
NetSuite (kichik biznes uchun)

INTEGRATSIYA
TMS + WMS + ERP = To'liq ko'rinish (End-to-end Visibility). Bu integratsiya xarajatlarni 15-25% kamaytiradi.""",
                "content_ru": """СИСТЕМЫ TMS, WMS И ERP

Современная логистика не работает без программного обеспечения.

TMS — СИСТЕМА УПРАВЛЕНИЯ ТРАНСПОРТОМ
Управляет процессом перевозки.

ОСНОВНЫЕ ФУНКЦИИ
Оптимизация маршрутов (Route Optimization)
Выбор перевозчика и сравнение цен
Отслеживание грузов (Freight Tracking)
Автоматизация документооборота
Анализ затрат

ВЕДУЩИЕ TMS ПРОГРАММЫ
Oracle Transportation Management (OTM)
SAP Transportation Management
MercuryGate
JDA (Blue Yonder)
Descartes

WMS — СИСТЕМА УПРАВЛЕНИЯ СКЛАДОМ
Управляет операциями внутри склада.

ОСНОВНЫЕ ФУНКЦИИ
Управление запасами (в реальном времени)
Выполнение заказов (Order Picking)
Приёмка и отгрузка (Receiving & Shipping)
Оптимизация размещения (Slotting)
Управление персоналом (Labor Management)

ВЕДУЩИЕ WMS ПРОГРАММЫ
Manhattan Associates
Blue Yonder (JDA)
SAP Extended Warehouse Management
Oracle WMS
Korber (HighJump)

ERP — ПЛАНИРОВАНИЕ РЕСУРСОВ ПРЕДПРИЯТИЯ
Управляет всей компанией в единой системе.

МОДУЛИ, СВЯЗАННЫЕ С ЛОГИСТИКОЙ
Управление запасами
Закупки (Procurement)
Продажи и заказы
Финансы и учёт
Производственное планирование

ВЕДУЩИЕ ERP СИСТЕМЫ
SAP S/4HANA — лидер корпоративного рынка
Oracle ERP Cloud
Microsoft Dynamics 365
NetSuite (для малого бизнеса)

ИНТЕГРАЦИЯ
TMS + WMS + ERP = Полная прозрачность (End-to-end Visibility). Эта интеграция снижает затраты на 15-25%.""",
                "content_en": """TMS, WMS AND ERP SYSTEMS

Modern logistics cannot function without software.

TMS — TRANSPORTATION MANAGEMENT SYSTEM
Manages the transportation process.

KEY FUNCTIONS
Route Optimization
Carrier selection and price comparison
Freight Tracking
Document automation
Cost analysis

LEADING TMS SOFTWARE
Oracle Transportation Management (OTM)
SAP Transportation Management
MercuryGate
JDA (Blue Yonder)
Descartes

WMS — WAREHOUSE MANAGEMENT SYSTEM
Manages operations inside the warehouse.

KEY FUNCTIONS
Inventory management (real-time)
Order Picking
Receiving & Shipping
Slotting optimization
Labor Management

LEADING WMS SOFTWARE
Manhattan Associates
Blue Yonder (JDA)
SAP Extended Warehouse Management
Oracle WMS
Korber (HighJump)

ERP — ENTERPRISE RESOURCE PLANNING
Manages the entire company in one system.

LOGISTICS-RELATED MODULES
Inventory management
Procurement
Sales and orders
Finance and accounting
Production planning

LEADING ERP SYSTEMS
SAP S/4HANA — corporate market leader
Oracle ERP Cloud
Microsoft Dynamics 365
NetSuite (for small business)

INTEGRATION
TMS + WMS + ERP = End-to-end Visibility. This integration reduces costs by 15-25%.""",
            },
            {
                "order": 2,
                "title_uz": "AI, IoT va Zamonaviy Texnologiyalar",
                "title_ru": "ИИ, IoT и современные технологии",
                "title_en": "AI, IoT and Modern Technologies",
                "desc_uz": "Sun'iy intellekt, Internet of Things, blockchain va dron yetkazib berish",
                "desc_ru": "Искусственный интеллект, IoT, блокчейн и доставка дронами",
                "desc_en": "Artificial intelligence, IoT, blockchain and drone delivery",
                "content_uz": """AI, IoT VA ZAMONAVIY TEXNOLOGIYALAR

Texnologiya logistikani inqilobiy o'zgartirishda davom etmoqda.

SUN'IY INTELLEKT (AI) LOGISTIKADA

TALABNI BASHORAT QILISH (Demand Forecasting)
AI algoritmlari tarix ma'lumotlari asosida talab hajmini bashorat qiladi. Walmart, Amazon bu texnologiyani keng qo'llaydi. Ortiqcha inventarni 30% kamaytiradi.

MARSHRUT OPTIMALLASHTIRISH
Google Maps API + AI = optimal marshrut. UPS "ORION" tizimi yiliga $400 mln tejaydi. Har haydovchi uchun yillik 100 milya yo'lni qisqartiradi.

ROBOTOTEXNIKA
Amazon Kiva robotlari — omborlar. Autonomous Mobile Robots (AMR). Sortlash robotlari (Sorting robots). Yuk ko'tarish robotlari (Goods-to-Person).

IoT — INTERNET OF THINGS

REAL-VAQT KUZATUV
GPS tracker — har bir yuk mashinasi uchun. RFID teglari — omborlarda. Sensor ma'lumotlari — harorat, namlik, zarbalar.

SOVUQ ZANJIR (Cold Chain)
Harorat monitoringi 24/7. Og'ish bo'lganda avtomatik ogohlantirish. FDA qoidalariga muvofiqlik ta'minlanadi.

BLOCKCHAIN
Hujjatlar soxtalashtirib bo'lmaydi. Tovar kelib chiqishi isbotlanadi. Walmart yengil ko'katlar uchun IBM Food Trust ishlatadi. Mango izlanishi: 7 kundan 2 soniyaga qisqardi.

DRON VA AVTONOM YETKAZIB BERISH
Amazon Prime Air — FAA ruxsati olingan
Wing (Alphabet/Google) — tijorat yetkazib berish
Nuro — avtonom yuk mashinasi (Kroger, Domino's)
Waymo — o'z-o'zidan haydovchi yuk mashinasi

KELAJAK TENDENTSIYALARI
Hyperloop — Musk konsepti, logistika uchun
Flying warehouses — Amazon patenti
3D printing on demand — mahalliy ishlab chiqarish""",
                "content_ru": """ИИ, IoT И СОВРЕМЕННЫЕ ТЕХНОЛОГИИ

Технологии продолжают революционизировать логистику.

ИСКУССТВЕННЫЙ ИНТЕЛЛЕКТ (ИИ) В ЛОГИСТИКЕ

ПРОГНОЗИРОВАНИЕ СПРОСА (Demand Forecasting)
Алгоритмы ИИ прогнозируют объём спроса на основе исторических данных. Walmart, Amazon широко применяют эту технологию. Сокращает избыточные запасы на 30%.

ОПТИМИЗАЦИЯ МАРШРУТОВ
Google Maps API + ИИ = оптимальный маршрут. Система UPS "ORION" экономит $400 млн в год. Сокращает ежегодный пробег на 100 миль на водителя.

РОБОТОТЕХНИКА
Роботы Amazon Kiva — для складов. Автономные мобильные роботы (AMR). Роботы-сортировщики (Sorting robots). Подъёмные роботы (Goods-to-Person).

IoT — ИНТЕРНЕТ ВЕЩЕЙ

ОТСЛЕЖИВАНИЕ В РЕАЛЬНОМ ВРЕМЕНИ
GPS-трекер — для каждого грузовика. RFID-метки — на складах. Данные датчиков — температура, влажность, удары.

ХОЛОДОВАЯ ЦЕПОЧКА (Cold Chain)
Мониторинг температуры 24/7. Автоматическое оповещение при отклонениях. Обеспечивается соответствие требованиям FDA.

БЛОКЧЕЙН
Документы невозможно подделать. Доказывается происхождение товара. Walmart использует IBM Food Trust для листовых овощей. Отслеживание манго: сократилось с 7 дней до 2 секунд.

ДРОНЫ И АВТОНОМНАЯ ДОСТАВКА
Amazon Prime Air — получено разрешение FAA
Wing (Alphabet/Google) — коммерческая доставка
Nuro — автономный грузовик (Kroger, Domino's)
Waymo — беспилотный грузовик

ТЕНДЕНЦИИ БУДУЩЕГО
Hyperloop — концепция Маска для логистики
Летающие склады — патент Amazon
3D-печать по запросу — местное производство""",
                "content_en": """AI, IoT AND MODERN TECHNOLOGIES

Technology continues to revolutionize logistics.

ARTIFICIAL INTELLIGENCE (AI) IN LOGISTICS

DEMAND FORECASTING
AI algorithms predict demand volume based on historical data. Walmart, Amazon widely apply this technology. Reduces excess inventory by 30%.

ROUTE OPTIMIZATION
Google Maps API + AI = optimal route. UPS "ORION" system saves $400 million per year. Reduces annual mileage by 100 miles per driver.

ROBOTICS
Amazon Kiva robots — for warehouses. Autonomous Mobile Robots (AMR). Sorting robots. Goods-to-Person lifting robots.

IoT — INTERNET OF THINGS

REAL-TIME TRACKING
GPS tracker — for every truck. RFID tags — in warehouses. Sensor data — temperature, humidity, shocks.

COLD CHAIN
Temperature monitoring 24/7. Automatic alerts upon deviation. FDA compliance ensured.

BLOCKCHAIN
Documents cannot be forged. Product origin is proven. Walmart uses IBM Food Trust for leafy greens. Mango tracing: reduced from 7 days to 2 seconds.

DRONES AND AUTONOMOUS DELIVERY
Amazon Prime Air — FAA approval obtained
Wing (Alphabet/Google) — commercial delivery
Nuro — autonomous vehicle (Kroger, Domino's)
Waymo — self-driving truck

FUTURE TRENDS
Hyperloop — Musk's concept for logistics
Flying warehouses — Amazon patent
3D printing on demand — local manufacturing""",
            },
        ],
    },
    {
        "order": 6,
        "title_uz": "Yetkazib Berish va Last Mile",
        "title_ru": "Доставка и Last Mile логистика",
        "title_en": "Delivery and Last Mile Logistics",
        "desc_uz": "Oxirgi mil logistikasi, kuryerlik xizmatlari va mijozga yetkazib berish",
        "desc_ru": "Логистика последней мили, курьерские службы и доставка клиенту",
        "desc_en": "Last mile logistics, courier services and customer delivery",
        "lessons": [
            {
                "order": 1,
                "title_uz": "UPS, FedEx, USPS: AQSh Yetkazib Berish Gigantlari",
                "title_ru": "UPS, FedEx, USPS: Гиганты доставки США",
                "title_en": "UPS, FedEx, USPS: US Delivery Giants",
                "desc_uz": "Uchta yirik yetkazib berish kompaniyasining solishtirilishi va xizmatlari",
                "desc_ru": "Сравнение трёх крупнейших компаний доставки и их услуги",
                "desc_en": "Comparison of the three largest delivery companies and their services",
                "content_uz": """UPS, FEDEX, USPS: AQSh YETKAZIB BERISH GIGANTLARI

Bu uchta kompaniya AQShning yetkazib berish infratuzilmasining asosini tashkil etadi.

UPS (United Parcel Service)
1907-yilda Seattle'da tashkil etilgan. Yillik daromad: $100+ mlrd. Xodimlar soni: 540,000+. 220 mamlakatda xizmat ko'rsatadi.

UPS XIZMATLARI
UPS Ground — 1-5 kun, arzon narx
UPS 2nd Day Air — 2 kun kafolat
UPS Next Day Air — ertangi kuchgacha
UPS Worldwide Express — xalqaro tezkor
UPS My Choice — yetkazib berish vaqtini tanlash
UPS Access Points — do'konlarda yig'ib olish

FEDEX (Federal Express)
1971-yilda Frederick Smith tomonidan tashkil etilgan. Yillik daromad: $90+ mlrd. 220 mamlakatda. Memphis — asosiy hub ("SuperHub").

FEDEX XIZMATLARI
FedEx Ground — iqtisodiy yetkazib berish
FedEx Express — tezkor (ertangi kuchgacha)
FedEx Freight — og'ir yuk tashish (LTL)
FedEx International Priority — xalqaro
FedEx Office — chop etish va qadoqlash xizmatlari

USPS (United States Postal Service)
1775-yildan beri faoliyat yuritadi. Davlat tashkiloti. Har kuni 160 million manzilga xizmat ko'rsatadi. AQShning eng katta yetkazib berish tarmog'i.

USPS XIZMATLARI
First-Class Mail — harflar, qutilar
Priority Mail — 1-3 kun
Priority Mail Express — ertangi kunchgacha kafolat
Media Mail — kitoblar uchun arzon
USPS Marketing Mail — reklama pochta

TAQQOSLASH JADVALI
|Xizmat|UPS|FedEx|USPS|
|Tezlik|Yaxshi|Eng tez|O'rta|
|Narx|O'rta|Qimmat|Arzon|
|Kuzatuv|Zo'r|Zo'r|Yaxshi|
|Og'ir yuk|Ha|Ha|Yo'q|""",
                "content_ru": """UPS, FEDEX, USPS: ГИГАНТЫ ДОСТАВКИ США

Эти три компании составляют основу инфраструктуры доставки в США.

UPS (United Parcel Service)
Основана в Сиэтле в 1907 году. Годовая выручка: $100+ млрд. Сотрудников: 540 000+. Обслуживает 220 стран.

УСЛУГИ UPS
UPS Ground — 1-5 дней, низкая цена
UPS 2nd Day Air — гарантия 2 дня
UPS Next Day Air — до следующего утра
UPS Worldwide Express — международная экспресс-доставка
UPS My Choice — выбор времени доставки
UPS Access Points — самовывоз из магазинов

FEDEX (Federal Express)
Основана Фредериком Смитом в 1971 году. Годовая выручка: $90+ млрд. Присутствует в 220 странах. Мемфис — главный хаб ("SuperHub").

УСЛУГИ FEDEX
FedEx Ground — экономичная доставка
FedEx Express — срочная (до следующего утра)
FedEx Freight — перевозка тяжёлых грузов (LTL)
FedEx International Priority — международная
FedEx Office — услуги печати и упаковки

USPS (United States Postal Service)
Работает с 1775 года. Государственная организация. Обслуживает 160 миллионов адресов ежедневно. Крупнейшая доставочная сеть в США.

УСЛУГИ USPS
First-Class Mail — письма, небольшие посылки
Priority Mail — 1-3 дня
Priority Mail Express — гарантия до следующего утра
Media Mail — дешёво для книг
USPS Marketing Mail — рекламная почта

ТАБЛИЦА СРАВНЕНИЯ
|Услуга|UPS|FedEx|USPS|
|Скорость|Хорошая|Самая быстрая|Средняя|
|Цена|Средняя|Дорогая|Дешёвая|
|Отслеживание|Отличное|Отличное|Хорошее|
|Тяжёлые грузы|Да|Да|Нет|""",
                "content_en": """UPS, FEDEX, USPS: US DELIVERY GIANTS

These three companies form the backbone of US delivery infrastructure.

UPS (United Parcel Service)
Founded in Seattle in 1907. Annual revenue: $100+ billion. Employees: 540,000+. Serves 220 countries.

UPS SERVICES
UPS Ground — 1-5 days, low price
UPS 2nd Day Air — 2-day guarantee
UPS Next Day Air — by next morning
UPS Worldwide Express — international express
UPS My Choice — choose delivery time
UPS Access Points — pick up at stores

FEDEX (Federal Express)
Founded by Frederick Smith in 1971. Annual revenue: $90+ billion. In 220 countries. Memphis — main hub ("SuperHub").

FEDEX SERVICES
FedEx Ground — economical delivery
FedEx Express — express (by next morning)
FedEx Freight — heavy freight (LTL)
FedEx International Priority — international
FedEx Office — printing and packaging services

USPS (United States Postal Service)
Operating since 1775. Government organization. Serves 160 million addresses daily. America's largest delivery network.

USPS SERVICES
First-Class Mail — letters, small packages
Priority Mail — 1-3 days
Priority Mail Express — guaranteed by next morning
Media Mail — cheap for books
USPS Marketing Mail — advertising mail

COMPARISON TABLE
|Service|UPS|FedEx|USPS|
|Speed|Good|Fastest|Medium|
|Price|Medium|Expensive|Cheap|
|Tracking|Excellent|Excellent|Good|
|Heavy freight|Yes|Yes|No|""",
            },
        ],
    },
    {
        "order": 7,
        "title_uz": "Logistika Kasblari va Martaba",
        "title_ru": "Профессии и карьера в логистике",
        "title_en": "Logistics Careers and Professions",
        "desc_uz": "AQShda logistika sohasidagi kasblar, maoshlar va martaba yo'llari",
        "desc_ru": "Профессии в сфере логистики США, зарплаты и карьерные пути",
        "desc_en": "Logistics professions in the US, salaries and career paths",
        "lessons": [
            {
                "order": 1,
                "title_uz": "AQShda Logistika Kasblari va Maoshlar",
                "title_ru": "Профессии логистики в США и зарплаты",
                "title_en": "Logistics Professions in the US and Salaries",
                "desc_uz": "Asosiy kasblar, ish haqlari, talab qilinadigan ko'nikmalar va sertifikatlar",
                "desc_ru": "Основные профессии, заработная плата, необходимые навыки и сертификаты",
                "desc_en": "Key professions, salaries, required skills and certifications",
                "content_uz": """AQShDA LOGISTIKA KASBLARI VA MAOSHLAR

AQSh logistika sektori kuchli mehnat bozoriga ega.

ASOSIY KASBLAR VA MAOSHLAR (yillik, USD)

OPERATSION LAVOZIMLAR
Warehouse Associate (Ombor xodimi): $35,000 — $50,000
Forklift Operator: $38,000 — $55,000
Truck Driver (CDL): $55,000 — $85,000
Dispatcher (Dispetcher): $45,000 — $65,000

MENEJERLIK LAVOZIMLAR
Logistics Coordinator: $50,000 — $70,000
Supply Chain Analyst: $65,000 — $90,000
Warehouse Manager: $70,000 — $100,000
Transportation Manager: $80,000 — $115,000
Supply Chain Manager: $95,000 — $135,000
Director of Logistics: $120,000 — $180,000
VP of Supply Chain: $150,000 — $250,000+

MUTAXASSIS LAVOZIMLAR
Customs Broker: $60,000 — $90,000
Freight Broker: $50,000 — $100,000+ (komissiya bilan)
Import/Export Specialist: $55,000 — $80,000
Procurement Manager: $90,000 — $130,000

MUHIM SERTIFIKATLAR
APICS CPIM — Certified in Production & Inventory Management
APICS CSCP — Certified Supply Chain Professional
CLTD — Certified in Logistics, Transportation and Distribution
CTB — Certified Transportation Broker
Customs Broker License (CBP) — davlat imtihoni

KERAKLI KO'NIKMALAR
Excel va ma'lumotlar tahlili
ERP/WMS/TMS tizimlari bilan ishlash
Incoterms bilimi
Muzokaralar olib borish
Loyiha boshqaruvi

YIRIK KOMPANIYALAR
Amazon, Walmart, UPS, FedEx
XPO Logistics, C.H. Robinson
DHL Supply Chain (AQSh filiali)
Kuehne+Nagel, Expeditors International""",
                "content_ru": """ПРОФЕССИИ ЛОГИСТИКИ В США И ЗАРПЛАТЫ

Логистический сектор США обладает сильным рынком труда.

ОСНОВНЫЕ ПРОФЕССИИ И ЗАРПЛАТЫ (в год, USD)

ОПЕРАЦИОННЫЕ ДОЛЖНОСТИ
Warehouse Associate (Сотрудник склада): $35 000 — $50 000
Forklift Operator (Оператор погрузчика): $38 000 — $55 000
Truck Driver (CDL): $55 000 — $85 000
Dispatcher (Диспетчер): $45 000 — $65 000

МЕНЕДЖЕРСКИЕ ДОЛЖНОСТИ
Logistics Coordinator: $50 000 — $70 000
Supply Chain Analyst: $65 000 — $90 000
Warehouse Manager: $70 000 — $100 000
Transportation Manager: $80 000 — $115 000
Supply Chain Manager: $95 000 — $135 000
Director of Logistics: $120 000 — $180 000
VP of Supply Chain: $150 000 — $250 000+

СПЕЦИАЛИСТЫ
Customs Broker: $60 000 — $90 000
Freight Broker: $50 000 — $100 000+ (с комиссией)
Import/Export Specialist: $55 000 — $80 000
Procurement Manager: $90 000 — $130 000

ВАЖНЫЕ СЕРТИФИКАТЫ
APICS CPIM — Certified in Production & Inventory Management
APICS CSCP — Certified Supply Chain Professional
CLTD — Certified in Logistics, Transportation and Distribution
CTB — Certified Transportation Broker
Таможенная лицензия CBP — государственный экзамен

НЕОБХОДИМЫЕ НАВЫКИ
Excel и анализ данных
Работа с ERP/WMS/TMS системами
Знание Incoterms
Ведение переговоров
Управление проектами

КРУПНЫЕ КОМПАНИИ
Amazon, Walmart, UPS, FedEx
XPO Logistics, C.H. Robinson
DHL Supply Chain (филиал в США)
Kuehne+Nagel, Expeditors International""",
                "content_en": """LOGISTICS PROFESSIONS IN THE US AND SALARIES

The US logistics sector has a strong labor market.

KEY PROFESSIONS AND SALARIES (annual, USD)

OPERATIONAL POSITIONS
Warehouse Associate: $35,000 — $50,000
Forklift Operator: $38,000 — $55,000
Truck Driver (CDL): $55,000 — $85,000
Dispatcher: $45,000 — $65,000

MANAGEMENT POSITIONS
Logistics Coordinator: $50,000 — $70,000
Supply Chain Analyst: $65,000 — $90,000
Warehouse Manager: $70,000 — $100,000
Transportation Manager: $80,000 — $115,000
Supply Chain Manager: $95,000 — $135,000
Director of Logistics: $120,000 — $180,000
VP of Supply Chain: $150,000 — $250,000+

SPECIALIST POSITIONS
Customs Broker: $60,000 — $90,000
Freight Broker: $50,000 — $100,000+ (with commission)
Import/Export Specialist: $55,000 — $80,000
Procurement Manager: $90,000 — $130,000

IMPORTANT CERTIFICATIONS
APICS CPIM — Certified in Production & Inventory Management
APICS CSCP — Certified Supply Chain Professional
CLTD — Certified in Logistics, Transportation and Distribution
CTB — Certified Transportation Broker
Customs Broker License (CBP) — government exam

REQUIRED SKILLS
Excel and data analysis
Working with ERP/WMS/TMS systems
Incoterms knowledge
Negotiation
Project management

MAJOR COMPANIES
Amazon, Walmart, UPS, FedEx
XPO Logistics, C.H. Robinson
DHL Supply Chain (US branch)
Kuehne+Nagel, Expeditors International""",
            },
        ],
    },
]


class Command(BaseCommand):
    help = "Amerika logistikasi kursini bazaga yuklaydi"

    def handle(self, *args, **options):
        self.stdout.write("Mavjud ma'lumotlar o'chirilmoqda...")
        Section.objects.all().delete()

        self.stdout.write("Kurs ma'lumotlari yuklanmoqda...")

        for sec_data in COURSE:
            section = Section.objects.create(
                order=sec_data["order"],
                title_uz=sec_data["title_uz"],
                title_ru=sec_data["title_ru"],
                title_en=sec_data["title_en"],
                description_uz=sec_data["desc_uz"],
                description_ru=sec_data["desc_ru"],
                description_en=sec_data["desc_en"],
            )
            self.stdout.write(f"  ✓ Bo'lim: {section.title_uz}")

            for les_data in sec_data["lessons"]:
                lesson = Lesson.objects.create(
                    section=section,
                    order=les_data["order"],
                    title_uz=les_data["title_uz"],
                    title_ru=les_data["title_ru"],
                    title_en=les_data["title_en"],
                    description_uz=les_data["desc_uz"],
                    description_ru=les_data["desc_ru"],
                    description_en=les_data["desc_en"],
                    content_uz=les_data["content_uz"],
                    content_ru=les_data["content_ru"],
                    content_en=les_data["content_en"],
                )
                self.stdout.write(f"      → Dars: {lesson.title_uz}")

        total_sections = Section.objects.count()
        total_lessons = Lesson.objects.count()
        self.stdout.write(self.style.SUCCESS(
            f"\n✅ Tayyor! {total_sections} bo'lim, {total_lessons} dars yuklandi."
        ))
