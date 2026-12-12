# کتابخانه‌ی اسناد فنی حفاری و عملیات چاه

مجموعه‌ای موضوع‌بندی‌شده از **۱٬۰۶۶ سند** برای استفاده‌ی فنی و آموزشی. فایل‌ها بر اساس موضوع و نقش سند مرتب شده‌اند؛ فایل‌های اصلی حفظ شده‌اند و هیچ فراداده‌ای مانند نویسنده یا سال، بدون پشتوانه‌ی خود سند اضافه نشده است.

| قالب | تعداد |
|---|---:|
| PDF | ۶۳۰ |
| Word (`.doc`, `.docx`) | ۳۸۲ |
| PowerPoint (`.ppt`, `.pptx`) | ۴۲ |
| Excel (`.xls`, `.xlsx`) | ۹ |
| میانبر Windows | ۲ |
| متن ساده | ۱ |

## شروع سریع

- برای جست‌وجوی کل مخزن، از [`CATALOG.csv`](CATALOG.csv) استفاده کنید. فهرست مسیر، قالب، حوزه‌ی موضوعی، اندازه و SHA-256 هر سند را دارد.
- گزارش پاک‌سازی و فایل‌های تکراری: [`CLEANUP_LOG.csv`](CLEANUP_LOG.csv).
- گزارش مقایسه‌ی جفت‌های Word/PDF: [`FORMAT-PAIRS.csv`](FORMAT-PAIRS.csv).
- گزارش نام‌های اصلاح‌شده: [`RENAMING_LOG.csv`](RENAMING_LOG.csv).

## راهنمای پوشه‌ها

| مسیر | محتوا |
|---|---|
| `Drilling/Instructions/` | اینستراکشن‌های اجرایی؛ زیرپوشه‌ی `Daily-Operations/` مجموعه‌ی دستورهای روزانه را نگه می‌دارد |
| `Drilling/Procedures/` | پروسیجرهای اجرایی؛ دسته‌بندی موضوعی |
| `Drilling/Programs/` | برنامه‌های حفاری و عملیات؛ مستقل از اینستراکشن‌ها و پروسیجرها |
| `Well-Operations/Instructions/`، `Well-Operations/Procedures/`، `Well-Operations/Programs/` | همین تفکیک برای اسناد عملیات تکمیل و مداخله‌ی چاه |
| `Drilling/BHA/`، `Drilling/Directional/`، `Drilling/Drill-Bits/` | رشته‌ی حفاری و BHA، حفاری جهت‌دار و مته‌ها |
| `Drilling/Casing-and-Liners/`، `Cementing/`، `Drilling-Fluids-and-Mud/`، `Well-Control/`، `Fishing-and-Stuck-Pipe/` | موضوعات تخصصی حفاری |
| `Drilling/Drilling-Fluids-and-Mud/Reference-Handbook/` | فصل‌ها، نمایه‌ها و منابع راهنمای سیالات؛ از برگه‌های داده‌ی محصول جدا شده‌اند |
| `Drilling/Manuals/`، `Handbooks/`، `Guidelines/`، `Standards-and-API/`، `Training/`، `Reports/` | انواع منبع و سند؛ زیرپوشه‌ها بر اساس حوزه یا سازمان |
| `Well-Operations/`، `Production/`، `Well-Testing-and-DST/` | تکمیل، تعمیر و مداخله‌ی چاه، تولید، آزمون و DST |
| `Geology-and-Reservoir/`، `HSE-and-Safety/`، `Operations/` | زمین‌شناسی، ایمنی و اسناد عملیاتی عمومی |
| `Other/Needs-Review/` | مواردی که دسته‌بندی مطمئنشان ممکن نبود |
| `Other/External-Shortcuts/` | میانبرهای Windows؛ خود فایل میانبر نگه داشته شده و محتوای مقصد آن تضمین‌شده نیست |

### قواعد طبقه‌بندی

