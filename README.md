# KNN and Decision Tree ML

<div dir="rtl" lang="fa">

<h2>توضیح پروژه</h2>

<p>
این مخزن پروژه تمرین یادگیری ماشین است که بر روی مجموعه‌داده <strong>Bank Marketing</strong> اجرا شده است. هدف، مقایسه و بررسی دو روش دسته‌بندی—<strong>K نزدیک‌ترین همسایه (KNN)</strong> و <strong>درخت تصمیم (Decision Tree)</strong>—برای پیش‌بینی پاسخ مشتری به پیشنهاد وام است.
</p>

<p>
پروژه شامل آماده‌سازی داده، تحلیل آماری، پاک‌سازی، مهندسی ویژگی، تقسیم آموزش/اعتبارسنجی/آزمون، جست‌وجوی پارامترها، مقایسه پیاده‌سازی دستی KNN با کتابخانه Scikit-learn، آزمون حذف ویژگی‌ها و تحلیل نتایج است.
</p>

<h2>ویژگی‌های پروژه</h2>

<ul>
<li>تحلیل اولیه داده شامل انواع ستون‌ها، مقادیر گم‌شده، داده‌های تکراری و توزیع متغیر هدف</li>
<li>شناسایی داده‌های پرت با روش IQR و بررسی مقادیر unknown و pdays</li>
<li>تفکیک ویژگی‌های عددی و دسته‌ای و حذف ستون <code>duration</code> برای جلوگیری از نشت داده</li>
<li>تقسیم ۷۰٪ آموزش، ۱۵٪ اعتبارسنجی و ۱۵٪ آزمون با Stratified Split</li>
<li>پیاده‌سازی KNN دستی به همراه مقایسه با <code>KNeighborsClassifier</code></li>
<li>جست‌وجوی پارامترهای درخت تصمیم و رسم درخت بهینه و نمودارهای overfitting</li>
<li>محاسبه معیارهای Accuracy، Precision، Recall، F1 و Balanced Accuracy</li>
<li>اجرای آزمایش Ablation روی ویژگی‌های <code>pdays</code>، <code>previous</code> و <code>poutcome</code></li>
<li>تولید HTML راست‌به‌چپ برای نمایش فارسی نوت‌بوک</li>
</ul>

<h2>ساختار مخزن</h2>

</div>

```text
KNN_and_Decision_tree_ML/
├── Dataset/
│   └── bank+marketing/
│       ├── bank/                 # داده‌های اصلی و توضیحات ویژگی‌ها
│       └── bank-additional/      # نسخه‌ی تکمیلی مجموعه‌داده
├── Project/
│   ├── Notebook.ipynb            # نوت‌بوک اصلی تحلیل و آموزش
│   ├── Notebook_Report.html      # گزارش HTML آماده‌شده
│   ├── Notebook.html.bak         # نسخه پشتیبان HTML
│   ├── CSS_notebook_rtl.py       # اعمال استایل راست‌به‌چپ به خروجی HTML
│   ├── requirements.txt          # وابستگی‌های پروژه
│   ├── figures/                  # نمودارها و تصاویر خروجی
│   ├── results/                  # جدول‌های CSV نتایج، جست‌وجوی شبکه‌ای و آزمون‌های Ablation
│   └── Math/
│       ├── Math.md               # محاسبات دستی KNN با LaTeX
│       └── Math_LaTeX.to_export.pdf
└── تمرین دوم.docx
```

<div dir="rtl" lang="fa">

<h2>نحوه اجرای پروژه</h2>

<h3>۱. دریافت مخزن</h3>

</div>

```bash
git clone https://github.com/AA-Kalam/KNN_and_Decision_tree_ML.git
cd KNN_and_Decision_tree_ML
```

<div dir="rtl" lang="fa">

<h3>۲. ایجاد محیط مجازی و نصب وابستگی‌ها</h3>

