![SliceEcho · elagrnh signal lab](docs/images/banner.svg)

# SliceEcho

[راهنمای فارسی](#persian) · [Python engine](lab.py) · [Tests](test_lab.py)

Reconstruct a synthetic CT slice from parallel projections and see where streaks come from.

<p dir="rtl">از پرتوهای موازی یک برش مصنوعی سی‌تی بازسازی کن و منشأ رگه‌های تصویر را ببین.</p>

| English · sample run | فارسی · خروجی نمونه |
| --- | --- |
| [![SliceEcho output in English](docs/images/en.png)](docs/images/en.png) | [![خروجی فارسی](docs/images/fa.png)](docs/images/fa.png) |

*These figures use the default simulation and the app’s chart code. Select an image for full size.*

## How many angles does it take to rebuild a slice?

Nine overlapping ellipses define a mathematical phantom. Each view integrates their chord lengths over 144 parallel rays. Stack those detector rows in angular order and the sinogram appears. A ramp filter sharpens each row before linear interpolation and backprojection onto a 96 × 96 grid.

The sharpness slider blends adjacent filtered samples. Display colors clip intensities to [0,1], while the root mean square error uses the full reconstruction.

## Run locally

Use Python 3.10+ and a modern browser. No packages, accounts or network downloads are needed. From the project directory, run

```bash
python app.py
```

Open [http://127.0.0.1:8705/](http://127.0.0.1:8705/) and move a slider. Choose **فارسی** for the right-to-left interface. **Reset** restores the example. Press Ctrl+C in the terminal to stop. If the port is busy, run `python app.py 9000` and use the printed address.

## One experiment

Keep noise at 2 and sharpness at 100%. Raise the view count from **9 to 108**. On the included phantom the RMSE falls from **0.2493 to 0.0591**. Compare the streaks around the small bright disk and the edges of the two dark ellipses.

### Export and explore

Each CSV row contains a pixel position and two intensities, reference and reconstruction. The simplified model has no patient scans, scanner geometry calibration or DICOM input.

The Python calculations live in [lab.py](lab.py). The [local server](app.py) serves a [Canvas renderer](web/charts.js) and a [bilingual interface](web/ui.js). Run the tests from this directory.

```bash
python -m unittest -v
```

> Educational simulation with synthetic examples. No clinical validation or medical use.

<a id="persian"></a>

<h2 dir="rtl">برای بازسازی یک برش به چند زاویه نیاز داریم؟</h2>

<p dir="rtl">نه بیضی روی هم یک جسم فرضی یا فانتوم می‌سازند. در هر زاویه، برنامه طول مسیر عبور ۱۴۴ پرتو موازی از بیضی‌ها را با وزن هر بیضی جمع می‌کند. کنار هم قرار دادن ردیف‌های آشکارساز به ترتیب زاویه، سینوگرام را می‌سازد. پس از فیلتر رمپ، هر ردیف با درون‌یابی خطی روی شبکهٔ ۹۶ در ۹۶ بازتاب داده می‌شود.</p>

<p dir="rtl">با کم کردن وضوح، نمونه‌های مجاور بیشتر با هم ترکیب می‌شوند. برای نمایش، شدت‌ها به بازهٔ صفر تا یک محدودند. محاسبهٔ خطا از همهٔ مقادیر بازسازی استفاده می‌کند.</p>

<h3 dir="rtl">اجرای برنامه</h3>

<p dir="rtl">با پایتون ۳٫۱۰ یا جدیدتر و یک مرورگر به‌روز، برنامه را بدون نصب کتابخانهٔ جانبی اجرا کن. ترمینال را در پوشهٔ پروژه باز کن و دستور زیر را بزن.</p>

```bash
python app.py
```

<p dir="rtl">در مرورگر <a href="http://127.0.0.1:8705/">صفحهٔ محلی پروژه</a> را باز کن و روی «فارسی» بزن. با تغییر هر تنظیم، نتیجه دوباره محاسبه می‌شود. برای برگشت به مثال اولیه روی «بازنشانی» بزن. برای توقف برنامه در ترمینال از Ctrl+C استفاده کن.</p>

<h3 dir="rtl">یک آزمایش کوتاه</h3>

<p dir="rtl">نویز را روی ۲ و وضوح را روی ۱۰۰ درصد بگذار. تعداد نماها را از <b>۹ به ۱۰۸</b> افزایش بده. در فانتوم نمونه خطای بازسازی از **۰٫۲۴۹۳ به ۰٫۰۵۹۱** می‌رسد. به رگه‌های کنار دیسک روشن و لبهٔ دو بیضی تیره دقت کن.</p>

<h3 dir="rtl">خروجی و ادامهٔ کار</h3>

<p dir="rtl">هر ردیف CSV مختصات یک پیکسل و شدت مرجع و بازسازی آن را دارد. مدل هندسی ساده است و ورودی دایکام، اسکن بیمار یا کالیبراسیون دستگاه ندارد.</p>

<p dir="rtl">برای اجرای آزمون‌ها از دستور زیر استفاده کن. این پروژه یک شبیه‌سازی آموزشی با داده‌های نمونه است و برای استفادهٔ پزشکی اعتبارسنجی نشده است.</p>

```bash
python -m unittest -v
```

---

[elagrnh](https://github.com/elagrnh) · Signal lab 05 · [Vazir font credits and license](web/fonts/LICENSE.txt)
