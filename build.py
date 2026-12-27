# -*- coding: utf-8 -*-
# اجرا: python build.py   (فایل‌های HTML داخل پوشه‌ی out ساخته می‌شن)
import os, html

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")

# ---- این‌ها رو یک بار این‌جا عوض کن، همه‌ی صفحه‌ها به‌روز می‌شن ----
BRAND = "سادیار"
WHATSAPP = "https://wa.me/[شماره]"
EMAIL = "[ایمیل]"
# ---------------------------------------------------------------------

NAV = [
    ("index.html", "خانه", "home"),
    ("services.html", "خدمات", "services"),
    ("tools.html", "ابزارهای رایگان", "tools"),
    ("portfolio.html", "نمونه‌کار", "portfolio"),
    ("pricing.html", "قیمت", "pricing"),
    ("blog.html", "منابع", "blog"),
    ("about.html", "درباره‌ی ما", "about"),
]

FONT = '<link href="https://fonts.googleapis.com/css2?family=Vazirmatn:wght@400;600;800&display=swap" rel="stylesheet">'


def e(s):
    return html.escape(s, quote=True)


def header(active):
    items = "".join(
        '<a href="%s"%s>%s</a>' % (h, ' class="on" aria-current="page"' if k == active else "", t)
        for h, t, k in NAV
    )
    return (
        '<header class="top"><div class="wrap"><nav aria-label="منوی اصلی">'
        '<a class="logo" href="index.html">%s</a>'
        '<div class="menu">%s</div>'
        '<a class="btn btn-acc" href="contact.html">رزرو مشاوره</a>'
        "</nav></div></header>" % (BRAND, items)
    )


def footer():
    return """
<footer class="foot"><div class="wrap">
  <div class="fcols">
    <div><b>%(b)s</b>ساخت و رشد پیج شخصی برای متخصص‌ها:<br>ایده، تولید، انتشار و تحلیل در یک سیستم.</div>
    <div><b>خدمات</b>
      <a href="services.html">همه‌ی خدمات</a>
      <a href="pricing.html">قیمت و بسته‌ها</a>
      <a href="portfolio.html">نمونه‌کار</a>
    </div>
    <div><b>ابزارهای رایگان</b>
      <a href="tool-reel-ideas.html">ایده‌ساز ریلز</a>
      <a href="tools.html">همه‌ی ابزارها</a>
    </div>
    <div><b>منابع</b>
      <a href="blog.html">مقاله‌ها</a>
      <a href="about.html">درباره‌ی ما</a>
      <a href="contact.html">تماس</a>
      <a href="privacy.html">حریم خصوصی</a>
    </div>
  </div>
  <div class="mission">ما می‌خوایم متخصص‌ها فقط جلوی دوربین بیان و بقیه‌ی کار ساخته‌ی یک سیستم منظم باشه. قول فالوور نمی‌دیم؛ قول تولید منظم و اندازه‌گیری شفاف می‌دیم.</div>
</div></footer>""" % {"b": BRAND}


def page(fname, title, desc, active, body, banner=False, script=""):
    ban = ""
    if banner:
        ban = '<div class="banner">ایده‌ساز رایگان ریلز آماده است. <a href="tool-reel-ideas.html">همین حالا امتحانش کن</a></div>'
    doc = (
        '<!DOCTYPE html>\n<html lang="fa" dir="rtl">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        "<title>%s | %s</title>\n"
        '<meta name="description" content="%s">\n%s\n<link rel="stylesheet" href="style.css">\n</head>\n<body>\n'
        "%s%s\n<main>%s</main>\n%s\n%s</body>\n</html>\n"
    ) % (e(title), BRAND, e(desc), FONT, ban, header(active), body, footer(), script)
    with open(os.path.join(OUT, fname), "w", encoding="utf-8") as f:
        f.write(doc)


def faq(items):
    return "".join("<details><summary>%s</summary><p>%s</p></details>" % (q, a) for q, a in items)


def band(title, text, btn_text, href):
    return (
        '<section class="s"><div class="band"><h2>%s</h2><p>%s</p>'
        '<a class="btn btn-white" href="%s">%s</a></div></section>' % (title, text, href, btn_text)
    )


def phead(crumbs, label, h1, sub):
    c = " / ".join(crumbs)
    return (
        '<div class="wrap"><div class="phead"><div class="crumb">%s</div>'
        '<span class="label">%s</span><h1>%s</h1><p class="sub">%s</p></div></div>' % (c, label, h1, sub)
    )


HOME = '<a href="index.html">خانه</a>'

