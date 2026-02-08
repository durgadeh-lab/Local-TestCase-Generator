$model = "llama3.2"
$url = "http://localhost:11434/api/generate"
$body = @{
    model = $model
    prompt = "Are you ready?"
    stream = $false
} | ConvertTo-Json

Write-Host "Checking connection to Ollama ($model)..."

try {
    $response = Invoke-RestMethod -Uri $url -Method Post -Body $body -ContentType "application/json" -ErrorAction Stop
    Write-Host "Success! Response from Ollama:" -ForegroundColor Green
    Write-Host $response.response
    exit 0
} catch {
    Write-Host "Error: Could not connect to Ollama or Model not found." -ForegroundColor Red
    Write-Host $_.Exception.Message
    exit 1
}
