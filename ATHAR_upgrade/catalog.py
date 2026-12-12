
# ATHAR Heritage Catalog

# Cities:
# ID, English name, Arabic name,
# Wikipedia article, Wikimedia category

CITIES = [
    ("C001", "Hebron", "الخليل",
     "Hebron", "Hebron"),

    ("C002", "Bethlehem", "بيت لحم",
     "Bethlehem", "Bethlehem"),

    ("C003", "Jericho", "أريحا",
     "Jericho", "Jericho"),

    ("C004", "Nablus", "نابلس",
     "Nablus", "Nablus"),

    ("C005", "Jerusalem", "القدس",
     "Old City of Jerusalem", "Old City of Jerusalem"),

    ("C006", "Ramallah", "رام الله",
     "Ramallah", "Ramallah"),

    ("C007", "Jenin", "جنين",
     "Jenin", "Jenin"),

    ("C008", "Tulkarm", "طولكرم",
     "Tulkarm", "Tulkarm"),

    ("C009", "Qalqilya", "قلقيلية",
     "Qalqilya", "Qalqilya"),

    ("C010", "Salfit", "سلفيت",
     "Salfit", "Salfit"),

    ("C011", "Tubas", "طوباس",
     "Tubas", "Tubas"),

    ("C012", "Gaza City", "مدينة غزة",
     "Gaza City", "Gaza City"),

    ("C013", "Jabalia", "جباليا",
     "Jabalia", "Jabalia"),

    ("C014", "Deir al-Balah", "دير البلح",
     "Deir al-Balah", "Deir al-Balah"),

    ("C015", "Khan Yunis", "خان يونس",
     "Khan Yunis", "Khan Yunis"),

    ("C016", "Rafah", "رفح",
     "Rafah", "Rafah (Palestine)")
]


# Heritage Sites:
# ID, City ID, English name, Arabic name,
# Category, English description, Arabic description,
# Wikipedia article, Wikimedia category, Interests