# ============================ خانه ============================
home = """
<div class="wrap">
  <div class="hero">
    <span class="label">برای روانشناس‌ها و مربی‌ها</span>
    <h1>پیج شخصی‌ات رو بساز تا مراجع و شاگرد پیدات کنه</h1>
    <p class="sub">تو متخصص حوزه‌ی خودتی. ما ایده، ضبط، ادیت، انتشار و تحلیل پیجت رو یک‌جا مرتب می‌کنیم، با هزینه‌ای که با آژانس‌های بزرگ قابل مقایسه نیست.</p>
    <div class="actions">
      <a class="btn btn-acc" href="contact.html">رزرو مشاوره‌ی رایگان</a>
      <a class="btn btn-ghost" href="tool-reel-ideas.html">ایده‌ی رایگان بگیر</a>
    </div>
    <div class="stats">
      <div class="stat"><b>۸ تا ۱۲</b><span>ریل در ماه</span></div>
      <div class="stat"><b>۳ روز کاری</b><span>تحویل ادیت بعد از دریافت فیلم</span></div>
      <div class="stat"><b>هر ماه</b><span>گزارش شفاف نتیجه</span></div>
    </div>
  </div>

  <section class="s">
    <h2>یک سیستم، از ایده تا تحلیل</h2>
    <p class="lead">به‌جای چند فریلنسر جدا، یک چرخه‌ی ثابت که هر ماه تکرار می‌شه و بهتر می‌شه.</p>
    <div class="cols">
      <a class="col" href="services.html#ideas"><h3>ایده‌یابی</h3><p>تقویم ماهانه از روی پروفایل و ستون‌های محتوای خودت.</p><span class="more">بیشتر ←</span></a>
      <a class="col" href="services.html#scripts"><h3>اسکریپت و تأیید تو</h3><p>پیش‌نویس با هوش مصنوعی، تأیید نهایی با خودت.</p><span class="more">بیشتر ←</span></a>
      <a class="col" href="services.html#edit"><h3>ضبط و ادیت</h3><p>برنامه‌ی ضبط، برش و ریتم حرفه‌ای.</p><span class="more">بیشتر ←</span></a>
      <a class="col" href="services.html#subs"><h3>زیرنویس و کاور</h3><p>زیرنویس فارسی بازبینی‌شده و کاور هماهنگ با برندت.</p><span class="more">بیشتر ←</span></a>
      <a class="col" href="services.html#publish"><h3>انتشار</h3><p>زمان‌بندی و انتشار منظم، بدون درگیری تو.</p><span class="more">بیشتر ←</span></a>
      <a class="col" href="services.html#report"><h3>تحلیل و گزارش</h3><p>آمار هر ویدیو، درس‌ها و تصمیم ماه بعد.</p><span class="more">بیشتر ←</span></a>
    </div>
  </section>

  <section class="s">
    <h2>ساخته‌شده برای متخصص‌ها</h2>
    <p class="lead">دو مسیر اول با تجربه‌ی مشخص. مسیرهای بعدی بعد از این‌ها اضافه می‌شن.</p>
    <div class="cols">
      <div class="col"><h3>روانشناس‌ها</h3><p>محتوای آموزشی و ساده، با خطوط قرمز حرفه‌ای که خودت تعیین می‌کنی و تأیید نهایی با تو.</p><a class="more" href="portfolio.html">نمونه‌ی برنامه ←</a></div>
      <div class="col"><h3>مربی‌های باشگاه</h3><p>تمرین کوتاه، اشتباه‌های رایج و نتیجه‌ی شاگردها، با رعایت ایمنی و رضایت شاگرد.</p><a class="more" href="services.html">خدمات ←</a></div>
      <div class="col"><h3>وکیل‌ها <span class="soon">به‌زودی</span></h3><p>آموزش حقوقی ساده برای مردم، با رعایت قوانین تبلیغات حرفه‌ای.</p></div>
    </div>
  </section>

  <section class="s">
    <h2>ابزار رایگان: ایده‌ساز ریلز</h2>
    <p class="lead">تخصص و موضوعت رو بنویس و سه ایده‌ی آماده بگیر. بدون ثبت‌نام.</p>
    <a class="btn btn-acc" href="tool-reel-ideas.html">امتحانش کن</a>
  </section>

  <section class="s">
    <h2>چطور شروع می‌شه</h2>
    <ol class="steps">
      <li><div><b>جلسه‌ی شناخت</b>۳۰ دقیقه حرف می‌زنیم؛ تخصص، مخاطب، لحن و خطوط قرمزت رو می‌نویسیم.</div></li>
      <li><div><b>ستون‌های محتوا</b>۳ تا ۵ موضوع ثابت که پیجت رو قابل‌تشخیص می‌کنه.</div></li>
      <li><div><b>هر ماه: تقویم، ضبط، ادیت</b>تو تأیید می‌کنی، جلوی دوربین می‌آی، بقیه با ما.</div></li>
      <li><div><b>انتشار و گزارش</b>آخر ماه ببینیم چی جواب داد و ماه بعد بهتر بسازیم.</div></li>
    </ol>
  </section>

  <section class="s">
    <h2>بسته‌ها</h2>
    <div class="plans">
      <div class="plan"><h3>شروع</h3><p>برای شروع منظم</p><div class="price">[قیمت]</div><ul><li>۱۲ ایده در تقویم ماهانه</li><li>۸ ریل در ماه</li><li>زیرنویس و کاور</li></ul><a class="btn btn-ghost" href="pricing.html">جزئیات</a></div>
      <div class="plan pop"><span class="pill">پیشنهادی</span><h3>رشد</h3><p>برای رشد مداوم</p><div class="price">[قیمت]</div><ul><li>۱۶ ایده در تقویم ماهانه</li><li>۱۲ ریل در ماه</li><li>گزارش دوهفته‌ای با یک پیشنهاد مشخص</li></ul><a class="btn btn-acc" href="pricing.html">جزئیات</a></div>
    </div>
  </section>
  %s
</div>
""" % band("با یک جلسه‌ی ۳۰ دقیقه‌ای شروع کن", "بگو کجایی و چی می‌خوای؛ پیشنهاد مشخص می‌گیری، بدون تعهد.", "رزرو مشاوره‌ی رایگان", "contact.html")

page("index.html", "ساخت پیج شخصی برای روانشناس و مربی",
     "ایده، ضبط، ادیت، انتشار و تحلیل پیج اینستاگرام برای روانشناس‌ها و مربی‌ها، در یک سیستم منظم.",
     "home", home, banner=True)

