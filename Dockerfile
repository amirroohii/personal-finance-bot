# Dockerfile (ساختار تک-مرحله‌ای و بهینه)

# استفاده از ایمیج کامل‌تر bookworm که نیاز به نصب build-essential را برطرف می‌کند.
FROM python:3.11-bookworm

# تنظیم پوشه کاری
WORKDIR /app

# تنظیم متغیرهای محیطی برای پایتون
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# نصب فقط نیازمندی‌های سیستمی ضروری برای اتصال به PostgreSQL
RUN apt-get update \
    && apt-get install -y --no-install-recommends libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# کپی کردن فایل نیازمندی‌ها
COPY requirements.txt .

# ارتقا pip و نصب پکیج‌های پایتون
RUN pip install --upgrade pip
RUN pip install --no-cache-dir -r requirements.txt

# کپی کردن تمام سورس کد پروژه به داخل کانتینر
# (فایل‌هایی که در .dockerignore لیست شده‌اند، نادیده گرفته می‌شوند)
COPY . .

# دستور پیش‌فرض برای اجرای ربات
CMD ["python", "-m", "src.main"]