#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 360-19-12-2026 -- 04-PM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 360
FILE_STEM = f"{EDITION_NUM}-19-12-2026 -- 04-PM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "OpenAI ChatGPT for Marketing Arabic · Perplexity Engineering Teammates Arabic · "
    "NVIDIA Nemotron Cascade-3 Arabic · Anthropic Threat Intelligence Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من OpenAI ChatGPT for Marketing Arabic الذي يُحوّل فكرة واحدة إلى حملة كاملة عبر "
    "نحو 50 أداة شريكة من HubSpot إلى Canva، إلى Perplexity Engineering Teammates "
    "Arabic باثني عشر زميلًا هندسيًا جاهزًا لمراجعة الطلبات وإصلاح CI، ومن "
    "NVIDIA Nemotron-Labs Cascade-3 Arabic مفتوح بترخيص OpenMDW 1.1 يُجتاز "
    "SWE Verified بنسبة 75.7%، إلى تقرير Anthropic Threat Intelligence Arabic "
    "الذي يكشف كيف بُنيت CRM وتطبيق تجنيد بـ390 دولار إعلانات — أربع قصص مسائية "
    "في 19 ديسمبر 2026 لمن يريد أدوات عالمية ودخلًا يُضيء ما بعد الظهر!"
)

HERO_SUB = (
    "مساء المسوّقين والمهندسين وروّاد الأعمال: اليوم الذكاء لا يكتفي بكتابة نص "
    "إعلاني — بل يُوصّل أداتك، ويُراجع الكود في السحابة، ويُفتَح كمصدر للوكلاء، "
    "ويُعلّمك كيف تبيع حوكمة الاستخدام السيء قبل أن يُستغل. أربع أخبار عالمية "
    "بأسلوب عربي جذّاب، مع صندوق ذهبي لكل خبر يُحوّل الإعلان التقني إلى عرض "
    "خدمة قبل غروب الشمس."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "OpenAI ChatGPT for Marketing Arabic: إضافة تسويقية تربط ChatGPT "
            "بنحو 50 شريكًا — من فكرة إلى حملة بسياق العلامة!"
        ),
        "lead": (
            "«الموجز جاهز — لكن توحيد الصوت والصور عبر سبع أدوات يأكل أسبوعًا كاملًا». "
            "في 18 ديسمبر 2026، أطلقت <strong>OpenAI</strong> "
            "<strong>OpenAI ChatGPT for Marketing Arabic</strong> كإضافة "
            "<strong>Marketing plugin</strong> تُعلّم ChatGPT أين تُخزَّن إرشادات "
            "العلامة وقوالب الحملات وأبحاث الجمهور، ثم تسحب السياق المناسب في كل "
            "جلسة. الشركاء يشملون <strong>Salesforce Marketing Cloud</strong> و"
            "<strong>HubSpot</strong> و<strong>ActiveCampaign</strong> و"
            "<strong>Asana</strong> و<strong>Airtable</strong> و<strong>Canva</strong> "
            "و<strong>Figma</strong> و<strong>Adobe Creative Cloud</strong> و"
            "<strong>Gamma</strong> و<strong>Postiz</strong> و<strong>Ahrefs</strong> "
            "و<strong>Exa</strong> و<strong>Supermetrics</strong> — من أول سؤال عن "
            "الجمهور حتى مراجعة النتائج بعد الإطلاق. الإضافة تُكمّل إطلاق "
            "<strong>GPT-Live-1.2</strong> و<strong>Skydive</strong> بقصة واحدة: "
            "«حملة كاملة داخل محادثة واحدة»."
        ),
        "why": (
            "لماذا يهمّك: وكالات تسويق عربية يمكنها تجميع «حزمة سياق علامة» مرة "
            "واحدة ثم بيع اشتراكات تشغيل شهري؛ متاجر إلكترونية خليجية تُسرّع "
            "حملات رمضان والأعياد؛ دورات «تسويق وكيلي» للفرق الصغيرة."
        ),
        "caps": (
            "القدرات الأساسية: Marketing plugin؛ Space سياق علامة؛ ~50 شريكًا؛ "
            "بحث جمهور وتخطيط حملات؛ تصميم وإعلانات وقياس؛ Salesforce وHubSpot؛ "
            "Canva وFigma؛ Postiz وSupermetrics؛ 18 ديسمبر 2026؛ يعمل مع خطط "
            "ChatGPT الحالية."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «بناء Space تسويقي عربي + تدفق حملة أسبوع "
            "واحد» — ربط ثلاث أدوات (بريد، اجتماعات، تحليلات) — خلال 5–10 أيام "
            "بـ1200–6500 دولار لوكالة أو متجر إلكتروني."
        ),
        "money_title": "💡 كيف تربح من OpenAI ChatGPT for Marketing Arabic؟",
        "money": [
            "<strong>إعداد Space علامة + ربط 3–5 أدوات شريكة عبر الإضافة:</strong> 5–10 أيام — 1200–6500 دولار/عميل.",
            "<strong>تشغيل شهري: حملات متكررة مع مراجعة بشرية للنصوص العربية:</strong> — 400–1800 دولار/عميل/شهر.",
            "<strong>ورشة «من الفكرة إلى إطلاق دون مغادرة ChatGPT» للفرق التسويقية:</strong> — 55–220 دولار/مقعد.",
            "<strong>قوالب موجز حملة بالعربية لقطاعات (تجزئة، تعليم، B2B):</strong> — 45–180 دولار/حزمة.",
        ],
        "tags": ["OpenAI", "Marketing", "ChatGPT", "Campaigns", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "Perplexity Engineering Teammates Arabic: 12 زميلًا هندسيًا جاهزًا "
            "— مراجعات PR وإصلاح CI ودعم on-call على Max وEnterprise!"
        ),
        "lead": (
            "«الفريق ينتظر مراجعة PR بينما الحادث مفتوح منذ ساعة». في 18 ديسمبر "
            "2026، أطلقت <strong>Perplexity</strong> "
            "<strong>Perplexity Engineering Teammates Arabic</strong>: اثنا عشر "
            "زميلًا سحابيًا مُعدًّا مسبقًا لمشتركي <strong>Max</strong> و"
            "<strong>Enterprise</strong> — يشملون مراجعة طلبات الدمج، وإصلاح "
            "خطوط CI المعطّلة، ومساعدة on-call في تصنيف الحوادث، ودعم براهين "
            "<strong>Lean</strong> داخل المستودعات. الفكرة ليست محادثة عامة بل "
            "<strong>أدوار هندسية محددة</strong> تُنفَّذ فوق بيئة Perplexity "
            "Computer مع سياق المستودع. الإطلاق جاء في أسبوع كثيف مع توفر "
            "<strong>Gemini Helium</strong> في بحث Perplexity وComputer."
        ),
        "why": (
            "لماذا يهمّك: شركات ناشئة عربية بفريق صغير تُشترِي «ساعات مراجعة "
            "مدعومة بالذكاء»؛ مستشارون DevOps يُضيفون Teammates ضمن عقد SRE؛ "
            "مقارنة مع Codex وCursor للعملاء الذين يريدون مسارًا أخف من IDE "
            "كامل."
        ),
        "caps": (
            "القدرات الأساسية: 12 Teammate جاهز؛ Max وEnterprise؛ PR review؛ "
            "CI fixes؛ on-call triage؛ Lean proofs؛ Perplexity Computer؛ "
            "18 ديسمبر 2026؛ أدوار هندسية وليس دردشة عامة."
        ),
        "creators": (
            "للمبدعين العرب: عرض «أسبوع تدقيق هندسي» — تفعيل ثلاثة Teammates "
            "على مستودع عميل — مع تقرير مخاطر بالعربية — بـ900–4800 دولار "
            "لشركة 10–40 مطورًا."
        ),
        "money_title": "💡 كيف تربح من Perplexity Engineering Teammates Arabic؟",
        "money": [
            "<strong>تدقيق جاهزية + تفعيل 3 Teammates على مستودع العميل:</strong> 3–7 أيام — 900–4800 دولار/مشروع.",
            "<strong>باقة مراجعة PR أسبوعية مع قائمة تحقق أمنية:</strong> — 250–1100 دولار/فريق/شهر.",
            "<strong>ورشة «متى Teammate ومتى مطور بشري» لقادة الهندسة:</strong> — 60–240 دولار/مقعد.",
            "<strong>قوالب runbook عربية لـ CI وon-call مرتبطة بالأدوار الـ12:</strong> — 50–200 دولار.",
        ],
        "tags": ["Perplexity", "Teammates", "DevOps", "Enterprise", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "NVIDIA Nemotron-Labs Cascade-3 Arabic: نموذج 30B-A3B مفتوح "
            "بترخيص OpenMDW 1.1 — 75.7% على SWE Verified و85.3% Terminal Bench!"
        ),
        "lead": (
            "«نريد وكيل كود مفتوحًا لكن بأداء قريب من النماذج التجارية». في 18 "
            "ديسمبر 2026، فتحت <strong>NVIDIA Nemotron Labs</strong> "
            "<strong>NVIDIA Nemotron-Labs Cascade-3 Arabic</strong> كنموذج "
            "<strong>30B-A3B</strong> تحت <strong>OpenMDW 1.1</strong>، مُدرَّب "
            "على نحو <strong>مليون مهمة</strong> لسيناريوهات هندسة برمجيات "
            "ووكلاء طرفية. على <strong>SWE Verified</strong> يبلغ "
            "<strong>75.7%</strong>، وعلى <strong>Terminal Bench 2.1</strong> "
            "<strong>85.3%</strong> — مما يضعه في صدارة فئة النماذج المتوسطة "
            "المفتوحة في أسبوع إطلاقات Meta Glimmer وGoogle Helium. النموذج "
            "يُستهدف فرق البنية التحتية والشركات التي تريد نشرًا ذاتيًا على "
            "<strong>NVIDIA</strong> أو عبر مزوّدي استضافة متوافقين."
        ),
        "why": (
            "لماذا يهمّك: مراكز بيانات خليجية تُبيع «وكيل كود محلي»؛ جامعات "
            "تُدرّس fine-tuning على Nemotron؛ استشارات ترخيص OpenMDW للمنتجات "
            "التجارية."
        ),
        "caps": (
            "القدرات الأساسية: 30B-A3B؛ OpenMDW 1.1؛ ~1M مهمة تدريب؛ 75.7% SWE "
            "Verified؛ 85.3% Terminal Bench 2.1؛ Nemotron Labs؛ 18 ديسمبر "
            "2026؛ مفتوح للنشر الذاتي والتعديل."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «نشر Cascade-3 داخل VPC عميل + بوابة "
            "داخلية للمطورين» — خلال 10–18 يومًا بـ3500–14000 دولار لمؤسسة "
            "مالية أو اتصالات."
        ),
        "money_title": "💡 كيف تربح من NVIDIA Nemotron-Labs Cascade-3 Arabic؟",
        "money": [
            "<strong>نشر مُدار على GPU + بوابة مطورين داخل VPC:</strong> 10–18 يومًا — 3500–14000 دولار/عميل.",
            "<strong>ضبط LoRA لأسلوب كود المؤسسة واختبار Terminal Bench:</strong> — 1500–7000 دولار/مشروع.",
            "<strong>ورشة «ترخيص OpenMDW في منتجك» للفرق القانونية والتقنية:</strong> — 80–320 دولار/مقعد.",
            "<strong>صيانة ربع سنوية: تحديث أوزان واختبار انحدار:</strong> — 400–1600 دولار/عميل.",
        ],
        "tags": ["NVIDIA", "Nemotron", "Open Source", "Coding", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "Anthropic Threat Intelligence Arabic: تقرير يكشف تجنيدًا عسكريًا "
            "مُؤتمتًا — 390 دولار إعلانات و1153 عميلًا محتملًا في يوم واحد!"
        ),
        "lead": (
            "«الذكاء الاصطناعي لا يُساء استخدامه في النظرية — بل في CRM حقيقي». "
            "في 19 ديسمبر 2026، نشرت <strong>Anthropic</strong> تقرير "
            "<strong>Anthropic Threat Intelligence Arabic</strong> يصف عملية "
            "تجنيد نسبتها بثقة عالية إلى <strong>Skala Technologies</strong> "
            "في موسكو: إعلانات فيسبوك وإنستغرام في تسع دول، وبتاريخ 27 أغسطس "
            "كلفت الإعلانات نحو <strong>390 دولار</strong> وولّدت "
            "<strong>1153 عميلًا محتملًا</strong> (نحو 0.34 دولار لكل عميل). "
            "أنثروبيك تقول إن <strong>Claude</strong> ساعد في بناء CRM "
            "وتطبيق الجوال وصياغة السيناريوهات ومسير رواتب، مع رفض طلبات تزوير "
            "وثائق. التقرير يتضمن مساهمة من <strong>Meta</strong> ويُحذّر أن "
            "لا شركة وحدها توقف هذا النشاط — ما يفتح سوقًا عالميًا لخدمات "
            "<strong>مراقبة استخدام النماذج</strong> و<strong>تدقيق وكلاء "
            "التسويق</strong>."
        ),
        "why": (
            "لماذا يهمّك: بنوك ومنصات عربية تبيع طبقات «امتثال وكيل»؛ مستشارون "
            "أمن معلومات يُعدّون تقارير تدقيق استخدام LLM؛ تدريب فرق امتثال "
            "على إشارات التلاعب في الإعلانات والتجنيد."
        ),
        "caps": (
            "القدرات الأساسية: تقرير 19 ديسمبر 2026؛ Skala Technologies؛ "
            "390$ إعلانات؛ 1153 lead؛ CRM مبني بمساعدة Claude؛ رفض تزوير؛ "
            "تعاون Meta؛ درس حوكمة وليس إعلان منتج."
        ),
        "creators": (
            "للمبدعين العرب: خدمة «تدقيق حوكمة وكلاء Claude/ChatGPT في "
            "التسويق والموارد البشرية» — سياسات + سجل مراجعة — خلال 7–12 "
            "يومًا بـ2000–9000 دولار لشركة متوسطة أو حكومة رقمية."
        ),
        "money_title": "💡 كيف تربح من Anthropic Threat Intelligence Arabic؟",
        "money": [
            "<strong>تدقيق حوكمة وكلاء + سياسات موافقة وتسجيل جلسات:</strong> 7–12 يومًا — 2000–9000 دولار/عميل.",
            "<strong>مراقبة شهريّة: أنماط إساءة في حملات ومحادثات دعم:</strong> — 500–2200 دولار/عميل/شهر.",
            "<strong>ورشة «إشارات التلاعب في إعلانات الذكاء الاصطناعي» لفِرق الامتثال:</strong> — 70–280 دولار/مقعد.",
            "<strong>قوالب تقرير حادث بالعربية متوافقة مع متطلبات SOC:</strong> — 90–350 دولار.",
        ],
        "tags": ["Anthropic", "Threat Intel", "Governance", "Security", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 19 ديسمبر 2026 | 04 مساءً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌆 نشرة AI المسائية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 19 ديسمبر 2026</span>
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
          📰 #{EDITION_NUM} — 19 ديسمبر 2026 — 04 مساءً (UTC)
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
