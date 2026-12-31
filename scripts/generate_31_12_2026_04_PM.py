#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 396-31-12-2026 -- 04-PM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 396
FILE_STEM = f"{EDITION_NUM}-31-12-2026 -- 04-PM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Microsoft Nvidia Anthropic Cloud Arabic · OpenAI Broadcom Custom Chips Arabic · "
    "OpenAI Head of Preparedness Arabic · Amazon OpenAI Investment Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من Microsoft Nvidia Anthropic Cloud Arabic حيث يتراكم نحو خمسة مليارات من مايكروسوفت وعشرة من نفيديا "
    "وثلاثون مليار دولار التزام سحابي لجيجاواط حوسبة Grace Blackwell على Azure، "
    "إلى OpenAI Broadcom Custom Chips Arabic ورقائق الذكاء الأولى المصمّمة بالشراكة لتخفيف ضغط طلبات GPU، "
    "ومن OpenAI Head of Preparedness Arabic منصب أمان حدودي بأجر يتجاوز نصف مليون دولار يحميك من قدرات الخطر، "
    "إلى Amazon OpenAI Investment Arabic ومفاوضات استثمار قد تبلغ عشرة مليارات تُعيد رسم خريطة البنية التحتية — "
    "أربع قصص مسائية في 31 ديسمبر 2026 لمن يريد فهم موجة الاستثمار العملاقة ويحوّلها إلى دخل استشاري واضح!"
)

