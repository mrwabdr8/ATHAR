from(bucket: "tourism_events")
    |> range(
        start: 2026-10-01T00:00:00Z,
        stop: 2027-01-01T00:00:00Z
    )
    |> filter(fn: (r) =>
        r._measurement == "tourism_activity" and
        r.event_type == "visit_completed" and
        r._field == "count"
    )
    |> group(columns: ["site_id", "city_id"])
    |> aggregateWindow(
        every: 1d,
        fn: sum,
        createEmpty: false,
        timeSrc: "_start"
    )
    |> set(key: "_measurement", value: "daily_visits")
    |> set(key: "_field", value: "total_visits")
    |> to(
        bucket: "tourism_daily_summary",
        org: "athar"
    )