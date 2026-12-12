from fastapi import Depends
from backend.routers.auth import require_roles

import json

from datetime import date, timedelta
from fastapi import APIRouter, HTTPException

from backend.config import (
    INFLUXDB_BUCKET,
    INFLUXDB_ORG
)

from backend.database.connections import (
    influx_client,
    mongo_db
)

router = APIRouter(tags=["Tourism Analytics"])


@router.get(
    "/analytics/summary",
    dependencies=[Depends(require_roles("admin"))]
)
def analytics_summary(
    start_date: date | None = None,
    end_date: date | None = None
):

    end_date = end_date or date.today()
    start_date = start_date or (
        end_date - timedelta(days=90)
    )

    if start_date > end_date:
        raise HTTPException(400, "Invalid date range")

    stop_date = end_date + timedelta(days=1)

    base = f'''
    from(bucket: {json.dumps(INFLUXDB_BUCKET)})
      |> range(
          start: {start_date}T00:00:00Z,
          stop: {stop_date}T00:00:00Z
      )
      |> filter(fn: (r) =>
          r._measurement == "tourism_activity"
      )
    '''

    def execute(query):

        tables = influx_client.query_api().query(
            query=base + query,
            org=INFLUXDB_ORG
        )

        return [
            record.values
            for table in tables
            for record in table.records
        ]

    # 1. Most Visited Sites

    visits = execute('''
      |> filter(fn: (r) =>
          r._field == "count" and
          r.event_type =~ /visit/ and
          exists r.site_id
      )
      |> group(columns: ["site_id"])
      |> sum()
    ''')

    popular_sites = []

    for row in visits:

        site = mongo_db.sites.find_one({
            "_id": row["site_id"]
        })

        popular_sites.append({
            "site_id": row["site_id"],
            "name": site.get("name", row["site_id"])
                    if site else row["site_id"],
            "visits": int(row["_value"])
        })

    popular_sites.sort(
        key=lambda x: x["visits"],
        reverse=True
    )

    # 2. Daily Visits

    daily = execute('''
      |> filter(fn: (r) =>
          r._field == "count" and
          r.event_type =~ /visit/
      )
      |> group()
      |> aggregateWindow(
          every: 1d,
          fn: sum,
          createEmpty: false,
          timeSrc: "_start"
      )
    ''')

    daily_visits = [
        {
            "date": row["_time"].date().isoformat(),
            "visits": int(row["_value"])
        }
        for row in daily
    ]

    # 3. Booking Events

    bookings = execute('''
      |> filter(fn: (r) =>
          r._field == "count" and
          r.event_type =~ /^booking_/
      )
      |> group(columns: ["event_type"])
      |> sum()
    ''')

    booking_events = {
        row["event_type"]: int(row["_value"])
        for row in bookings
    }

    # 4. Average Ratings

    ratings = execute('''
      |> filter(fn: (r) =>
          r._field == "rating" and
          exists r.target_id and
          exists r.target_type
      )
      |> group(columns: ["target_id", "target_type"])
      |> mean()
    ''')

    average_ratings = [
        {
            "target_id": row["target_id"],
            "target_type": row["target_type"],
            "average_rating": round(row["_value"], 2)
        }
        for row in ratings
    ]

    # 5. Average Booking Lead Time

    lead_time = execute('''
      |> filter(fn: (r) =>
          r._field == "lead_time_hours" and
          exists r.site_id
      )
      |> group(columns: ["site_id"])
      |> mean()
    ''')

    average_lead_time = [
        {
            "site_id": row["site_id"],
            "hours": round(row["_value"], 2)
        }
        for row in lead_time
    ]

    # Final Dashboard Data

    return {
        "source": "InfluxDB + MongoDB",
        "start_date": start_date.isoformat(),
        "end_date": end_date.isoformat(),
        "total_visits": sum(
            s["visits"] for s in popular_sites
        ),
        "popular_sites": popular_sites,
        "daily_visits": daily_visits,
        "booking_events": booking_events,
        "average_ratings": average_ratings,
        "average_lead_time": average_lead_time
    }



