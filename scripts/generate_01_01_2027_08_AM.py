#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 398-01-01-2027 -- 08-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 398
FILE_STEM = f"{EDITION_NUM}-01-01-2027 -- 08-AM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Anthropic Claude Duet Arabic · Perplexity for Engineering Arabic · "
    "NVIDIA NOCA Arabic · Meta Muse Network Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من Anthropic Claude Duet Arabic الذي يخرج من المعاينة البحثية ليعمل كرفيق استباقي "
    "يراجع بريدك وجدولك وينفّذ مهامًا بموافقتك، إلى Perplexity for Engineering Arabic "
    "مساحة هندسة متعددة النماذج مع زملاء وكلاء يستمرون بعد إغلاق الحاسوب، "
    "ومن NVIDIA NOCA Arabic عدة مفتوحة المصدر لأتمتة استخدام الحاسوب بعزل أمني، "
    "إلى Meta Muse Network Arabic شبكة تنسيق بين مساعدين شخصيين للعائلة والفريق — "
    "أربع قصص صباحية في أول يناير 2027 لمن يريد أدوات عالمية ودخلًا يبدأ مع فنجان القهوة!"
)

HERO_SUB = (
    "صباح روّاد الوكلاء والاستشاريين: الوكيل الذي ينتظر أمرك فقط يتأخر عن المنافس؛ "
    "من يبيع تشغيلًا استباقيًا آمنًا، أو مساحة هندسة بلا انقطاع سياق، أو أتمتة حاسوب "
    "معزولة، أو تنسيقًا بين وكلاء بموافقات دقيقة، يملك أربعة عروض قبل اجتماع العميل. "
    "أربع أخبار عالمية بأسلوب عربي جذّاب، مع صندوق ذهبي لكل خبر يُحوّل الخبر إلى خطة ربح."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "Anthropic Claude Duet Arabic: وكيل استباقي يخرج من البحث "
            "— يراقب البريد والتقويم ويتصرف قبل أن تطلب!"
        ),
        "lead": (
            "«صباحك يبدأ بخمسين رسالة — والوكيل ينتظر أن تسأله». "
            "في ديسمبر 2026، أعلنت <strong>Anthropic</strong> أن <strong>Claude Duet</strong> "
            "خرج من المعاينة البحثية ضمن حزمة <strong>Anthropic Claude Duet Arabic</strong>: "
            "رفيق رقمي يعمل في الخلفية على جهازك، يقرأ البريد والتقويم ويُهيّئ مسودات إجراءات "
            "مثل جدولة اجتماعات أو تلخيص سلاسل طويلة، مع <strong>موافقة صريحة</strong> قبل أي "
            "إرسال أو حجز. بخلاف الدردشة التفاعلية، Duet يُصمَّم ليكون <strong>استباقيًا</strong>: "
            "يقترح متابعات، يُذكّر بالمواعيد، ويُكمّل مهامًا روتينية بينما تركز على العمل "
            "العميق. Anthropic تُؤكّد ضوابط خصوصية وتقارير نشاط تظهر ما فعله الوكيل ولِمَ — "
            "نموذج يهم فرق الامتثال في الخليج. لروّاد الخليج: عرض «أسبوع Duet منظم» "
            "للمديرين التنفيذيين الذين يغرقون في المراسلات."
        ),
        "why": (
            "لماذا يهمّك: يفتح سوق «مساعد تنفيذي رقمي»؛ يقلّل زمن الاستجابة للعملاء؛ "
            "يتطلّب ضبط حدود واضحة؛ مناسب لوكالات تُغلّف إعدادًا آمنًا؛ "
            "لا يستبدل قرارات استراتيجية حساسة."
        ),
        "caps": (
            "القدرات الأساسية: Claude Duet؛ استباقي؛ بريد وتقويم؛ موافقات؛ تلخيص؛ "
            "متابعات؛ خصوصية؛ ديسمبر 2026؛ Anthropic؛ إنتاجية تنفيذية."
        ),
        "creators": (
            "للمبدعين العرب: باقة «Duet للمدير» — ضبط حسابات، سياسات موافقة، تدريب أسبوع — "
            "6–9 أيام بـ2100–8400 دولار للشركات في دبي والرياض."
        ),
        "money_title": "💡 كيف تربح من Anthropic Claude Duet Arabic؟",
        "money": [
            "<strong>إعداد Claude Duet مع سياسات موافقة وتقارير نشاط:</strong> 6–9 أيام — 2100–8400 دولار/عميل.",
            "<strong>مراجعة شهرية لمهام الوكيل وضبط الحدود:</strong> — 420–1680 دولار/عميل/شهر.",
            "<strong>ورشة «من دردشة إلى وكيل استباقي» للفرق التنفيذية:</strong> — 70–280 دولار/مقعد.",
            "<strong>قوالب عربية لسجل موافقات الوكيل الرقمي:</strong> — 50–200 دولار.",
        ],
        "tags": ["Anthropic", "Claude Duet", "Proactive", "Executive", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "Perplexity for Engineering Arabic: مساحة هندسة متعددة النماذج "
            "— تبدّل Claude وGPT وGemini وGrok دون فقدان السياق!"
        ),
        "lead": (
            "«المهمة بدأت على Claude — ثم احتجت قوة Gemini للواجهة، فضاع السياق». "
            "في 19 ديسمبر 2026، أطلقت <strong>Perplexity</strong> "
            "<strong>Perplexity for Engineering</strong> تحت اسم "
            "<strong>Perplexity for Engineering Arabic</strong>: مساحة عمل للمهندسين "
            "تجمع نماذج <strong>Anthropic وOpenAI وGoogle وxAI</strong> في مسار واحد، "
            "مع تشغيل كود على آلات محلية وبعيدة وسحابية، وتفويض مهام طويلة إلى "
            "<strong>Teammates</strong> وكلاء مستمرين يعملون بعد إغلاق اللابتوب. "
            "المنصة متاحة لخطط <strong>Pro وMax</strong> وللفرق المؤسسية، "
            "وتركز على الحفاظ على السياق عند تبديل النموذج — قفزة لفرق لا تريد "
            "الالتزام بمورد واحد. لاستشاريي البرمجيات العرب: بيع «مختبر نماذج موحّد» "
            "لشركة ناشئة تختبر عدة وكلاء برمجة قبل عقد سنوي."
        ),
        "why": (
            "لماذا يهمّك: يُقلّل الاعتماد على نموذج واحد؛ يُسرّع مقارنة الأداء على مشاريع حقيقية؛ "
            "يفتح خدمة تدريب على سير عمل متعدد النماذج؛ يحتاج حوكمة مفاتيح API؛ "
            "لا يحلّ مشكلة جودة الكود بدون مراجعة بشرية."
        ),
        "caps": (
            "القدرات الأساسية: Perplexity for Engineering؛ متعدد النماذج؛ Teammates؛ "
            "تشغيل كود؛ سياق مستمر؛ Pro وMax؛ ديسمبر 2026؛ فرق هندسة؛ وكلاء طويلة الأمد."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «سير عمل هندسة Perplexity» — إعداد فرق + Teammates + سياسة نماذج — "
            "10–14 يومًا بـ4800–19200 دولار."
        ),
        "money_title": "💡 كيف تربح من Perplexity for Engineering Arabic؟",
        "money": [
            "<strong>نشر مساحة هندسة Perplexity لفرق 5–20 مهندسًا:</strong> 10–14 يومًا — 4800–19200 دولار.",
            "<strong>لوحة مقارنة نماذج شهرية على مشاريع العميل:</strong> — 480–1920 دولار/شهر.",
            "<strong>دورة «Teammates ووكلاء لا ينامون» للمطوّرين:</strong> — 80–320 دولار/مقعد.",
            "<strong>دليل عربي لتبديل النماذج دون كسر السياق:</strong> — 55–220 دولار.",
        ],
        "tags": ["Perplexity", "Engineering", "Multi-model", "Teammates", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "NVIDIA NOCA Arabic: Open Computer Agent مفتوح المصدر "
            "— أتمتة حاسوب ومتصفح وطرفية بعزل وموافقات أدوات!"
        ),
        "lead": (
            "«الوكيل نقرّ زرًا خاطئًا — والعميل أوقف المشروع». "
            "في 19 ديسمبر 2026، أصدرت <strong>NVIDIA</strong> "
            "<strong>Open Computer Agent (NOCA)</strong> ضمن إطار "
            "<strong>NVIDIA NOCA Arabic</strong>: مجموعة أدوات مفتوحة المصدر "
            "لأتمتة استخدام الحاسوب من وكلاء الذكاء الاصطناعي. تتضمن واجهة "
            "<strong>CLI</strong>، بيئة تشغيل <strong>OpenShell</strong> معزولة، "
            "ومتحكّمات للحاسوب والمتصفح والطرفية على الجهاز المستهدف، "
            "مع <strong>موافقات قابلة للضبط</strong> على كل أداة. "
            "أوضاع تنفيذ <strong>Native وCodex وLite</strong> تُتيح مواءمة بين الأداء والأمان. "
            "المشروع يستهدف فرق الأمن والعمليات التي تريد أتمتة دون منح الوكيل صلاحيات غير مقيدة — "
            "مناسب لوكالات MENA التي تبني «موظفًا رقميًا» للمكاتب الخلفية. "
            "للمبدعين: حزمة نشر NOCA داخل شبكة العميل خلال أسبوعين."
        ),
        "why": (
            "لماذا يهمّك: يُخفّض تكلفة بناء computer-use من الصفر؛ عزل يطمئن الأمن؛ "
            "مفتوح المصدر يُسهّل التخصيص؛ يحتاج اختبارًا على بيئات العميل؛ "
            "لا يُلغي مسؤولية مراجعة الأفعال الحساسة."
        ),
        "caps": (
            "القدرات الأساسية: NVIDIA؛ NOCA؛ Open Computer Agent؛ OpenShell؛ "
            "متصفح وطرفية؛ موافقات أدوات؛ مفتوح المصدر؛ ديسمبر 2026؛ أتمتة مكتب."
        ),
        "creators": (
            "للمبدعين العرب: نشر NOCA مع سياسة موافقات لقطاع التأمين أو اللوجستيات — "
            "12–18 يومًا بـ5600–22400 دولار."
        ),
        "money_title": "💡 كيف تربح من NVIDIA NOCA Arabic؟",
        "money": [
            "<strong>تنصيب NOCA مع عزل OpenShell واختبار 3–5 مسارات:</strong> 12–18 يومًا — 5600–22400 دولار.",
            "<strong>صيانة وتحديث سياسات الأدوات شهريًا:</strong> — 560–2240 دولار/عميل/شهر.",
            "<strong>ورشة «أتمتة حاسوب بأمان للمؤسسات»:</strong> — 75–300 دولار/مقعد.",
            "<strong>قائمة تحقق امتثال قبل تفعيل وكلاء الحاسوب:</strong> — 60–240 دولار.",
        ],
        "tags": ["NVIDIA", "NOCA", "Computer Use", "Open Source", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "Meta Muse Network Arabic: شبكة تعاون بين وكلاء شخصيين "
            "— خطط العائلة والفريق بموافقات دقيقة على الخصوصية!"
        ),
        "lead": (
            "«نسّق اجتماع العائلة عبر عشر محادثات — بينما كل واحد يستخدم مساعدًا مختلفًا». "
            "في ديسمبر 2026، أطلقت <strong>Meta</strong> "
            "<strong>Muse Network</strong> ضمن منتج <strong>Meta Muse Network Arabic</strong>: "
            "ميزة تسمح لمساعدك الشخصي <strong>Muse</strong> بالتواصل مع مساعدين آخرين "
            "لأصدقائك وزملائك وعائلتك لتنسيق الخطط، والعمل في مساحات مشتركة، "
            "وإنجاز المتابعات — مع <strong>ضوابط مشاركة وموافقة</strong> على مستوى دقيق. "
            "الفكرة: وكلاء يتفاوضون نيابة عن البشر على تفاصيل الوقت والمكان دون كشف "
            "تقويم كامل دون إذن. Meta تستهدف الاستخدام الاجتماعي والمهني الخفيف؛ "
            "لروّاد الأعمال العرب فرصة «تصميم سير عمل تنسيق وكلاء» للفعاليات والفرق "
            "الهجينة. انتبه: النجاح يعتمد على ثقة المستخدمين في حدود المشاركة."
        ),
        "why": (
            "لماذا يهمّك: يفتح نماذج تنسيق B2B2C؛ يُنشئ طلب استشارات خصوصية؛ "
            "مناسب لمنظمي فعاليات ومجتمعات؛ يتطلّب تعليم المستخدمين للموافقات؛ "
            "لا يُحلّ تعارضات الجدولة المعقدة دائمًا."
        ),
        "caps": (
            "القدرات الأساسية: Meta؛ Muse Network؛ تعاون وكلاء؛ خصوصية؛ موافقات؛ "
            "مساحات مشتركة؛ تنسيق خطط؛ ديسمبر 2026؛ مساعد شخصي؛ A2A اجتماعي."
        ),
        "creators": (
            "للمبدعين العرب: ورشة تطبيقية «وكلاء يتفاوضون عنك» للفرق الهجينة — "
            "يومان بـ1400–5600 دولار للمؤسسات الإقليمية."
        ),
        "money_title": "💡 كيف تربح من Meta Muse Network Arabic؟",
        "money": [
            "<strong>تصميم سياسات مشاركة وكلاء لفريق أو عائلة ممتدة:</strong> 4–7 أيام — 1600–6400 دولار.",
            "<strong>إدارة فعالية بتنسيق وكلاء Muse لمدعوين:</strong> — 800–3200 دولار/فعالية.",
            "<strong>دورة «خصوصية الوكلاء المتصلة» بالعربية:</strong> — 65–260 دولار/مقعد.",
            "<strong>قوالب موافقات عربية للتعاون بين المساعدين:</strong> — 45–180 دولار.",
        ],
        "tags": ["Meta", "Muse", "Agent Network", "Privacy", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 1 يناير 2027 | 08 صباحاً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">☀️ نشرة AI الصباحية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 1 يناير 2027</span>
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
          📰 #{EDITION_NUM} — 1 يناير 2027 — 08 صباحاً (UTC)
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
    if len(data) > 1 and data[1:2] == b"\x00":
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