#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 359-19-12-2026 -- 08-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 359
FILE_STEM = f"{EDITION_NUM}-19-12-2026 -- 08-AM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Meta Muse Glimmer 1.5 Arabic · OpenAI Skydive Windows Arabic · "
    "Anthropic Conjectures Grants Arabic · Anthropic ZDR Downstream Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من Meta Muse Glimmer 1.5 Arabic الذي يُشغّل وكيلًا متعدد الوسائط بسياق "
    "مليون رمز على حاسوب بذاكرة 32 جيجابايت تحت ترخيص Apache-2.0، إلى OpenAI "
    "Skydive Windows Arabic الذي يُحرّك الفأرة واللوحة المفاتيح على Windows "
    "مع ساعة مجانية أسبوعيًا، ومن برنامج Anthropic Conjectures Grants Arabic "
    "بميزانية تصل إلى 100 مليون دولار لاختبار فرضيات علمية مولّدة بالذكاء "
    "الاصطناعي، إلى Anthropic ZDR Downstream Arabic الذي يُتيح لعملائك "
    "صفراحتفاظ بالبيانات داخل منتجك — أربع قصص صباحية في 19 ديسمبر 2026 "
    "لمن يريد أدوات عالمية ودخلًا يُضيء بداية اليوم!"
)

HERO_SUB = (
    "صباح المطورين وروّاد الأعمال: اليوم الذكاء ليس سحابة فقط — بل جهاز "
    "محلي بلا فاتورة API، ومساعد يتحكم بسطح المكتب، ومختبر أبحاث بمنح حقيقية، "
    "وعقد امتثال يُباع للمؤسسات. أربع أخبار عالمية بأسلوب عربي جذّاب، مع "
    "صندوق ذهبي لكل خبر يُحوّل الإعلان التقني إلى عرض خدمة قبل انتهاء "
    "القهوة."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "Meta Muse Glimmer 1.5 Arabic: وكيل محلي 30 مليار معيارًا — سياق "
            "مليون+ رمز على 32 جيجابايت وApache-2.0 مفتوح!"
        ),
        "lead": (
            "«أريد وكيلًا يرى الشاشة ويكتب الكود دون أن تُراقب الفاتورة كل "
            "ساعة». في 18 ديسمبر 2026، أطلقت <strong>Meta Superintelligence "
            "Labs</strong> <strong>Meta Muse Glimmer 1.5 Arabic</strong> "
            "كنموذج كثيف <strong>29.6 مليار معيارًا</strong> متعدد الوسائط "
            "تحت <strong>Apache-2.0</strong> على dev.meta.ai وHugging Face: "
            "مدخل نص وصورة وفيديو، <strong>سياق يتجاوز مليون رمز</strong>، "
            "وكميات INT4 وNVFP4 تُدخل الأوزان والسياق ضمن <strong>32 جيجابايت "
            "RAM</strong> على Mac أو GPU استهلاكي. الحزمة "
            "<strong>muse-inference</strong> مفتوحة على GitHub (PyTorch و"
            "ExecuTorch)، مع دعم llama.cpp وvLLM وSGLang. على مؤشر "
            "<strong>Artificial Analysis v5.1</strong> يحقق "
            "<strong>31 نقطة</strong> — أعلى نموذج مفتوح تحت 50B — مقابل 6 "
            "في الإصدار 1.0؛ <strong>34.8%</strong> على Terminal-Bench 4.1 "
            "و<strong>76.5%</strong> على ScreenSpot Pro. Meta لا تقدّم API "
            "رسميًا؛ السحابة اختيارية عبر مزوّدين خارجيين."
        ),
        "why": (
            "لماذا يهمّك: يفتح سوق «وكلاء محليون» للعيادات والقانون والتعليم "
            "العربي؛ يُبسّط عروض الخصوصية «بياناتك لا تغادر المكتب»؛ فرصة "
            "تدريب واستشارات للمؤسسات الخليجية التي تُقيّد السحابة."
        ),
        "caps": (
            "القدرات الأساسية: 29.6B كثيف؛ ViT-G/14؛ 1M+ سياق؛ quant INT4/"
            "NVFP4؛ muse-inference؛ DFlash-2؛ 31 على AA v5.1؛ Terminal-Bench "
            "وScreenSpot؛ بدون API Meta؛ 18 ديسمبر 2026؛ أوزان على HF."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «نشر وكيل Glimmer محلي لعيادة أو مكتب "
            "قانوني» — نشر Open WebUI + muse-inference — خلال 7–14 يومًا "
            "بـ800–4500 دولار لعميل يدفع مرة واحدة بدل اشتراك سحابي."
        ),
        "money_title": "💡 كيف تربح من Meta Muse Glimmer 1.5 Arabic؟",
        "money": [
            "<strong>تركيب وكيل محلي + ضبط INT4 وفق عتاد العميل:</strong> 5–10 أيام — 800–4500 دولار/مشروع.",
            "<strong>صيانة ربع سنوية: تحديث muse-inference واختبار سياق طويل:</strong> — 200–750 دولار/عميل.",
            "<strong>ورشة «وكيل الشاشة دون إرسال بيانات للسحابة» للفرق العربية:</strong> — 45–180 دولار/مقعد.",
            "<strong>حزمة سكربتات نشر ثلاثة سيناريوهات (تعليم، مالية، دعم):</strong> — 60–240 دولار.",
        ],
        "tags": ["Meta", "Muse Glimmer", "Local", "Apache-2.0", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "OpenAI Skydive Windows Arabic: استخدام الحاسوب على Windows رسميًا "
            "— وساعة مجانية أسبوعيًا لخطط Plus وBusiness!"
        ),
        "lead": (
            "«الوكيل كان على Mac فقط — فريقنا على Windows تُهمّش». في 18 "
            "ديسمبر 2026، أطلقت <strong>OpenAI</strong> "
            "<strong>OpenAI Skydive Windows Arabic</strong> كإصدار رسمي "
            "لوكيل <strong>استخدام الحاسوب</strong> على <strong>Windows "
            "10/11</strong>، بعد إطلاقه سابقًا على Mac. الميزة تسمح للنموذج "
            "برؤية الشاشة والنقر والكتابة ضمن سياسات موافقة المستخدم. لمشتركي "
            "<strong>ChatGPT Plus</strong> و<strong>Business Standard</strong> "
            "على Windows وMac: <strong>ساعة مجانية واحدة أسبوعيًا</strong> "
            "حتى <strong>2 يناير 2027</strong> لتجربة Skydive دون فوترة "
            "إضافية. يعمل Skydive بجانب <strong>GPT-6.3 Astra</strong> و"
            "خطوط Codex؛ OpenAI تُحذّر من حدود الأمان وتنصح بمراقبة الجلسات "
            "في بيئات العمل. الإعلان جاء في نفس يوم <strong>GPT-Live-1.2</strong> "
            "ليوحّد قصة «وكيل يرى ويسمع ويُحرّك سطح المكتب»."
        ),
        "why": (
            "لماذا يهمّك: يفتح خدمات أتمتة مكاتب عربية على Windows؛ وكالات "
            "تُبيع «تدقيق Skydive + سياسات موافقة»؛ مقارنة مع بدائل خفيفة "
            "مثل divemakeup للعملاء الحساسين للذاكرة."
        ),
        "caps": (
            "القدرات الأساسية: Windows 10/11؛ رؤية شاشة ونقر؛ Plus/Business؛ "
            "ساعة مجانية/أسبوع حتى 2 يناير 2027؛ Mac مسبقًا؛ Codex؛ حدود "
            "أمان؛ 18 ديسمبر 2026؛ تجربة قبل الاشتراك الكامل."
        ),
        "creators": (
            "للمبدعين العرب: عرض «أسبوع أتمتة مكتب Windows» — خمس مهام "
            "متكررة (تقارير، جداول، بريد) — بـ600–3200 دولار لشركة 20–100 "
            "موظفًا مع دليل موافقات داخلية."
        ),
        "money_title": "💡 كيف تربح من OpenAI Skydive Windows Arabic؟",
        "money": [
            "<strong>تدقيق جاهزية Skydive + سياسة موافقات للموظفين:</strong> 3–7 أيام — 500–2800 دولار/عميل.",
            "<strong>تشغيل أسبوعي: مهام متكررة مع سجل مراجعة بشري:</strong> — 150–600 دولار/عميل/شهر.",
            "<strong>ورشة «متى تُفعّل Skydive ومتى تمنعه» لمديري تقنية المعلومات:</strong> — 50–200 دولار/مقعد.",
            "<strong>قوالب SOP لثلاثة قطاعات (محاسبة، لوجستيات، دعم):</strong> — 40–160 دولار/حزمة.",
        ],
        "tags": ["OpenAI", "Skydive", "Windows", "Computer Use", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "Anthropic Conjectures Grants Arabic: حتى 100 مليون دولار لاختبار "
            "فرضيات علمية من Claude — فرصة للباحثين العرب!"
        ),
        "lead": (
            "«الذكاء الاصطناعي يقترح فرضيات — لكن من يمول التجربة؟». في 17 "
            "ديسمبر 2026، أعلنت <strong>Anthropic</strong> برنامج "
            "<strong>Anthropic Conjectures Grants Arabic</strong> بعد نشر "
            "مئات <strong>فرضيات أحياء جزيئية</strong> ولّدها "
            "<strong>Claude</strong>: ميزانية إجمالية تصل إلى "
            "<strong>100 مليون دولار</strong> لمنح علماء يختبرون هذه الفرضيات "
            "في مختبرات حقيقية. الهدف ليس استبدال الباحثين بل تسريع دورة "
            "«فرضية → تجربة → نتيجة». الطلبات مفتوحة للفرق الأكاديمية "
            "والصناعية؛ يُقيَّم كل مقترح على جدوى المختبر وإمكانية نشر "
            "النتائج. البرنامج يُكمّل إعلانات Anthropic عن Rattle وFlashProve "
            "في أسبوع كثيف: من البرمجة المُثبتة إلى العلم التجريبي الممول."
        ),
        "why": (
            "لماذا يهمّك: جامعات عربية ومراكز أبحاث يمكنها التقديم أو "
            "الشراكة مع مختبرات غربية؛ مستشارون يُعدّون ملفات منح بالعربية؛ "
            "قنوات محتوى «كيف نترجم فرضية Claude إلى بروتوكول مختبري»."
        ),
        "caps": (
            "القدرات الأساسية: حتى 100M$؛ فرضيات أحياء جزيئية من Claude؛ "
            "اختبار مختبري؛ أكاديميا وصناعة؛ 17 ديسمبر 2026؛ شفافية نتائج؛ "
            "يُكمّل برامج أبحاث Anthropic الأخرى."
        ),
        "creators": (
            "للمبدعين العرب: خدمة «تدقيق ملف منحة Conjectures + ترجمة "
            "بروتوكول تجريبي» — 10–15 يومًا — 1200–6000 دولار لمعهد أبحاث "
            "أو شركة biotech ناشئة."
        ),
        "money_title": "💡 كيف تربح من Anthropic Conjectures Grants Arabic؟",
        "money": [
            "<strong>إعداد ملف منحة + خطة مختبر قابلة للتدقيق:</strong> 10–15 يومًا — 1200–6000 دولار/فريق.",
            "<strong>ترجمة فرضيات Claude إلى بروتوكولات عربية/إنجليزية موحّدة:</strong> — 400–1800 دولار/حزمة.",
            "<strong>ورشة «من الفرضية الذكية إلى تجربة قابلة للنشر» للباحثين:</strong> — 60–250 دولار/مقعد.",
            "<strong>مرافقة ربع سنوية لفرق فازت بمنح جزئية:</strong> — 300–1200 دولار/فريق.",
        ],
        "tags": ["Anthropic", "Conjectures", "Grants", "Science", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "Anthropic ZDR Downstream Arabic: صفراحتفاظ بيانات لعملائك داخل "
            "منتجك — Enterprise Frontier Safeguards بيتا عامة!"
        ),
        "lead": (
            "«العميل النهائي يرفض أن تمر بياناته عبر سحابة المزوّد». في 17 "
            "ديسمبر 2026، فتحت <strong>Anthropic</strong> بيتا عامة لـ"
            "<strong>Anthropic ZDR Downstream Arabic</strong> ضمن "
            "<strong>Enterprise Frontier Safeguards (EFS)</strong>: شركات تبني "
            "منتجات على <strong>Claude</strong> يمكنها تقديم "
            "<strong>صفراحتفاظ بيانات (ZDR)</strong> لعملائهم المؤهّلين — "
            "دون أن تحتفظ Anthropic أو مزوّد السحابة بنسخة من المدخلات "
            "والمخرجات. البيانات والمراقبة الأمنية تُخزَّن في "
            "<strong>Amazon S3</strong> أو <strong>Google Cloud Storage</strong> "
            "لدى العميل أو شركة المنتج؛ لا تُستخدم لتدريب النماذج. طُوِّر "
            "EFS مع أكثر من <strong>100 عميل</strong>، يشمل ربع <strong>Fortune "
            "100</strong>؛ شركاء مثل Blitzy وHarvey اختبروا النسخة السفلية في "
            "بيتا خاصة. النماذج القادرة تشمل <strong>Claude Fable 5.2</strong> "
            "وأحدث إصدارات Claude للمؤسسات."
        ),
        "why": (
            "لماذا يهمّك: شركات SaaS عربية تُضيف شريحة «امتثال ZDR» برسوم "
            "أعلى؛ مستشارون امتثال يُبيعون تكامل S3/GCS؛ يُكمّل رسالة "
            "الخصوصية مع Muse المحلي وSkydive المُراقَب."
        ),
        "caps": (
            "القدرات الأساسية: ZDR للعملاء النهائيين؛ EFS؛ تخزين S3/GCS؛ "
            "لا تدريب على البيانات؛ Fable 5.2؛ بيتا 17 ديسمبر 2026؛ Fortune "
            "100 شريك؛ منتجات Claude الطرف الثالث."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «طبقة ZDR لمنتج SaaS عربي على Claude» — "
            "هندسة تخزين + عقد امتثال — خلال 14–21 يومًا بـ5000–18000 دولار "
            "لشركة B2B في قطاع صحي أو مالي."
        ),
        "money_title": "💡 كيف تربح من Anthropic ZDR Downstream Arabic؟",
        "money": [
            "<strong>تصميم معمارية ZDR + ربط S3/GCS لمنتج Claude:</strong> 14–21 يومًا — 5000–18000 دولار/عميل.",
            "<strong>تدقيق امتثال سنوي: مسار البيانات وعقود العملاء:</strong> — 800–3500 دولار/عميل.",
            "<strong>ورشة «بع منتجك بشعار صفراحتفاظ حقيقي» لفِرق المنتج:</strong> — 70–280 دولار/مقعد.",
            "<strong>قوالب DPA وملحق ZDR بالعربية لثلاثة قطاعات:</strong> — 90–350 دولار.",
        ],
        "tags": ["Anthropic", "ZDR", "Enterprise", "Privacy", "Arabic"],
    },
]


