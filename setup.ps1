Write-Host "Bắt đầu cài đặt môi trường..."

# 1. Kiểm tra Python version
try {
    python --version
} catch {
    Write-Host "Python chưa được cài. Vui lòng cài đặt Python."
    exit 1
}

# 2. Tạo virtual environment nếu chưa có
if (-Not (Test-Path ".venv")) {
    Write-Host "Tạo virtual environment..."
    python -m venv .venv
}

# 3. Kích hoạt virtualenv
& ".\.venv\Scripts\Activate.ps1"

# 4. Cập nhật pip
pip install --upgrade pip

# 5. Cài đặt dependencies
Write-Host "Cài đặt dependencies từ requirements.txt..."
pip install -r requirements.txt

# 6. Kiểm tra Redis server
try {
    $ping = redis-cli ping
    if ($ping -eq "PONG") {
        Write-Host "Redis server đang chạy."
    } else {
        Write-Host "Redis server không phản hồi. Vui lòng kiểm tra lại."
    }
} catch {
    Write-Host "Redis chưa được cài hoặc chưa chạy. Vui lòng cài và khởi động Redis."
}

# 7. Tạo database nếu dùng sqlite
if (-Not (Test-Path "instance\runfortime.db")) {
    Write-Host "Tạo database sqlite runfortime.db..."
    New-Item -ItemType Directory -Path "instance" -Force | Out-Null
    New-Item -ItemType File -Path "instance\runfortime.db" | Out-Null
}

# 8. Khởi tạo database schema
Write-Host "Khởi tạo database schema..."
if (-Not (Test-Path "migrations")) {
    flask db init
}
flask db migrate -m "Initial migration"
flask db upgrade

Write-Host "Hoàn tất cài đặt môi trường.`n"

# 9. Đếm ngược thời gian để bắt đầu
Write-Host "Chương trình sẽ bắt đầu sau 5 giây..."
for ($i = 5; $i -ge 1; $i--) {
    Write-Host "Năm $i..."
    Start-Sleep -Seconds 1
}
Write-Host "🚀 Bắt đầu chương trình!"

# 10. Kiểm tra cổng và chạy server
$PORT = 60000
$MAX_PORT = 60100

function Is-Port-In-Use($port) {
    $used = netstat -ano | Select-String ":$port\s"
    return $used -ne $null
}

while (Is-Port-In-Use $PORT) {
    Write-Host "⚠️ Cổng $PORT đã bị chiếm. Đang thử cổng kế tiếp..."
    $PORT++
    if ($PORT -gt $MAX_PORT) {
        Write-Host "❌ Không tìm được cổng khả dụng trong khoảng $PORT-$MAX_PORT."
        exit 1
    }
}

Write-Host "✅ Sử dụng cổng $PORT để chạy server."

# 11. Chạy gunicorn (nếu đã cài qua pip)
gunicorn -b 127.0.0.1:$PORT main:app
