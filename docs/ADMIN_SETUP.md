# ساخت مدیر کامل روی دیتابیس درست

فروشنده بدون superuser هم با همان حساب سایت وارد ادمین می‌شود و فقط داده‌های خودش را مدیریت می‌کند.
برای مدیریت کامل کاربران و دسته‌بندی‌ها، superuser جدا بسازید.

## لوکال

در پوشه backend با محیط پایتون پروژه:

```powershell
uv sync
uv run python manage.py migrate
uv run python manage.py createsuperuser
```

نام کاربری، ایمیل، نام نمایشی و رمز خصوصی را وارد کنید. ورود: http://127.0.0.1:8000/admin/

## Neon / Vercel

ساخت کاربر در SQLite محلی، حسابی در Neon ایجاد نمی‌کند. متغیرهای Production را
از داشبورد Vercel به محیط ترمینال امن منتقل کنید (DATABASE_URL، DJANGO_SECRET_KEY،
DJANGO_DEBUG=0 و DJANGO_ALLOWED_HOSTS). آن‌ها را در Git یا چت منتشر نکنید.
پس از اتصال به همان دیتابیس Production، migrate و createsuperuser بالا را اجرا کنید.
در حالت غیرتعاملی نام نمایشی نیز لازم است:

```powershell
# رمز را با ورودی امن بخوانید؛ در خط فرمان یا تاریخچه ننویسید.
$adminSecret = Read-Host 'رمز مدیر' -AsSecureString
$env:DJANGO_SUPERUSER_PASSWORD = [System.Net.NetworkCredential]::new('', $adminSecret).Password
uv run python manage.py createsuperuser --noinput --username YOUR_PRIVATE_ADMIN --email YOUR_EMAIL --display_name 'مدیر سامانه'
Remove-Item Env:DJANGO_SUPERUSER_PASSWORD
```

ورود: https://ham-kharid-backend.vercel.app/admin/login/
اگر حساب از قبل موجود است، ایجاد مجدد نکنید؛ `python manage.py changepassword USERNAME`
را با همان اتصال Neon اجرا کنید. رمز پیش‌فرض عمومی برای superuser ایجاد نشده است.
