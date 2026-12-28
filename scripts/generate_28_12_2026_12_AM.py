#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 385-28-12-2026 -- 12-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 385
FILE_STEM = f"{EDITION_NUM}-28-12-2026 -- 12-AM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Meta Manus Agent Acquisition Arabic · Google Gemini Video Verification SynthID Arabic · "
    "Giselle Visual AI Builder Open Source Arabic · LensAI Agent Cost Tracing Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من Meta Manus Agent Acquisition Arabic حيث يستحوذ ميتا على وكيل عام بأكثر من ملياري "
    "دولار ليخدم مليارات المستخدمين عبر Meta AI، إلى Google Gemini Video Verification "
    "SynthID Arabic الذي يُميّز مقاطع الفيديو المولّدة بالذكاء الاصطناعي في تطبيق Gemini، "
    "ومن Giselle Visual AI Builder Open Source Arabic حيث تبنّي تطبيقات متعددة النماذج "
    "بالسحب والإفلات تحت رخصة Apache، إلى LensAI Agent Cost Tracing Arabic الذي يضبط "
    "تكاليف الـLLM لكل مستخدم ومهمة — أربع قصص ليلية في 28 ديسمبر 2026 لمن يريد وكلاء "
    "عالمية وشفافية مالية ودخلًا يُضيء بداية أسبوع جديد!"
)

