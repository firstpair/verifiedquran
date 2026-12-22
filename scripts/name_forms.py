"""The reviewed inventory of named entities and the search keys that nominate
their occurrences. Keys are in the Latin alphabet of scripts/search_key.py
(key-v1), so no Arabic is typed here. Each row:

  slug, kind, English name, translated names, Russian name, forms, evidence

A form is (type, certain, token keys...). Each token key is a regular
expression on one token's search key. The first token may carry a
conjunction, the vocative particle or a preposition; that prefix is added by
the nominator unless the form is marked raw. `certain` says the skeleton is
distinctive enough that a match needs no second sign. Otherwise the English
witness must name the entity in the same verse, or a reviewer must decide.
Evidence is a regular expression on the English translation of the verse.
"""

N, T = "named", "title"
ROWS = [
    # people
    ("adam", "person", "Adam", ["Adam"], "Адам", [(N, True, "'?Adm")], r"\bAdam\b"),
    ("nuh", "person", "Nuh", ["Noah"], "Нух", [(N, True, "nwHA?")], r"\bNoah\b"),
    ("idris", "person", "Idris", ["Idris", "Enoch"], "Идрис", [(N, True, "Adrys")], r"\bIdr[iī]s\b|\bEnoch\b"),
    ("hud", "person", "Hud", ["Hud"], "Худ", [(N, False, "hwdA?")], r"\bH[uū]d\b"),
    ("salih", "person", "Salih", ["Salih"], "Салих", [(N, False, "SAlHA?")], r"\bS[aā]lih\b"),
    ("ibrahim", "person", "Ibrahim", ["Abraham"], "Ибрахим", [(N, True, "AbrAhy?m")], r"\bAbraham\b"),
    ("lut", "person", "Lut", ["Lot"], "Лут", [(N, True, "lwTA?")], r"\bLot\b"),
    ("ismail", "person", "Ismail", ["Ishmael"], "Исмаил", [(N, True, "AsmAEyl")], r"\bIshmael\b"),
    ("ishaq", "person", "Ishaq", ["Isaac"], "Исхак", [(N, True, "AsHAq")], r"\bIsaac\b"),
    ("yaqub", "person", "Yaqub", ["Jacob"], "Якуб", [(N, True, "yEqwb"), (T, False, "AsrA'yl")], r"\bJacob\b|\bIsrael\b"),
    ("yusuf", "person", "Yusuf", ["Joseph"], "Юсуф", [(N, True, "ywsf")], r"\bJoseph\b"),
    ("ayyub", "person", "Ayyub", ["Job"], "Айюб", [(N, True, "Aywb")], r"\bJob\b"),
    ("shuayb", "person", "Shuayb", ["Shuayb"], "Шуайб", [(N, True, "\\$EybA?")], r"\bShu.ayb\b"),
    ("musa", "person", "Musa", ["Moses"], "Муса", [(N, True, "mwsyA?")], r"\bMoses\b"),
    ("harun", "person", "Harun", ["Aaron"], "Харун", [(N, True, "hArwn")], r"\bAaron\b"),
    ("dhul-kifl", "person", "Dhul-Kifl", ["Dhul-Kifl"], "Зуль-Кифль", [(N, True, "\\*A", "Alkfl")], r"Dhul-Kifl"),
    ("dawud", "person", "Dawud", ["David"], "Давуд", [(N, True, "dAwd")], r"\bDavid\b"),
    ("sulayman", "person", "Sulayman", ["Solomon"], "Сулейман", [(N, True, "slymAn")], r"\bSolomon\b"),
    ("ilyas", "person", "Ilyas", ["Elijah", "Elias"], "Ильяс", [(N, True, "AlyAs"), (N, True, "Al", "yAsyn")], r"\bElias\b|\bElijah\b|\bIly[aā]s"),
    ("alyasa", "person", "Alyasa", ["Elisha"], "Альяса", [(N, True, "AlysE")], r"\bElisha\b"),
    ("yunus", "person", "Yunus", ["Jonah"], "Юнус", [(N, True, "ywns"), (T, True, "\\*A", "Alnwn"), (T, False, "kSAHb", "AlHwt")], r"\bJonah\b"),
    ("zakariyya", "person", "Zakariyya", ["Zachariah"], "Закария", [(N, True, "zkryA")], r"\bZachariah\b"),
    ("yahya", "person", "Yahya", ["John"], "Яхья", [(N, False, "yHyyA?")], r"\bJohn\b"),
    ("isa", "person", "Isa", ["Jesus"], "Иса", [(N, True, "EysyA?"), (T, True, "AlmsyH")], r"\bJesus\b|\bMessiah\b"),
    ("maryam", "person", "Maryam", ["Mary"], "Марьям", [(N, True, "mrym")], r"\bMary\b"),
    ("imran", "person", "Imran", ["Imran"], "Имран", [(N, True, "EmrAn")], r"Imr[aā]n"),
    ("muhammad", "person", "Muhammad", ["Muhammad"], "Мухаммад", [(N, True, "mHmd"), (N, False, "AHmd")], r"\bMuhammad\b|\bAhmad\b"),
    ("zayd", "person", "Zayd", ["Zayd"], "Зейд", [(N, False, "zyd")], r"\bZayd\b"),
    ("abu-lahab", "person", "Abu Lahab", ["Abu Lahab"], "Абу Лахаб", [(N, True, "Aby", "lhb")], r"Ab[uū] Lahab"),
    ("luqman", "person", "Luqman", ["Luqman"], "Лукман", [(N, True, "lqmAn")], r"Luqm[aā]n"),
    ("uzayr", "person", "Uzayr", ["Ezra"], "Узайр", [(N, True, "Ezyr")], r"\bEzra\b|Uzayr"),
    ("dhul-qarnayn", "person", "Dhul-Qarnayn", ["Dhul-Qarnayn"], "Зуль-Карнайн", [(N, True, "\\*[Ay]", "Alqrnyn")], r"Dhul-Qarnayn"),
    ("talut", "person", "Talut", ["Saul"], "Талут", [(N, True, "TAlwt")], r"\bSaul\b"),
    ("jalut", "person", "Jalut", ["Goliath"], "Джалут", [(N, True, "jAlwt")], r"\bGoliath\b"),
    ("firawn", "person", "Firawn", ["Pharaoh"], "Фараон", [(T, True, "frEwn")], r"\bPharaoh"),
    ("haman", "person", "Haman", ["Haman"], "Хаман", [(N, True, "hAmAn")], r"H[aā]m[aā]n"),
    ("qarun", "person", "Qarun", ["Korah"], "Карун", [(N, True, "qArwn")], r"\bKorah\b|Q[aā]r[uū]n"),
    ("samiri", "person", "al-Samiri", ["the Samiri"], "Самири", [(T, True, "(?:Al)?sAmry")], r"S[aā]miri"),
    ("azar", "person", "Azar", ["Azar"], "Азар", [(N, True, "'Azr")], r"[AĀ]zar"),
    # angels and jinn
    ("jibril", "angel", "Jibril", ["Gabriel"], "Джибриль", [(N, True, "jbryl")], r"\bGabriel\b"),
    ("mikal", "angel", "Mikal", ["Michael"], "Микаил", [(N, True, "myky?Al")], r"\bMichael\b"),
    ("harut", "angel", "Harut", ["Harut"], "Харут", [(N, True, "hArwt")], r"H[aā]r[uū]t"),
    ("marut", "angel", "Marut", ["Marut"], "Марут", [(N, True, "mArwt")], r"M[aā]r[uū]t"),
    ("malik", "angel", "Malik", ["Malik"], "Малик", [(N, False, "mAlk")], r"\bM[aā]lik\b"),
    ("iblis", "jinn", "Iblis", ["Iblis"], "Иблис", [(N, True, "Ablys")], r"Ibl[iī]s"),
    # groups
    ("bani-israil", "group", "Bani Israil", ["Children of Israel"], "сыны Исраила", [(N, True, "bn[wy]A?", "AsrA'yl")], r"Children of Israel|Israelites"),
    ("ad", "group", "Ad", ["Ad"], "адиты", [(N, False, "EAdA?")], r"[‘ʿ']?[AĀ]d\b"),
    ("thamud", "group", "Thamud", ["Thamud"], "самудяне", [(N, True, "vmwdA?")], r"Tham[uū]d"),
    ("madyan", "group", "Madyan", ["Midian"], "Мадьян", [(N, True, "mdyn")], r"\bMidian\b|Madyan"),
    ("quraysh", "group", "Quraysh", ["Quraysh"], "курайшиты", [(N, True, "qry\\$")], r"Quraysh"),
    ("rum", "group", "al-Rum", ["the Romans", "the Byzantines"], "римляне", [(N, True, "Alrwm")], r"Romans|Byzantin"),
    ("yajuj", "group", "Yajuj", ["Gog"], "Яджудж", [(N, True, "yAjwj")], r"\bGog\b"),
    ("majuj", "group", "Majuj", ["Magog"], "Маджудж", [(N, True, "mAjwj")], r"\bMagog\b"),
    ("saba", "group", "Saba", ["Sheba"], "Саба", [(N, True, "sbA")], r"\bSheba\b|Saba"),
    ("tubba", "group", "Tubba", ["Tubba"], "народ Тубба", [(N, False, "tbE")], r"Tubba"),
    ("ayka", "group", "Ashab al-Ayka", ["the people of the Forest"], "жители Айки", [(N, True, "AlAykp|lykp")], r"Forest|Aykah|thicket"),
    ("rass", "group", "Ashab al-Rass", ["the people of Rass"], "жители Расса", [(N, True, "Alrs")], r"\bRass\b"),
    ("hijr", "group", "Ashab al-Hijr", ["the people of Hijr"], "жители Хиджра", [(N, False, "AlHjr")], r"\bHijr\b"),
    ("ukhdud", "group", "Ashab al-Ukhdud", ["the people of the trench"], "люди рва", [(N, True, "AlAxdwd")], r"trench|ditch"),
    ("yahud", "group", "al-Yahud", ["the Jews"], "иудеи", [(N, True, "Alyhwd"), (N, False, "hwdA?")], r"\bJews?\b"),
    ("nasara", "group", "al-Nasara", ["the Christians"], "христиане", [(N, True, "(?:Al)?nSAryA?")], r"\bChristians?\b"),
    ("sabiun", "group", "al-Sabiun", ["the Sabians"], "сабии", [(N, True, "AlSAb(?:yn|wn)")], r"Sabians"),
    ("majus", "group", "al-Majus", ["the Magians"], "огнепоклонники", [(N, True, "Almjws")], r"Magians"),
    # places
    ("makka", "place", "Makka", ["Makkah", "Bakkah"], "Мекка", [(N, True, "mkp"), (N, True, "bkp")], r"Makkah|Bakkah"),
    ("madina", "place", "al-Madina", ["Madinah"], "Медина", [(N, False, "Almdynp"), (N, True, "yvrb")], r"Madinah|Yathrib"),
    ("misr", "place", "Misr", ["Egypt"], "Египет", [(N, False, "mSrA?")], r"\bEgypt\b"),
    ("babil", "place", "Babil", ["Babylon"], "Вавилон", [(N, True, "bAbl")], r"Babylon"),
    ("tur", "place", "al-Tur", ["the Mount", "Mount Sinai"], "гора Тур", [(N, True, "(?:Al)?Twr")], r"\bMount\b|T[uū]r\b"),
    ("sinai", "place", "Sina", ["Sinai"], "Синай", [(N, True, "synA'"), (N, True, "synyn")], r"Sinai"),
    ("tuwa", "place", "Tuwa", ["Tuwa"], "Тува", [(N, False, "TwyA?")], r"Tuw[aā]"),
    ("badr", "place", "Badr", ["Badr"], "Бадр", [(N, False, "bdr")], r"\bBadr\b"),
    ("hunayn", "place", "Hunayn", ["Hunayn"], "Хунейн", [(N, True, "Hnyn")], r"Hunayn"),
    ("safa", "place", "al-Safa", ["Safa"], "ас-Сафа", [(N, False, "AlSfA")], r"Saf[aā]"),
    ("marwa", "place", "al-Marwa", ["Marwah"], "аль-Марва", [(N, True, "Almrwp")], r"Marwah?"),
    ("arafat", "place", "Arafat", ["Arafat"], "Арафат", [(N, True, "ErfAt")], r"Araf[aā]t"),
    ("judi", "place", "al-Judi", ["Mount Judi"], "аль-Джуди", [(N, True, "Aljwdy")], r"J[uū]di"),
    ("kaba", "place", "al-Kaba", ["the Kabah"], "Кааба", [(N, True, "AlkEbp")], r"Ka.bah"),
    ("iram", "place", "Iram", ["Iram"], "Ирам", [(N, False, "Arm")], r"\bIram\b"),
    ("ahqaf", "place", "al-Ahqaf", ["the sand dunes"], "аль-Ахкаф", [(N, True, "AlAHqAf")], r"Ahq[aā]f|sand"),
    ("masjid-haram", "place", "al-Masjid al-Haram", ["the Sacred Mosque"], "Заповедная мечеть", [(N, True, "(?:Al|l)msjd", "AlHrAm")], r"Sacred Mosque"),
    ("masjid-aqsa", "place", "al-Masjid al-Aqsa", ["the Aqsa Mosque"], "мечеть аль-Акса", [(N, True, "Almsjd", "AlAqSA")], r"Aqs[aā]"),
    # scriptures and idols
    ("tawrat", "scripture", "al-Tawrat", ["the Torah"], "Таурат", [(N, True, "AltwryAp")], r"Torah"),
    ("injil", "scripture", "al-Injil", ["the Gospel"], "Инджиль", [(N, True, "AlAnjyl")], r"Gospel"),
    ("zabur", "scripture", "al-Zabur", ["the Psalms"], "Забур", [(N, False, "(?:Al)?zbwrA?")], r"Psalms"),
    ("wadd", "idol", "Wadd", ["Wadd"], "Вадд", [(N, False, "wdA")], r"\bWadd\b"),
    ("suwa", "idol", "Suwa", ["Suwa"], "Сува", [(N, True, "swAEA")], r"Suw[aā]"),
    ("yaghuth", "idol", "Yaghuth", ["Yaghuth"], "Ягус", [(N, True, "ygwv")], r"Yagh[uū]th"),
    ("yauq", "idol", "Yauq", ["Yauq"], "Яук", [(N, True, "yEwq")], r"Ya.[uū]q"),
    ("nasr", "idol", "Nasr", ["Nasr"], "Наср", [(N, False, "nsrA")], r"\bNasr\b"),
    ("lat", "idol", "al-Lat", ["Lat"], "аль-Лат", [(N, True, "AllAt")], r"\bL[aā]t\b"),
    ("uzza", "idol", "al-Uzza", ["Uzza"], "аль-Узза", [(N, True, "AlEzyA")], r"Uzz[aā]"),
    ("manat", "idol", "Manat", ["Manat"], "Манат", [(N, True, "mnwA?p")], r"Man[aā]t"),
    ("baal", "idol", "Baal", ["Baal"], "Баал", [(N, False, "bElA")], r"Ba.a?l\b"),
    # the divine name
    ("allah", "divine", "Allah", ["Allah", "God"], "Аллах", [("raw", True, "(?:[wf])?(?:'A|A)?[btl]?A?llhm?")], r"\bAllah|\bGod\b"),
]
