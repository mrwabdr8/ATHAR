$password = (
    (Get-Content .env |
    Where-Object { $_ -match '^REDIS_PASSWORD=' }) `
    -replace '^REDIS_PASSWORD=', ''
)

function Invoke-AtharRedis {
    docker exec -e "REDISCLI_AUTH=$password" `
        athar_redis redis-cli --raw @args
}

# Query 1: Retrieve active session
Write-Host "QUERY 1: Active Session"

Invoke-AtharRedis HGETALL session:demo001

# Query 2: Remaining session lifetime
Write-Host "QUERY 2: Session TTL"

Invoke-AtharRedis TTL session:demo001

# Query 3: Cached heritage site
Write-Host "QUERY 3: Cached Heritage Site"

Invoke-AtharRedis GET site:S001:details

# Query 4: Top visited sites
Write-Host "QUERY 4: Top Visited Sites"

Invoke-AtharRedis ZREVRANGE ranking:sites:all `
    0 4 WITHSCORES

# Query 5: Top visited sites in Hebron

Write-Host "QUERY 5: Top Visited Sites in Hebron"

Invoke-AtharRedis ZINTERSTORE ranking:hebron `
    2 ranking:sites:all city:C001:sites `
    WEIGHTS 1 0 AGGREGATE SUM

Invoke-AtharRedis ZREVRANGE ranking:hebron `
    0 4 WITHSCORES

Invoke-AtharRedis EXPIRE ranking:hebron 300