# ============================ خدمات ============================
def block(idv, title, text, bullets, tags):
    return (
        '<div class="block" id="%s"><div class="t"><h3>%s</h3><p>%s</p><ul>%s</ul></div>'
        '<div class="tags">%s</div></div>'
        % (idv, title, text, "".join("<li>%s</li>" % b for b in bullets), "".join('<span class="tag">%s</span>' % t for t in tags))
    )

services = phead([HOME, "خدمات"], "خدمات", "همه‌ی کارهایی که برای پیجت انجام می‌دیم",
                 "از «چی بسازم؟» تا «چی جواب داد؟»، هر ماه در یک چرخه‌ی ثابت.") + """
<div class="wrap">
  <section class="s">""" + block("ideas", "ایده‌یابی و تقویم محتوا", "تقویم ماهانه‌ای که از پروفایل و ستون‌های خودت ساخته می‌شه، نه ایده‌ی عمومی.",
                                  ["پروفایل برند: تخصص، مخاطب، لحن، خطوط قرمز", "۳ تا ۵ ستون محتوا با هدف مشخص", "درس‌های ماه قبل وارد ایده‌های ماه بعد می‌شه"],
                                  ["۱۲ تا ۱۶ ایده در ماه", "جلسه‌ی شناخت"]) \
         + block("scripts", "اسکریپت و تأیید متخصص", "هوش مصنوعی پیش‌نویس می‌نویسه؛ هیچ اسکریپتی بدون تأیید تو ضبط نمی‌شه.",
                 ["اسکریپت ۳۰ ثانیه‌ای به زبان گفتاری", "هر ایده با یادداشت خطوط قرمز", "ایده‌های حساس با نشان «نیاز به بازبینی»"],
                 ["دروازه‌ی تأیید", "پیش‌نویس با AI"]) \
         + block("edit", "ضبط و ادیت", "برنامه‌ی ضبط، برش و ریتم. تو جلوی دوربین می‌آی، ادیت با ماست.",
                 ["۲ تا ۳ جلسه‌ی ضبط ۹۰ دقیقه‌ای در ماه", "ادیت ظرف حداکثر ۳ روز کاری بعد از دریافت فیلم", "یک بازبینی برای هر ریل"],
                 ["ضبط", "ادیت"]) \
         + block("subs", "زیرنویس و کاور", "زیرنویس فارسی با بازبینی انسانی و کاور هماهنگ با برندت.",
                 ["زیرنویس پایین کادر، فضای بالا برای متن قلاب", "غلط‌گیری املایی قبل از ادیت نهایی", "کاور یکدست برای شبکه‌ی پیجت"],
                 ["زیرنویس فارسی", "کاور"]) \
         + block("publish", "انتشار منظم", "زمان‌بندی و انتشار طبق تقویم، بدون اینکه درگیرش بشی.",
                 ["۲ تا ۳ ریل در هفته", "کپشن هماهنگ با لحن تو"],
                 ["زمان‌بندی", "کپشن"]) \
         + block("report", "تحلیل و گزارش ماهانه", "آمار هر ویدیو، الگوی چیزهایی که جواب داد و تصمیم برای ماه بعد.",
                 ["گزارش پایان ماه (در بسته‌ی رشد: دوهفته‌ای)", "یک پیشنهاد مشخص در هر گزارش", "یک جلسه‌ی مرور ۳۰ دقیقه‌ای"],
                 ["گزارش", "درس‌ها"]) \
         + block("tools", "ابزارهای رایگان", "چند ابزار ساده که بدون ثبت‌نام می‌تونی همین حالا استفاده کنی.",
                 ["ایده‌ساز ریلز (آماده)", "ابزارهای بعدی در راهن"],
                 ["رایگان"]) + """
  </section>

  <section class="s">
    <h2>کجا هوش مصنوعی، کجا آدم</h2>
    <div class="tblwrap"><table class="tbl">
      <thead><tr><th>مرحله</th><th>هوش مصنوعی</th><th>آدم</th></tr></thead>
      <tbody>
        <tr><td>ساخت پروفایل</td><td>خلاصه‌ی جلسه</td><td>تو و ما تصمیم می‌گیریم</td></tr>
        <tr><td>تقویم و اسکریپت</td><td>پیش‌نویس از روی پروفایل</td><td>انتخاب و تأیید تو</td></tr>
        <tr><td>ضبط و ادیت</td><td>زیرنویس و پیشنهاد کاور</td><td>فیلم‌برداری، برش و ریتم</td></tr>
        <tr><td>تحلیل</td><td>خواندن آمار و استخراج الگو</td><td>تفسیر و تصمیم</td></tr>
      </tbody>
    </table></div>
  </section>
  """ + band("آماده‌ای شروع کنیم؟", "جلسه‌ی شناخت ۳۰ دقیقه‌ست و بدون تعهد.", "رزرو مشاوره", "contact.html") + "</div>"
services = services.replace("ابزارهای بعدی در راهن", "ابزارهای بعدی در راه")
page("services.html", "خدمات", "ایده‌یابی، اسکریپت، ضبط و ادیت، زیرنویس، انتشار و گزارش ماهانه برای پیج شخصی متخصص‌ها.", "services", services)

# ============================ ابزارها (هاب) ============================
def tcard(name, desc, href=None):
    if href:
        return '<a class="col" href="%s"><h3>%s</h3><p>%s</p><span class="more">امتحان کن ←</span></a>' % (href, name, desc)
    return '<div class="col"><h3>%s<span class="soon">به‌زودی</span></h3><p>%s</p></div>' % (name, desc)

