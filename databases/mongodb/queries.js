const athar = db.getSiblingDB("athar_db");

print("QUERY 1: Heritage Sites in Hebron");

printjson(
    athar.sites.find({
        city_id: "C001"
    }).toArray()
);
print("QUERY 2: Top-Rated Heritage Sites");

printjson(
    athar.reviews.aggregate([
        {
            $match: {
                target_type: "site"
            }
        },
        {
            $group: {
                _id: "$target_id",
                average_rating: { $avg: "$rating" },
                total_reviews: { $sum: 1 }
            }
        },
        {
            $lookup: {
                from: "sites",
                localField: "_id",
                foreignField: "_id",
                as: "site"
            }
        },
        {
            $unwind: "$site"
        },
        {
            $project: {
                _id: 0,
                site_name: "$site.name",
                average_rating: 1,
                total_reviews: 1
            }
        },
        {
            $sort: {
                average_rating: -1
            }
        },
        {
            $limit: 5
        }
    ]).toArray()
);
print("QUERY 3: Booking Statistics");

printjson(
    athar.bookings.aggregate([
        {
            $group: {
                _id: "$status",
                total_bookings: { $sum: 1 },
                total_value: { $sum: "$total_price" }
            }
        },
        {
            $sort: {
                total_bookings: -1
            }
        }
    ]).toArray()
);