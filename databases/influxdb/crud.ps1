$ErrorActionPreference = "Stop"

$config = Get-Content .env | ConvertFrom-StringData

$url = $config.INFLUXDB_URL
$token = $config.INFLUXDB_TOKEN
$org = $config.INFLUXDB_ORG
$bucket = $config.INFLUXDB_BUCKET

$headers = @{
    Authorization = "Token $token"
}

$timestamp = [DateTimeOffset]::UtcNow.ToUnixTimeMilliseconds()

$writeUri = "$url/api/v2/write?org=$org&bucket=$bucket&precision=ms"

$queryUri = "$url/api/v2/query?org=$org"

$deleteUri = "$url/api/v2/delete?org=$org&bucket=$bucket"

function Read-TestEvent {

    $query = @"
from(bucket: "$bucket")
    |> range(start: -1h)
    |> filter(fn: (r) => r._measurement == "athar_crud_test")
    |> filter(fn: (r) => r.event_type == "test_event")
"@

    $result = Invoke-WebRequest `
        -UseBasicParsing `
        -Uri $queryUri `
        -Method Post `
        -Headers $headers `
        -ContentType "application/vnd.flux" `
        -Body $query

    Write-Host $result.Content
}

# 1. CREATE

Write-Host "1. CREATE"

$body = "athar_crud_test,event_type=test_event count=1i $timestamp"

Invoke-WebRequest `
    -UseBasicParsing `
    -Uri $writeUri `
    -Method Post `
    -Headers $headers `
    -ContentType "text/plain" `
    -Body $body | Out-Null

Write-Host "Event created successfully!"

# 2. READ

Write-Host "2. READ"

Read-TestEvent

# 3. UPDATE

Write-Host "3. UPDATE"

$body = "athar_crud_test,event_type=test_event count=5i $timestamp"

Invoke-WebRequest `
    -UseBasicParsing `
    -Uri $writeUri `
    -Method Post `
    -Headers $headers `
    -ContentType "text/plain" `
    -Body $body | Out-Null

Read-TestEvent

# 4. DELETE

Write-Host "4. DELETE"

$deleteBody = @{
    start = [DateTime]::UtcNow.AddHours(-1).ToString("o")
    stop = [DateTime]::UtcNow.AddMinutes(1).ToString("o")
    predicate = '_measurement="athar_crud_test" AND event_type="test_event"'
} | ConvertTo-Json

Invoke-WebRequest `
    -UseBasicParsing `
    -Uri $deleteUri `
    -Method Post `
    -Headers $headers `
    -ContentType "application/json" `
    -Body $deleteBody | Out-Null

# 5. Verify deletion

Write-Host "5. VERIFY DELETION"

Read-TestEvent

Write-Host "InfluxDB CRUD operations completed!"