tools = phead([HOME, "ابزارهای رایگان"], "ابزارهای رایگان", "ابزارهای رایگان برای متخصص‌های شبکه‌های اجتماعی",
              "برای ایده، نوشتن و بهینه‌سازی. بدون ثبت‌نام و بدون کارت.") + """
<div class="wrap">
  <section class="s">
    <h2>ساخت و نوشتن</h2>
    <p class="lead">ایده، قلاب و اسکریپت برای ریلز.</p>
    <div class="cols">""" + tcard("ایده‌ساز ریلز", "سه ایده با قلاب، اسکریپت ۳۰ ثانیه‌ای و فراخوان.", "tool-reel-ideas.html") \
    + tcard("قلاب‌ساز", "چند جمله‌ی شروع ۳ ثانیه‌ای برای موضوعت.") \
    + tcard("کپشن‌ساز", "کپشن هماهنگ با لحن تو.") + """</div>
  </section>
  <section class="s">
    <h2>تحقیق و بهینه‌سازی</h2>
    <p class="lead">ببین پیجت کجاست و چه چیزی رو بهتر کنی.</p>
    <div class="cols">""" + tcard("ممیزی پیج", "چند معیار ساده برای ارزیابی پیج شخصی.") \
    + tcard("تحلیل ریل‌ها", "آمار ریل‌هات رو بده و الگوی چیزهایی که جواب داد بگیر.") + """</div>
  </section>
  <section class="s">
    <h2>سؤال‌های متداول</h2>""" + faq([
        ("ابزارها رایگانن؟", "بله، رایگانن و ثبت‌نام نمی‌خوان."),
        ("حساب کاربری لازمه؟", "نه. فقط برای دریافت ایده‌های بیشتر ایمیل می‌خوایم، آن هم اختیاریه."),
        ("ابزارها برای کدوم تخصص‌ها هستن؟", "فعلاً روانشناس و مربی باشگاه. تخصص‌های بیشتر بعداً اضافه می‌شن."),
        ("ابزارهای «به‌زودی» کی میان؟", "هر وقت آماده شدن این‌جا اعلام می‌کنیم."),
    ]) + """
  </section>
  """ + band("ابزار فقط شروعه", "اگه می‌خوای کل چرخه رو ما برات اجرا کنیم، با ما صحبت کن.", "رزرو مشاوره", "contact.html") + "</div>"
page("tools.html", "ابزارهای رایگان", "ابزارهای رایگان برای ایده و نوشتن ریلز اینستاگرام برای روانشناس‌ها و مربی‌ها.", "tools", tools)

# ============================ ابزار ایده‌ساز ============================
tool_script = """<script>
(function () {
  var $ = function (id) { return document.getElementById(id); };
  var state = { niche: "روانشناس", tone: "گرم", offset: 0 };

  ["niche", "tone"].forEach(function (g) {
    $(g).addEventListener("click", function (ev) {
      var b = ev.target.closest(".chip");
      if (!b) return;
      Array.prototype.forEach.call($(g).children, function (c) { c.setAttribute("aria-pressed", "false"); });
      b.setAttribute("aria-pressed", "true");
      state[g] = b.dataset.v;
    });
  });

  /* مرحله‌ی ۱: نتیجه‌ی ساختگی (بدون AI).
     بعداً فقط همین تابع عوض می‌شه:
     return fetch("/api/ideas", {method:"POST", headers:{"Content-Type":"application/json"}, body: JSON.stringify(input)}).then(function (r) { return r.json(); }); */
  function makeIdeas(input) {
    var t = input.topic;
    var T = [
      { title: "غلط یا درست؟ درباره‌ی " + t, hook: "همه فکر می‌کنن " + t + " یعنی ضعف؛ ولی این درست نیست.", body: "یک باور رایج درباره‌ی «" + t + "» رو بگو، بعد با دو جمله‌ی ساده توضیح بده چرا کامل درست نیست و یک مثال روزمره بیار.", cta: "اگه این رو دیدی ذخیره‌ش کن تا بعداً دوباره ببینی." },
      { title: "تمرین ۶۰ ثانیه‌ای برای " + t, hook: "یک کار کوچیک که همین الان درباره‌ی " + t + " می‌تونی بکنی.", body: "یک تمرین ساده در ۳ مرحله بگو. هر مرحله یک جمله باشه تا بیننده همون لحظه امتحان کنه.", cta: "تمرین رو امتحان کن و نتیجه‌ش رو برام بنویس." },
      { title: "سه نشونه که درباره‌ی " + t + " باید جدی‌ش بگیری", hook: "اگه این سه چیز رو داری، " + t + " فقط یک حس گذرا نیست.", body: "سه نشونه‌ی ساده رو با مثال بگو و آخرش بگو کی منطقیه سراغ متخصص بری.", cta: "برای وقت مشاوره، پیام بده." }
    ];
    var tone = { "گرم": "با لحن گرم و همدلانه", "علمی": "با لحن علمی و دقیق", "صمیمی": "با لحن صمیمی و خودمونی" }[input.tone];
    return Promise.resolve([0, 1, 2].map(function (i) {
      var x = T[(i + input.offset) % 3];
      return { title: x.title, hook: x.hook, script: tone + ": " + x.body, cta: x.cta };
    }));
  }

  function el(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text !== undefined) n.textContent = text;
    return n;
  }
  function card(idea) {
    var c = el("div", "res");
    c.appendChild(el("h3", "", idea.title));
    c.appendChild(el("div", "k", "قلاب (۳ ثانیه)")); c.appendChild(el("p", "", idea.hook));
    c.appendChild(el("div", "k", "اسکریپت (۳۰ ثانیه)")); c.appendChild(el("p", "", idea.script));
    c.appendChild(el("div", "k", "فراخوان")); c.appendChild(el("p", "", idea.cta));
    var a = el("div", "acts");
    var copy = el("button", "", "کپی"); copy.type = "button";
    copy.addEventListener("click", function () {
      var txt = idea.title + "\\n" + idea.hook + "\\n" + idea.script + "\\n" + idea.cta;
      navigator.clipboard.writeText(txt).then(function () { copy.textContent = "کپی شد"; }, function () { copy.textContent = "کپی نشد"; });
    });
    a.appendChild(copy);
    c.appendChild(a);
    return c;
  }

  function generate() {
    var topic = $("topic").value.trim();
    if (topic.length < 3) { $("msg").textContent = "موضوع ویدیو رو بنویس."; return; }
    $("msg").textContent = "";
    makeIdeas({ niche: state.niche, tone: state.tone, topic: topic, offset: state.offset })
      .then(function (ideas) {
        var box = $("results"); box.replaceChildren();
        ideas.forEach(function (i) { box.appendChild(card(i)); });
        var again = el("button", "btn btn-ghost", "ساخت دوباره"); again.type = "button";
        again.addEventListener("click", function () { state.offset += 1; generate(); });
        box.appendChild(again);
        $("gate").hidden = false;
        box.scrollIntoView({ behavior: "smooth", block: "start" });
      })
      .catch(function () { $("msg").textContent = "ساخت ایده‌ها ناموفق بود. دوباره امتحان کن."; });
  }
  $("go").addEventListener("click", function () { state.offset = 0; generate(); });
  $("mailbtn").addEventListener("click", function () {
    var v = $("mail").value.trim();
    if (!/^\\S+@\\S+\\.\\S+$/.test(v)) { $("mail").focus(); return; }
    $("mailbtn").textContent = "ثبت شد";   /* مرحله‌ی بعد: ارسال به سرویس ایمیل */
  });
})();
</script>
"""

