
// ATHAR - Palestinian Heritage Tourism Platform

const $ = id => document.getElementById(id);
const first = (...ids) => ids.map($).find(Boolean);
const val = (...ids) => first(...ids)?.value ?? "";

const put = (id, value) => {
    if ($(id)) $(id).innerHTML = value;
};

const text = (id, value) => {
    if ($(id)) $(id).textContent = value ?? "";
};

const hide = (id, value) => {
    if ($(id)) $(id).hidden = value;
};

const setVal = (id, value) => {
    if ($(id)) $(id).value = value;
};

const e = value => String(value ?? "").replace(
    /[&<>"']/g,
    c => ({
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#39;"
    }[c])
);


// ==========================================
// 1. TRANSLATIONS
// ==========================================

const translations = {
    discover_palestine: ["Discover Palestine", "اكتشف فلسطين"],
    home: ["Home", "الرئيسية"],
    experiences: ["Experiences", "التجارب السياحية"],
    discover: ["Discover", "اكتشف"],
    planner: ["Trip Planner", "مخطط الرحلات"],
    my_trips: ["My Trips", "رحلاتي"],
    reviews: ["Reviews", "التقييمات"],
    analytics: ["Analytics", "الإحصائيات"],
    login: ["Sign In", "تسجيل الدخول"],
    logout: ["Sign Out", "تسجيل الخروج"],
    create_account: ["Create Account", "إنشاء حساب"],
    my_account: ["My Account", "حسابي"],
    welcome_back: ["WELCOME BACK", "أهلًا بعودتك"],
    welcome_athar: ["Welcome to ATHAR", "أهلًا بك في أثر"],

    hero_label: ["PALESTINE · CULTURE · HERITAGE", "فلسطين · ثقافة · تراث"],
    hero_title: ["Every place has a story.", "لكل مكان حكاية"],
    hero_description: [
        "Discover Palestine through its ancient cities and living heritage.",
        "اكتشف فلسطين من خلال مدنها وتراثها."
    ],
    hero_placeholder: ["Where would you like to go?", "إلى أين ترغب بالذهاب؟"],
    explore_now: ["Explore Palestine", "اكتشف فلسطين"],
    personalized_journey: ["Plan a personalized journey", "خطط لرحلة تناسب اهتماماتك"],
    hero_location: ["PALESTINE — A LAND OF HERITAGE", "فلسطين — أرض التراث والحضارة"],

    heritage_cities: ["Heritage Destinations", "وجهة تراثية"],
    historic_sites: ["Heritage Sites", "موقع تراثي"],
    local_guides: ["Local Guides", "مرشد سياحي"],
    heritage_tours: ["Heritage Tours", "جولة سياحية"],
    destinations_label: ["DISCOVER PALESTINE", "اكتشف فلسطين"],
    explore_cities: ["Explore our destinations", "استكشف مدن فلسطين"],
    cities_description: ["Discover the history of Palestinian cities.", "تعرف على تاريخ المدن الفلسطينية."],
    heritage_label: ["PLACES WITH A STORY", "أماكن تحمل حكايات"],
    discover_heritage: ["Discover our heritage", "اكتشف تراثنا"],
    sites_description: ["Explore historical and archaeological landmarks.", "استكشف المعالم التاريخية والأثرية."],

    city: ["City", "المدينة"],
    category: ["Category", "التصنيف"],
    all_cities: ["All Cities", "جميع المدن"],
    all_categories: ["All Categories", "جميع التصنيفات"],
    historical: ["Historical", "تاريخي"],
    religious: ["Religious", "ديني"],
    archaeological: ["Archaeological", "أثري"],
    cultural: ["Cultural", "ثقافي"],
    explore: ["Explore", "استكشف"],
    recommendations: ["Recommendations", "مواقع مقترحة"],

    tours_and_stays: ["Tours and Accommodation", "الجولات والإقامة"],
    experiences_description: ["Discover guides, tours and places to stay.", "تعرف على المرشدين والجولات وأماكن الإقامة."],
    tours: ["Tours", "الجولات"],
    guides: ["Guides", "المرشدون"],
    guesthouses: ["Guesthouses", "بيوت الضيافة"],
    tour: ["Tour", "جولة"],
    guide: ["Guide", "مرشد سياحي"],
    guesthouse: ["Guesthouse", "بيت ضيافة"],
    accommodation: ["Accommodation", "إقامة"],
    stay: ["Stay", "إقامة"],
    site: ["Site", "موقع"],

    smart_discovery: ["SMART DISCOVERY", "الاكتشاف الذكي"],
    semantic_search: ["Search by meaning", "البحث حسب المعنى"],
    search_description: ["Search in Arabic or English.", "ابحث بالعربية أو الإنجليزية."],
    search_question: ["What would you like to discover?", "ماذا ترغب في اكتشافه؟"],
    search_placeholder: ["Historical places and traditional markets", "أماكن تاريخية وأسواق شعبية"],
    search: ["Search", "بحث"],
    exact_match: ["Exact Match", "نتيجة مطابقة"],
    similarity: ["Similarity", "التشابه الدلالي"],

    smart_planner: ["Smart Heritage Trip Planner", "مخطط الرحلات التراثية الذكي"],
    planner_description: ["Find a tour matching your budget, time and interests.", "اعثر على جولة تناسب ميزانيتك ووقتك واهتماماتك."],
    budget: ["Total Budget (ILS)", "الميزانية بالشيكل"],
    available_hours: ["Available Hours", "الساعات المتاحة"],
    participants: ["Participants", "عدد المشاركين"],
    interests: ["Interests", "الاهتمامات"],
    interests_placeholder: ["History and architecture", "التاريخ والعمارة"],
    generate_trip: ["Generate My Trip", "خطط رحلتي"],

    bookings_description: ["Create and manage reservations.", "أنشئ الحجوزات وتابع حالتها."],
    booking_type: ["Booking Type", "نوع الحجز"],
    select_experience: ["Select Experience", "اختر التجربة"],
    rooms: ["Rooms", "عدد الغرف"],
    guests: ["Guests", "عدد الضيوف"],
    check_in: ["Check-in", "تاريخ الوصول"],
    check_out: ["Check-out", "تاريخ المغادرة"],
    create_booking: ["Create Booking", "إنشاء الحجز"],
    my_bookings: ["My Bookings", "حجوزاتي"],
    manage_bookings: ["Manage Bookings", "إدارة الحجوزات"],

    visitor_reviews: ["Visitor Reviews", "تقييمات الزوار"],
    reviews_description: ["Explore visitor experiences.", "تعرف على تجارب الزوار."],
    completed_booking: ["Completed Booking ID", "رقم الحجز المكتمل"],
    review_type: ["Review Type", "نوع التقييم"],
    heritage_site: ["Heritage Site", "موقع تراثي"],
    target_id: ["Target ID", "رقم الموقع أو الخدمة"],
    rating: ["Rating", "التقييم"],
    comment: ["Your Review", "اكتب رأيك"],
    submit_review: ["Submit Review", "إرسال التقييم"],
    all_reviews: ["All Reviews", "جميع التقييمات"],

    administration: ["ADMINISTRATION", "الإدارة"],
    analytics_dashboard: ["Tourism Analytics Dashboard", "لوحة الإحصائيات السياحية"],
    start_date: ["Start Date", "تاريخ البداية"],
    end_date: ["End Date", "تاريخ النهاية"],
    generate_analytics: ["Generate Analytics", "عرض الإحصائيات"],

    account_description: ["Your heritage journey starts here.", "تبدأ رحلتك لاكتشاف التراث من هنا."],
    email: ["Email Address", "البريد الإلكتروني"],
    password: ["Password", "كلمة المرور"],
    confirm_password: ["Confirm Password", "تأكيد كلمة المرور"],
    full_name: ["Full Name", "الاسم الكامل"],
    no_account: ["Don't have an account?", "ليس لديك حساب؟"],
    already_account: ["Already have an account?", "لديك حساب بالفعل؟"],

    edit_profile: ["Edit Profile", "تعديل الملف الشخصي"],
    preferred_languages: ["Preferred Languages", "اللغات المفضلة"],
    save_profile: ["Save Changes", "حفظ التعديلات"],
    profile_saved: ["Profile saved. Graph synchronization queued.", "تم حفظ الملف الشخصي وإرسال مهمة المزامنة."],

    footer_description: ["Preserving heritage. Connecting people.", "نحافظ على التراث ونربط الناس به."],
    about_project: ["About ATHAR", "عن أثر"],
    project_description: ["Palestinian Heritage Tourism Platform", "منصة السياحة التراثية الفلسطينية"],
    academic_project: ["Academic Project — 2026", "مشروع أكاديمي — 2026"],
    photo_credits: ["Photo sources and licenses are displayed in galleries.", "تظهر مصادر الصور وتراخيصها داخل المعارض."],

    palestine: ["Palestine", "فلسطين"],
    view_photos: ["View Photos", "عرض الصور"],
    view_sites: ["Explore Sites", "استكشف المواقع"],
    plan_visit: ["Plan a Visit", "خطط للزيارة"],
    no_photos: ["Photos unavailable", "الصور غير متوفرة"],
    photos: ["Photos", "صور"],

    price: ["Price", "السعر"],
    duration: ["Duration", "المدة"],
    minutes: ["minutes", "دقيقة"],
    available_seats: ["Available Seats", "المقاعد المتاحة"],
    scheduled: ["Scheduled Date", "موعد الجولة"],
    book_now: ["Book Now", "احجز الآن"],
    unavailable: ["Unavailable", "غير متاح"],
    availability: ["Availability", "التوفر"],
    languages: ["Languages", "اللغات"],
    per_night: ["per night", "لليلة"],
    ils: ["ILS", "شيكل"],

    recommended_plan: ["Recommended Trip", "الرحلة المقترحة"],
    alternative: ["Alternative Trip", "رحلة بديلة"],
    total_price: ["Total Price", "السعر الإجمالي"],
    remaining_budget: ["Remaining Budget", "الميزانية المتبقية"],
    included_sites: ["Included Sites", "المواقع المشمولة"],
    nearby_sites: ["Nearby Sites", "المواقع القريبة"],
    no_plan: ["No available tour matches your constraints.", "لا توجد جولة تناسب ميزانيتك ووقتك."],
    suggested_sites: ["Suggested Sites", "مواقع مقترحة"],

    requested: ["Requested", "قيد الطلب"],
    confirmed: ["Confirmed", "مؤكد"],
    completed: ["Completed", "مكتمل"],
    cancelled: ["Cancelled", "ملغى"],
    cancel: ["Cancel", "إلغاء"],
    confirm: ["Confirm", "تأكيد"],
    complete: ["Complete", "إكمال"],
    booking_id: ["Booking ID", "رقم الحجز"],

    visitor: ["Visitor", "زائر"],
    admin: ["Administrator", "مدير النظام"],
    guesthouse_provider: ["Accommodation Provider", "مقدم خدمة الإقامة"],

    total_visits: ["Total Visits", "إجمالي الزيارات"],
    booking_requests: ["Booking Requests", "طلبات الحجز"],
    confirmed_events: ["Confirmed Events", "تأكيد الحجوزات"],
    completed_events: ["Completed Events", "إكمال الحجوزات"],
    popular_sites: ["Most Visited Sites", "المواقع الأكثر زيارة"],
    daily_visits: ["Daily Visits", "الزيارات اليومية"],
    average_ratings: ["Average Ratings", "متوسط التقييمات"],
    booking_events: ["Booking Events", "أحداث الحجوزات"],
    lead_time: ["Average Lead Time (hours)", "متوسط المدة بين الحجز والزيارة"],
    booking_created: ["Booking Created", "إنشاء حجز"],
    booking_confirmed: ["Booking Confirmed", "تأكيد حجز"],
    booking_completed: ["Booking Completed", "إكمال حجز"],
    booking_cancelled: ["Booking Cancelled", "إلغاء حجز"],

    monthly_visits: ["Monthly Visits", "الزيارات الشهرية"],
    busiest_days: ["Busiest Days", "الأيام الأكثر زيارة"],
    seasonal_visits: ["Seasonal Visits", "الزيارات حسب الفصل"],
    peak_month: ["Peak Month", "شهر الذروة"],
    peak_season: ["Peak Season", "موسم الذروة"],
    busiest_day: ["Busiest Day", "اليوم الأكثر زيارة"],

    Monday: ["Monday", "الاثنين"],
    Tuesday: ["Tuesday", "الثلاثاء"],
    Wednesday: ["Wednesday", "الأربعاء"],
    Thursday: ["Thursday", "الخميس"],
    Friday: ["Friday", "الجمعة"],
    Saturday: ["Saturday", "السبت"],
    Sunday: ["Sunday", "الأحد"],

    Winter: ["Winter", "الشتاء"],
    Spring: ["Spring", "الربيع"],
    Summer: ["Summer", "الصيف"],
    Autumn: ["Autumn", "الخريف"],

    no_results: ["No results found.", "لا توجد نتائج."],
    loading: ["Loading...", "جارٍ التحميل..."],
    login_required: ["Please sign in to continue.", "يرجى تسجيل الدخول للمتابعة."],
    login_success: ["Logged in successfully.", "تم تسجيل الدخول بنجاح."],
    logout_success: ["Logged out successfully.", "تم تسجيل الخروج بنجاح."],
    register_success: ["Account created.", "تم إنشاء الحساب."],
    password_mismatch: ["Passwords do not match.", "كلمتا المرور غير متطابقتين."],
    booking_success: ["Booking created successfully.", "تم إنشاء الحجز بنجاح."],
    status_success: ["Booking status updated.", "تم تحديث حالة الحجز."],
    review_success: ["Review submitted successfully.", "تم إرسال التقييم."],
    access_denied: ["Access denied.", "ليس لديك صلاحية الوصول."],
    session_expired: ["Session expired.", "انتهت صلاحية الجلسة."],
    invalid_credentials: ["Invalid email or password.", "البريد الإلكتروني أو كلمة المرور غير صحيحة."],
    email_exists: ["Email already registered.", "البريد الإلكتروني مسجل مسبقًا."],
    invalid_transition: ["Invalid booking status transition.", "لا يمكن تغيير حالة الحجز."],
    no_rooms: ["No rooms available.", "لا توجد غرف متاحة."],
    no_seats: ["Not enough available seats.", "لا توجد مقاعد كافية."],
    completed_required: ["Booking must be completed.", "يجب إكمال الحجز قبل التقييم."],
    duplicate_review: ["Review already exists.", "تم إرسال التقييم مسبقًا."],
    network_error: ["Unable to connect to ATHAR.", "تعذر الاتصال بمنصة أثر."],

    archive_notice: ["Heritage documentation. Current access is not verified.", "توثيق تراثي. لم يتم التحقق من إمكانية الوصول حاليًا."],

    close: ["Close", "إغلاق"],
    source: ["Photo source", "مصدر الصورة"],
    author: ["Photographer", "المصور"],
    license: ["License", "الترخيص"],
    services: ["Services", "الخدمات"],
    view_details: ["View Details", "عرض التفاصيل"],
    covered_sites: ["Covered Sites", "المواقع المشمولة"],
    no_ratings: ["No ratings yet", "لا توجد تقييمات بعد"],
    no_services: ["No services listed", "لا توجد خدمات مدرجة"],
    service_area: ["Heritage site in the service area", "موقع تراثي ضمن منطقة الخدمة"]
};


// ==========================================
// 2. APPLICATION STATE
// ==========================================

let language =
    localStorage.getItem("athar-language") === "ar"
        ? "ar"
        : "en";

let token =
    sessionStorage.getItem("athar-token") || null;

let currentUser = null;
let activeSection = "explore";
let catalogType = "tours";
let pendingBooking = null;
let editorUserId = null;

const state = {
    cities: [],
    allSites: [],
    sites: [],
    tours: [],
    guides: [],
    stays: [],
    searchResults: [],
    planner: null,
    bookings: [],
    managedBookings: false,
    reviews: [],
    analytics: null,
    gallery: null,
    provider: null
};

const serviceNames = {
    T001: "جولة الخليل التراثية",
    T002: "جولة بيت لحم الثقافية",
    T003: "جولة المشي في الخليل",
    G001: "عمر حسن",
    G002: "يوسف أحمد",
    H001: "بيت الضيافة التراثي"
};

const interestNames = {
    I001: "التاريخ",
    I002: "العمارة",
    I003: "التراث الديني",
    I004: "الآثار",
    I005: "الأسواق الشعبية",
    I006: "الطعام الشعبي"
};

const languageNames = {
    Arabic: "العربية",
    English: "الإنجليزية",
    French: "الفرنسية",
    Spanish: "الإسبانية",
    German: "الألمانية"
};

const t = key =>
    translations[key]?.[language === "ar" ? 1 : 0]
    ?? key;

const tr = (en, ar) =>
    language === "ar" ? ar : en;


// ==========================================
// 3. HELPER FUNCTIONS
// ==========================================

function localized(value) {
    if (Array.isArray(value)) {
        return value.map(localized).join(" · ");
    }

    if (value && typeof value === "object") {
        return localized(
            value[language] ?? value.en ?? value.ar ?? ""
        );
    }

    return String(value ?? "");
}

function nameOf(item) {
    if (!item) return "";
    if (typeof item === "string") return item;

    return (
        localized(item["name_" + language]) ||
        (language === "ar" ? serviceNames[item._id] : "") ||
        localized(item.name) ||
        localized(item.title) ||
        localized(item.name_en) ||
        localized(item.name_ar) ||
        item._id ||
        item.id ||
        ""
    );
}

function descriptionOf(item) {
    return (
        localized(item?.["description_" + language]) ||
        localized(item?.description) ||
        localized(item?.description_en) ||
        localized(item?.description_ar)
    );
}

function cityName(id) {
    return nameOf(
        state.cities.find(x => x._id === id)
    ) || id || "";
}

function siteName(id) {
    return nameOf(
        state.allSites.find(x => x._id === id)
    ) || id || "";
}

function categoryOf(value) {
    return t(String(value || "").toLowerCase());
}

function listOf(data, ...keys) {
    if (Array.isArray(data)) return data;

    for (const key of keys) {
        if (Array.isArray(data?.[key])) {
            return data[key];
        }
    }

    return [];
}

function formatDate(value) {
    if (!value) return "—";

    let raw = String(value);

    if (
        /^\d{4}-\d\d-\d\dT/.test(raw) &&
        !/(Z|[+-]\d\d:\d\d)$/.test(raw)
    ) {
        raw += "Z";
    }

    const date = new Date(raw);

    return Number.isNaN(date.getTime())
        ? raw
        : date.toLocaleString(tr("en-GB", "ar-PS"));
}

const card = content =>
    `<article class="card">${content}</article>`;

function render(id, items, template) {
    put(
        id,
        items.length
            ? items.map(template).join("")
            : `<div class="empty-state">
                 ${e(t("no_results"))}
               </div>`
    );
}

function loading(id) {
    put(id, `<div class="loading">${e(t("loading"))}</div>`);
}


// ==========================================
// 4. API AND ERROR HANDLING
// ==========================================

function message(value, error = false) {
    const element = $("message");

    if (!element) {
        console[error ? "error" : "log"](value);
        return;
    }

    element.textContent = value;
    element.hidden = false;
    element.style.display = "block";
    element.style.borderColor = error
        ? "#a94442"
        : "#32634c";
}

function clearMessage() {
    if ($("message")) {
        $("message").style.display = "none";
    }
}

const apiErrors = {
    "Invalid email or password": "invalid_credentials",
    "Email already registered": "email_exists",
    "Access denied": "access_denied",
    "Not authenticated": "login_required",
    "Invalid or expired session": "session_expired",
    "Invalid status transition": "invalid_transition",
    "Not enough available seats": "no_seats",
    "Booking must be completed": "completed_required",
    "Review already exists": "duplicate_review"
};

async function api(path, method = "GET", body = null) {
    const sentToken = token;
    const headers = {};

    if (sentToken) {
        headers.Authorization = "Bearer " + sentToken;
    }

    const options = { method, headers };

    if (body !== null) {
        if (body instanceof URLSearchParams) {
            options.body = body;
        } else {
            headers["Content-Type"] = "application/json";
            options.body = JSON.stringify(body);
        }
    }

    let response;

    try {
        response = await fetch(path, options);
    } catch {
        throw Error(t("network_error"));
    }

    const raw = await response.text();

    let data;

    try {
        data = JSON.parse(raw);
    } catch {
        data = { detail: raw };
    }

    if (!response.ok) {
        if (
            response.status === 401 &&
            sentToken &&
            token === sentToken &&
            path !== "/auth/login"
        ) {
            clearSession();
        }

        const detail = data.detail;

        throw Error(
            typeof detail === "string"
                ? t(apiErrors[detail] || detail)
                : JSON.stringify(detail || data)
        );
    }

    return data;
}

async function run(fn) {
    try {
        clearMessage();

        return await (
            typeof fn === "function" ? fn() : fn
        );
    } catch (error) {
        message(error.message || String(error), true);
        console.error(error);
    }
}

async function submitForm(event, fn) {
    event?.preventDefault();

    const button = event?.submitter;

    if (button) button.disabled = true;

    try {
        await run(fn);
    } finally {
        if (button) button.disabled = false;
    }
}


// ==========================================
// 5. LANGUAGE AND NAVIGATION
// ==========================================

function applyLanguage() {
    document.documentElement.lang = language;
    document.documentElement.dir = tr("ltr", "rtl");

    document.querySelectorAll("[data-i18n]").forEach(el => {
        if (translations[el.dataset.i18n]) {
            el.textContent = t(el.dataset.i18n);
        }
    });

    document.querySelectorAll("[data-placeholder]").forEach(el => {
        if (translations[el.dataset.placeholder]) {
            el.placeholder = t(el.dataset.placeholder);
        }
    });

    text("languageButton", tr("العربية", "English"));

    updateAccountUI();
    translateProfile();
}

function toggleLanguage() {
    language = tr("ar", "en");

    localStorage.setItem("athar-language", language);

    applyLanguage();
    renderCityOptions();
    renderCities();
    renderSites();
    renderCatalog();
    renderSearch();
    renderPlanner();
    renderBookings();
    renderReviews();
    renderAnalytics();
    fillBookingOptions();

    if (state.gallery && $("galleryDialog")?.open) {
        renderGallery(state.gallery);
    }

    if (state.provider && $("providerDialog")?.open) {
        renderProviderDetails(state.provider);
    }

    clearMessage();
}

function show(id, autoLoad = true) {
    if (id === "home") id = "explore";

    if (id === "analytics" && currentUser?.role !== "admin") {
        show("account", false);
        message(t("access_denied"), true);
        return;
    }

    if (id === "bookings" && !currentUser) {
        show("account", false);
        message(t("login_required"), true);
        return;
    }

    activeSection = id;

    document.querySelectorAll("main section").forEach(section => {
        if ([
            "explore", "catalog", "search", "planner",
            "bookings", "reviews", "analytics", "account"
        ].includes(section.id)) {
            section.classList.toggle("active", section.id === id);
        }
    });

    for (const selector of [".hero", ".heritage-strip"]) {
        const element = document.querySelector(selector);

        if (element) {
            element.hidden = id !== "explore";
        }
    }

    document.querySelectorAll("nav button").forEach(button => {
        button.classList.toggle(
            "selected",
            button.getAttribute("onclick")?.includes("'" + id + "'") ||
            button.dataset.section === id
        );
    });

    clearMessage();

    window.scrollTo({ top: 0, behavior: "smooth" });

    if (!autoLoad) return;

    if (id === "explore") run(loadSites);
    if (id === "catalog") run(loadTours);
    if (id === "reviews") run(loadReviews);

    if (id === "bookings") {
        run(async () => {
            if (currentUser?.role === "visitor") {
                await updateBookingFields();
                await loadBookings();
            } else {
                await loadManagedBookings();
            }
        });
    }
}


// ==========================================
// 6. PHOTOS AND GALLERIES
// ==========================================

function validImageURL(url) {
    return (
        typeof url === "string" &&
        /^\/assets\/(?:images|heritage_photos)\/[a-zA-Z0-9/_-]+\.(jpg|jpeg|png|webp)$/i.test(url)
    );
}

function safeLink(value) {
    try {
        const url = new URL(value);

        return ["https:", "http:"].includes(url.protocol)
            ? url.href
            : null;
    } catch {
        return null;
    }
}

function galleryOf(item) {
    return [
        ...listOf(item?.gallery),
        ...listOf(item?.photos)
    ].filter(
        (photo, index, array) =>
            photo &&
            validImageURL(photo.url) &&
            array.findIndex(x => x?.url === photo.url) === index
    );
}

function imageMarkup(item) {
    const photo = galleryOf(item)[0];

    return photo
        ? `<img src="${e(photo.url)}"
                alt="${e(nameOf(item))}"
                loading="lazy">`
        : `<div class="photo-placeholder">
                ${e(nameOf(item))}
           </div>`;
}

function photoCredits(photo) {
    const source = safeLink(photo.source);
    const license = safeLink(photo.license_url);

    return `
        ${e(photo.author || photo.artist || "")}
        ${e(photo.license || "")}

        ${source ? `
            <a href="${e(source)}"
               target="_blank"
               rel="noopener noreferrer">
                ${e(t("source"))}
            </a>
        ` : ""}

        ${license ? `
            <a href="${e(license)}"
               target="_blank"
               rel="noopener noreferrer">
                ${e(t("license"))}
            </a>
        ` : ""}
    `;
}

function renderGallery(item) {
    state.gallery = item;

    const photos = galleryOf(item);

    text("galleryTitle", nameOf(item));
    text("galleryDescription", descriptionOf(item));

    put(
        "galleryImages",
        photos.length
            ? photos.map(photo => `
                <figure>
                    <img src="${e(photo.url)}"
                         alt="${e(nameOf(item))}"
                         loading="lazy">

                    <figcaption>
                        ${photoCredits(photo)}
                    </figcaption>
                </figure>
            `).join("")
            : `<div class="empty-state">
                 ${e(t("no_photos"))}
               </div>`
    );

    put(
        "galleryCredits",
        photos.map(photo => `
            <p>
                ${e(photo.title || "")}
                ${photoCredits(photo)}
            </p>
        `).join("")
    );
}

function openGallery(type, id) {
    if (id === undefined) {
        id = type;
        type = "site";
    }

    const items = type === "city"
        ? state.cities
        : [
            ...state.allSites,
            ...state.sites,
            ...state.searchResults.map(x => x.data || x),
            ...listOf(state.planner?.suggested_sites)
        ];

    const item = items.find(x => x?._id === id);

    if (!item) return;

    renderGallery(item);

    const dialog = $("galleryDialog");

    if (dialog && !dialog.open) {
        dialog.showModal();
    }
}

function closeGallery() {
    $("galleryDialog")?.close();
}

document.addEventListener("error", event => {
    if (!(event.target instanceof HTMLImageElement)) return;

    const placeholder = document.createElement("div");

    placeholder.className = "photo-placeholder";
    placeholder.textContent = event.target.alt || t("no_photos");

    event.target.replaceWith(placeholder);
}, true);


// ==========================================
// 7. CITIES AND HERITAGE SITES
// ==========================================

function renderCityOptions() {
    const filter = val("cityFilter");
    const planner = val("plannerCity");

    const options = state.cities.map(city => `
        <option value="${e(city._id)}">
            ${e(nameOf(city))}
        </option>
    `).join("");

    put(
        "cityFilter",
        `<option value="">${e(t("all_cities"))}</option>` +
        options
    );

    put("plannerCity", options);
    setVal("cityFilter", filter);

    if (state.cities.some(city => city._id === planner)) {
        setVal("plannerCity", planner);
    }
}

function renderCities() {
    render("cityResults", state.cities, city => `
        <article class="city-card">

            <div class="city-image">
                ${imageMarkup(city)}
            </div>

            <div class="city-content">
                <h3>${e(nameOf(city))}</h3>

                <p>
                    ${state.allSites.filter(s =>
                        s.city_id === city._id
                    ).length}
                    ${e(t("historic_sites"))}
                </p>

                <button type="button"
                        data-city="${e(city._id)}">
                    ${e(t("view_sites"))}
                </button>

                <button type="button"
                        data-gallery-type="city"
                        data-gallery-id="${e(city._id)}">
                    ${e(t("view_photos"))}
                </button>
            </div>

        </article>
    `);
}

function siteCard(site) {
    if (!site) return "";

    const archival = [
        "C012", "C013", "C014", "C015", "C016"
    ].includes(site.city_id) || site.heritage_only;

    return `
        <article class="destination-card">

            <div class="destination-image">
                ${imageMarkup(site)}

                <span class="image-badge">
                    ${e(categoryOf(site.category))}
                </span>

                <span class="photo-count">
                    ${galleryOf(site).length}
                    ${e(t("photos"))}
                </span>
            </div>

            <div class="destination-content">

                <span class="location">
                    ${e(cityName(site.city_id))}
                    · ${e(t("palestine"))}
                </span>

                <h3>${e(nameOf(site))}</h3>

                <p>${e(descriptionOf(site))}</p>

                ${site.similar_visitors != null ? `
                    <p>${language === "ar" ? "زوار باهتمامات مشتركة زاروا الموقع" : "Visitors with shared interests who visited"}: ${e(site.similar_visitors)}</p>
                ` : ""}

                ${archival ? `
                    <small>${e(t("archive_notice"))}</small>
                ` : ""}

                <div class="card-actions">

                    <button type="button"
                            data-gallery-type="site"
                            data-gallery-id="${e(site._id)}">
                        ${e(t("view_photos"))}
                    </button>

                    ${archival ? "" : `
                        <button type="button"
                                class="outline-button"
                                data-plan-city="${e(site.city_id)}">
                            ${e(t("plan_visit"))}
                        </button>
                    `}

                </div>

            </div>

        </article>
    `;
}

function renderSites() {
    render("siteResults", state.sites, siteCard);
}

async function loadCities() {
    state.cities = listOf(await api("/cities"), "cities");

    renderCityOptions();
    renderCities();
}

async function loadSites() {
    loading("siteResults");

    const params = new URLSearchParams();

    if (val("cityFilter")) {
        params.set("city_id", val("cityFilter"));
    }

    if (val("categoryFilter")) {
        params.set("category", val("categoryFilter"));
    }

    state.sites = listOf(
        await api("/sites?" + params),
        "sites"
    );

    renderSites();
}

async function exploreCity(id) {
    show("explore", false);

    setVal("cityFilter", id);
    setVal("categoryFilter", "");

    await loadSites();

    $("heritageSites")?.scrollIntoView({
        behavior: "smooth"
    });
}

async function loadRecommendations() {
    if (!requireLogin()) return;

    const result = await api("/recommendations");

    // ATHAR: recommendation evidence
    state.sites = listOf(result, "recommendations")
        .map(x => ({
            ...(x.site || x.data || x),
            similar_visitors: x.similar_visitors ?? 0
        }))
        .filter(x => x._id);

    renderSites();
}


// ==========================================
// 8. TOURS AND PROVIDERS
// ==========================================

function bookingButton(type, id) {
    return `
        <button type="button"
                data-book-type="${e(type)}"
                data-book-id="${e(id)}">
            ${e(t("book_now"))}
        </button>
    `;
}

function tourAvailable(tour) {
    if (!tour?.scheduled_at) return false;

    let raw = String(tour.scheduled_at);

    if (!/(Z|[+-]\d\d:\d\d)$/.test(raw)) {
        raw += "Z";
    }

    return (
        Number(tour.available_seats) > 0 &&
        new Date(raw).getTime() > Date.now()
    );
}

function tourCard(tour) {
    return card(`
        <span class="badge">${e(t("tour"))}</span>

        <h3>${e(nameOf(tour))}</h3>

        <p>
            ${e(t("price"))}:
            ${e(tour.price ?? tour.price_per_person)}
            ${e(t("ils"))}
        </p>

        <p>
            ${e(t("duration"))}:
            ${e(tour.duration_minutes ?? tour.duration_min)}
            ${e(t("minutes"))}
        </p>

        <p>
            ${e(t("available_seats"))}:
            ${e(tour.available_seats)}
        </p>

        <p>
            ${e(t("scheduled"))}:
            ${e(formatDate(tour.scheduled_at))}
        </p>

        ${tourAvailable(tour)
            ? bookingButton("tour", tour._id)
            : `<button disabled>${e(t("unavailable"))}</button>`
        }
    `);
}

function providerServices(provider) {
    const ar = {
        WiFi: "إنترنت لاسلكي",
        Breakfast: "وجبة إفطار"
    };

    return [...new Set([
        ...listOf(provider["services_" + language]),
        ...listOf(provider.services).map(service =>
            language === "ar"
                ? ar[service] || service
                : service
        )
    ])];
}

function serviceMarkup(provider) {
    const services = providerServices(provider);

    return `
        <h4>${e(t("services"))}</h4>

        ${services.length
            ? `<ul>
                 ${services.map(service =>
                     `<li>${e(localized(service))}</li>`
                 ).join("")}
               </ul>`
            : `<p>${e(t("no_services"))}</p>`
        }
    `;
}

function languagesOf(provider) {
    return Array.isArray(provider.languages)
        ? provider.languages.map(item =>
            tr(item, languageNames[item] || item)
        ).join(" · ")
        : localized(provider.languages);
}

function detailsButton(provider) {
    return `
        <button type="button"
                class="outline-button"
                data-provider-details="${e(provider._id)}">
            ${e(t("view_details"))}
        </button>
    `;
}

function guideCard(provider) {
    return card(`
        <span class="badge">${e(t("guide"))}</span>

        <h3>${e(nameOf(provider))}</h3>

        <p>${e(cityName(provider.city_id))}</p>
        <p>${e(descriptionOf(provider))}</p>

        <p>
            ${e(t("languages"))}:
            ${e(languagesOf(provider))}
        </p>

        ${serviceMarkup(provider)}
        ${detailsButton(provider)}
    `);
}

function stayCard(provider) {
    return card(`
        <span class="badge">${e(t("guesthouse"))}</span>

        <h3>${e(nameOf(provider))}</h3>

        <p>${e(cityName(provider.city_id))}</p>
        <p>${e(descriptionOf(provider))}</p>

        <p>
            ${e(provider.price_per_night)}
            ${e(t("ils"))}
            ${e(t("per_night"))}
        </p>

        ${serviceMarkup(provider)}

        <div class="card-actions">

            <button type="button"
                    data-availability="${e(provider._id)}">
                ${e(t("availability"))}
            </button>

            ${bookingButton("stay", provider._id)}
            ${detailsButton(provider)}

        </div>
    `);
}

function renderCatalog() {
    const items = catalogType === "tours"
        ? state.tours
        : catalogType === "guides"
            ? state.guides
            : state.stays;

    const template = catalogType === "tours"
        ? tourCard
        : catalogType === "guides"
            ? guideCard
            : stayCard;

    render("catalogResults", items, template);
}

async function loadTours() {
    catalogType = "tours";

    loading("catalogResults");

    state.tours = listOf(
        await api("/tours"),
        "tours"
    );

    renderCatalog();
}

async function loadGuides() {
    catalogType = "guides";

    loading("catalogResults");

    state.guides = listOf(
        await api("/guides"),
        "guides", "providers"
    );

    renderCatalog();
}

async function loadStays() {
    catalogType = "stays";

    loading("catalogResults");

    state.stays = listOf(
        await api("/guesthouses"),
        "guesthouses", "providers"
    );

    renderCatalog();
}

function loadGuesthouses() {
    return loadStays();
}

async function loadAvailability(id) {
    const result = await api(
        "/guesthouses/" +
        encodeURIComponent(id) +
        "/availability"
    );

    const resultText = listOf(
        result, "availability", "inventory"
    ).map(item =>
        `${item.date} — ${item.available_rooms} ${t("rooms")}`
    ).join("\n");

    message(resultText || t("no_rooms"));
}


// ==========================================
// 9. PROVIDER PROFILE DETAILS
// ==========================================

function providerDialog() {
    let dialog = $("providerDialog");

    if (!dialog) {
        dialog = document.createElement("dialog");

        dialog.id = "providerDialog";

        dialog.style.cssText = `
            width: min(760px, 92vw);
            max-height: 85vh;
            overflow: auto;
            padding: 25px;
            border: 0;
            border-radius: 16px;
            background: white;
            color: #173e32;
        `;

        document.body.append(dialog);
    }

    return dialog;
}

function renderProviderDetails(data) {
    const provider = data.provider || data;
    const photos = galleryOf(provider);

    const rating = data.average_rating == null
        ? t("no_ratings")
        : Number(data.average_rating).toFixed(1) + " / 5";

    const dialog = providerDialog();

    dialog.innerHTML = `
        <form method="dialog">
            <button type="submit" class="outline-button">
                ${e(t("close"))}
            </button>
        </form>

        <br>

        <span class="badge">
            ${e(t(provider.type))}
        </span>

        <h2>${e(nameOf(provider))}</h2>

        <p>${e(cityName(provider.city_id))}</p>
        <p>${e(descriptionOf(provider))}</p>

        <hr>

        ${serviceMarkup(provider)}

        <h4>${e(t("languages"))}</h4>
        <p>${e(languagesOf(provider))}</p>

        <h4>${e(t("average_ratings"))}</h4>

        <p>
            ${e(rating)}
            · ${e(data.total_reviews ?? 0)}
            ${e(t("reviews"))}
        </p>

        ${provider.price_per_night != null ? `
            <p>
                ${e(provider.price_per_night)}
                ${e(t("ils"))}
                ${e(t("per_night"))}
            </p>
        ` : ""}

        ${listOf(data.covered_sites).length ? `
            <h4>${e(t("covered_sites"))}</h4>

            <ul>
                ${data.covered_sites.map(site =>
                    `<li>${e(
                        typeof site === "string"
                            ? siteName(site)
                            : nameOf(site)
                    )}</li>`
                ).join("")}
            </ul>
        ` : ""}

        ${listOf(data.tours).length ? `
            <h4>${e(t("tours"))}</h4>

            ${data.tours.map(tour =>
                `<p>${e(nameOf(tour))}</p>`
            ).join("")}
        ` : ""}

        <hr>

        <h4>${e(t("photos"))}</h4>

        ${photos.length ? photos.map(photo => `
            <figure>

                <img src="${e(photo.url)}"
                     alt="${e(photo.title || "")}"
                     style="
                        width:100%;
                        max-height:320px;
                        object-fit:cover;
                        border-radius:10px;
                     ">

                <figcaption>
                    ${e(photo.subject_type === "service_area"
                        ? t("service_area")
                        : photo.title || ""
                    )}

                    <p>${photoCredits(photo)}</p>
                </figcaption>

            </figure>
        `).join("") : `<p>${e(t("no_photos"))}</p>`}

        <hr>

        <h4>${e(t("reviews"))}</h4>

        ${listOf(data.reviews).length
            ? data.reviews.map(review => `
                <div class="panel">
                    <p>${e(review.rating)} / 5</p>
                    <p>${e(review.comment)}</p>
                </div>
              `).join("")
            : `<p>${e(t("no_ratings"))}</p>`
        }
    `;
}

async function showProviderDetails(id) {
    state.provider = await api(
        "/providers/" + encodeURIComponent(id)
    );

    renderProviderDetails(state.provider);

    const dialog = providerDialog();

    if (!dialog.open) {
        dialog.showModal();
    }
}


// ==========================================
// 10. SEMANTIC SEARCH
// ==========================================

function heroSearch(event) {
    event?.preventDefault();

    const query = val("heroQuery").trim();

    show("search", false);

    setVal("searchQuery", query);
    setVal("searchType", "sites");

    return run(search);
}

async function search() {
    loading("searchResults");

    const params = new URLSearchParams({
        q: val("searchQuery").trim(),
        search_type: val("searchType") || "sites",
        top_k: "5"
    });

    state.searchResults = listOf(
        await api("/search?" + params),
        "results"
    );

    renderSearch();
}

function renderSearch() {
    render("searchResults", state.searchResults, item => {
        const doc = item.data || item.document || item;

        const label = item.exact_match
            ? t("exact_match")
            : item.score != null
                ? t("similarity") + ": " +
                  Number(item.score).toFixed(3)
                : t("search");

        if (doc.comment != null) {
            return card(`
                <span class="badge">${e(label)}</span>

                <p>${e(doc.comment)}</p>

                <p>
                    ${e(t("rating"))}:
                    ${e(doc.rating)} / 5
                </p>
            `);
        }

        return `
            <div>
                <span class="badge">${e(label)}</span>
                ${siteCard(doc)}
            </div>
        `;
    });
}


// ==========================================
// 11. SMART TRIP PLANNER
// ==========================================

async function planTrip() {
    loading("plannerResults");

    const params = new URLSearchParams({
        city_id: val("plannerCity"),
        budget: val("plannerBudget", "budget"),
        hours: val("plannerHours", "hours"),
        interests: val("plannerInterests", "interests"),
        participants: val("plannerParticipants", "participants") || "1"
    });

    state.planner = await api("/planner?" + params);

    renderPlanner();
}

function renderPlanner() {
    const data = state.planner;

    if (!data) {
        put("plannerResults", "");
        return;
    }

    const plans = data.recommended_plan
        ? [
            data.recommended_plan,
            ...listOf(data.alternatives)
        ]
        : [];

    if (!plans.length) {
        put("plannerResults", `
            <div class="empty-state">
                ${e(t("no_plan"))}
            </div>

            <h3>${e(t("suggested_sites"))}</h3>

            ${listOf(data.suggested_sites)
                .map(x => siteCard(x.site || x))
                .join("")}
        `);

        return;
    }

    put(
        "plannerResults",
        plans.map((plan, index) => {
            const tour = plan.tour || plan;

            const id = plan.tour_id ||
                tour._id ||
                tour.id;

            const sites = listOf(
                plan.sites ||
                plan.included_sites ||
                tour.sites
            );

            const nearby = listOf(
                plan.nearby_suggestions ||
                plan.nearby_sites ||
                plan.nearby
            );

            return `
                <article class="plan-card">

                    <span class="badge">
                        ${e(t(index
                            ? "alternative"
                            : "recommended_plan"
                        ))}
                    </span>

                    <h3>
                        ${e(nameOf({
                            _id: id,
                            name: plan.tour_name ||
                                  tour.name ||
                                  tour.title
                        }))}
                    </h3>

                    <div class="plan-metrics">

                        <div>
                            ${e(t("total_price"))}

                            <strong>
                                ${e(
                                    plan.total_price ??
                                    plan.total_cost ??
                                    tour.total_price ??
                                    "—"
                                )}
                                ${e(t("ils"))}
                            </strong>
                        </div>

                        <div>
                            ${e(t("duration"))}

                            <strong>
                                ${e(
                                    plan.duration_minutes ??
                                    tour.duration_minutes ??
                                    tour.duration_min ??
                                    "—"
                                )}
                                ${e(t("minutes"))}
                            </strong>
                        </div>

                        <div>
                            ${e(t("remaining_budget"))}

                            <strong>
                                ${e(plan.remaining_budget ?? "—")}
                                ${e(t("ils"))}
                            </strong>
                        </div>

                    </div>

                    <p>
                        ${e(t("guide"))}:
                        ${e(nameOf(plan.guide || tour.guide)
                            || plan.guide_name || "")}
                    </p>

                    <p>
                        ${e(t("scheduled"))}:
                        ${e(formatDate(
                            plan.scheduled_at || tour.scheduled_at
                        ))}
                    </p>

                    <h4>${e(t("included_sites"))}</h4>

                    ${sites.map(site => `
                        <p>${e(typeof site === "string"
                            ? siteName(site)
                            : nameOf(site.site || site)
                        )}</p>
                    `).join("")}

                    ${nearby.length ? `
                        <h4>${e(t("nearby_sites"))}</h4>

                        ${nearby.map(site => `
                            <p>${e(typeof site === "string"
                                ? siteName(site)
                                : nameOf(site.site || site)
                            )}</p>
                        `).join("")}
                    ` : ""}

                    ${id ? bookingButton("tour", id) : ""}

                </article>
            `;
        }).join("")
    );
}


// ==========================================
// 12. BOOKINGS
// ==========================================

function fillBookingOptions() {
    const type = val("bookingType");
    const selected = val("targetId");

    const items = type === "tour"
        ? state.tours.filter(tourAvailable)
        : state.stays;

    put(
        "targetId",
        `<option value="">
            ${e(t("select_experience"))}
         </option>` +
        items.map(item => `
            <option value="${e(item._id)}">
                ${e(nameOf(item))}
            </option>
        `).join("")
    );

    if (items.some(item => item._id === selected)) {
        setVal("targetId", selected);
    }
}

async function updateBookingFields() {
    const tour = val("bookingType") === "tour";

    hide("tourFields", !tour);
    hide("stayFields", tour);

    for (const id of [
        "bookingParticipants",
        "checkIn", "checkOut",
        "rooms", "guests"
    ]) {
        if ($(id)) {
            $(id).required = id === "bookingParticipants"
                ? tour
                : !tour;
        }
    }

    if (tour) {
        state.tours = listOf(
            await api("/tours"),
            "tours"
        );
    } else {
        state.stays = listOf(
            await api("/guesthouses"),
            "guesthouses", "providers"
        );
    }

    fillBookingOptions();
}

function requireLogin() {
    if (currentUser) return true;

    show("account", false);

    message(t("login_required"), true);

    return false;
}

async function prepareBooking(type, id) {
    const participants = activeSection === "planner"
        ? state.planner?.participants ||
          val("plannerParticipants", "participants") ||
          1
        : 1;

    if (!currentUser) {
        pendingBooking = {
            type, id, participants
        };

        requireLogin();
        return;
    }

    if (currentUser.role !== "visitor") {
        throw Error(t("access_denied"));
    }

    show("bookings", false);

    setVal("bookingType", type);

    await updateBookingFields();

    setVal("targetId", id);

    if (type === "tour") {
        setVal("bookingParticipants", participants);
    }

    await loadBookings();
}

async function createBooking() {
    if (!requireLogin()) return;

    if (currentUser.role !== "visitor") {
        throw Error(t("access_denied"));
    }

    const body = {
        type: val("bookingType"),
        target_id: val("targetId"),
        participants: Number(val("bookingParticipants") || 1),
        rooms: Number(val("rooms") || 1),
        guests: Number(val("guests") || 1)
    };

    if (body.type === "stay") {
        body.check_in = val("checkIn");
        body.check_out = val("checkOut");
    }

    const result = await api(
        "/bookings", "POST", body
    );

    await loadBookings();
    await updateBookingFields();

    message(
        t("booking_success") +
        "\n" +
        t("booking_id") + ": " +
        (result._id || result.booking_id || result.booking?._id || "")
    );
}

function bookingCard(item) {
    const target = [
        ...state.tours,
        ...state.stays
    ].find(x => x._id === item.target_id);

    const providerId = item.provider_id || (
        item.type === "tour"
            ? target?.guide_id
            : item.target_id
    );

    const provider = (
        item.type === "tour"
            ? state.guides
            : state.stays
    ).find(x => x._id === providerId);

    const providerName = nameOf(provider);

    const actions = [];

    if (["requested", "confirmed"].includes(item.status)) {
        actions.push(["cancelled", "cancel"]);
    }

    if (state.managedBookings && item.status === "requested") {
        actions.push(["confirmed", "confirm"]);
    }

    if (state.managedBookings && item.status === "confirmed") {
        actions.push(["completed", "complete"]);
    }

    return card(`
        <span class="badge">${e(t(item.status))}</span>

        <h3>${e(nameOf(target) || item.target_id)}</h3>

        <p>
            ${e(t(item.type === "tour"
                ? "tour"
                : "accommodation"
            ))}
        </p>

        ${providerId ? `
            <p>
                ${e(t(item.type === "tour"
                    ? "guide"
                    : "guesthouse"
                ))}:
                ${e(providerName || providerId)}
            </p>

            <p>
                ${e(item.type === "tour"
                    ? tr("Guide ID", "رقم المرشد")
                    : tr("Guesthouse ID", "رقم بيت الضيافة")
                )}:
                <bdi>${e(providerId)}</bdi>
            </p>
        ` : ""}

        <p>
            ${e(t("total_price"))}:
            ${e(item.total_price)} ${e(t("ils"))}
        </p>

        <p>
            ${e(t("booking_id"))}:
            ${e(item._id)}
        </p>

        <div class="card-actions">

            ${actions.map(([status, label]) => `
                <button type="button"
                        data-status="${status}"
                        data-booking="${e(item._id)}">
                    ${e(t(label))}
                </button>
            `).join("")}

        </div>
    `);
}

function renderBookings() {
    render("bookingResults", state.bookings, bookingCard);
}

async function loadBookings() {
    if (!requireLogin()) return;

    state.managedBookings = false;

    const activeToken = token;

    const result = await api("/bookings/me");

    if (activeToken !== token) return;

    state.bookings = listOf(result, "bookings");

    renderBookings();
}

async function loadManagedBookings() {
    if (![
        "admin", "guide", "guesthouse_provider"
    ].includes(currentUser?.role)) {
        throw Error(t("access_denied"));
    }

    state.managedBookings = true;

    const activeToken = token;

    const result = await api("/bookings/manage");

    if (activeToken !== token) return;

    state.bookings = listOf(result, "bookings");

    renderBookings();
}

async function updateStatus(id, status) {
    await api(
        "/bookings/" +
        encodeURIComponent(id) +
        "/status",
        "PATCH",
        { status }
    );

    if (state.managedBookings) {
        await loadManagedBookings();
    } else {
        await loadBookings();
        await updateBookingFields();
    }

    message(t("status_success"));
}


// ==========================================
// 13. REVIEWS
// ==========================================

async function loadReviews() {
    state.reviews = listOf(
        await api("/reviews"),
        "reviews"
    );

    renderReviews();
}

function renderReviews() {
    render("reviewResults", state.reviews, review => {
        const target = [
            ...state.allSites,
            ...state.guides,
            ...state.stays
        ].find(x => x._id === review.target_id);

        const rating = Math.max(
            0,
            Math.min(5, Math.round(Number(review.rating) || 0))
        );

        return card(`
            <span class="badge">
                ${e(t("rating"))}: ${rating} / 5
            </span>

            <p style="color:#c4a16a;font-size:23px">
                ${"★".repeat(rating)}
                ${"☆".repeat(5 - rating)}
            </p>

            <h3>
                ${e(nameOf(target) || review.target_id)}
            </h3>

            <p>${e(review.comment)}</p>
        `);
    });
}

async function createReview() {
    if (!requireLogin()) return;

    if (currentUser.role !== "visitor") {
        throw Error(t("access_denied"));
    }

    await api("/reviews", "POST", {
        booking_id: val("reviewBooking"),
        target_type: val("reviewType"),
        target_id: val("reviewTarget"),
        rating: Number(val("rating")),
        comment: val("comment").trim()
    });

    $("reviewForm")?.reset();

    await loadReviews();

    message(t("review_success"));
}


// ==========================================
// 14. ANALYTICS AND PEAK SEASONS
// ==========================================

function barChart(label, items) {
    const max = Math.max(
        1,
        ...items.map(item => Number(item.value) || 0)
    );

    return card(`
        <h3>${e(label)}</h3>

        ${items.length ? items.map(item => {
            const width = Math.max(
                0,
                Math.min(
                    100,
                    (Number(item.value) || 0) / max * 100
                )
            );

            return `
                <p>
                    ${e(item.label)} — ${e(item.value ?? 0)}
                </p>

                <div class="bar">
                    <div style="width:${width}%"></div>
                </div>
            `;
        }).join("") : e(t("no_results"))}
    `);
}

function monthLabel(value) {
    const date = new Date(value + "-01T00:00:00Z");

    return Number.isNaN(date.getTime())
        ? value
        : date.toLocaleDateString(
            tr("en-GB", "ar-PS"),
            {
                month: "long",
                year: "numeric",
                timeZone: "UTC"
            }
        );
}

function peakValues(items, key, formatter) {
    const max = Math.max(
        0,
        ...items.map(item => Number(item.visits) || 0)
    );

    if (max <= 0) return "—";

    return items
        .filter(item => Number(item.visits) === max)
        .map(item => formatter(item[key]))
        .join(tr(", ", "، "));
}

async function loadAnalytics() {
    if (currentUser?.role !== "admin") {
        throw Error(t("access_denied"));
    }

    const params = new URLSearchParams();

    if (val("startDate")) {
        params.set("start_date", val("startDate"));
    }

    if (val("endDate")) {
        params.set("end_date", val("endDate"));
    }

    const activeToken = token;

    const [summary, peaks] = await Promise.all([
        api("/analytics/summary?" + params),
        api("/analytics/peaks?" + params)
    ]);

    if (
        activeToken !== token ||
        currentUser?.role !== "admin"
    ) return;

    state.analytics = {
        ...summary,
        peaks
    };

    renderAnalytics();
}

function renderAnalytics() {
    const data = state.analytics;

    if (!data || currentUser?.role !== "admin") {
        put("analyticsMetrics", "");
        put("analyticsCharts", "");
        return;
    }

    const events = data.booking_events || {};

    const metrics = [
        [t("total_visits"), data.total_visits],
        [t("booking_requests"), events.booking_created || 0],
        [t("confirmed_events"), events.booking_confirmed || 0],
        [t("completed_events"), events.booking_completed || 0]
    ];

    const peaks = data.peaks;

    if (peaks) {
        metrics.push(
            [
                t("peak_month"),
                peakValues(
                    listOf(peaks.monthly_visits),
                    "month",
                    monthLabel
                )
            ],
            [
                t("peak_season"),
                peakValues(
                    listOf(peaks.seasonal_visits),
                    "season",
                    t
                )
            ],
            [
                t("busiest_day"),
                peakValues(
                    listOf(peaks.busiest_days),
                    "day",
                    t
                )
            ]
        );
    }

    put(
        "analyticsMetrics",
        metrics.map(([label, value]) => card(`
            <p>${e(label)}</p>
            <div class="metric">${e(value ?? 0)}</div>
        `)).join("")
    );

    let charts =

        barChart(
            t("popular_sites"),
            listOf(data.popular_sites).map(item => ({
                label: siteName(item.site_id) ||
                       localized(item.name),
                value: item.visits ?? item.count
            }))
        ) +

        barChart(
            t("daily_visits"),
            listOf(data.daily_visits).map(item => ({
                label: item.date || item.day,
                value: item.visits ?? item.count
            }))
        ) +

        barChart(
            t("average_ratings"),
            listOf(data.average_ratings).map(item => ({
                label: item.target_id,
                value: item.average_rating ?? item.rating
            }))
        ) +

        barChart(
            t("booking_events"),
            Object.entries(events).map(([key, value]) => ({
                label: t(key),
                value
            }))
        ) +

        barChart(
            t("lead_time"),
            listOf(data.average_lead_time).map(item => ({
                label: siteName(item.site_id),
                value: item.hours ??
                       item.average_lead_time_hours ??
                       item.avg_lead_time_hours
            }))
        );

    if (peaks) {
        charts +=

            barChart(
                t("monthly_visits"),
                listOf(peaks.monthly_visits).map(item => ({
                    label: monthLabel(item.month),
                    value: item.visits
                }))
            ) +

            barChart(
                t("seasonal_visits"),
                listOf(peaks.seasonal_visits).map(item => ({
                    label: t(item.season),
                    value: item.visits
                }))
            ) +

            barChart(
                t("busiest_days"),
                listOf(peaks.busiest_days).map(item => ({
                    label: t(item.day),
                    value: item.visits
                }))
            );
    }

    put("analyticsCharts", charts);
}


// ==========================================
// 15. AUTHENTICATION
// ==========================================

function switchAuth(mode) {
    hide("loginForm", mode !== "login");
    hide("registerForm", mode !== "register");

    clearMessage();
}

function updateAccountUI() {
    const logged = Boolean(currentUser);
    const visitor = currentUser?.role === "visitor";
    const admin = currentUser?.role === "admin";

    const provider = [
        "guide",
        "guesthouse_provider"
    ].includes(currentUser?.role);

    hide("guestAccount", logged);
    hide("userAccount", !logged);

    hide("navBookings", !(visitor || admin || provider));

    text(
        "navBookings",
        t(admin || provider
            ? "manage_bookings"
            : "my_trips")
    );

    hide("navAnalytics", !admin);
    hide("recommendationButton", !visitor);
    hide("bookingForm", !visitor);
    hide("reviewForm", !visitor);
    hide("myBookingsButton", !visitor);
    hide("manageBookingsButton", !(admin || provider));
    hide("profileManage", !(admin || provider));
    hide("profileAnalytics", !admin);

    for (const id of [
        "profileBookings",
        "profilePlanner",
        "profileReviews"
    ]) {
        hide(id, !visitor);
    }

    text(
        "accountButton",
        logged ? currentUser.name : t("login")
    );

    text(
        "profile",
        logged
            ? currentUser.name + " · " + currentUser.email
            : ""
    );

    text(
        "profileRole",
        logged ? t(currentUser.role) : ""
    );

    text(
        "profileAvatar",
        logged
            ? String(currentUser.name || "").charAt(0).toUpperCase()
            : ""
    );

    hide("profileEditor", !visitor);

    const id = currentUser?.id ||
        currentUser?._id ||
        null;

    if (!visitor || editorUserId !== id) {
        hide("editProfileForm", true);
    }

    editorUserId = id;

    translateProfile();
}

function clearSession() {
    token = null;
    currentUser = null;

    sessionStorage.removeItem("athar-token");

    state.bookings = [];
    state.analytics = null;
    state.managedBookings = false;

    put("bookingResults", "");
    put("analyticsMetrics", "");
    put("analyticsCharts", "");
    put("profileInterests", "");
    put("profileLanguages", "");

    setVal("editProfileName", "");

    hide("editProfileForm", true);

    updateAccountUI();

    if (["bookings", "analytics"].includes(activeSection)) {
        show("account", false);
    }

    switchAuth("login");
}

async function login() {
    const credentials = new URLSearchParams({
        username: val("loginEmail").trim(),
        password: val("loginPassword")
    });

    const result = await api(
        "/auth/login",
        "POST",
        credentials
    );

    token = result.access_token;

    try {
        currentUser = await api("/auth/me");
    } catch (error) {
        clearSession();
        throw error;
    }

    sessionStorage.setItem("athar-token", token);

    setVal("loginPassword", "");

    updateAccountUI();

    if (pendingBooking && currentUser.role === "visitor") {
        const booking = pendingBooking;

        pendingBooking = null;

        await prepareBooking(booking.type, booking.id);

        setVal("bookingParticipants", booking.participants);
    } else {
        pendingBooking = null;
        show("account", false);
    }

    message(t("login_success"));
}

async function register() {
    if (
        $("confirmPassword") &&
        val("registerPassword") !== val("confirmPassword")
    ) {
        throw Error(t("password_mismatch"));
    }

    const email = val("registerEmail").trim();

    await api("/auth/register", "POST", {
        name: val("registerName").trim(),
        email,
        password: val("registerPassword")
    });

    $("registerForm")?.reset();

    switchAuth("login");

    setVal("loginEmail", email);

    message(t("register_success"));
}

async function logout() {
    try {
        if (token) {
            await api("/auth/logout", "POST");
        }
    } finally {
        pendingBooking = null;

        clearSession();

        show("account", false);
    }

    message(t("logout_success"));
}

async function restoreSession() {
    if (!token) {
        updateAccountUI();
        return;
    }

    try {
        currentUser = await api("/auth/me");

        updateAccountUI();
    } catch {
        clearSession();
    }
}


// ==========================================
// 16. VISITOR PROFILE
// ==========================================

function createProfileEditor() {
    const account = $("userAccount");

    if (!account || $("profileEditor")) return;

    const container = document.createElement("div");

    container.id = "profileEditor";
    container.hidden = true;

    container.innerHTML = `
        <div class="panel">
            <button id="editProfileButton"
                    type="button"
                    class="full-button">
            </button>
        </div>

        <form id="editProfileForm"
              class="panel"
              hidden>

            <h2 id="editProfileTitle"></h2>

            <label id="profileNameLabel"
                   for="editProfileName">
            </label>

            <input id="editProfileName"
                   minlength="2"
                   maxlength="100"
                   required>

            <label id="profileInterestsLabel"></label>

            <div id="profileInterests"
                 class="grid"
                 style="gap:8px;margin-top:10px">
            </div>

            <br>

            <label id="profileLanguagesLabel"></label>

            <div id="profileLanguages"
                 class="grid"
                 style="gap:8px;margin-top:10px">
            </div>

            <br>

            <div class="card-actions">

                <button id="saveProfileButton"
                        type="submit">
                </button>

                <button id="cancelProfileButton"
                        type="button"
                        class="outline-button">
                </button>

            </div>

        </form>
    `;

    const anchor = account.querySelector(".profile-panel");

    if (anchor) {
        anchor.after(container);
    } else {
        account.append(container);
    }

    $("editProfileButton").addEventListener(
        "click",
        () => run(loadVisitorProfile)
    );

    $("cancelProfileButton").addEventListener(
        "click",
        () => hide("editProfileForm", true)
    );

    $("editProfileForm").addEventListener(
        "submit",
        event => submitForm(event, saveVisitorProfile)
    );
}

function createCheckbox(group, value, label, checked) {
    const wrapper = document.createElement("label");

    wrapper.style.cssText = `
        display:flex;
        align-items:center;
        gap:12px;
        padding:12px;
        background:#f8f6f0;
        border-radius:9px;
        cursor:pointer;
    `;

    const input = document.createElement("input");

    input.type = "checkbox";
    input.name = group;
    input.value = value;
    input.checked = checked;

    input.style.cssText = `
        width:18px;
        height:18px;
        margin:0;
        accent-color:#173e32;
    `;

    const span = document.createElement("span");

    span.textContent = label;

    wrapper.append(input, span);

    return wrapper;
}

function translateProfile() {
    if (!$("profileEditor")) return;

    const labels = {
        editProfileButton: "edit_profile",
        editProfileTitle: "edit_profile",
        profileNameLabel: "full_name",
        profileInterestsLabel: "interests",
        profileLanguagesLabel: "preferred_languages",
        saveProfileButton: "save_profile",
        cancelProfileButton: "cancel"
    };

    for (const [id, key] of Object.entries(labels)) {
        text(id, t(key));
    }

    document.querySelectorAll(
        'input[name="profileInterest"]'
    ).forEach(input => {
        input.nextElementSibling.textContent = tr(
            input.dataset.english,
            interestNames[input.value] || input.dataset.english
        );
    });

    document.querySelectorAll(
        'input[name="profileLanguage"]'
    ).forEach(input => {
        input.nextElementSibling.textContent = tr(
            input.value,
            languageNames[input.value] || input.value
        );
    });
}

async function loadVisitorProfile() {
    if (currentUser?.role !== "visitor") {
        throw Error(t("access_denied"));
    }

    const activeToken = token;

    const [profile, result] = await Promise.all([
        api("/auth/profile"),
        api("/auth/interests")
    ]);

    if (
        token !== activeToken ||
        currentUser?.role !== "visitor"
    ) return;

    setVal("editProfileName", profile.name);

    put("profileInterests", "");
    put("profileLanguages", "");

    for (const interest of listOf(result, "interests")) {
        const englishName =
            typeof interest.name === "string"
                ? interest.name
                : interest.name_en ||
                  interest.name?.en ||
                  interest._id;

        const node = createCheckbox(
            "profileInterest",
            interest._id,
            tr(
                englishName,
                interestNames[interest._id] || englishName
            ),
            listOf(profile.interest_ids).includes(interest._id)
        );

        node.querySelector("input").dataset.english = englishName;

        $("profileInterests")?.append(node);
    }

    for (const [english, arabic] of Object.entries(languageNames)) {
        $("profileLanguages")?.append(
            createCheckbox(
                "profileLanguage",
                english,
                tr(english, arabic),
                listOf(profile.preferred_languages).includes(english)
            )
        );
    }

    hide("editProfileForm", false);

    translateProfile();

    $("editProfileForm")?.scrollIntoView({
        behavior: "smooth",
        block: "center"
    });
}

async function saveVisitorProfile() {
    if (currentUser?.role !== "visitor") {
        throw Error(t("access_denied"));
    }

    const activeToken = token;

    const checked = name => Array.from(
        document.querySelectorAll(
            `input[name="${name}"]:checked`
        ),
        input => input.value
    );

    const result = await api(
        "/auth/profile",
        "PATCH",
        {
            name: val("editProfileName").trim(),
            interest_ids: checked("profileInterest"),
            preferred_languages: checked("profileLanguage")
        }
    );

    if (activeToken !== token || !currentUser) return;

    Object.assign(currentUser, {
        name: result.name,
        interest_ids: result.interest_ids,
        preferred_languages: result.preferred_languages
    });

    updateAccountUI();

    hide("editProfileForm", true);

    message(t("profile_saved"));
}


// ==========================================
// 17. EVENT HANDLERS
// ==========================================

function bind(id, event, handler) {
    const element = $(id);

    if (element && !element.getAttribute("on" + event)) {
        element.addEventListener(event, handler);
    }
}

function bindForm(id, handler) {
    bind(
        id,
        "submit",
        event => submitForm(event, handler)
    );
}

function bindClick(id, handler) {
    bind(id, "click", event => {
        event.preventDefault();

        run(handler);
    });
}

function bindEvents() {
    const forms = {
        loginForm: login,
        registerForm: register,
        bookingForm: createBooking,
        reviewForm: createReview,
        searchForm: search,
        plannerForm: planTrip,
        analyticsForm: loadAnalytics
    };

    for (const [id, handler] of Object.entries(forms)) {
        bindForm(id, handler);
    }

    for (const [id, handler] of [
        ["searchQuery", search],
        ["plannerCity", planTrip],
        ["startDate", loadAnalytics]
    ]) {
        const form = $(id)?.closest("form");

        if (
            form &&
            !form.getAttribute("onsubmit") &&
            ![
                "searchForm",
                "plannerForm",
                "analyticsForm"
            ].includes(form.id)
        ) {
            form.addEventListener(
                "submit",
                event => submitForm(event, handler)
            );
        }
    }

    const hero = $("heroQuery")?.closest("form");

    if (hero && !hero.getAttribute("onsubmit")) {
        hero.addEventListener("submit", heroSearch);
    }

    bind("cityFilter", "change", () => run(loadSites));

    bind("categoryFilter", "change", () => run(loadSites));

    bind(
        "bookingType",
        "change",
        () => run(updateBookingFields)
    );

    bindClick("languageButton", toggleLanguage);

    bindClick(
        "accountButton",
        () => show("account", false)
    );

    bindClick("recommendationButton", loadRecommendations);

    bindClick("myBookingsButton", loadBookings);

    bindClick("manageBookingsButton", loadManagedBookings);

    bindClick("profileBookings", () => show("bookings"));

    bindClick("profilePlanner", () => show("planner"));

    bindClick("profileReviews", () => show("reviews"));

    bindClick("profileManage", () => show("bookings"));

    bindClick("profileAnalytics", () => show("analytics"));

    bindClick("logoutButton", logout);

    bindClick("closeGallery", closeGallery);

    document.addEventListener("click", event => {
        const button = event.target.closest("button");

        if (!button) return;

        const data = button.dataset;

        let action = null;

        if (data.city) {
            action = () => exploreCity(data.city);
        }

        else if (data.galleryType && data.galleryId) {
            action = () => openGallery(
                data.galleryType,
                data.galleryId
            );
        }

        else if (data.planCity) {
            action = () => {
                show("planner", false);

                setVal("plannerCity", data.planCity);
            };
        }

        else if (data.bookType && data.bookId) {
            action = () => prepareBooking(
                data.bookType,
                data.bookId
            );
        }

        else if (data.availability) {
            action = () => loadAvailability(
                data.availability
            );
        }

        else if (data.providerDetails) {
            action = () => showProviderDetails(
                data.providerDetails
            );
        }

        else if (data.status && data.booking) {
            action = () => updateStatus(
                data.booking,
                data.status
            );
        }

        if (action) {
            event.preventDefault();

            button.disabled = true;

            run(action).finally(() => {
                button.disabled = false;
            });
        }
    });
}


// ==========================================
// 18. INITIALIZE APPLICATION
// ==========================================

async function initialize() {
    createProfileEditor();

    bindEvents();

    applyLanguage();

    show("explore", false);

    loading("cityResults");
    loading("siteResults");

    await restoreSession();

    const requests = [
        ["cities", "/cities", "cities"],
        ["allSites", "/sites", "sites"],
        ["guides", "/guides", "guides", "providers"],
        ["tours", "/tours", "tours"],
        ["stays", "/guesthouses", "guesthouses", "providers"]
    ];

    const results = await Promise.allSettled(
        requests.map(item => api(item[1]))
    );

    const failures = [];

    results.forEach((result, index) => {
        const [key, , ...keys] = requests[index];

        if (result.status === "fulfilled") {
            state[key] = listOf(result.value, ...keys);
        } else {
            failures.push(
                result.reason?.message ||
                String(result.reason)
            );
        }
    });

    state.sites = state.allSites;

    text("cityCount", state.cities.length);
    text("siteCount", state.allSites.length);
    text("guideCount", state.guides.length);
    text("tourCount", state.tours.length);

    renderCityOptions();
    renderCities();
    renderSites();
    renderCatalog();
    fillBookingOptions();
    updateAccountUI();

    if (failures.length) {
        message(failures.join("\n"), true);
    }
}

if (document.readyState === "loading") {
    document.addEventListener(
        "DOMContentLoaded",
        () => run(initialize),
        { once: true }
    );
} else {
    run(initialize);
}
 
// ==========================================
// 19. INTEGRATED SITE DETAILS
// ==========================================

(() => {

    if (document.getElementById("siteDetailsDialog")) {
        return;
    }

    const translate = (en, ar) =>
        language === "ar" ? ar : en;

    // Add Details Button

    const originalSiteCard = siteCard;

    siteCard = function(site) {

        if (!site) return "";

        return originalSiteCard(site).replace(
            /<\/article>\s*$/,
            `
                <div style="padding:12px">

                    <button
                        type="button"
                        class="full-button"
                        data-site-details="${e(site._id)}">

                        ${translate(
                            "View Details",
                            "عرض التفاصيل"
                        )}

                    </button>

                </div>

            </article>
            `
        );
    };


    // Create Details Window

    const dialog = document.createElement("dialog");

    dialog.id = "siteDetailsDialog";

    dialog.style.cssText = `
        width:min(850px,92vw);
        max-height:85vh;
        overflow:auto;
        padding:25px;
        border:0;
        border-radius:16px;
        background:white;
        color:#173e32;
    `;

    document.body.append(dialog);

    let requestNumber = 0;


    function closeButton() {

        return `
            <form method="dialog">

                <button
                    type="submit"
                    class="outline-button">

                    ${translate("Close", "إغلاق")}

                </button>

            </form>
        `;
    }


    // Render Related Sites

    function relatedSites(items) {

        if (!items.length) {

            return `<p>${e(t("no_results"))}</p>`;
        }

        return items.map(item => {

            const site = item.site || item;

            return `
                <article class="card">

                    <h3>${e(nameOf(site))}</h3>

                    <p>
                        ${e(cityName(site.city_id))}
                    </p>

                    <p>
                        ${e(descriptionOf(site))}
                    </p>

                    ${item.similarity != null ? `

                        <p>
                            ${translate(
                                "Similarity",
                                "درجة التشابه"
                            )}

                            ${e(
                                Number(item.similarity)
                                    .toFixed(3)
                            )}
                        </p>

                    ` : ""}

                    <button
                        type="button"
                        data-site-details="${e(site._id)}">

                        ${translate(
                            "View Details",
                            "عرض التفاصيل"
                        )}

                    </button>

                </article>
            `;

        }).join("");
    }


    // Render Site Details

    function renderSiteDetails(data) {

        const site = data.site;

        const statistics = data.statistics || {};

        const photos = galleryOf(site);

        const rating =
            statistics.average_rating == null

                ? translate(
                    "No ratings yet",
                    "لا توجد تقييمات بعد"
                  )

                : Number(
                    statistics.average_rating
                  ).toFixed(1) + " / 5";

        dialog.innerHTML = `

            ${closeButton()}

            <br>

            <span class="badge">

                ${e(categoryOf(site.category))}

            </span>

            <h2>${e(nameOf(site))}</h2>

            <p>
                ${e(
                    nameOf(data.city) ||
                    cityName(site.city_id)
                )}
            </p>

            <p>${e(descriptionOf(site))}</p>

            ${[
                "C012", "C013", "C014",
                "C015", "C016"
            ].includes(site.city_id) ||
            site.heritage_only

                ? `<p>${e(t("archive_notice"))}</p>`

                : ""

            }

            <hr>

            <h3>
                ${translate("Photos", "الصور")}
            </h3>

            ${photos.length ? photos.map(photo => `

                <figure>

                    <img
                        src="${e(photo.url)}"
                        alt="${e(nameOf(site))}"
                        style="
                            width:100%;
                            max-height:350px;
                            object-fit:cover;
                            border-radius:12px;
                        ">

                    <figcaption>
                        ${photoCredits(photo)}
                    </figcaption>

                </figure>

            `).join("") : `

                <p>${e(t("no_photos"))}</p>

            `}


            <hr>

            <h3>
                ${translate(
                    "Tourism Statistics",
                    "الإحصائيات السياحية"
                )}
            </h3>

            <p>
                ${translate(
                    "Statistics period",
                    "فترة الإحصائيات"
                )}

                ${e(statistics.period_days ?? 365)}

                ${translate("days", "يوم")}
            </p>

            <div class="plan-metrics">

                <div>

                    ${e(t("total_visits"))}

                    <strong>
                        ${e(statistics.total_visits ?? 0)}
                    </strong>

                </div>

                <div>

                    ${e(t("average_ratings"))}

                    <strong>${e(rating)}</strong>

                </div>

            </div>


            <hr>

            <h3>

                ${translate(
                    "Nearby Heritage Sites",
                    "المواقع التراثية القريبة"
                )}

            </h3>

            ${relatedSites(data.nearby_sites || [])}


            <hr>

            <h3>

                ${translate(
                    "Local Guides",
                    "المرشدون السياحيون"
                )}

            </h3>

            ${(data.guides || []).length

                ? data.guides.map(guide => `

                    <article class="card">

                        <h3>${e(nameOf(guide))}</h3>

                        <p>
                            ${e(descriptionOf(guide))}
                        </p>

                        <p>

                            ${e(t("languages"))}

                            ${e(languagesOf(guide))}

                        </p>

                    </article>

                `).join("")

                : `<p>${e(t("no_results"))}</p>`

            }


            <hr>

            <h3>

                ${translate(
                    "Semantically Similar Sites",
                    "المواقع المتشابهة دلاليًا"
                )}

            </h3>

            ${relatedSites(data.similar_sites || [])}

            <hr>
            <h3>${translate("Top Visitor Reviews", "أبرز تقييمات الزوار")}</h3>
            ${(data.top_reviews || []).length
                ? data.top_reviews.map(review => `
                    <article class="card">
                        <strong>${e(review.rating)} / 5</strong>
                        <p>${e(review.comment || "")}</p>
                    </article>
                `).join("")
                : `<p>${translate("No reviews yet", "لا توجد تقييمات بعد")}</p>`}


            <hr>

            <h3>

                ${translate(
                    "Data Integration",
                    "تكامل قواعد البيانات"
                )}

            </h3>

            <div style="
                display:flex;
                flex-wrap:wrap;
                gap:8px;
            ">

                ${(data.data_sources || []).map(
                    database => `

                        <span class="badge">
                            ${e(database)}
                        </span>

                    `
                ).join("")}

                <span class="badge">
                    Redis Cache
                </span>

            </div>

        `;

        dialog.scrollTop = 0;
    }


    // Fetch Integrated Data

    async function openSiteDetails(id) {

        const request = ++requestNumber;

        dialog.innerHTML = `

            ${closeButton()}

            <h3>
                ${translate(
                    "Loading site details...",
                    "جارٍ تحميل تفاصيل الموقع..."
                )}
            </h3>

        `;

        if (!dialog.open) {

            dialog.showModal();
        }

        try {

            const data = await api(
                "/sites/" +
                encodeURIComponent(id) +
                "/details"
            );

            if (
                request !== requestNumber ||
                !dialog.open
            ) {
                return;
            }

            renderSiteDetails(data);

        } catch (error) {

            if (
                request !== requestNumber ||
                !dialog.open
            ) {
                return;
            }

            dialog.innerHTML = `

                ${closeButton()}

                <p>${e(error.message)}</p>

                <button
                    type="button"
                    data-site-details="${e(id)}">

                    ${translate(
                        "Try Again",
                        "إعادة المحاولة"
                    )}

                </button>

            `;
        }
    }


    // Handle Details Button

    document.addEventListener("click", event => {

        const button = event.target.closest(
            "[data-site-details]"
        );

        if (!button) return;

        event.preventDefault();

        openSiteDetails(
            button.dataset.siteDetails
        );
    });


    dialog.addEventListener("close", () => {

        requestNumber++;
    });


    // Refresh Existing Cards

    if (state.sites.length) {
        renderSites();
    }

    if (state.searchResults.length) {
        renderSearch();
    }

})();
