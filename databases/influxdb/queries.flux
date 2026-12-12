// ATHAR - Time Series Analytics

activity = from(bucket: "tourism_events")
    |> range(
        start: 2026-10-01T00:00:00Z,
        stop: 2027-01-01T00:00:00Z
    )
    |> filter(fn: (r) =>
        r._measurement == "tourism_activity"
    )

visits = activity
    |> filter(fn: (r) =>
        r.event_type == "visit_completed" and
        r._field == "count"
    )

// Q1. Most Visited Sites

visits
    |> group(columns: ["site_id"])
    |> sum()
    |> group()
    |> sort(columns: ["_value"], desc: true)
    |> yield(name: "most_visited_sites")


// Q2. Daily Visits

visits
    |> group()
    |> aggregateWindow(
        every: 1d,
        fn: sum,
        createEmpty: false,
        timeSrc: "_start"
    )
    |> yield(name: "daily_visits")


// Q3. Monthly Visits

visits
    |> group()
    |> aggregateWindow(
        every: 1mo,
        fn: sum,
        createEmpty: false,
        timeSrc: "_start"
    )
    |> yield(name: "monthly_visits")


// Q4. Booking Status Analysis

activity
    |> filter(fn: (r) =>
        r._field == "count" and
        r.event_type =~ /^booking_/
    )
    |> group(columns: ["event_type"])
    |> sum()
    |> yield(name: "booking_status")


// Q5. Average Ratings

activity
    |> filter(fn: (r) =>
        (
            r.event_type == "review_submitted" or
            r.event_type == "review_created"
        ) and
        r._field == "rating"
    )
    |> group(columns: ["target_type", "target_id"])
    |> mean()
    |> yield(name: "average_ratings")


// Q6. Booking-to-Visit Lead Time

activity
    |> filter(fn: (r) =>
        r.event_type == "visit_completed" and
        r._field == "lead_time_hours"
    )
    |> group(columns: ["site_id"])
    |> mean()
    |> yield(name: "average_lead_time")