tool = phead([HOME, '<a href="tools.html">ابزارهای رایگان</a>', "ایده‌ساز ریلز"], "ایده‌ساز رایگان ریلز",
             "ایده‌ی ریلزی بگیر که مراجع و شاگرد جذب کنه",
             "رایگان، بدون ثبت‌نام. تخصصت و موضوع رو بگو؛ سه ایده با قلاب، اسکریپت و فراخوان بگیر.") + """
<div class="wrap" style="max-width:820px">
  <div class="tool">
    <h2 id="l1">تخصصت چیه؟</h2>
    <div class="chips" role="group" aria-labelledby="l1" id="niche">
      <button class="chip" type="button" aria-pressed="true" data-v="روانشناس">روانشناس</button>
      <button class="chip" type="button" aria-pressed="false" data-v="مربی باشگاه">مربی باشگاه</button>
    </div>
    <h2 id="l2">لحن</h2>
    <div class="chips" role="group" aria-labelledby="l2" id="tone">
      <button class="chip" type="button" aria-pressed="true" data-v="گرم">گرم</button>
      <button class="chip" type="button" aria-pressed="false" data-v="علمی">علمی</button>
      <button class="chip" type="button" aria-pressed="false" data-v="صمیمی">صمیمی</button>
    </div>
    <h2><label for="topic">درباره‌ی چی ویدیو می‌سازی؟</label></h2>
    <textarea id="topic" dir="auto" placeholder="مثلاً: اضطراب قبل از جلسه‌ی کاری"></textarea>
    <button class="btn btn-acc" id="go" type="button">ساخت ایده‌ها</button>
    <p id="msg" role="status" aria-live="polite"></p>
  </div>
  <div id="results" aria-live="polite"></div>
  <div class="gate" id="gate" hidden>
    <p>ایده‌های بیشتر می‌خوای؟ ایمیلت رو بذار تا ۱۰ ایده‌ی دیگه برات بفرستیم.</p>
    <div class="row">
      <input type="email" id="mail" placeholder="ایمیل" dir="ltr" aria-label="ایمیل">
      <button class="btn btn-acc" id="mailbtn" type="button">بفرست</button>
    </div>
  </div>

  <section class="s">
    <h2>چطور کار می‌کنه</h2>
    <ol class="steps">
      <li><div><b>تخصصت رو انتخاب کن</b>روانشناس یا مربی باشگاه.</div></li>
      <li><div><b>لحن رو انتخاب کن</b>گرم، علمی یا صمیمی.</div></li>
      <li><div><b>موضوع رو بنویس</b>به زبان ساده، همون‌طور که فکر می‌کنی.</div></li>
      <li><div><b>سه ایده بگیر</b>کپی کن یا دوباره بساز. برای ایده‌های بیشتر ایمیلت رو بذار.</div></li>
    </ol>
  </section>
  <section class="s">
    <h2>سؤال‌های متداول</h2>""" + faq([
        ("این ابزار رایگانه؟", "بله، رایگانه و ثبت‌نام نمی‌خواد."),
        ("می‌تونم مستقیم منتشرشون کنم؟", "نه. ایده‌ها پیش‌نویس‌ان؛ قبل از انتشار خودت بخون، اصلاح کن و با قوانین حرفه‌ات تطبیق بده."),
        ("اسکریپت‌ها چقدر طولانی‌ان؟", "حدود ۳۰ ثانیه، یعنی ۷۰ تا ۹۰ کلمه."),
        ("بعد از ایده چی؟", "ایده فقط شروعه. اگه می‌خوای ضبط، ادیت و انتشارش رو ما انجام بدیم، رزرو مشاوره بزن."),
    ]) + """
  </section>
  """ + band("از ایده تا ریلِ منتشرشده", "ضبط، ادیت، زیرنویس و تحلیل با ما؛ تو فقط جلوی دوربین بیا.", "رزرو مشاوره‌ی رایگان", "contact.html") + "</div>"
