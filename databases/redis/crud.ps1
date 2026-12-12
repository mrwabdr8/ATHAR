$password = (
    (Get-Content .env |
    Where-Object { $_ -match '^REDIS_PASSWORD=' }) `
    -replace '^REDIS_PASSWORD=', ''
)

function Invoke-AtharRedis {
    docker exec -e "REDISCLI_AUTH=$password" `
        athar_redis redis-cli --raw @args
}

# CREATE
Write-Host "1. CREATE"

Invoke-AtharRedis SET test:site "Heritage Site"

# READ
Write-Host "2. READ"

Invoke-AtharRedis GET test:site

# UPDATE
Write-Host "3. UPDATE"

Invoke-AtharRedis SET test:site "Updated Heritage Site"

Invoke-AtharRedis GET test:site

# DELETE
Write-Host "4. DELETE"

Invoke-AtharRedis DEL test:site

# Verification
Invoke-AtharRedis EXISTS test:site

Write-Host "CRUD operations completed!"