- **Instruction** دستور یا گام اجراییِ یک کار است؛ **Procedure** روش اجراییِ مرحله‌به‌مرحله است؛ **Program** طرح یا توالی برنامه‌ریزی‌شده‌ی عملیات است. این سه نوع سند در پوشه‌های جدا نگه داشته می‌شوند.
- دستورهای روزانه زیر `Drilling/Instructions/Daily-Operations/` قرار دارند؛ این پوشه از `Procedures/` و `Programs/` مستقل است.
- اسناد صریحاً نام‌گذاری‌شده به‌عنوان instruction یا procedure از دسته‌های صرفاً موضوعی به پوشه‌ی نوع سند منتقل شده‌اند؛ موارد دوگانه‌ای که عنوانشان «Program and Procedure» است در Programs باقی می‌مانند تا نسخه‌ی برنامه‌ریزی‌شده گم نشود.
- پوشه‌های نوع سند (مانند Manuals یا Training) فقط وقتی استفاده می‌شوند که موضوع سند، دسته‌بندی دقیق‌تری را نقض نکند.
- نام فایل‌ها تا حد امکان خوانا و توصیفی است. الگوی پیشنهادی `عنوان - نویسنده یا سازمان - سال` است؛ اطلاعات نامعلوم حدس زده نمی‌شود و در موارد نامطمئن نام اصلی حفظ می‌شود. اصلاح نام‌ها کامل و یک‌باره نیست: در این مرحله ۲۴ نامِ دارای غلط املایی یا قالب‌بندیِ روشن اصلاح شده و تغییرها در `RENAMING_LOG.csv` ثبت شده‌اند؛ نام‌هایی که اصلاحشان نیازمند حدس درباره‌ی عنوان، چاه، شرکت یا سال باشد عمداً حفظ شده‌اند.

## خروجی‌های ادغام‌شده

نسخه‌های ادغام‌شده در کنار منابع اصلی قرار دارند:

- `Drilling/Cementing/Training/Oil Well Cementing - Lectures 1-2 (Merged).pdf`
- `Drilling/Well-Control/Training/Well Control Course - Chapters 1-6 (Merged).docx`
- `Drilling/BHA/Presentations/Drill String Design and Components - Chapters 1-2 (Merged).pptx`
- `Drilling/Drill-Bits/Presentations/Drill Bit Technology - General and PDC (Merged).pptx`

در ادغام‌ها محتوای متمایز نگه داشته شده و فقط تکرارهای شناسایی‌شده حذف شده‌اند؛ فایل‌های مبنا حذف نشده‌اند.

## پاک‌سازی و محدودیت‌های بررسی

- **۲۰ فایل تکراریِ بایت‌به‌بایت** بر اساس SHA-256 حذف شده‌اند؛ نسخه‌ی باقی‌مانده و دلیل هر مورد در `CLEANUP_LOG.csv` آمده است.
- **۵۵ جفت DOCX/PDF هم‌نام** با استخراج متن غربالگری شده‌اند. شباهت متنی برابری کاملِ صفحه‌آرایی، تصویرها، جدول‌ها یا پیوست‌ها را اثبات نمی‌کند؛ بنابراین هر دو قالب حفظ شده‌اند. ۳۰ DOCX که قبلاً خودکار کنار گذاشته شده بودند از Git بازیابی شدند. جزئیات و امتیازهای مقایسه در `FORMAT-PAIRS.csv` ثبت است.
- `Other/Needs-Review/5- Contact Point.pdf` و `mmsearch.pdf` هرکدام یک صفحه و بدون متن قابل‌استخراج‌اند؛ برای تعیین موضوع باید تصویر صفحه بررسی شود. فایل placeholder یک‌خطی نیز حفظ شده است.
- یک نسخه‌ی فارسی درباره‌ی مبانی شبکه و اینترنت از دسته‌ی حفاری جدا شده است: `Other/Non-Drilling-Needs-Review/Computer and Internet Basics - Farsi (Non-Drilling).pdf`.
- تبدیل گروهی Word و PowerPoint به PDF انجام نشده است؛ ابزار Office و فونت B Nazanin در محیط موجود نبودند. برای فایل‌های فارسی، پس از فراهم‌شدن ابزار و فونت باید راست‌به‌چپ و چیدمان خروجی کنترل شود.
- فایل منبع [`CONE BITS.pptx`](Drilling/Drill-Bits/Presentations/Source-Decks/CONE%20BITS.pptx) هنگام بررسی خطای CRC داشت؛ تا زمان اعتبارسنجی مجدد، برای استخراج محتوا یا ساخت خروجی تازه به آن اتکا نکنید.

## نگه‌داری فهرست

`CATALOG.csv` نمایه‌ای از فایل‌های محتوایی مخزن است و خود گزارش‌ها و README را فهرست نمی‌کند. پس از افزودن، حذف، تغییرنام یا جابه‌جایی اسناد، آن را با `python3 tools/build_catalog.py` به‌روزرسانی و با `python3 tools/build_catalog.py --check` اعتبارسنجی کنید. مقدار SHA-256 برای تشخیص تغییر محتوای فایل است؛ تغییر مسیر به‌تنهایی هش را عوض نمی‌کند.