page("tool-reel-ideas.html", "ایده‌ساز رایگان ریلز", "ایده‌ساز رایگان ریلز اینستاگرام برای روانشناس‌ها و مربی‌ها: سه ایده با قلاب، اسکریپت و فراخوان.", "tools", tool, script=tool_script)

# ============================ قیمت ============================
pricing = phead([HOME, "قیمت"], "قیمت و بسته‌ها", "بسته‌ای که به مرحله‌ی تو می‌خوره",
                "قیمت ماهانه، بدون قرارداد بلندمدت. قیمت‌ها بعد از جلسه‌ی شناخت نهایی می‌شن.") + """
<div class="wrap">
  <section class="s">
    <div class="plans">
      <div class="plan"><h3>رایگان</h3><p>برای امتحان ابزارها</p><div class="price">۰</div>
        <ul><li>ایده‌ساز ریلز</li><li>ابزارهای بعدی هر وقت آماده شدن</li><li>بدون ثبت‌نام</li></ul>
        <a class="btn btn-ghost" href="tool-reel-ideas.html">امتحان کن</a></div>
      <div class="plan"><h3>شروع</h3><p>برای شروع منظم</p><div class="price">[قیمت] در ماه</div>
        <ul><li>پروفایل برند و ستون‌های محتوا</li><li>۱۲ ایده در تقویم ماهانه</li><li>۸ ریل در ماه (۲ در هفته)</li><li>۲ جلسه‌ی ضبط ۹۰ دقیقه‌ای</li><li>زیرنویس و کاور</li><li>یک بازبینی برای هر ریل</li><li>گزارش پایان ماه</li><li>یک جلسه‌ی مرور ۳۰ دقیقه‌ای</li></ul>
        <a class="btn btn-ghost" href="contact.html">رزرو مشاوره</a></div>
      <div class="plan pop"><span class="pill">پیشنهادی</span><h3>رشد</h3><p>برای رشد مداوم</p><div class="price">[قیمت] در ماه</div>
        <ul><li>همه‌ی امکانات شروع</li><li>۱۶ ایده در تقویم ماهانه</li><li>۱۲ ریل در ماه (۳ در هفته)</li><li>۳ جلسه‌ی ضبط ۹۰ دقیقه‌ای</li><li>گزارش دوهفته‌ای با یک پیشنهاد مشخص</li></ul>
        <a class="btn btn-acc" href="contact.html">رزرو مشاوره</a></div>
    </div>
    <p class="note">ادیت ظرف حداکثر ۳ روز کاری بعد از دریافت فیلم تحویل می‌شه. هر وقت بخوای لغو کنی، لغو می‌کنی.</p>
  </section>
  <section class="s">
    <h2>سؤال‌های متداول</h2>""" + faq([
        ("ابزارهای رایگان واقعاً رایگانن؟", "بله. بدون ثبت‌نام و بدون کارت."),
        ("فالوور و فروش تضمین می‌کنید؟", "نه. تعهد ما تولید منظم، اندازه‌گیری شفاف و تصمیم‌گیری بر اساس داده است."),
        ("چرا قیمت نوشته نشده؟", "بعد از جلسه‌ی شناخت و فهمیدن نیازت قیمت نهایی رو می‌گیری."),
        ("کی محتوا رو تأیید می‌کنه؟", "همیشه خودت. هیچ ریلی بدون تأیید تو ضبط یا منتشر نمی‌شه."),
        ("می‌تونم بسته رو عوض کنم؟", "بله، هر ماه می‌تونی از شروع به رشد برگردی یا برعکس."),
        ("اگه فیلم رو دیر بدم چی؟", "زمان تحویل ادیت از لحظه‌ی دریافت فیلم حساب می‌شه."),
    ]) + """
  </section>
  """ + band("نمی‌دونی کدوم بسته؟", "در جلسه‌ی شناخت با هم انتخاب می‌کنیم.", "رزرو مشاوره‌ی رایگان", "contact.html") + "</div>"
page("pricing.html", "قیمت و بسته‌ها", "بسته‌های شروع و رشد برای ساخت و مدیریت پیج شخصی متخصص‌ها.", "pricing", pricing)