def article_html(a, idx):
    items = "\n".join(f"          <li>{m}</li>" for m in a["money"])
    tags = "\n".join(f'        <span class="tag">{t}</span>' for t in a["tags"])
    return f"""
    <article class="article" id="article-{idx}">
      <div class="article-number">{a["num"]}</div>
      <h2>{a["h2"]}</h2>
      <p class="article-lead">{a["lead"]}</p>
      <p>{a["why"]}</p>
      <p>{a["caps"]}</p>
      <p>{a["creators"]}</p>

      <div class="money-box">
        <h3>{a["money_title"]}</h3>
        <ul>
{items}
        </ul>
      </div>

      <div class="tags">
{tags}
      </div>
    </article>"""


def build_html():
    body = "".join(article_html(a, i) for i, a in enumerate(ARTICLES, 1))
    desc = (
        f"أحدث أخبار الذكاء الاصطناعي العالمية بالعربية — {TOPICS_PLAIN}، "
        "وأفكار لتحقيق الدخل من AI"
    )
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="{desc}">
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 19 ديسمبر 2026 | 08 صباحاً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">☀️ نشرة AI الصباحية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 19 ديسمبر 2026</span>
        <span>☀️ 08 صباحاً (UTC)</span>
        <span>📰 4 أخبار عالمية</span>
        <span>🔢 الإصدار {EDITION_NUM}</span>
      </div>
    </header>
{body}

    <footer class="site-footer">
      <p>نشرة أخبار الذكاء الاصطناعي العالمية — إصدار {FILE_STEM}</p>
      <p style="margin-top: 0.5rem;"><a href="index.html">← جميع الإصدارات</a></p>
    </footer>

  </div>

