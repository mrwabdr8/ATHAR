const athar = db.getSiblingDB("athar_db");

const testId = "TEST_" + new ObjectId().toHexString();

// CREATE
print("1. CREATE");

athar.sites.insertOne({
    _id: testId,
    name: "Test Heritage Site",
    city_id: "C001",
    category: "Historical",
    description: {
        en: "Temporary test site"
    },
    interest_ids: ["I001"],
    photos: []
});

// READ
print("2. READ");

printjson(
    athar.sites.findOne({ _id: testId })
);

// UPDATE
print("3. UPDATE");

athar.sites.updateOne(
    { _id: testId },
    {
        $set: {
            name: "Updated Heritage Site"
        }
    }
);

printjson(
    athar.sites.findOne({ _id: testId })
);

// DELETE
print("4. DELETE");

printjson(
    athar.sites.deleteOne({ _id: testId })
);

print("CRUD operations completed!");