# ============================ نمونه‌کار ============================
portfolio = phead([HOME, "نمونه‌کار"], "نمونه‌کار", "این‌جا نشون می‌دیم کار ما چطور پیش می‌ره",
                  "هنوز مشتری واقعی نداریم؛ برای همین یک نمونه‌ی فرضی کامل می‌بینی.") + """
<div class="wrap">
  <section class="s">
    <h2>نمونه‌ی فرضی: روانشناس بالینی (CBT)</h2>
    <p class="lead">این یک نمونه برای نشون‌دادن روشه، نه مشتری واقعی.</p>
    <div class="block"><div class="t"><h3>پروفایل برند</h3>
      <ul>
        <li><b>تخصص:</b> روانشناس بالینی با رویکرد شناختی‌رفتاری؛ اضطراب و استرس بزرگسالان</li>
        <li><b>مخاطب:</b> شاغل‌های ۲۵ تا ۴۰ ساله‌ی شهری که هنوز سراغ درمان نرفته‌اند</li>
        <li><b>جایگاه:</b> روانشناسی ساده و علمی برای آدم‌های شلوغ</li>
        <li><b>لحن:</b> گرم، ساده، بدون قضاوت</li>
        <li><b>خطوط قرمز:</b> تشخیص‌دادن مخاطب، توصیه‌ی دارو، قول بهبودی، نقل مورد مراجع</li>
      </ul></div></div>
    <h3 class="sh" style="font-size:20px;margin:20px 0 10px">چهار ستون محتوا</h3>
    <div class="tblwrap"><table class="tbl"><thead><tr><th>ستون</th><th>هدف</th><th>توضیح</th></tr></thead><tbody>
      <tr><td>بشناسش</td><td>دیده‌شدن</td><td>توضیح ساده‌ی یک مفهوم روانشناختی در ۳۰ ثانیه</td></tr>
      <tr><td>غلط یا درست؟</td><td>اشتراک‌گذاری</td><td>شکستن یک باور رایج درباره‌ی ذهن و اضطراب</td></tr>
      <tr><td>تمرین ۶۰ ثانیه‌ای</td><td>ذخیره و اعتماد</td><td>یک تمرین کوتاه که بیننده همان لحظه امتحان کند</td></tr>
      <tr><td>کی سراغ متخصص بروم؟</td><td>وقت‌گرفتن</td><td>کم‌کردن ترس از درمان و توضیح اولین جلسه</td></tr>
    </tbody></table></div>
  </section>
  <section class="s">
    <h2>برنامه‌ی ۹۰ روزه</h2>
    <ol class="steps">
      <li><div><b>ماه اول: پایه</b>جلسه‌ی شناخت، پروفایل، ستون‌ها و اولین ۸ ریل.</div></li>
      <li><div><b>ماه دوم: ریتم</b>تولید منظم، اولین گزارش و درس‌ها وارد تقویم می‌شن.</div></li>
      <li><div><b>ماه سوم: بهینه‌سازی</b>تکرار قالب‌هایی که جواب داد و کنار گذاشتن بقیه.</div></li>
    </ol>
  </section>
  <section class="s">
    <h2>نمونه‌ی واقعی بعدی</h2>
    <div class="col"><h3>اولین نمونه‌ی واقعی این‌جا اضافه می‌شه <span class="soon">به‌زودی</span></h3><p>هر نمونه با اجازه‌ی خود متخصص و با اعداد واقعی منتشر می‌شه.</p></div>
  </section>
  """ + band("می‌خوای اولین نمونه‌ی واقعی تو باشی؟", "در جلسه‌ی شناخت پروفایل خودت رو شروع می‌کنیم.", "رزرو مشاوره", "contact.html") + "</div>"
page("portfolio.html", "نمونه‌کار", "نمونه‌ی فرضی پروفایل برند و ستون‌های محتوا برای روانشناس، و روش کار ۹۰ روزه.", "portfolio", portfolio)

# ============================ منابع ============================
def post(cat, title, text):
    return '<div class="post"><div class="meta">%s · به‌زودی</div><h3>%s</h3><p>%s</p></div>' % (cat, title, text)

blog = phead([HOME, "منابع"], "منابع", "راهنمای رشد پیج برای متخصص‌ها",
             "مقاله‌های کوتاه و عملی درباره‌ی ایده، تولید و تحلیل ریلز.") + """
<div class="wrap">
  <section class="s">
    <div class="post feat"><div class="meta">راهنمای ویژه · به‌زودی</div><h3>از صفر تا ۸ ریل در ماه: برنامه‌ی تولید برای متخصص‌های شلوغ</h3><p>یک چرخه‌ی ساده که با ۲ جلسه‌ی ضبط در ماه جواب می‌ده.</p></div>
    <div class="cats"><a class="on" href="blog.html">همه</a><a href="blog.html">ایده‌یابی</a><a href="blog.html">تولید</a><a href="blog.html">تحلیل</a><a href="blog.html">مارکتینگ پایه</a></div>
    <div class="grid2">""" + post("ایده‌یابی", "چطور ستون محتوا انتخاب کنیم", "چرا ۳ تا ۵ موضوع ثابت از ده‌ها ایده‌ی پراکنده بهتره.") \
    + post("تولید", "قلاب ۳ ثانیه‌ای چیه و چطور نوشته می‌شه", "چند الگوی ساده برای شروع ریل.") \
    + post("تحلیل", "کدوم عدد ریل رو باید نگاه کنی", "از ده‌ها عدد، سه تا که واقعاً تصمیم‌ساز هستن.") \
    + post("مارکتینگ پایه", "بیو و هایلایت: اولین چیزی که مراجع می‌بینه", "یک چک‌لیست کوتاه برای پروفایل.") + """</div>
    <p class="note" style="margin-top:16px">مقاله‌ها هنوز نوشته نشدن. اولین‌ها به همین ترتیب منتشر می‌شن.</p>
  </section>
  """ + band("به‌جای خوندن، بساز", "ایده‌ساز رایگان رو امتحان کن و اولین ایده‌ات رو بگیر.", "ایده‌ساز ریلز", "tool-reel-ideas.html") + "</div>"
page("blog.html", "منابع", "مقاله‌ها و راهنماهای کوتاه برای ایده‌یابی، تولید و تحلیل ریلز متخصص‌ها.", "blog", blog)

