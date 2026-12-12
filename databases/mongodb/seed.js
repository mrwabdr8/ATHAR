const athar = db.getSiblingDB("athar_db");

// Insert sample records without creating duplicates
function seed(collection, documents) {
    documents.forEach(doc => {
        athar.getCollection(collection).updateOne(
            { _id: doc._id },
            { $setOnInsert: doc },
            { upsert: true }
        );
    });
}

// 1. Cities
seed("cities", [
    { _id: "C001", name: "Hebron", name_ar: "الخليل", country: "Palestine" },
    { _id: "C002", name: "Bethlehem", name_ar: "بيت لحم", country: "Palestine" },
    { _id: "C003", name: "Jericho", name_ar: "أريحا", country: "Palestine" },
    { _id: "C004", name: "Nablus", name_ar: "نابلس", country: "Palestine" }
]);

// 2. Interests
seed("interests", [
    { _id: "I001", name: "History" },
    { _id: "I002", name: "Architecture" },
    { _id: "I003", name: "Religious Heritage" },
    { _id: "I004", name: "Archaeology" },
    { _id: "I005", name: "Local Markets" },
    { _id: "I006", name: "Traditional Food" }
]);

// 3. Users
seed("users", [
    {
        _id: "V001",
        name: "Ahmad Ali",
        email: "ahmad@example.com",
        password_hash: null,
        role: "visitor",
        interests: ["I001", "I002"],
        languages: ["Arabic", "English"]
    },
    {
        _id: "V002",
        name: "Sara Khaled",
        email: "sara@example.com",
        password_hash: null,
        role: "visitor",
        interests: ["I001", "I003"],
        languages: ["Arabic"]
    },
    {
        _id: "V003",
        name: "Lina Omar",
        email: "lina@example.com",
        password_hash: null,
        role: "visitor",
        interests: ["I004", "I005"],
        languages: ["English"]
    },
    {
        _id: "U002",
        name: "Omar Hassan",
        email: "omar@example.com",
        password_hash: null,
        role: "guide"
    },
    {
        _id: "U003",
        name: "Mona Ali",
        email: "mona@example.com",
        password_hash: null,
        role: "guesthouse_provider"
    },
    {
        _id: "U004",
        name: "Yousef Ahmad",
        email: "yousef@example.com",
        password_hash: null,
        role: "guide"
    },
    {
        _id: "A001",
        name: "Administrator",
        email: "admin@example.com",
        password_hash: null,
        role: "admin"
    }
]);