</body>
</html>
"""


HTML = build_html()

INDEX_ENTRY = f"""      <li>
        <a href="{FILE_STEM}.html">
          📰 #{EDITION_NUM} — 19 ديسمبر 2026 — 08 صباحاً (UTC)
          <br>
          <small style="color: var(--text-muted); font-weight: 400;">{TOPICS}</small>
        </a>
      </li>
"""


def update_index():
    content = INDEX.read_text(encoding="utf-8")
    marker = '    <ul class="edition-list">\n'
    if FILE_STEM not in content:
        content = content.replace(marker, marker + INDEX_ENTRY)
        with open(INDEX, "w", encoding="utf-8", newline="\n") as f:
            f.write(content)
        print(f"Updated: {INDEX}")
    else:
        print(f"Index already contains entry: {INDEX}")


def update_readme():
    new = f"news/{FILE_STEM}.html"
    encoded = FILE_STEM.replace(" ", "%20")
    content = README.read_text(encoding="utf-8")
    new_line = (
        f"- [`{new}`](news/{encoded}.html) — أحدث إصدار #{EDITION_NUM} ({TOPICS_PLAIN}) "
        f"(4 أخبار + أفكار ربح من AI)"
    )
    lines = content.splitlines()
    for i, line in enumerate(lines):
        if "أحدث إصدار" in line and "news/" in line:
            if FILE_STEM in line:
                print(f"README already points to latest: {README}")
                return
            lines[i] = new_line
            break
    else:
        raise SystemExit("ERROR: could not find README latest edition line")
    with open(README, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")
    print(f"Written: {README}")


def validate_output():
    data = OUTPUT.read_bytes()
    if b"\x00" in data:
        raise SystemExit("ERROR: null bytes found in output")
    if data[:3] == b"\xef\xbb\xbf":
        raise SystemExit("ERROR: BOM found in output")
    text = OUTPUT.read_text(encoding="utf-8")
    if "article-4" not in text:
        raise SystemExit("ERROR: missing article-4")
    if text.count('class="article"') != 4:
        raise SystemExit(f"ERROR: expected 4 articles, found {text.count('class=\"article\"')}")
    if not text.startswith("<!DOCTYPE html>"):
        raise SystemExit("ERROR: invalid HTML start")
    if not text.rstrip().endswith("</html>"):
        raise SystemExit("ERROR: invalid HTML end")
    bad_patterns = [
        "dollar",
        "mlions",
        "millones",
        "bringing",
        "الLlatin",
        "أfكar",
        "dolgar",
        "البروtokol",
        "أktober",
        "disappoint",
        "Arabs:",
        "القدrات",
        "frighten",
        "simulates",
        "المشkلة",
        "mezclar",
        "prefe r",
        "الإصrador",
        "يبni",
        "عArabية",
        "أكtober",
        "ت TECH",
        "democratize",
    ]
    for pat in bad_patterns:
        if pat in text:
            raise SystemExit(f"ERROR: mixed-script typo found: {pat}")
    if re.search(r"[yY][\u064B-\u0652\u0670]", text):
        raise SystemExit("ERROR: Latin y with Arabic diacritic found")
    if "\u00fc" in text or "yü" in text:
        raise SystemExit("ERROR: Latin ü found — use Arabic يُ")
    try:
        data.decode("utf-8")
    except UnicodeDecodeError:
        raise SystemExit("ERROR: file is not valid UTF-8")
    if data[1:2] == b"\x00":
        raise SystemExit("ERROR: possible UTF-16 encoding detected")
    print("Validation passed: UTF-8, no null bytes, 4 articles, valid HTML structure")


def main():
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(HTML)
    print(f"Written: {OUTPUT}")
    print(f"Size: {OUTPUT.stat().st_size} bytes")
    validate_output()
    update_index()
    update_readme()


if __name__ == "__main__":
    main()