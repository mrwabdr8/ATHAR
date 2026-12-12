$ErrorActionPreference = "Stop"

# 1. Load configuration

$config = Get-Content .env | ConvertFrom-StringData

$url = $config.INFLUXDB_URL
$token = $config.INFLUXDB_TOKEN
$org = $config.INFLUXDB_ORG
$bucket = $config.INFLUXDB_BUCKET

# 2. Retrieve MongoDB data

$query = "JSON.stringify({visits:db.visits.find().toArray(),bookings:db.bookings.find().toArray(),reviews:db.reviews.find().toArray(),sites:db.sites.find().toArray()})"

$data = docker exec athar_mongodb mongosh athar_db `
    --quiet --eval $query | ConvertFrom-Json

if ($LASTEXITCODE -ne 0) {
    throw "MongoDB connection failed."
}

# 3. Convert dates to Unix timestamps

function Get-Timestamp($date) {
    return ([DateTimeOffset]$date).ToUnixTimeMilliseconds()
}

$lines = @()

# 4. Visit Events

foreach ($visit in $data.visits) {

    $site = $data.sites |
        Where-Object { $_._id -eq $visit.site_id }

    $booking = $data.bookings |
        Where-Object { $_._id -eq $visit.booking_id }

    $timestamp = Get-Timestamp $visit.visited_at

    $leadTime = (
        [DateTimeOffset]$visit.visited_at -
        [DateTimeOffset]$booking.created_at
    ).TotalHours

    $leadTime = $leadTime.ToString(
        "0.######",
        [System.Globalization.CultureInfo]::InvariantCulture
    )

    $tags = "event_type=visit_completed"
    $tags += ",site_id=$($visit.site_id)"
    $tags += ",city_id=$($site.city_id)"

    $fields = "count=1i"
    $fields += ",lead_time_hours=$leadTime"
    $fields += ',event_id="' + $visit._id + '"'

    $lines += "tourism_activity,$tags $fields $timestamp"
}

# 5. Booking Events

foreach ($booking in $data.bookings) {

    foreach ($status in $booking.status_history) {

        $timestamp = Get-Timestamp $status.timestamp

        $eventType = "booking_$($status.status)"

        if ($status.status -eq "requested") {
            $eventType = "booking_created"
        }

        $tags = "event_type=$eventType"
        $tags += ",target_id=$($booking.target_id)"
        $tags += ",booking_type=$($booking.type)"

        $fields = "count=1i"
        $fields += ',event_id="' +
            $booking._id + '_' + $status.status + '"'

        $lines += "tourism_activity,$tags $fields $timestamp"
    }
}

# 6. Review Events

foreach ($review in $data.reviews) {

    $timestamp = Get-Timestamp $review.created_at

    $tags = "event_type=review_submitted"
    $tags += ",target_type=$($review.target_type)"
    $tags += ",target_id=$($review.target_id)"

    $fields = "count=1i"
    $fields += ",rating=$($review.rating)i"
    $fields += ',event_id="' + $review._id + '"'

    $lines += "tourism_activity,$tags $fields $timestamp"
}

# 7. Write events to InfluxDB

$headers = @{
    Authorization = "Token $token"
}

$body = $lines -join "`n"

$uri = "$url/api/v2/write?org=$org&bucket=$bucket&precision=ms"

$response = Invoke-WebRequest `
    -UseBasicParsing `
    -Uri $uri `
    -Method Post `
    -Headers $headers `
    -ContentType "text/plain; charset=utf-8" `
    -Body $body

# 8. Display results

Write-Host "ATHAR InfluxDB data loaded successfully!"
Write-Host "HTTP Status: $($response.StatusCode)"
Write-Host "Total Events: $($lines.Count)"
Write-Host "Visit Events: $($data.visits.Count)"
Write-Host "Review Events: $($data.reviews.Count)"