</div>

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r Project/requirements.txt
```

<div dir="rtl" lang="fa">

<p>در سیستم‌های Windows، فعال‌سازی محیط مجازی به‌صورت زیر است:</p>

</div>

```bash
.venv\Scripts\activate
```

<div dir="rtl" lang="fa">

<h3>۳. اجرای نوت‌بوک</h3>

</div>

```bash
jupyter lab Project/Notebook.ipynb
```

<div dir="rtl" lang="fa">

<p>همچنین می‌توانید فایل <code>Notebook_Report.html</code> را مستقیماً در مرورگر باز کنید. برای بازسازی یا اصلاح راست‌به‌چپ خروجی HTML نیز از اسکریپت زیر استفاده کنید:</p>

</div>

```bash
python Project/CSS_notebook_rtl.py Project/Notebook_Report.html
```

<div dir="rtl" lang="fa">

<h2>نتایج اصلی</h2>

<p>نتایج زیر بر روی مجموعه آزمون نهایی گزارش شده‌اند. مقایسه KNN برای یک زیرنمونه طبقه‌بندی‌شده از ۵۰۰۰ نمونه اجرا شده تا مقایسه‌ای منصفانه و قابل مدیریت باشد.</p>

<table dir="rtl">
<thead>
<tr><th align="right">مدل</th><th>Accuracy</th><th>Macro F1</th><th>Balanced Accuracy</th><th>زمان آموزش</th><th>زمان پیش‌بینی</th></tr>
</thead>
<tbody>
<tr><td><strong>Decision Tree</strong></td><td>۰٫۸۸۳۱</td><td>۰٫۶۴۷۳</td><td>۰٫۶۲۱۴</td><td>۰٫۱۸۱۵ ثانیه</td><td>۰٫۰۰۲۹ ثانیه</td></tr>
<tr><td><strong>Custom KNN</strong></td><td>۰٫۸۷۲۲</td><td>۰٫۵۹۶۷</td><td>۰٫۵۷۸۶</td><td>تقریباً ۰ ثانیه</td><td>۷٫۵۰۴۴ ثانیه</td></tr>
<tr><td><strong>Scikit-learn KNN</strong></td><td>۰٫۸۷۲۲</td><td>۰٫۵۹۶۷</td><td>۰٫۵۷۸۶</td><td>۰٫۰۰۱۲ ثانیه</td><td>۰٫۰۷۲۶ ثانیه</td></tr>
</tbody>
</table>

<p>
درخت تصمیم Accuracy و Macro F1 بالاتری نسبت به هر دو پیاده‌سازی KNN در آزمون نهایی دارد. نمونه‌های آماده‌سازی‌شده یکسان هستند و نتایج پیاده‌سازی دستی KNN و Scikit-learn با یکدیگر برابرند؛ تفاوت اصلی در سرعت پیش‌بینی و بهینه‌سازی اجرا است.
</p>

<h3>تأثیر مهم‌ترین ویژگی‌ها در درخت تصمیم</h3>

<table dir="rtl">
<thead>
<tr><th align="right">رتبه</th><th align="right">ویژگی</th><th>اهمیت</th></tr>
</thead>
<tbody>
<tr><td>۱</td><td>پیشینۀ موفق کمپین قبلی <code>poutcome_success</code></td><td>۰٫۲۳۷۱</td></tr>
<tr><td>۲</td><td>موجودی حساب <code>balance</code></td><td>۰٫۱۳۱۹</td></tr>
<tr><td>۳</td><td>سن <code>age</code></td><td>۰٫۱۲۹۱</td></tr>
<tr><td>۴</td><td>روز تماس <code>day</code></td><td>۰٫۰۹۴۰</td></tr>
<tr><td>۵</td><td>تعداد روزهای گذشته از آخرین تماس <code>pdays</code></td><td>۰٫۰۵۴۹</td></tr>
</tbody>
</table>

<h2>مبانی ریاضی KNN و درخت تصمیم</h2>

<p>
محاسبات فاصله اقلیدسی، رأی‌گیری اکثریت، تأثیر مقدار <code>K</code> و مقایسه حالت‌های آرا وزنی در فایل <code>Project/Math/Math.md</code> همراه با فرمول‌های LaTeX توضیح داده شده‌اند.
</p>

<h2>دانلود فایل‌های خروجی</h2>

<ul>
<li><a href="Project/Notebook_Report.html"><code>Notebook_Report.html</code></a>: گزارش کامل HTML</li>
<li><a href="Project/figures"><code>Project/figures/</code></a>: نمودارهای تحلیلی و مقایسه‌ای</li>
<li><a href="Project/results"><code>Project/results/</code></a>: جدول‌های CSV نتایج، جست‌وجوی شبکه‌ای و آزمون‌های Ablation</li>
<li><a href="Project/Math/Math.md"><code>Project/Math/Math.md</code></a>: محاسبات دستی و فرمول‌های ریاضی</li>
</ul>

<h2>اطلاعات پروژه</h2>

<ul>
<li><strong>دانشجو:</strong> امیرعباس کلامی‌زاده</li>
<li><strong>شماره دانشجویی:</strong> 40511054</li>
<li><strong>درس:</strong> یادگیری ماشین</li>
<li><strong>تمرین:</strong> تمرین دوم</li>
</ul>

</div>