# ATHAR PEAK ANALYTICS

from datetime import (
    date as PeakDate,
    datetime as PeakDateTime,
    timedelta as PeakDelta,
    timezone as PeakTimezone
)

from collections import defaultdict
from fastapi import Depends, HTTPException

from backend.config import (
    INFLUXDB_BUCKET,
    INFLUXDB_ORG
)

from backend.database.connections import influx_client
from backend.routers.auth import require_roles


WEEKDAYS = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
]


SEASONS = {
    12: "Winter",
    1: "Winter",
    2: "Winter",
    3: "Spring",
    4: "Spring",
    5: "Spring",
    6: "Summer",
    7: "Summer",
    8: "Summer",
    9: "Autumn",
    10: "Autumn",
    11: "Autumn"
}


@router.get(
    "/peaks" if router.prefix == "/analytics"
    else "/analytics/peaks"
)
def get_tourism_peaks(
    start_date: PeakDate | None = None,
    end_date: PeakDate | None = None,
    user: dict = Depends(require_roles("admin"))
):

    end_date = end_date or PeakDateTime.now(
        PeakTimezone.utc
    ).date()

    start_date = start_date or (
        end_date - PeakDelta(days=89)
    )

    if start_date > end_date:

        raise HTTPException(
            400, "Invalid date range"
        )

    start = start_date.isoformat() + "T00:00:00Z"

    stop = (
        end_date + PeakDelta(days=1)
    ).isoformat() + "T00:00:00Z"


    # Aggregate daily visits from InfluxDB

    query = f'''
    from(bucket: "{INFLUXDB_BUCKET}")
      |> range(
          start: time(v: "{start}"),
          stop: time(v: "{stop}")
      )
      |> filter(fn: (r) =>
          r._measurement == "tourism_activity"
          and r._field == "count"
          and r.event_type =~ /visit/
      )
      |> group()
      |> aggregateWindow(
          every: 1d,
          fn: sum,
          createEmpty: false,
          timeSrc: "_start"
      )
      |> yield(name: "daily_visits")
    '''

    tables = influx_client.query_api().query(
        query=query,
        org=INFLUXDB_ORG
    )

    monthly = defaultdict(int)

    weekdays = {
        day: 0 for day in WEEKDAYS
    }

    seasons = {
        "Winter": 0,
        "Spring": 0,
        "Summer": 0,
        "Autumn": 0
    }

    total_visits = 0

    for table in tables:

        for record in table.records:

            timestamp = record.get_time()

            visits = int(
                record.get_value() or 0
            )

            month = timestamp.strftime("%Y-%m")

            day = WEEKDAYS[timestamp.weekday()]

            season = SEASONS[timestamp.month]

            monthly[month] += visits

            weekdays[day] += visits

            seasons[season] += visits

            total_visits += visits


    monthly_visits = [
        {"month": month, "visits": visits}
        for month, visits in sorted(monthly.items())
    ]

    busiest_days = [
        {"day": day, "visits": visits}
        for day, visits in sorted(
            weekdays.items(),
            key=lambda item: item[1],
            reverse=True
        )
    ]

    seasonal_visits = [
        {"season": season, "visits": visits}
        for season, visits in sorted(
            seasons.items(),
            key=lambda item: item[1],
            reverse=True
        )
    ]

    return {
        "source": "InfluxDB",
        "start_date": start_date.isoformat(),
        "end_date": end_date.isoformat(),
        "timezone": "UTC",
        "total_visits": total_visits,

        "monthly_visits": monthly_visits,

        "busiest_days": busiest_days,

        "seasonal_visits": seasonal_visits,

        "peak_month": max(
            monthly_visits,
            key=lambda item: item["visits"],
            default=None
        ) if total_visits else None,

        "peak_season": (
            seasonal_visits[0]
            if total_visits else None
        ),

        "busiest_day": (
            busiest_days[0]
            if total_visits else None
        )
    }
