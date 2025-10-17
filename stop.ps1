# stop.ps1 (ASCII-safe)
# Stops PositivePrabhakar FastAPI server if running.

$ProjectPath = "D:\PositivePrabhakar"
$PidFile = Join-Path $ProjectPath "start.pid"

if (-not (Test-Path $PidFile)) {
    Write-Output "No PID file found - server might not be running."
    exit 0
}

try {
    $pid = Get-Content $PidFile -ErrorAction Stop
    $p = Get-Process -Id $pid -ErrorAction Stop
    Write-Output ("Stopping PositivePrabhakar server (PID {0})..." -f $pid)
    Stop-Process -Id $pid -Force -ErrorAction Stop
    Remove-Item $PidFile -ErrorAction SilentlyContinue
    Write-Output "Server stopped successfully."
} catch {
    Write-Output "Server not found or already stopped. Cleaning up PID file."
    Remove-Item $PidFile -ErrorAction SilentlyContinue
}