# ============================ درباره ============================
about = phead([HOME, "درباره‌ی ما"], "درباره‌ی ما", "ما سیستم می‌سازیم، نه جادو",
              "برای متخصص‌هایی که تخصصشون عالیه ولی وقت ندارن آنلاین رو خودشون مدیریت کنن.") + """
<div class="wrap">
  <section class="s">
    <h2>ماجرای ما</h2>
    <p class="lead">آژانس‌های بزرگ برای بیشتر متخصص‌ها گرون‌اند و کار تنهایی هم وقت زیادی می‌گیره. ما وسط این دو راه ایستادیم: یک چرخه‌ی منظم، با هوش مصنوعی برای کارهای تکراری و آدم برای تصمیم‌ها.</p>
    <div class="cols">
      <div class="col"><h3>تأیید همیشه با خودت</h3><p>هوش مصنوعی پیش‌نویس می‌نویسه؛ تصمیم نهایی با متخصصه.</p></div>
      <div class="col"><h3>بدون قول فالوور</h3><p>ما تولید منظم و اندازه‌گیری شفاف رو تعهد می‌کنیم، نه عدد فالوور.</p></div>
      <div class="col"><h3>شفاف و قابل اندازه‌گیری</h3><p>هر ماه گزارش می‌گیری که چی ساخته شد و چی جواب داد.</p></div>
    </div>
  </section>
  <section class="s">
    <h2>تیم</h2>
    <div class="col"><h3>[نام تو]</h3><p>[یک یا دو جمله درباره‌ی سابقه‌ات]</p></div>
  </section>
  """ + band("بیا حرف بزنیم", "جلسه‌ی شناخت ۳۰ دقیقه‌ست و بدون تعهد.", "رزرو مشاوره", "contact.html") + "</div>"
page("about.html", "درباره‌ی ما", "سادیار؛ سیستم ساخت و رشد پیج شخصی برای روانشناس‌ها و مربی‌ها.", "about", about)

# ============================ تماس ============================
contact_script = """<script>
(function () {
  var wa = %s, mail = %s;
  function msg() {
    var n = document.getElementById("n").value.trim();
    var p = document.getElementById("p").value.trim();
    var m = document.getElementById("m").value.trim();
    return "سلام، من " + n + " هستم. تخصص: " + p + ". " + m;
  }
  document.getElementById("send-wa").addEventListener("click", function () {
    window.open(wa + "?text=" + encodeURIComponent(msg()), "_blank", "noopener");
  });
  document.getElementById("send-mail").addEventListener("click", function () {
    window.location.href = "mailto:" + mail + "?subject=" + encodeURIComponent("رزرو مشاوره") + "&body=" + encodeURIComponent(msg());
  });
})();
</script>
""" % (repr(WHATSAPP).replace("'", '"'), repr(EMAIL).replace("'", '"'))

contact = phead([HOME, "تماس"], "رزرو مشاوره", "بیا ۳۰ دقیقه حرف بزنیم",
                "بگو کجایی و چی می‌خوای. جلسه‌ی شناخت رایگانه و بدون تعهد.") + """
<div class="wrap" style="max-width:720px">
  <section class="s">
    <div class="form">
      <div><label for="n">اسمت</label><input type="text" id="n" dir="auto"></div>
      <div><label for="p">تخصصت</label><input type="text" id="p" dir="auto" placeholder="مثلاً روانشناس بالینی"></div>
      <div><label for="m">می‌خوای چی کمکت کنیم؟</label><textarea id="m" dir="auto"></textarea></div>
      <button class="btn btn-acc" id="send-wa" type="button">ارسال در واتساپ</button>
      <button class="btn btn-ghost" id="send-mail" type="button">ارسال با ایمیل</button>
    </div>
  </section>
  <section class="s">
    <h2>بعد از ارسال چی می‌شه؟</h2>
    <ol class="steps">
      <li><div><b>جواب می‌دیم</b>برای هماهنگی زمان جلسه.</div></li>
      <li><div><b>جلسه‌ی ۳۰ دقیقه‌ای</b>تخصص، مخاطب و هدفت رو می‌شنویم.</div></li>
      <li><div><b>پیشنهاد مشخص</b>بسته و قیمت متناسب با نیازت.</div></li>
    </ol>
  </section>
</div>"""
page("contact.html", "رزرو مشاوره", "رزرو جلسه‌ی شناخت ۳۰ دقیقه‌ای رایگان برای ساخت پیج شخصی.", "contact", contact, script=contact_script)

# ============================ حریم خصوصی ============================
privacy = phead([HOME, "حریم خصوصی"], "حریم خصوصی", "حریم خصوصی", "پیش‌نویس؛ قبل از انتشار نهایی باید بازبینی حقوقی بشه.") + """
<div class="wrap" style="max-width:760px">
  <section class="s">
    <h2>چه اطلاعاتی می‌گیریم</h2>
    <p>ایمیلی که برای دریافت ایده‌های بیشتر می‌نویسی، و پیامی که در فرم تماس می‌فرستی. متن موضوعی که در ابزار رایگان می‌نویسی فقط برای ساخت همان ایده استفاده می‌شه.</p>
    <h2>برای چی استفاده می‌کنیم</h2>
    <p>برای ارسال ایده‌ها و جواب‌دادن به درخواست مشاوره. اطلاعات تو رو نمی‌فروشیم.</p>
    <h2>حذف اطلاعات</h2>
    <p>هر وقت بخوای، با ایمیل یا پیام به ما بگو تا اطلاعاتت حذف بشه.</p>
    <h2>تماس</h2>
    <p>[ایمیل]</p>
  </section>
</div>"""
page("privacy.html", "حریم خصوصی", "سیاست حریم خصوصی سادیار.", "privacy", privacy)

print("ساخته شد:", ", ".join(sorted(f for f in os.listdir(OUT) if f.endswith(".html"))))
