const athar = db.getSiblingDB("athar_db");

athar.users.createIndex(
    { email: 1 },
    { unique: true }
);

athar.sites.createIndex(
    { city_id: 1, category: 1 }
);

athar.providers.createIndex(
    { type: 1, city_id: 1 }
);

athar.tours.createIndex(
    { guide_id: 1, scheduled_at: 1 }
);

athar.bookings.createIndex(
    { visitor_id: 1, created_at: -1 }
);

athar.bookings.createIndex(
    { target_id: 1, status: 1 }
);

athar.reviews.createIndex(
    { target_type: 1, target_id: 1, rating: -1 }
);

athar.visits.createIndex(
    { site_id: 1, visited_at: -1 }
);

athar.stay_inventory.createIndex(
    { guesthouse_id: 1, date: 1 },
    { unique: true }
);

athar.sync_tasks.createIndex(
    { status: 1 }
);

print("ATHAR indexes created successfully!");