# Hamkharid API

راهنمای ساخت superuser محلی یا روی Neon و بازیابی رمز: [ADMIN_SETUP.md](docs/ADMIN_SETUP.md).
ساخت superuser محلی حسابی روی Production ایجاد نمی‌کند؛ اتصال DATABASE_URL باید متعلق به Neon باشد.

## مشخصات تحویل — این قسمت را دانشجو تکمیل کند

- نام و نام خانوادگی: **تکمیل شود**
- شماره دانشجویی: **تکمیل شود**
- زمان نوبت ارائه: **تکمیل شود**؛ کد را چهار ساعت قبل از نوبت فریز کنید.
- ارزش پیشنهادی: خرید مصرف‌کننده با تعداد کم و قیمت عمده در جشنوارهٔ محدود برند.
- سایت: https://ham-kharid-frontend.vercel.app/
- API و ادمین: https://ham-kharid-backend.vercel.app/admin/
- مخزن: https://github.com/mohadesostadhl/ham-kharid-backend
- فرانت‌اند: https://github.com/mohadesostadhl/ham-kharid-frontend
- فروشندهٔ نمونه آنلاین: `catalog_demo` / `Hamkharid-Sample-2026!`؛ فقط برای دادهٔ نمونه.
- خریدار: ثبت‌نام مستقل در سایت؛ مدیر کامل: حساب خصوصی ساخته‌شده با createsuperuser.
- ممیزی: https://ham-kharid-frontend.vercel.app/delivery

Final four-phase delivery, test accounts, admin setup and remaining external steps:
[FINAL_DELIVERY.md](docs/FINAL_DELIVERY.md). AI assistance: [AI_DISCLOSURE.md](AI_DISCLOSURE.md).

Django + Django REST Framework + PostgreSQL. Independent local Git repository.

```powershell
uv sync
docker compose up -d postgres
uv run python manage.py migrate
uv run python manage.py seed_demo
uv run python manage.py runserver 127.0.0.1:8000
```

In another terminal in this folder, run deadline processing:

```powershell
uv run python manage.py process_deadlines --watch
```

Frontend lives in the independent sibling `../frontend` repository.
Open http://127.0.0.1:3000 after starting it. Use the same hostname consistently.

For the Django admin, run `uv run python manage.py createsuperuser` after migrating,
then open http://127.0.0.1:8000/admin/ with the backend running.
See the setup guide for permissions and marketplace management actions.

See [setup and development demo accounts](docs/SETUP_GUIDE.md),
[architecture](docs/ARCHITECTURE.md), [test results](docs/TESTING.md),
and [Persian presentation guide](docs/PRESENTATION_GUIDE.md).

For Neon and Vercel production setup, see [Vercel deployment](docs/VERCEL_DEPLOYMENT.md).