// 4. Heritage Sites
seed("sites", [
    {
        _id: "S001",
        name: "Hebron Old City",
        name_ar: "البلدة القديمة في الخليل",
        city_id: "C001",
        category: "Historical",
        description: {
            en: "Historic stone buildings, traditional architecture and local markets.",
            ar: "مبان حجرية تاريخية وعمارة تراثية وأسواق شعبية."
        },
        interest_ids: ["I001", "I002", "I005"],
        photos: []
    },
    {
        _id: "S002",
        name: "Ibrahimi Mosque",
        name_ar: "الحرم الإبراهيمي",
        city_id: "C001",
        category: "Religious",
        description: {
            en: "A religious landmark with historical architecture.",
            ar: "معلم ديني وتاريخي يتميز بعمارته."
        },
        interest_ids: ["I001", "I002", "I003"],
        photos: []
    },
    {
        _id: "S003",
        name: "Church of the Nativity",
        name_ar: "كنيسة المهد",
        city_id: "C002",
        category: "Religious",
        description: {
            en: "A historic church and religious heritage site.",
            ar: "كنيسة تاريخية وموقع للتراث الديني."
        },
        interest_ids: ["I001", "I003"],
        photos: []
    },
    {
        _id: "S004",
        name: "Bethlehem Old City",
        name_ar: "البلدة القديمة في بيت لحم",
        city_id: "C002",
        category: "Historical",
        description: {
            en: "Traditional streets, historic buildings and cultural heritage.",
            ar: "شوارع تراثية ومبان تاريخية وتراث ثقافي."
        },
        interest_ids: ["I001", "I002", "I005"],
        photos: []
    },
    {
        _id: "S005",
        name: "Tell es-Sultan",
        name_ar: "تل السلطان",
        city_id: "C003",
        category: "Archaeological",
        description: {
            en: "An archaeological site containing remains of ancient settlements.",
            ar: "موقع أثري يضم بقايا مستوطنات بشرية قديمة."
        },
        interest_ids: ["I001", "I004"],
        photos: []
    },
    {
        _id: "S006",
        name: "Hisham Palace",
        name_ar: "قصر هشام",
        city_id: "C003",
        category: "Archaeological",
        description: {
            en: "Historic palace ruins, mosaics and Islamic architecture.",
            ar: "آثار قصر تاريخي وفسيفساء وعمارة إسلامية."
        },
        interest_ids: ["I001", "I002", "I004"],
        photos: []
    },
    {
        _id: "S007",
        name: "Nablus Old City",
        name_ar: "البلدة القديمة في نابلس",
        city_id: "C004",
        category: "Historical",
        description: {
            en: "Traditional markets, historic buildings and Palestinian food.",
            ar: "أسواق شعبية ومبان تاريخية ومأكولات فلسطينية."
        },
        interest_ids: ["I001", "I005", "I006"],
        photos: []
    },
    {
        _id: "S008",
        name: "Sebastia",
        name_ar: "سبسطية",
        city_id: "C004",
        category: "Archaeological",
        description: {
            en: "Ancient archaeological remains and historical monuments.",
            ar: "آثار قديمة ومعالم تاريخية."
        },
        interest_ids: ["I001", "I004"],
        photos: []
    }
]);

// 5. Providers
seed("providers", [
    {
        _id: "G001",
        owner_user_id: "U002",
        type: "guide",
        name: "Omar Hassan",
        city_id: "C001",
        description: "Heritage tour guide",
        languages: ["Arabic", "English"],
        experience_years: 5,
        covered_sites: ["S001", "S002"],
        services: ["Walking Tours"],
        photos: []
    },
    {
        _id: "G002",
        owner_user_id: "U004",
        type: "guide",
        name: "Yousef Ahmad",
        city_id: "C002",
        description: "Historical and religious tours",
        languages: ["Arabic", "English"],
        experience_years: 4,
        covered_sites: ["S003", "S004"],
        services: ["Guided Tours"],
        photos: []
    },
    {
        _id: "H001",
        owner_user_id: "U003",
        type: "guesthouse",
        name: "Heritage Guesthouse",
        city_id: "C001",
        description: "Traditional Palestinian accommodation",
        rooms: 5,
        price_per_night: 150,
        currency: "ILS",
        services: ["WiFi", "Breakfast"],
        photos: []
    }
]);

// 6. Tours
seed("tours", [
    {
        _id: "T001",
        name: "Hebron Heritage Tour",
        guide_id: "G001",
        site_ids: ["S001", "S002"],
        price: 80,
        currency: "ILS",
        duration_minutes: 180,
        scheduled_at: ISODate("2026-10-15T09:00:00Z"),
        capacity: 15,
        available_seats: 14
    },
    {
        _id: "T002",
        name: "Bethlehem Cultural Tour",
        guide_id: "G002",
        site_ids: ["S003", "S004"],
        price: 100,
        currency: "ILS",
        duration_minutes: 120,
        scheduled_at: ISODate("2026-11-10T09:00:00Z"),
        capacity: 10,
        available_seats: 9
    },
    {
        _id: "T003",
        name: "Hebron Walking Tour",
        guide_id: "G001",
        site_ids: ["S001", "S002"],
        price: 70,
        currency: "ILS",
        duration_minutes: 120,
        scheduled_at: ISODate("2026-12-20T09:00:00Z"),
        capacity: 12,
        available_seats: 12
    }
]);

