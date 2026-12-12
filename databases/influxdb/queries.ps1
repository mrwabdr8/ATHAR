$ErrorActionPreference = "Stop"

$config = Get-Content .env | ConvertFrom-StringData

$url = $config.INFLUXDB_URL
$token = $config.INFLUXDB_TOKEN
$org = $config.INFLUXDB_ORG

$headers = @{
    Authorization = "Token $token"
    Accept = "application/csv"
}

$query = Get-Content `
    .\databases\influxdb\queries.flux -Raw

$uri = "$url/api/v2/query?org=$org"

$result = Invoke-WebRequest `
    -UseBasicParsing `
    -Uri $uri `
    -Method Post `
    -Headers $headers `
    -ContentType "application/vnd.flux" `
    -Body $query

Write-Host "ATHAR Time Series Analytics"
Write-Host $result.Content