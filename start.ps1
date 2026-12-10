$ErrorActionPreference = 'Stop'
if (-not (Get-Command docker -ErrorAction SilentlyContinue)) { throw 'Docker Desktop / Docker CLI was not found. Install and start Docker Desktop first.' }
if (-not (Test-Path '.env')) { Copy-Item '.env.example' '.env'; Write-Host 'Created .env from .env.example. Review secrets before sharing this project.' -ForegroundColor Yellow }
docker compose up --build -d
if ($LASTEXITCODE -ne 0) { throw 'Docker Compose failed to start. Review the error above.' }
Write-Host 'Waiting for the API container...' -ForegroundColor Cyan
$ready = $false
for ($i=0; $i -lt 30; $i++) {
  try { docker compose exec -T backend node -e "fetch('http://localhost:5000/health').then(r=>process.exit(r.ok?0:1)).catch(()=>process.exit(1))"; if ($LASTEXITCODE -eq 0) { $ready = $true; break } } catch {}
  Start-Sleep -Seconds 2
}
if (-not $ready) { throw 'API did not become ready. Run: docker compose logs backend postgres' }
docker compose exec -T backend node dist/db/seed.js
if ($LASTEXITCODE -ne 0) { throw 'Demo data seeding failed. Check backend logs.' }
docker compose ps
Write-Host 'RouteSphere is ready: http://localhost:3004' -ForegroundColor Green
Write-Host 'Demo login: admin@routesphere.local / RouteSphere@123' -ForegroundColor Green