// 7. Bookings
seed("bookings", [
    {
        _id: "B001",
        visitor_id: "V001",
        type: "tour",
        target_id: "T001",
        participants: 1,
        total_price: 80,
        currency: "ILS",
        status: "completed",
        created_at: ISODate("2026-10-10T08:00:00Z"),
        scheduled_at: ISODate("2026-10-15T09:00:00Z"),
        status_history: [
            {
                status: "requested",
                timestamp: ISODate("2026-10-10T08:00:00Z")
            },
            {
                status: "confirmed",
                timestamp: ISODate("2026-10-10T09:00:00Z")
            },
            {
                status: "completed",
                timestamp: ISODate("2026-10-15T12:00:00Z")
            }
        ]
    },
    {
        _id: "B002",
        visitor_id: "V002",
        type: "tour",
        target_id: "T002",
        participants: 1,
        total_price: 100,
        currency: "ILS",
        status: "completed",
        created_at: ISODate("2026-11-05T08:00:00Z"),
        scheduled_at: ISODate("2026-11-10T09:00:00Z"),
        status_history: [
            {
                status: "requested",
                timestamp: ISODate("2026-11-05T08:00:00Z")
            },
            {
                status: "confirmed",
                timestamp: ISODate("2026-11-06T08:00:00Z")
            },
            {
                status: "completed",
                timestamp: ISODate("2026-11-10T11:00:00Z")
            }
        ]
    },
    {
        _id: "B003",
        visitor_id: "V003",
        type: "stay",
        target_id: "H001",
        check_in: "2026-12-20",
        check_out: "2026-12-22",
        rooms_requested: 1,
        guests: 2,
        total_price: 300,
        currency: "ILS",
        status: "requested",
        created_at: ISODate("2026-12-06T08:00:00Z"),
        status_history: [
            {
                status: "requested",
                timestamp: ISODate("2026-12-06T08:00:00Z")
            }
        ]
    }
]);

// 8. Reviews
seed("reviews", [
    {
        _id: "R001",
        visitor_id: "V001",
        booking_id: "B001",
        target_type: "site",
        target_id: "S001",
        rating: 5,
        comment: "I enjoyed the traditional markets and historic architecture.",
        created_at: ISODate("2026-10-15T13:00:00Z")
    },
    {
        _id: "R002",
        visitor_id: "V001",
        booking_id: "B001",
        target_type: "guide",
        target_id: "G001",
        rating: 5,
        comment: "The guide explained the history very well.",
        created_at: ISODate("2026-10-15T13:10:00Z")
    },
    {
        _id: "R003",
        visitor_id: "V002",
        booking_id: "B002",
        target_type: "site",
        target_id: "S003",
        rating: 4,
        comment: "A wonderful religious and historical experience.",
        created_at: ISODate("2026-11-10T12:00:00Z")
    }
]);

// 9. Visits
seed("visits", [
    {
        _id: "VS001",
        visitor_id: "V001",
        site_id: "S001",
        booking_id: "B001",
        visited_at: ISODate("2026-10-15T09:30:00Z")
    },
    {
        _id: "VS002",
        visitor_id: "V001",
        site_id: "S002",
        booking_id: "B001",
        visited_at: ISODate("2026-10-15T11:00:00Z")
    },
    {
        _id: "VS003",
        visitor_id: "V002",
        site_id: "S003",
        booking_id: "B002",
        visited_at: ISODate("2026-11-10T09:30:00Z")
    },
    {
        _id: "VS004",
        visitor_id: "V002",
        site_id: "S004",
        booking_id: "B002",
        visited_at: ISODate("2026-11-10T10:30:00Z")
    }
]);

// 10. Stay Inventory
seed("stay_inventory", [
    {
        _id: "H001_20261220",
        guesthouse_id: "H001",
        date: "2026-12-20",
        total_rooms: 5,
        available_rooms: 5
    },
    {
        _id: "H001_20261221",
        guesthouse_id: "H001",
        date: "2026-12-21",
        total_rooms: 5,
        available_rooms: 5
    }
]);

// 11. Synchronization Tasks
// Initially empty until synchronization is implemented.

// Display collection counts
print("ATHAR sample data loaded successfully!");

athar.getCollectionNames().sort().forEach(name => {
    print(name + ": " + athar.getCollection(name).countDocuments());
});