HERO_SUB = (
    "ليلة روّاد المنتج ومدراء التكنولوجيا والمستقلين: الاستحواذات أصبحت على وكلاء مدفوعة "
    "الاشتراك لا على نماذج فقط، والثقة الرقمية أصبحت فحص فيديو بلمسة واحدة، وبناء التطبيق "
    "أصبح مرئيًا ومفتوح المصدر، والربحية أصبحت تتبّع تكلفة كل استدعاء أداة. أربع أخبار "
    "عالمية بأسلوب عربي جذّاب، مع صندوق ذهبي لكل خبر يُحوّل الخبر إلى خطة دخل واضحة."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "Meta Manus Agent Acquisition Arabic: ميتا تستحوذ على Manus — وكيل عام "
            "للبحث والبرمجة والتحليل بأكثر من 2 مليار دولار ليدخل Meta AI!"
        ),
        "lead": (
            "«العميل يريد وكيلًا ينفّذ التقرير كاملًا — لا مساعدًا يطلب تعليمات كل دقيقة». "
            "في 29 ديسمبر 2025، أعلنت <strong>Meta</strong> عن استحواذها على <strong>Manus</strong>، "
            "شركة سنغافورية بناها مؤسّسون صينيون وقدّمت أول <strong>وكيل ذكاء اصطناعي عام</strong> "
            "قادر على التخطيط والتنفيذ باستقلالية في أبحاث السوق والبرمجة وتحليل البيانات. قُيّمت "
            "الصفقة بأكثر من <strong>ملياري دولار</strong>، وستواصل Meta تشغيل وبيع خدمة Manus مع "
            "دمجها في منتجاتها بما فيها <strong>Meta AI</strong>. Manus يخدم ملايين المستخدمين "
            "والشركات، وسبق أن تجاوزت إيراداتها المتكررة السنوية <strong>100 مليون دولار</strong> "
            "خلال ثمانية أشهر من الإطلاق. للوكالات العربية: الصفقة تعني موجة تكاملات «وكيل جاهز "
            "للأعمال» على واتساب وإنستغرام وميتا للأعمال — فرصة استشارات تهيئة وعقود تشغيل شهرية."
        ),
        "why": (
            "لماذا يهمّك: يُسرّع وصول وكلاء عامة للأسواق العربية؛ يفتح تدريبًا على سير عمل Manus "
            "للفرق التجارية؛ يُعزّز منافسة الوكلاء أمام ChatGPT وClaude؛ يخلق طلبًا على ضبط "
            "الحوكمة والامتثال عند دمج الوكيل في بيانات العميل."
        ),
        "caps": (
            "القدرات الأساسية: Manus؛ Meta؛ وكيل عام؛ استحواذ؛ Meta AI؛ بحث سوق؛ برمجة؛ "
            "تحليل بيانات؛ 29 ديسمبر 2025؛ أكثر من 2 مليار دولار؛ وكلاء مستقلة."
        ),
        "creators": (
            "للمبدعين العرب: باقة «Manus لقطاعك» — قوالب مهام عربية + سياسات بيانات — خلال "
            "7–12 يومًا بـ1400–5600 دولار لشركة تجارة إلكترونية أو مجموعة استثمارية."
        ),
        "money_title": "💡 كيف تربح من Meta Manus Agent Acquisition Arabic؟",
        "money": [
            "<strong>تهيئة Manus لفرق مبيعات وبحث (قوالب + مراجعة بشرية):</strong> 7–12 يومًا — 1400–5600 دولار/عميل.",
            "<strong>اشتراك شهري: إدارة مهام الوكيل وتحسين التكلفة:</strong> — 450–1800 دولار/شهر.",
            "<strong>مكتبة 15 سير عمل Manus (تقارير، عروض، كود):</strong> — 70–280 دولار.",
            "<strong>ورشة «من فكرة إلى تنفيذ بوكيل عام»:</strong> — 75–300 دولار/مقعد.",
        ],
        "tags": ["Meta", "Manus", "General Agent", "Acquisition", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "Google Gemini Video Verification SynthID Arabic: ارفع فيديو في Gemini "
            "واسأل «هل هذا مولّد بالذكاء الاصطناعي؟» — SynthID يحدّد المقاطع بدقة!"
        ),
        "lead": (
            "«الفيديو منتشر والشائعات تتضاعف — والفريق لا يعرف مصدر التلاعب». ضمن تحديثات "
            "<strong>Google</strong> لديسمبر 2025، أضافت تطبيق <strong>Gemini</strong> أداة "
            "<strong>التحقق من الفيديو</strong>: يمكنك رفع مقطع حتى <strong>100 ميجابايت</strong> "
            "أو <strong>90 ثانية</strong> وسؤال Gemini عما إذا كان المحتوى مُولَّدًا أو مُعدَّلًا "
            "بأدوات Google للذكاء الاصطناعي. النموذج يستعين بعلامات <strong>SynthID</strong> "
            "غير المرئية لتحليل المسارات الصوتية والمرئية وتحديد المقاطع التي تحتوي عناصر "
            "مولّدة بالذكاء الاصطناعي. للإعلام العربي والعلامات التجارية والامتثال: هذه ليست "
            "ميزة ترفيهية — إنها طبقة ثقة تُفتح كخدمة تدقيق محتوى واستشارات حماية سمعة."
        ),
        "why": (
            "لماذا يهمّك: يقلّل مخاطر الأخبار المزيفة بالفيديو؛ يخدم فرق الامتثال والعلاقات "
            "العامة؛ يُكمّل أدوات الصور والنص؛ يفتح منتجات فحص محتوى للمنصّات الإقليمية؛ "
            "يُنشئ طلبًا على تدريب فرق التحرير."
        ),
        "caps": (
            "القدرات الأساسية: Gemini؛ تحقق فيديو؛ SynthID؛ علامة مائية؛ 90 ثانية؛ "
            "100 ميجابايت؛ صوت وصورة؛ ديسمبر 2025؛ ثقة رقمية؛ كشف تزييف."
        ),
        "creators": (
            "للمبدعين العرب: خدمة «تدقيق فيديو أسبوعي» للقنوات الإخبارية — تقرير Gemini + "
            "توصيات — خلال 3–5 أيام إعداد أولي بـ800–3200 دولار لجهة إعلامية أو منصّة UGC."
        ),
        "money_title": "💡 كيف تربح من Google Gemini Video Verification SynthID Arabic؟",
        "money": [
            "<strong>إعداد غرفة عمليات تدقيق فيديو (سياسات + قوالب تقارير):</strong> 5–8 أيام — 800–3200 دولار/عميل.",
            "<strong>اشتراك شهري: فحص دفعي للمحتوى قبل النشر:</strong> — 300–1200 دولار/شهر.",
            "<strong>دليل امتثال SynthID لفِرق التسويق:</strong> — 45–180 دولار.",
            "<strong>تدريب صحفيين على التحقق السريع بالفيديو:</strong> — 55–220 دولار/مقعد.",
        ],
        "tags": ["Google", "Gemini", "SynthID", "Video", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "Giselle Visual AI Builder Open Source Arabic: منصّة مرئية مفتوحة المصدر "
            "— اربط GPT وClaude وGemini في سير عمل واحد بدون كود!"
        ),
        "lead": (
            "«المسوّق يريد أتمتة بحث المنافسين لساعات — والمهندس مشغول بإصلاح الـbacklog». "
            "في 29 ديسمبر 2025، أطلقت <strong>ROUTE06</strong> عالميًا <strong>Giselle</strong>، "
            "منصّة <strong>بناء تطبيقات ذكاء اصطناعي مرئية</strong> مفتوحة المصدر تحت "
            "<strong>Apache License 2.0</strong>. تُصمَّم المسارات بسحب وإفلات مثل مخطط "
            "انسيابي، وتُشغَّل مهام طويلة في بيئة تنفيذ منفصلة مع تتبّع تقدّم فوري. يمكن "
            "دمج نماذج مثل <strong>GPT-5.2</strong> و<strong>Claude Opus 4.5</strong> و"
            "<strong>Gemini 3 Flash</strong> في سير عمل واحد، مع تكامل <strong>GitHub</strong> "
            "للأتمتة حول Issues وطلبات الدمج ومعرفة مخصّصة من مستودعاتك. للفرق العربية "
            "غير التقنية: Giselle طريق سريع لبيع «تطبيق ذكاء اصطناعي لقطاعك» دون بناء فريق "
            "بايثون كامل."
        ),
        "why": (
            "لماذا يهمّك: يخفّض حاجز الدخول لبناء الوكلاء؛ مفتوح المصدر يتيح تخصيصًا محليًا؛ "
            "يدعم مهام طويلة كعمليات أعمال؛ يُكمّل Antigravity وWorkspace Studio بزاوية "
            "الشركات الصغيرة؛ يفتح استضافة وصيانة Giselle كخدمة."
        ),
        "caps": (
            "القدرات الأساسية: Giselle؛ مفتوح المصدر؛ Apache 2.0؛ محرر عقد؛ مهام طويلة؛ "
            "متعدد النماذج؛ GitHub؛ RAG؛ 29 ديسمبر 2025؛ بدون كود؛ giselles.ai."
        ),
        "creators": (
            "للمبدعين العرب: نشر Giselle على سحابة العميل مع 3 تطبيقات جاهزة (بحث، محتوى، "
            "مراجعة كود) — خلال 10–14 يومًا بـ1600–6400 دولار لشركة متوسطة أو مسرّع أعمال."
        ),
        "money_title": "💡 كيف تربح من Giselle Visual AI Builder Open Source Arabic؟",
        "money": [
            "<strong>نشر وضبط Giselle (تطبيقات + تكامل GitHub):</strong> 10–14 يومًا — 1600–6400 دولار/مشروع.",
            "<strong>اشتراك شهري: صيانة مسارات وتحسين تكلفة النماذج:</strong> — 400–1600 دولار/شهر.",
            "<strong>حزمة 10 قوالب Giselle لقطاع (تعليم، تجزئة، قانون):</strong> — 65–260 دولار.",
            "<strong>يوم تدريب «ابنِ أول تطبيق ذكاء اصطناعي مرئي»:</strong> — 500–2000 دولار/يوم.",
        ],
        "tags": ["Giselle", "Open Source", "No-Code", "Multi-Model", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "LensAI Agent Cost Tracing Arabic: تتبّع تكلفة الوكيل لحظة بلحظة "
            "— لكل مستخدم ومهمة وطلب LLM حتى تُسعّر SaaS الذكاء الاصطناعي بربحية!"
        ),
        "lead": (
            "«الوكيل يعمل والإيراد ثابت — وفجأة فاتورة النماذج تلتهم الهامش». في 25 ديسمبر "
            "2025، أطلقت <strong>LensAI</strong> نسخة <strong>بيتا</strong> العامة: أداة "
            "تحليلية تتتبّع وتُحلّل عمل الوكلاء من زاوية <strong>الأعمال والتشغيل</strong>، "
            "مع قياس استهلاك <strong>LLM</strong> والأدوات على مستوى المستخدم والمهمة والطلب "
            "في الوقت الفعلي. فُرضت الفكرة بعد ارتفاعات غير متوقعة في تكاليف النماذج أدت أحيانًا "
            "إلى تعطّل الخدمة — والحاجة إلى رؤية أوضح من أدوات المراقبة التقليدية. LensAI "
            "تسعى لتمكين فرق الذكاء الاصطناعي من إدارة الهوامش والتسعير بدل بناء وكيل فقط. "
            "للمستقلين والشركات العربية التي تبيع وكلاء للعملاء: بدون تتبّع تكلفة، كل عقد "
            "اشتراك مخاطرة — LensAI تُحوّل الاستشارة إلى «وحدة اقتصاد وكيل» قابلة للفوترة."
        ),
        "why": (
            "لماذا يهمّك: يمنع صدمات الفواتير؛ يُحسّن التسعير لكل عميل؛ يكشف أدوات مكلفة؛ "
            "يدعم نمو SaaS للوكلاء؛ يفتح تقارير ربحية شهرية للمستثمرين."
        ),
        "caps": (
            "القدرات الأساسية: LensAI؛ تتبّع تكلفة؛ وكلاء؛ LLM؛ وقت فعلي؛ مستخدم؛ مهمة؛ "
            "هامش؛ تسعير؛ 25 ديسمبر 2025؛ بيتا؛ getlens.ai."
        ),
        "creators": (
            "للمبدعين العرب: تدقيق اقتصاد وكيل لعميل SaaS — خريطة تكلفة + توصيات تسعير — "
            "خلال 5–7 أيام بـ950–3800 دولار لشركة ناشئة أو وكالة تبني وكلاء."
        ),
        "money_title": "💡 كيف تربح من LensAI Agent Cost Tracing Arabic؟",
        "money": [
            "<strong>تدقيق اقتصاد الوكيل وربط LensAI (لوحات + تنبيهات):</strong> 5–7 أيام — 950–3800 دولار/عميل.",
            "<strong>اشتراك شهري: مراجعة هوامش وضبط استدعاء الأدوات:</strong> — 350–1400 دولار/شهر.",
            "<strong>دليل تسعير وكيل SaaS للسوق العربي:</strong> — 50–200 دولار.",
            "<strong>ورشة «من الحرق إلى الربح في وكلاء LLM»:</strong> — 60–240 دولار/مقعد.",
        ],
        "tags": ["LensAI", "FinOps", "Agents", "LLM Costs", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 28 ديسمبر 2026 | 12 منتصف الليل</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌙 نشرة AI الليلية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 28 ديسمبر 2026</span>
        <span>🌙 12 منتصف الليل (UTC)</span>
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
          📰 #{EDITION_NUM} — 28 ديسمبر 2026 — 12 منتصف الليل (UTC)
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