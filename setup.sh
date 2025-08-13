#!/bin/bash

echo "Bắt đầu cài đặt môi trường..."

# 1. Kiểm tra python version
python3 --version || { echo "Python3 chưa được cài. Vui lòng cài đặt Python3."; exit 1; }



# 2. Tạo virtual environment (nếu chưa có)
if [ ! -d ".venv" ]; then
  echo "Tạo virtual environment..."
  python3 -m venv .venv
fi



# 3. Kích hoạt virtualenv
source .venv/bin/activate



# 4. Cập nhật pip
pip install --upgrade pip



# 5. Cài đặt dependencies
echo "Cài đặt dependencies từ requirements.txt..."
pip install -r requirements.txt



# 6. Kiểm tra Redis server
if ! redis-cli ping > /dev/null 2>&1; then
  echo "Redis server không chạy hoặc chưa cài đặt. Vui lòng cài và chạy Redis."
else
  echo "Redis server đang chạy."
fi



# 7. Tạo database nếu dùng sqlite (tạo file db rỗng nếu chưa có)
if [ ! -f "runfortime.db" ]; then
  echo "Tạo database sqlite runfortime.db..."
  mkdir -p instance
  touch instance/runfortime.db
fi



# 8. Khởi tạo database schema bằng lệnh migrate nếu có (Alembic hoặc Flask-Migrate)
echo "Khởi tạo database schema..."
if [ ! -d "migrations" ]; then
  flask db init
fi
flask db migrate -m "Initial migration"
flask db upgrade

echo "Hoàn tất cài đặt môi trường."



# 9. Đếm ngược thời gian để bắt đầu
echo "Chương trình sẽ bắt đầu sau 5 giây..."
for i in {5..1}; do
  echo "Năm $i..."
  sleep 1
done
echo "🚀 Bắt đầu chương trình!"



# 10. Chạy app với xử lý Ctrl + C
source .venv/bin/activate



trap ctrl_c INT
function ctrl_c() {
  echo ""
  echo "🛑 Đã nhận tín hiệu Ctrl + C. Đang dừng chương trình..."
  sleep 1
  echo "✅ Đã thoát an toàn."
  exit 0
}



PORT=60000
MAX_PORT=60100

while lsof -i :$PORT > /dev/null 2>&1; do
  echo "⚠️ Cổng $PORT đã bị chiếm. Đang thử cổng kế tiếp..."
  PORT=$((PORT + 1))
  if [ $PORT -gt $MAX_PORT ]; then
    echo "❌ Không tìm được cổng khả dụng trong khoảng $PORT-$MAX_PORT."
    exit 1
  fi
done

echo "✅ Sử dụng cổng $PORT để chạy server."
gunicorn -b 127.0.0.1:$PORT main:app