HERO_SUB = (
    "مساء المستشارين ومديري المعلومات وروّاد الأعمال التقنيين: العقود الضخمة ليست عنوانًا إخباريًا فقط — "
    "هي إشارة لمن يبني خدمات نشر، تدقيق، وتدريب قبل أن تصل الأنظمة إلى مكاتبكم. "
    "أربع أخبار عالمية بأسلوب عربي جذّاب، مع صندوق ذهبي لكل خبر يُحوّل الخبر إلى خطة دخل قابلة للتنفيذ."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "Microsoft Nvidia Anthropic Cloud Arabic: استثمارات ضخمة وجيجاواط Azure "
            "— Claude يعمل على Grace Blackwell ويعيد تشكيل سوق المؤسسات!"
        ),
        "lead": (
            "«المدير التقني يريد Claude لكن فريق السحابة يقول: البيانات لا تخرج من المنطقة». "
            "في أواخر ديسمبر 2025، أعلنت <strong>Microsoft</strong> و<strong>NVIDIA</strong> و<strong>Anthropic</strong> "
            "صفقة متعددة الأطراف تحت مظلة <strong>Microsoft Nvidia Anthropic Cloud Arabic</strong>: "
            "<strong>Microsoft</strong> تستثمر حتى <strong>5 مليارات دولار</strong>، "
            "و<strong>NVIDIA</strong> حتى <strong>10 مليارات دولار</strong>، "
            "بينما تلتزم <strong>Anthropic</strong> بإنفاق نحو <strong>30 مليار دولار</strong> "
            "لتشغيل أحمالها على <strong>Microsoft Azure</strong> — بما في ذلك التزام يصل إلى "
            "<strong>جيجاواط واحد</strong> من الحوسبة مدعومًا برقائق "
            "<strong>Grace Blackwell</strong> و<strong>Vera Rubin</strong>. "
            "الشراكة تشمل تحسين النماذج والرقائق معًا، ما يعني مسارًا واضحًا للمؤسسات العربية "
            "التي تريد <strong>Claude</strong> داخل عقد سحابي معروف مع مسار امتثال واضح."
        ),
        "why": (
            "لماذا يهمّك: يُسرّع توافر Claude على نطاق مؤسسي؛ يقلّل مخاطر نقص GPU قصير الأمد؛ "
            "يفتح فرصًا لشركاء تنفيذ محليين؛ يتطلّب قراءة دقيقة لشروط البيانات والمناطق؛ "
            "لا يُلغي الحاجة لتقييم أمني مستقل قبل الإنتاج."
        ),
        "caps": (
            "القدرات الأساسية: Microsoft؛ NVIDIA؛ Anthropic؛ Azure؛ استثمار 5B+10B؛ "
            "التزام 30B؛ جيجاواط حوسبة؛ Grace Blackwell؛ Vera Rubin؛ Claude؛ "
            "ديسمبر 2025؛ شراكة سحابية؛ مؤسسات."
        ),
        "creators": (
            "للمبدعين العرب: باكيج «خارطة طريق Claude على Azure لمدير معلومات» — "
            "10–14 يومًا بـ4800–19200 دولار."
        ),
        "money_title": "💡 كيف تربح من Microsoft Nvidia Anthropic Cloud Arabic؟",
        "money": [
            "<strong>تدقيق جاهزية نشر Claude على Azure (امتثال + تكلفة + فريق):</strong> 10–14 يومًا — 4800–19200 دولار/مشروع.",
            "<strong>اشتراك شهري: مراقبة حصص GPU وتقارير استخدام Claude للإدارة:</strong> — 650–2600 دولار/شهر.",
            "<strong>ورشة «فهم صفقة مايكروسوفت-نفيديا-Anthropic» لفرق الشراء:</strong> — 85–340 دولار/مقعد.",
            "<strong>قوالب RFP عربية لاختيار شريك تنفيذ سحابي:</strong> — 120–480 دولار.",
        ],
        "tags": ["Microsoft", "NVIDIA", "Anthropic", "Azure", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "OpenAI Broadcom Custom Chips Arabic: أول معالجات ذكاء اصطناعي داخلية "
            "— شراكة تصنيع تُخفّض الاعتماد الحصري على مورد GPU واحد!"
        ),
        "lead": (
            "«كل عميل يسأل: ماذا لو جفّت عقود الرقائق غدًا؟». "
            "في ديسمبر 2025، أبرمت <strong>OpenAI</strong> شراكة مع <strong>Broadcom</strong> "
            "ضمن <strong>OpenAI Broadcom Custom Chips Arabic</strong> لإنتاج "
            "<strong>أول معالجات ذكاء اصطناعي مصمّمة داخليًا</strong> للشركة — "
            "خطوة استراتيجية لتأمين قدرة حوسبة ضخمة مع طلب الخدمة الذي ينمو أسرع من العرض. "
            "الشراكة تكمّل صفقات <strong>NVIDIA</strong> و<strong>AMD</strong> و<strong>Oracle</strong> "
            "واستثمارات البنية التحتية الأخرى التي أعلنت خلال نفس الفترة. "
            "للوكالات العربية التي تبيع حلول <strong>ChatGPT Enterprise</strong> و<strong>API</strong>: "
            "الرسالة للعميل ليست «نموذج أذكى» فقط — بل «سلسلة توريد أكثر مرونة» "
            "قد تُترجم إلى استقرار سعر وتوافر على المدى المتوسط."
        ),
        "why": (
            "لماذا يهمّك: يُريح صناع القرار بشأن استمرارية الخدمة؛ يشجّع عقود متعددة السنوات؛ "
            "يفتح استشارات تقييم مخاطر مورد؛ يتطلّب صبرًا — الرقائق لا تصل بين ليلة وضحاها؛ "
            "لا يغيّر فورًا شروط API اليومية."
        ),
        "caps": (
            "القدرات الأساسية: OpenAI؛ Broadcom؛ رقائق مخصّصة؛ ASIC؛ توريد GPU؛ "
            "بنية تحتية؛ ديسمبر 2025؛ شراكة تصنيع؛ مؤسسات؛ استقرار عرض."
        ),
        "creators": (
            "للمبدعين العرب: تقرير «مخاطر سلسلة التوريد لذكاء المؤسسة» — "
            "5–7 أيام بـ2200–8800 دولار لمجلس إدارة أو جهة تنظيمية."
        ),
        "money_title": "💡 كيف تربح من OpenAI Broadcom Custom Chips Arabic؟",
        "money": [
            "<strong>تقرير مخاطر سلسلة توريد الرقائق + توصيات تفاوض عقود API:</strong> 5–7 أيام — 2200–8800 دولار.",
            "<strong>جلسة تنفيذية 90 دقيقة للإدارة العليا (عربي/إنجليزي):</strong> — 950–3800 دولار.",
            "<strong>اشتراك ربع سنوي: تحديثات صفقات البنية التحتية العالمية لمديري المشتريات:</strong> — 400–1600 دولار/ربع.",
            "<strong>قوالب عقد SLA عربية لخدمات OpenAI المؤسسية:</strong> — 95–380 دولار.",
        ],
        "tags": ["OpenAI", "Broadcom", "Chips", "Infrastructure", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "OpenAI Head of Preparedness Arabic: منصب أمان للحدود المتقدمة "
            "— راتب نصف مليون دولار ورسالة صريحة من ألتمان عن مخاطر النماذج!"
        ),
        "lead": (
            "«الفريق يطلق ميزة قوية — وقسم المخاطر لا يزال ورقة واحدة». "
            "في 30 ديسمبر 2025، علّق الرئيس التنفيذي <strong>Sam Altman</strong> علنًا على قدرات النماذج "
            "المتقدمة في اكتشاف ثغرات أنظمة — وفي الوقت نفسه تعلن <strong>OpenAI</strong> "
            "عن تعيين <strong>Head of Preparedness</strong> ضمن برنامج "
            "<strong>OpenAI Head of Preparedness Arabic</strong>: دور مرهق لكن حاسم "
            "براتب سنوي يُقدَّر بنحو <strong>555 ألف دولار</strong> مع حصص، "
            "مهمته تتبّع قدرات الذكاء الاصطناعي الحدودية التي قد تسبّب أذىً جسيمًا "
            "وإعداد خطط تخفيف قبل وصولها للسوق. للبنوك والاتصالات والحكومات الرقمية العربية: "
            "هذا إشارة لبيع <strong>خدمات تدقيق أمان ذكاء اصطناعي</strong> "
            "موازية لما تفعله الشركات الكبرى داخليًا."
        ),
        "why": (
            "لماذا يهمّك: يُشجّع ميزانيات أمان مستقلة؛ يُعزّز طلب المدققين الخارجيين؛ "
            "يُوضح أن الامتثال أصبح ميزة تنافسية؛ يتطلّب موظفين مؤهلين نادرين؛ "
            "لا يُلغي مسؤولية العميل عن بياناته."
        ),
        "caps": (
            "القدرات الأساسية: OpenAI؛ Preparedness؛ أمان حدودي؛ Sam Altman؛ "
            "توظيف قيادة؛ 30 ديسمبر 2025؛ مخاطر جسيمة؛ سياسات تخفيف؛ مؤسسات."
        ),
        "creators": (
            "للمبدعين العرب: باكيج «غرفة أزمة ذكاء اصطناعي» — سياسات، اختبارات، وتصعيد — "
            "12–18 يومًا بـ5600–22400 دولار."
        ),
        "money_title": "💡 كيف تربح من OpenAI Head of Preparedness Arabic؟",
        "money": [
            "<strong>بناء برنامج Preparedness مؤسسي (سياسات + اختبار + تصعيد):</strong> 12–18 يومًا — 5600–22400 دولار.",
            "<strong>تدقيق أمان وكلاء قبل الإطلاق العام (red-team مختصر):</strong> 4–6 أيام — 3200–12800 دولار.",
            "<strong>دورة «أمان النماذج الحدودية» لفرق CISO والامتثال:</strong> — 90–360 دولار/مقعد.",
            "<strong>قائمة فحص عربية لتقييم موردي الذكاء الاصطناعي:</strong> — 75–300 دولار.",
        ],
        "tags": ["OpenAI", "Safety", "Preparedness", "Governance", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "Amazon OpenAI Investment Arabic: محادثات استثمار قد تبلغ عشرة مليارات "
            "— أمازون تعيد رسم تحالفات السحابة والنماذج في نهاية العام!"
        ),
        "lead": (
            "«لدينا حساب AWS — ولا نعرف إن كان ChatGPT Enterprise سيعمل بنفس البساطة قريبًا». "
            "في 30 ديسمبر 2025، أفادت تقارير إعلامية أن <strong>Amazon</strong> "
            "تدرس استثمارًا في حدود <strong>10 مليارات دولار</strong> في <strong>OpenAI</strong> "
            "ضمن ملف <strong>Amazon OpenAI Investment Arabic</strong> — "
            "مع تنبيه أن المفاوضات لا تزال «متقلبة» وغير نهائية. "
            "الخبر يأتي وسط موجة صفقات بنية تحتية: شراكات رقائق، ترخيص محتوى، "
            "واستثمارات متقاطعة بين عمالقة التقنية — ما يعني أن "
            "المشتري العربي قد يواجه قريبًا <strong>حزمًا سحابية موحّدة</strong> "
            "تجمع AWS ونماذج OpenAI إن اكتملت الصفقة. لمحترفي الاستشارات: "
            "لحظة مثالية لبيع «خرائط قرار» قبل أن تُوقَّع العقود الطويلة."
        ),
        "why": (
            "لماذا يهمّك: قد يُبسّط التكامل لعملاء AWS؛ يُثير أسئلة تعددية الموردين؛ "
            "يفتح فرص تفاوض مجمّع للمؤسسات الكبرى؛ يتطلّب متابعة يومية للشروط؛ "
            "لا يلغي حتى الآن خيارات Google وAnthropic."
        ),
        "caps": (
            "القدرات الأساسية: Amazon؛ AWS؛ OpenAI؛ استثمار 10B محتمل؛ مفاوضات؛ "
            "30 ديسمبر 2025؛ بنية تحتية؛ سحابة؛ مؤسسات؛ تحالفات."
        ),
        "creators": (
            "للمبدعين العرب: ورشة «قرار سحابي 2026» لمجلس إدارة — "
            "يوم واحد + تقرير متابعة بـ1800–7200 دولار."
        ),
        "money_title": "💡 كيف تربح من Amazon OpenAI Investment Arabic؟",
        "money": [
            "<strong>ورشة قرار سحابي + تقرير تفاوض عقود (AWS/OpenAI/Google):</strong> يوم + 5 أيام — 1800–7200 دولار.",
            "<strong>اشتراك شهري: ملخص تنفيذي لصفقات البنية التحتية لمديري المشتريات:</strong> — 350–1400 دولار/شهر.",
            "<strong>محاكاة TCO ثلاثية السيناريو (AWS فقط / متعدد / هجين):</strong> — 2400–9600 دولار/مؤسسة.",
            "<strong>دليل عربي «أسئلة تطرحها على مورد الذكاء قبل التوقيع»:</strong> — 55–220 دولار.",
        ],
        "tags": ["Amazon", "AWS", "OpenAI", "Investment", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 31 ديسمبر 2026 | 04 مساءً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌆 نشرة AI المسائية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 31 ديسمبر 2026</span>
        <span>🌆 04 مساءً (UTC)</span>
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
          📰 #{EDITION_NUM} — 31 ديسمبر 2026 — 04 مساءً (UTC)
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