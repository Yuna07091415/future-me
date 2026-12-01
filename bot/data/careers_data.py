from typing import Optional

CAREERS_CATALOG = [
    {
        "id": "it",
        "name": "💻 IT va texnologiya",
        "careers": [
            {
                "id": "software_dev",
                "name": "Dasturchi (Software Engineer)",
                "description": "Veb-saytlar, mobil ilovalar, sun'iy intellekt tizimlari va dasturiy mahsulotlar yaratuvchi mutaxassis.",
                "tasks": "Kod yozish, tizim arxitekturasini loyihalash, xatolarni tuzatish va yangi funksiyalar ishlab chiqish.",
                "skills": "Python, JavaScript/TypeScript, algoritmlar, ma'lumotlar bazasi (SQL/NoSQL), Git, ingliz tili.",
                "where_to_learn": "TUIT, Inha, PDP Academy, Najot Ta'lim, Coursera, freeCodeCamp, CS50.",
                "future_opportunities": "Xalqaro kompaniyalarda masofaviy (Remote) ishlash, yuqori daromad va shaxsiy IT-startap ochish imkoniyati."
            },
            {
                "id": "cybersecurity",
                "name": "Kiberxavfsizlik mutaxassisi",
                "description": "Tashkilotlarning serverlari, tarmoqlari va foydalanuvchi ma'lumotlarini kiberhujumlardan himoya qiluvchi ekspert.",
                "tasks": "Zaifliklarni aniqlash, xavfsizlik auditini o‘tkazish, tarmoqni monitoring qilish va himoya tizimlarini sozlash.",
                "skills": "Linux, kompyuter tarmoqlari, Python/Bash, kriptografiya, etik xaking (Pentesting).",
                "where_to_learn": "TryHackMe, Hack The Box, Cisco Networking Academy, ixtisoslashtirilgan IT universitetlar.",
                "future_opportunities": "Banklar, davlat tashkilotlari va global texnologik kompaniyalarda eng talabgir va yuqori maoshli mutaxassislardan biri bo‘lish."
            },
            {
                "id": "data_analyst",
                "name": "Ma'lumotlar tahlilchisi (Data Analyst)",
                "description": "Katta hajmdagi ma'lumotlarni tahlil qilib, biznes va tashkilotlar uchun to‘g‘ri strategik qarorlar tayyorlaydigan mutaxassis.",
                "tasks": "Ma'lumotlarni tozalash, jadvallar va grafik dashboardlar tuzish, trend va prognozlarni aniqlash.",
                "skills": "SQL, Python (Pandas), Excel, Power BI / Tableau, statistika va mantiqiy fikrlash.",
                "where_to_learn": "Google Data Analytics (Coursera), Mohirdev, Kaggle, universitetlarning amaliy matematika yo‘nalishlari.",
                "future_opportunities": "Fintech, e-commerce, konsalting va xalqaro IT kompaniyalarda Data Scientist darajasigacha o‘sish."
            }
        ]
    },
    {
        "id": "medicine",
        "name": "🩺 Tibbiyot",
        "careers": [
            {
                "id": "doctor",
                "name": "Shifokor (Klinik mutaxassis)",
                "description": "Kasalliklarni aniqlash, davolash va inson salomatligini asrash bilan shug‘ullanuvchi oliy ma'lumotli mutaxassis.",
                "tasks": "Bemorlarni ko‘rikdan o‘tkazish, tahlillarni o‘qish, tashxis qo‘yish va davolash rejasini tuzish.",
                "skills": "Anatomiya, fiziologiya, klinik fikrlash, stressga chidamlilik, empatiya va doimiy o‘qish.",
                "where_to_learn": "Toshkent Tibbiyot Akademiyasi (TTA), Akfa / Central Asian University, xalqaro tibbiyot klinikalarida ordinatura.",
                "future_opportunities": "Xususiy klinikalarda ishlash, telemeditsina, xalqaro tibbiy litsenziya (USMLE) olish va ilmiy tadqiqotlar olib borish."
            },
            {
                "id": "biotech",
                "name": "Biotexnolog / Farmatsevt",
                "description": "Yangi dori vositalari, vaksinalar va zamonaviy tibbiy biotexnologiyalarni ishlab chiqishga ixtisoslashgan mutaxassis.",
                "tasks": "Laboratoriya tajribalari o‘tkazish, dori tarkibini tahlil qilish va sifat nazoratini ta'minlash.",
                "skills": "Biologiya, kimyo, genetika asoslari, laboratoriya uskunalari bilan ishlash, ingliz tili.",
                "where_to_learn": "Toshkent Farmatsevtika Instituti, O‘zMU Biologiya fakulteti, xorijiy ilmiy markazlar.",
                "future_opportunities": "Yirik farmatsevtika zavodlari, genetik laboratoriyalar va xalqaro R&D markazlarida faoliyat yuritish."
            }
        ]
    },
    {
        "id": "business",
        "name": "💼 Iqtisodiyot va biznes",
        "careers": [
            {
                "id": "accountant",
                "name": "Buxgalter / Moliyaviy Auditor",
                "description": "Kompaniyalarning moliyaviy hisobotlari, soliq to‘lovlari va byudjet intizomini nazorat qiluvchi mutaxassis.",
                "tasks": "Kirim-chiqim hisobini yuritish, balans tayyorlash, soliq hisobotlarini topshirish va audit o‘tkazish.",
                "skills": "1C Buxgalteriya, Excel, Soliq kodeksi, MHXS (IFRS), aniqlik va mas'uliyat.",
                "where_to_learn": "TDIU, TMI, ACCA/DipIFR kurslari, amaliy buxgalteriya maktablari.",
                "future_opportunities": "Yirik korxonalarda Bosh hisobchi, Moliyaviy direktor (CFO) yoki mustaqil auditorlik xizmati ochish."
            },
            {
                "id": "entrepreneur",
                "name": "Tadbirkor / Biznes boshqaruvchi",
                "description": "Yangi g‘oyalarni daromadli biznesga aylantiruvchi, jamoa tuzuvchi va bozorda qiymat yaratuvchi lider.",
                "tasks": "Biznes-reja tuzish, sarmoya jalb qilish, marketing va sotuvlarni boshqarish, jamoani yetaklash.",
                "skills": "Muzokaralar olib borish, moliyaviy savodxonlik, marketing, strategik fikrlash, liderlik.",
                "where_to_learn": "WIUT, BMBA, biznes inkubatorlar, amaliy tadbirkorlik dasturlari va real tajriba.",
                "future_opportunities": "O‘z kompaniyasini xalqaro bozorga olib chiqish, venchur loyihalarda qatnashish va ish o‘rinlari yaratish."
            },
            {
                "id": "marketer",
                "name": "Digital Marketing mutaxassisi",
                "description": "Mahsulot va brendlarni internet, ijtimoiy tarmoqlar va raqamli reklama orqali bozorda tanituvchi strateg.",
                "tasks": "Reklama kampaniyalarini ishlab chiqish, auditoriyani o‘rganish, kontent strategiya va natijalarni tahlil qilish.",
                "skills": "SMM, targeting, kopirayting, Google/Meta Ads, analitika va kreativ fikrlash.",
                "where_to_learn": "Najot Ta'lim, Maqsadli onlayn kurslar (HubSpot, Google Digital Garage), amaliy agentliklar.",
                "future_opportunities": "Xalqaro brendlar bilan hamkorlik, marketing agentligi tashkil etish va masofaviy konsalting."
            }
        ]
    },
    {
        "id": "education",
        "name": "📚 Ta'lim",
        "careers": [
            {
                "id": "teacher",
                "name": "Zamonaviy O‘qituvchi / EdTech Mentor",
                "description": "O‘quvchilarga bilim beruvchi, zamonaviy metodikalar yordamida ularning qobiliyatini rivojlantiruvchi ustoz.",
                "tasks": "Interaktiv darslar o‘tish, o‘quv dasturlari tayyorlash, o‘quvchilarni motivatsiya qilish va baholash.",
                "skills": "Pedagogika, notiqlik, sabr-toqat, raqamli ta'lim vositalari, psixologiya asoslari.",
                "where_to_learn": "TDPU, O‘zDJTU, Prezident maktablari metodik markazlari, TESOL/CELTA dasturlari.",
                "future_opportunities": "Xalqaro maktablarda dars berish, onlayn ta'lim platformalari va shaxsiy o‘quv markazi ochish."
            },
            {
                "id": "psychologist",
                "name": "Psixolog / Karyera maslahatchisi",
                "description": "Insonlarning ruhiy salomatligi, stressni boshqarishi va to‘g‘ri hayotiy qarorlar qabul qilishiga ko‘maklashuvchi mutaxassis.",
                "tasks": "Individual konsultatsiyalar o‘tkazish, psixologik testlar tahlili va treninglar tashkil etish.",
                "skills": "Faol tinglash, empatiya, psixodiagnostika, muloqot madaniyati va tahliliy tafakkur.",
                "where_to_learn": "O‘zMU Psixologiya fakulteti, xalqaro psixologiya institutlari va amaliy treninglar.",
                "future_opportunities": "Xususiy amaliyot, korporativ HR-psixologiya, maktab va universitetlarda maslahatchilik."
            }
        ]
    },
    {
        "id": "design",
        "name": "🎨 Dizayn va ijod",
        "careers": [
            {
                "id": "ui_ux",
                "name": "UI/UX Dizayner",
                "description": "Saytlar va mobil ilovalarning foydalanuvchi uchun qulay, tushunarli va chiroyli interfeysini yaratuvchi dizayner.",
                "tasks": "Foydalanuvchi tajribasini o‘rganish, prototiplar chizish, dizayn tizimlari va vizual maketlar yaratish.",
                "skills": "Figma, Adobe XD, ranglar va tipografiya nazariyasi, empatiya, UX tadqiqot.",
                "where_to_learn": "Google UX Design, Najot Ta'lim, PDP, YouTube (Figma darslari) va real portfolio loyihalari.",
                "future_opportunities": "IT kompaniyalar, xalqaro dizayn studiyalari va frilans bozorida yuqori daromadli loyihalar."
            },
            {
                "id": "graphic_designer",
                "name": "Grafik dizayner / Brending mutaxassisi",
                "description": "Kompaniyalar uchun logotip, reklama bannerlari, qadoq va yaxlit vizual uslub yaratuvchi ijodkor.",
                "tasks": "Brendbuklar ishlab chiqish, illyustratsiyalar chizish, poligrafiya va ijtimoiy tarmoq dizaynlari.",
                "skills": "Adobe Photoshop, Illustrator, kompozitsiya, rang hissi va kreativ tafakkur.",
                "where_to_learn": "Kamoliddin Behzod instituti, zamonaviy dizayn maktablari, Behance va Dribbble amaliyoti.",
                "future_opportunities": "Art-direktor darajasiga ko‘tarilish, xalqaro frilans va shaxsiy dizayn studiyasi ochish."
            },
            {
                "id": "chef",
                "name": "Shef-oshpaz / Gastronomiya",
                "description": "Yuqori didli taomlar yaratuvchi, menyu tuzuvchi va restoran oshxonasini boshqaruvchi ijodiy mutaxassis.",
                "tasks": "Mualliflik retseptlarini ishlab chiqish, mahsulot sifatini nazorat qilish, oshxona jamoasini boshqarish.",
                "skills": "Kulinariya texnologiyalari, ta'm uyg‘unligi, tozalik standartlari, tezkorlik va jamoa boshqaruvi.",
                "where_to_learn": "Kulinariya kollejlari, xalqaro gastronomiya akademiyalari va nufuzli restoranlarda shogirdlik.",
                "future_opportunities": "Mashhur restoranlarda bosh oshpaz bo‘lish, shaxsiy kafe/restoran tarmog‘ini yo‘lga qo‘yish."
            }
        ]
    },
    {
        "id": "engineering",
        "name": "⚙️ Muhandislik",
        "careers": [
            {
                "id": "robotics_engineer",
                "name": "Injener / Robototexnik",
                "description": "Sanoat uskunalari, avtomatlashtirilgan tizimlar va zamonaviy robotlarni loyihalovchi texnik mutaxassis.",
                "tasks": "Chizmalar yaratish, sxemalar yig‘ish, mexanizmlarni sinovdan o‘tkazish va dasturlash.",
                "skills": "Fizika, matematika, AutoCAD/SolidWorks, Arduino/mikrokontrollerlar, C++/Python.",
                "where_to_learn": "TDTU, Turin Politexnika Universiteti, Yangi O‘zbekiston Universiteti, texnoparklar.",
                "future_opportunities": "Yirik zavodlar, yashil energetika, aviatsiya va avtomobilsozlik sanoatida yetakchi muhandis bo‘lish."
            },
            {
                "id": "architect",
                "name": "Arxitektor / Urbanist",
                "description": "Zamonaviy, xavfsiz, ekologik va estetik jihatdan go‘zal binolar hamda shahar makonlarini loyihalovchi mutaxassis.",
                "tasks": "3D modellar tayyorlash, qurilish rejalari chizish, materiallar tanlash va loyiha nazorati.",
                "skills": "AutoCAD, Revit, 3ds Max, chizmachilik, geometriya va muhandislik tasavvuri.",
                "where_to_learn": "TAQU (Toshkent Arxitektura-Qurilish Universiteti), xalqaro arxitektura maktablari.",
                "future_opportunities": "Yirik qurilish kompaniyalari, xalqaro arxitektura byurolari va shaxsiy loyiha studiyasi."
            }
        ]
    },
    {
        "id": "legal",
        "name": "⚖️ Huquq",
        "careers": [
            {
                "id": "lawyer",
                "name": "Advokat / Korporativ yurist",
                "description": "Fuqarolar va tashkilotlarning qonuniy huquq va manfaatlarini himoya qiluvchi huquqshunos.",
                "tasks": "Shartnomalar tuzish, huquqiy maslahat berish, sud jarayonlarida himoyachi sifatida qatnashish.",
                "skills": "Qonunchilikni mukammal bilish, mantiqiy dalillash, notiqlik, hujjatlar bilan ishlash.",
                "where_to_learn": "TDYU (Toshkent Davlat Yuridik Universiteti), UWED, xalqaro huquq dasturlari.",
                "future_opportunities": "Xalqaro yuridik firmalar, yirik korporatsiyalarda bosh yurist yoki xususiy advokatlik byurosi."
            },
            {
                "id": "diplomat",
                "name": "Diplomat / Xalqaro munosabatlar",
                "description": "Davlatlararo hamkorlikni mustahkamlash, muzokaralar olib borish va mamlakat manfaatlarini himoya qilish sohasi mutaxassisi.",
                "tasks": "Xalqaro uchrashuvlar tashkil etish, siyosiy-iqtisodiy tahlillar tayyorlash va rasmiy muzokaralar o‘tkazish.",
                "skills": "Bir nechta xorijiy tillar, xalqaro huquq, diplomatiya etikasi, tarix va notiqlik.",
                "where_to_learn": "Jahon Iqtisodiyoti va Diplomatiya Universiteti (JIDU), xalqaro stipendiya dasturlari.",
                "future_opportunities": "Elchixonalar, BMT kabi xalqaro tashkilotlar va tashqi siyosat idoralarida nufuzli lavozimlar."
            },
            {
                "id": "judge",
                "name": "Sudya",
                "description": "Qonun ustuvorligini ta'minlab, nizolarni adolatli va mustaqil hal qiluvchi davlat hokimiyati vakili.",
                "tasks": "Ish materiallarini xolis o‘rganish, sud majlislarini boshqarish va qonuniy hukm chiqarish.",
                "skills": "Yuksak halollik, qonunlar bilimi, xolislik, ruhiy barqarorlik va qat'iyatlilik.",
                "where_to_learn": "TDYU va Sudyalar oliy maktabi, ko‘p yillik yuridik amaliyot.",
                "future_opportunities": "Jamiyatda adolatni qaror toptirishda hal qiluvchi o‘rin va yuksak davlat nufuzi."
            }
        ]
    },
    {
        "id": "other",
        "name": "✨ Boshqa kasblar",
        "careers": [
            {
                "id": "flight_attendant",
                "name": "Styuardessa / Avia-hamroh",
                "description": "Xalqaro aviaparvozlar davomida yo‘lovchilar xavfsizligi va yuqori darajadagi xizmat ko‘rsatishni ta'minlovchi mutaxassis.",
                "tasks": "Parvoz xavfsizligi qoidalarini tushuntirish, yo‘lovchilarga g‘amxo‘rlik qilish va favqulodda vaziyatlarda yordam berish.",
                "skills": "Ingliz va boshqa xorijiy tillar, xushmuomalalik, birinchi tibbiy yordam, stressga chidamlilik.",
                "where_to_learn": "Aviakompaniyalarning maxsus o‘quv markazlari (Uzbekistan Airways va xalqaro aviakompaniyalar).",
                "future_opportunities": "Dunyoning o‘nlab mamlakatlariga sayohat qilish, xalqaro aviakompaniyalarda ishlash va aviatsiya menejmentiga o‘tish."
            },
            {
                "id": "researcher",
                "name": "Ilmiy tadqiqotchi (Olim)",
                "description": "Yangi bilimlar, texnologiyalar va kashfiyotlar ustida izlanish olib boruvchi akademik mutaxassis.",
                "tasks": "Ilmiy maqolalar yozish, tajribalar o‘tkazish, grant loyihalarida ishtirok etish.",
                "skills": "Tanqidiy fikrlash, tadqiqot metodologiyasi, akademik ingliz tili, tahlil qilish.",
                "where_to_learn": "Yetakchi universitetlarning magistratura va doktorantura (PhD) dasturlari, xalqaro grantlar.",
                "future_opportunities": "Dunyo universitetlarida professor bo‘lish, ilmiy laboratoriyalar rahbarligi va innovatsion ixtirolar."
            }
        ]
    }
]


def get_category_by_id(category_id: str) -> Optional[dict]:
    for category in CAREERS_CATALOG:
        if category["id"] == category_id:
            return category
    return None


def get_career_by_id(career_id: str) -> Optional[dict]:
    for category in CAREERS_CATALOG:
        for career in category["careers"]:
            if career["id"] == career_id:
                return {**career, "category_name": category["name"], "category_id": category["id"]}
    return None