SITES = [

    # Hebron

    (
        "S001", "C001",
        "Hebron Old City",
        "البلدة القديمة في الخليل",
        "Historical",
        "Stone alleys, historic buildings and traditional markets form the historic centre of Hebron.",
        "أزقة حجرية ومبانٍ تاريخية وأسواق تقليدية تشكل قلب مدينة الخليل.",
        "Old City of Hebron",
        "Old City of Hebron",
        ["I001", "I002", "I005"]
    ),

    (
        "S002", "C001",
        "Ibrahimi Mosque",
        "المسجد الإبراهيمي",
        "Religious",
        "A historic religious complex in the old city of Hebron.",
        "معلم ديني وتاريخي يقع في البلدة القديمة في الخليل.",
        "Cave of the Patriarchs",
        "Cave of the Patriarchs",
        ["I001", "I002", "I003"]
    ),

    # Bethlehem

    (
        "S003", "C002",
        "Church of the Nativity",
        "كنيسة المهد",
        "Religious",
        "A historic church associated with the birth of Jesus and the pilgrimage tradition in Bethlehem.",
        "كنيسة تاريخية ترتبط بميلاد السيد المسيح وتقاليد الحج في بيت لحم.",
        "Church of the Nativity",
        "Church of the Nativity (Bethlehem)",
        ["I001", "I003"]
    ),

    (
        "S004", "C002",
        "Bethlehem Old City",
        "البلدة القديمة في بيت لحم",
        "Historical",
        "Historic streets, traditional houses and craft traditions surround the pilgrimage route.",
        "شوارع تاريخية وبيوت تقليدية وحرف تراثية تحيط بمسار الحج.",
        "Old City of Bethlehem",
        "Old City of Bethlehem",
        ["I001", "I002", "I005"]
    ),

    # Jericho

    (
        "S005", "C003",
        "Tell es-Sultan",
        "تل السلطان",
        "Archaeological",
        "The archaeological mound of Ancient Jericho preserves evidence of early settled communities.",
        "تل أثري في أريحا القديمة يحفظ شواهد على المجتمعات المستقرة المبكرة.",
        "Tell es-Sultan",
        "Tell es-Sultan",
        ["I001", "I004"]
    ),

    (
        "S006", "C003",
        "Hisham Palace",
        "قصر هشام",
        "Archaeological",
        "An Umayyad-era palace complex known for its architectural remains and mosaics.",
        "مجمع قصور من العصر الأموي يشتهر بآثاره المعمارية وفسيفسائه.",
        "Hisham's Palace",
        "Hisham's Palace",
        ["I001", "I002", "I004"]
    ),

    # Nablus

    (
        "S007", "C004",
        "Nablus Old City",
        "البلدة القديمة في نابلس",
        "Historical",
        "Historic markets, traditional soap production and old urban architecture.",
        "أسواق تاريخية وصناعة الصابون التقليدي وعمارة البلدة القديمة.",
        "Old City of Nablus",
        "Old City of Nablus",
        ["I001", "I005", "I006"]
    ),

    (
        "S008", "C004",
        "Sebastia",
        "سبسطية",
        "Archaeological",
        "An archaeological town in the Nablus governorate with remains from multiple historical periods.",
        "بلدة أثرية في محافظة نابلس تضم بقايا من عصور تاريخية متعددة.",
        "Sebastia, Nablus",
        "Sebastia",
        ["I001", "I004"]
    ),

    # Jerusalem

    (
        "S009", "C005",
        "Old City of Jerusalem",
        "البلدة القديمة في القدس",
        "Historical",
        "Historic walls, quarters, markets and religious monuments in the old city.",
        "أسوار وأحياء وأسواق ومعالم دينية في البلدة القديمة.",
        "Old City of Jerusalem",
        "Old City of Jerusalem",
        ["I001", "I002", "I003", "I005"]
    ),

    (
        "S010", "C005",
        "Dome of the Rock",
        "قبة الصخرة",
        "Religious",
        "A landmark of early Islamic architecture within Al-Haram al-Sharif.",
        "معلم من العمارة الإسلامية المبكرة داخل الحرم الشريف.",
        "Dome of the Rock",
        "Dome of the Rock",
        ["I001", "I002", "I003"]
    ),

    (
        "S011", "C005",
        "Al-Qibli Mosque",
        "المصلى القبلي",
        "Religious",
        "The historic congregational prayer hall at the southern end of Al-Aqsa Mosque compound.",
        "المصلى التاريخي في الجهة الجنوبية من المسجد الأقصى.",
        "Qibli Mosque",
        "Al-Qibli Mosque",
        ["I001", "I002", "I003"]
    ),

    (
        "S012", "C005",
        "Church of the Holy Sepulchre",
        "كنيسة القيامة",
        "Religious",
        "A major Christian pilgrimage church in the Christian Quarter of the old city.",
        "كنيسة تاريخية للحج المسيحي في حارة النصارى بالبلدة القديمة.",
        "Church of the Holy Sepulchre",
        "Church of the Holy Sepulchre",
        ["I001", "I003"]
    ),

    # Ramallah

    (
        "S013", "C006",
        "Ramallah Old Town",
        "البلدة القديمة في رام الله",
        "Historical",
        "Traditional houses and historic streets in the old town of Ramallah.",
        "بيوت تقليدية وشوارع تاريخية في البلدة القديمة في رام الله.",
        "Old Town of Ramallah",
        "Old Town of Ramallah",
        ["I001", "I002"]
    ),

    (
        "S014", "C006",
        "Mahmoud Darwish Museum",
        "متحف محمود درويش",
        "Cultural",
        "A cultural institution dedicated to the life and literary legacy of Mahmoud Darwish.",
        "مؤسسة ثقافية تعنى بحياة الشاعر محمود درويش وإرثه الأدبي.",
        "Mahmoud Darwish Museum",
        "Mahmoud Darwish Museum",
        ["I001"]
    ),

    # Jenin

    (
        "S015", "C007",
        "Burqin Church",
        "كنيسة برقين",
        "Religious",
        "A historic Christian church in Burqin, near Jenin.",
        "كنيسة مسيحية تاريخية في بلدة برقين قرب جنين.",
        "Burqin Church",
        "Burqin Church",
        ["I001", "I002", "I003"]
    ),

    # Tulkarm

    (
        "S016", "C008",
        "Khirbet Irtah",
        "خربة ارتاح",
        "Archaeological",
        "An archaeological area south of Tulkarm with historic remains and pottery traditions.",
        "منطقة أثرية جنوب طولكرم تضم بقايا تاريخية وتراث صناعة الفخار.",
        "Irtah",
        "Irtah",
        ["I001", "I004"]
    ),

    # Qalqilya

    (
        "S017", "C009",
        "Khirbet Sir",
        "خربة صير",
        "Archaeological",
        "An archaeological site east of Qalqilya.",
        "موقع أثري يقع شرق مدينة قلقيلية.",
        "Khirbet Sir",
        "Khirbet Sir",
        ["I001", "I004"]
    ),

    # Salfit

    (
        "S018", "C010",
        "Deir Istiya Old Town",
        "البلدة القديمة في دير استيا",
        "Historical",
        "A historic locality in Salfit governorate with traditional stone architecture.",
        "بلدة تاريخية في محافظة سلفيت تتميز بعمارتها الحجرية التقليدية.",
        "Deir Istiya",
        "Deir Istiya",
        ["I001", "I002"]
    ),

    # Tubas

    (
        "S019", "C011",
        "Tell el-Farah North",
        "تل الفارعة الشمالي",
        "Archaeological",
        "An archaeological mound in the Tubas governorate on the Nablus-Tubas road.",
        "تل أثري في محافظة طوباس على الطريق الواصل بين نابلس وطوباس.",
        "Tell el-Far'ah (North)",
        "Tell el-Far'ah (North)",
        ["I001", "I004"]
    ),

    # Gaza City

    (
        "S020", "C012",
        "Great Omari Mosque",
        "المسجد العمري الكبير",
        "Religious",
        "A landmark of Gaza's historic centre. This entry documents its heritage, not its current condition.",
        "معلم من معالم مركز غزة التاريخي. يوثق هذا السجل التراث ولا يصف الحالة الراهنة.",
        "Great Mosque of Gaza",
        "Great Mosque of Gaza",
        ["I001", "I002", "I003"]
    ),

    (
        "S021", "C012",
        "Saint Porphyrius Church",
        "كنيسة القديس برفيريوس",
        "Religious",
        "A historic Orthodox church complex in Gaza City.",
        "مجمع كنيسة أرثوذكسية تاريخية في مدينة غزة.",
        "Church of Saint Porphyrius",
        "Church of Saint Porphyrius",
        ["I001", "I003"]
    ),

    # North Gaza

    (
        "S022", "C013",
        "Byzantine Church of Jabalia",
        "الكنيسة البيزنطية في جباليا",
        "Archaeological",
        "An early Christian archaeological site in northern Gaza known for mosaic remains.",
        "موقع أثري مسيحي مبكر في شمال غزة اشتهر ببقايا الفسيفساء.",
        "Byzantine Church of Jabalia",
        "Byzantine Church of Jabalia",
        ["I001", "I003", "I004"]
    ),

    # Deir al-Balah

    (
        "S023", "C014",
        "Saint Hilarion Monastery",
        "دير القديس هيلاريون",
        "Archaeological",
        "The Tell Umm Amer monastic remains near Nuseirat in the central Gaza Strip.",
        "آثار مجمع رهباني في تل أم عامر قرب النصيرات في وسط قطاع غزة.",
        "Saint Hilarion Monastery",
        "Saint Hilarion Monastery",
        ["I001", "I003", "I004"]
    ),

    # Khan Yunis

    (
        "S024", "C015",
        "Barquq Castle",
        "قلعة برقوق",
        "Historical",
        "A historic fortified caravanserai in Khan Yunis associated with the Mamluk period.",
        "خان محصن تاريخي في خان يونس يعود إلى العصر المملوكي.",
        "Barquq Castle",
        "Barquq Castle",
        ["I001", "I002"]
    ),

    # Rafah

    (
        "S025", "C016",
        "Tell Rafah",
        "تل رفح",
        "Archaeological",
        "An archaeological location associated with the historical settlement of Rafah.",
        "موقع أثري يرتبط بالاستيطان التاريخي في رفح.",
        "Tell Rafah",
        "Tell Rafah",
        ["I001", "I004"]
    )
]
