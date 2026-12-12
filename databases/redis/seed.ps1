$ErrorActionPreference = "Stop"
$OutputEncoding = [System.Text.UTF8Encoding]::new($false)

$password = (
    (Get-Content .env |
    Where-Object { $_ -match '^REDIS_PASSWORD=' }) `
    -replace '^REDIS_PASSWORD=', ''
)

function Invoke-AtharRedis {
    docker exec -e "REDISCLI_AUTH=$password" `
        athar_redis redis-cli --raw @args
}

# 1. Sample Session
Invoke-AtharRedis HSET session:demo001 `
    user_id V001 `
    role visitor `
    language Arabic

Invoke-AtharRedis EXPIRE session:demo001 1800

# 2. Retrieve sites from MongoDB
$sites = docker exec athar_mongodb mongosh athar_db `
    --quiet --eval "JSON.stringify(db.sites.find().toArray())" |
    ConvertFrom-Json

# 3. Cache site details
foreach ($site in $sites) {

    $key = "site:$($site._id):details"

    $json = $site | ConvertTo-Json -Depth 10 -Compress

    $json | docker exec -i `
        -e "REDISCLI_AUTH=$password" `
        athar_redis redis-cli -x SETEX $key 300

    Invoke-AtharRedis ZADD `
        "city:$($site.city_id):sites" 0 $site._id
}

# 4. Cache tour listings
$tours = docker exec athar_mongodb mongosh athar_db `
    --quiet --eval "JSON.stringify(db.tours.find({guide_id:'G001'}).toArray())"

$tours | docker exec -i `
    -e "REDISCLI_AUTH=$password" `
    athar_redis redis-cli -x SETEX tours:C001:list 300

# 5. Retrieve visits from MongoDB
$visits = docker exec athar_mongodb mongosh athar_db `
    --quiet --eval "JSON.stringify(db.visits.find().toArray())" |
    ConvertFrom-Json

# 6. Build site rankings
Invoke-AtharRedis DEL ranking:sites:all

$groups = $visits | Group-Object site_id

foreach ($group in $groups) {
    Invoke-AtharRedis ZADD ranking:sites:all `
        $group.Count $group.Name
}

Write-Host "ATHAR Redis data loaded successfully!"