#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 375-24-12-2026 -- 04-PM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 375
FILE_STEM = f"{EDITION_NUM}-24-12-2026 -- 04-PM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "MuleRun Creator Studio Arabic · Windsurf Wave 13 Arabic · "
    "OpenAI Skills in Codex Arabic · OpenAI Prebuilt Agents API Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من MuleRun Creator Studio Arabic الذي يفتح اليوم عالميًا ويُجمّع البناء والتسعير "
    "والتوزيع على Siri وDiscord وTelegram في ثلاث خطوات مع تقييم آلي يُحوّل الديمو إلى "
    "منتج مدفوع، إلى Windsurf Wave 13 Arabic ووكلاء Cascade متوازون على فروع Git "
    "منفصلة مع SWE-1.5 مجاني لثلاثة أشهر، ومن OpenAI Skills in Codex Arabic الذي "
    "يُغلّف تعليماتك ونصوصك في حزم مهارات قابلة للمشاركة وفق المعيار المفتوح، إلى "
    "OpenAI Prebuilt Agents API Arabic بثلاثة وكلاء جاهزين لتشخيص CI ومراجعة الكود "
    "وفحص الأمان — أربع قصص مسائية في 24 ديسمبر 2026 لمن يريد أدوات عالمية ودخلًا "
    "يُضيء مع غروب العام!"
)

HERO_SUB = (
    "مساء البنّائين والمستشارين والمبدعين: اليوم لا يكفي نشر وكيل — بل يلزم تسعيره "
    "وتقييمه وتوزيعه، وفرق الهندسة تريد عدة جلسات متوازية دون تصادم الفروع، ومطوّرو "
    "Codex يبنون مهارات تُباع ويُشاركونها، وواجهة الوكلاء تقدّم وصفات إنتاج جاهزة "
    "مستمدة من تجربة داخلية حقيقية. أربع أخبار عالمية بأسلوب عربي يشدّ الانتباه، مع "
    "صندوق ذهبي لكل خبر يُحوّل الخبر إلى خطة ربح واضحة."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "MuleRun Creator Studio Arabic: إطلاق عالمي 24 ديسمبر — بناء ونشر وتحقيق "
            "دخل من الوكلاء بخطوات ثلاث وتقييم ذكي!"
        ),
        "lead": (
            "«الوكيل جميل في العرض — لكن لا أحد يدفع ولا أحد يثق به». في 24 ديسمبر 2025، "
            "أعلنت <strong>MuleRun</strong> الإطلاق العالمي لـ<strong>MuleRun Creator "
            "Studio Arabic</strong> على mulerun.com/creator: أول منصة مُصمّمة لتجميع "
            "دورة حياة الوكيل التجارية من الفكرة إلى الإيراد. ثلاث خطوات — تسجيل، "
            "رفع الكود، وصقل التجاري مع الفريق — تُحوّل أي إطار (ADK، LangGraph، n8n، "
            "Flowise) أو تطبيقًا مستقلًا إلى منتج مدفوع. المنصة تُوحّد استهلاك النماذج "
            "والوسائط عبر نظام اقتصادي واحد، وتُوفّر أدوات تقييم آلية تُحلّل الاستقرار "
            "والأمان والتطابق مع الوصف والاقتصاد، مستندة إلى بيانات تحويل حقيقية من أكثر "
            "من مليون مستخدم. التوزيع يشمل <strong>iPhone Siri</strong> و<strong>Discord</strong> "
            "و<strong>Telegram</strong>، مع تشغيل عالمي وبدء أقل من ثلاث ثوانٍ. قريبًا "
            "يُكمّل الإطلاق <strong>Agent Builder</strong> باللغة الطبيعية لمن لا يكتب "
            "كودًا. للمبدعين العرب: هذه لحظة بيع «وكيل قطاعي» قبل أن تمتلئ السوق بعروض "
            "مجانية بلا جودة."
        ),
        "why": (
            "لماذا يهمّك: حلقة إيراد مدمجة (على عكس منصات بلا طبقة دفع)؛ تقييم LLM "
            "للوكلاء المتنوعة يختصر مراجعات يدوية؛ مناسب لمطوّر يملك أداة عربية "
            "(تعليم، عقارات، محاسبة)؛ توزيع متعدد القنوات يوسّع الوصول؛ يُنشئ سوقًا "
            "حية للوكلاء المدفوعة."
        ),
        "caps": (
            "القدرات الأساسية: Creator Studio؛ إطلاق 24 ديسمبر 2025؛ تسعير وإيرادات؛ "
            "تقييم آلي؛ نماذج ووسائط موحّدة؛ Siri وDiscord وTelegram؛ ADK وLangGraph "
            "ون8n؛ Agent Builder قادم؛ بيانات تحويل عالمية؛ مناسب للمبدعين والوكالات."
        ),
        "creators": (
            "للمبدعين العرب: باقة «من فكرة عربية إلى وكيل مدرّ» — مواصفات، تسعير، "
            "ونشر خلال 10–16 يومًا بـ620–4960 دولار لمطوّر مستقل أو وكالة في الخليج "
            "ومصر."
        ),
        "money_title": "💡 كيف تربح من MuleRun Creator Studio Arabic؟",
        "money": [
            "<strong>بناء وكيل قطاعي + نشر وتسعير على MuleRun:</strong> 10–16 يومًا — 620–4960 دولار/عميل.",
            "<strong>اشتراك شهري: تحسين التقييم الآلي وتحديث الوصف والأسعار:</strong> — 155–620 دولار/وكيل/شهر.",
            "<strong>ورشة «من ديمو إلى منتج مدفوع على MuleRun»:</strong> — 45–180 دولار/مقعد.",
            "<strong>قالب حزمة تسويق عربية (Discord + Telegram + Siri):</strong> — 52–208 دولار.",
        ],
        "tags": ["MuleRun", "Creator Studio", "Agents", "Monetization", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "Windsurf Wave 13 Arabic: وكلاء Cascade متوازون — Git Worktrees ونوافذ "
            "جانبية وSWE-1.5 مجاني ثلاثة أشهر!"
        ),
        "lead": (
            "«جلسة واحدة للوكيل — والفريق ينتظر الدور». في 24 ديسمبر 2025، أطلقت "
            "<strong>Cognition</strong> تحديث <strong>Windsurf Wave 13 Arabic</strong> "
            "(Shipmas): دعمًا رسميًا لجلسات <strong>Cascade</strong> متعددة الوكلاء "
            "بالمتوازي مع <strong>Git worktrees</strong> حتى يعمل كل وكيل على فرع "
            "ومجلد منفصل دون تصادم ملفات. واجهة جديدة تعرض جلسات متعددة في ألواح "
            "وتبويبات لمراقبة التقدّم ومقارنة المخرجات. طرفية مخصّصة لـCascade (بيتا "
            "على macOS) تُشغّل أوامر الوكيل في zsh مُهيّأ لموثوقية أعلى. هدية "
            "المواسم: <strong>SWE-1.5 Free</strong> (Penguin Alpha) بنفس ذكاء "
            "SWE-1.5 وأداء SWE-Bench-Pro لكن بسرعة إنتاج عادية — مجاني للجميع ثلاثة "
            "أشهر ويصبح النموذج الافتراضي. إضافات: مؤشر نافذة السياق، <strong>Cascade "
            "Hooks</strong>، وقواعد مؤسسية عبر MDM. للوكالات العربية: بِع «مكتب وكلاء "
            "متوازٍ» قبل أن يغرق العميل في طوابير مهام متسلسلة."
        ),
        "why": (
            "لماذا يهمّك: تسريع الميزات عبر وكلاء متوازين؛ تقليل تعارضات Git في "
            "المشاريع الكبيرة؛ نموذج قوي مجاني يخفّض تكلفة التجربة؛ شفافية السياق "
            "تقلّل الأخطاء الصامتة؛ ميزات مؤسسية للفرق الموزّعة."
        ),
        "caps": (
            "القدرات الأساسية: Wave 13؛ Cascade؛ Git worktrees؛ جلسات متوازية؛ ألواح "
            "جانبية؛ طرفية مخصصة؛ SWE-1.5 Free؛ Cascade Hooks؛ مؤشر سياق؛ قواعد "
            "MDM؛ 24 ديسمبر 2025؛ Cognition/Windsurf."
        ),
        "creators": (
            "للمبدعين العرب: خدمة «أسبوع Shipmas» — إعداد worktrees + قواعد وكلاء "
            "لثلاث مهام متوازية — خلال 5–9 أيام بـ1750–7200 دولار لشركة تقنية "
            "بـ15+ مطوّرًا."
        ),
        "money_title": "💡 كيف تربح من Windsurf Wave 13 Arabic؟",
        "money": [
            "<strong>تصميم سير عمل وكلاء متوازين مع Git worktrees وHooks:</strong> 5–9 أيام — 1750–7200 دولار/فريق.",
            "<strong>اشتراك شهري: مراقبة جلسات Cascade وتدريب الفريق:</strong> — 290–1180 دولار/فريق/شهر.",
            "<strong>ورشة «ثلاثة وكلاء دون تصادم فروع» لقادة الهندسة:</strong> — 58–232 دولار/مقعد.",
            "<strong>حزمة قوالب Hooks عربية (اختبار، أمان، توثيق):</strong> — 42–168 دولار.",
        ],
        "tags": ["Windsurf", "Cognition", "Cascade", "SWE-1.5", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "OpenAI Skills in Codex Arabic: مهارات تُغلّف خبرتك — تعليمات وموارد "
            "ونصوص على معيار Agent Skills المفتوح!"
        ),
        "lead": (
            "«تكتب نفس البرومبت الطويل كل يوم — والوكيل ينسى المعيار». في 23 ديسمبر "
            "2025، أطلقت <strong>OpenAI</strong> <strong>OpenAI Skills in Codex "
            "Arabic</strong>: حزم مهارات تُوسّع <strong>Codex</strong> بقدرات مهمة "
            "محدّدة. كل مهارة تجمع تعليمات وموارد ونصوصًا اختيارية تُعلّم الوكيل "
            "سير عمل متكررًا بموثوقية. يمكن إنشاء المهارات بلغة طبيعية أو بنصوص "
            "يدوية، ومشاركتها مع الفريق أو المجتمع عبر <strong>GitHub</strong>. المنصة "
            "تُقترح مهارات جاهزة حسب ما يعمل عليه الفريق، وتبني على <strong>معيار "
            "Agent Skills</strong> المفتوح (agentskills.io) الذي تعتمده أدوات مثل "
            "<strong>VS Code</strong> و<strong>Cursor</strong> و<strong>Claude</strong>. "
            "يأتي الإطلاق بعد <strong>GPT-5.2-Codex</strong> بتحسينات أمنية وأداء. "
            "للمستشارين العرب: بِع «مكتبة مهارات قطاعية» بدل استشارات ساعة بساعة "
            "متكررة."
        ),
        "why": (
            "لماذا يهمّك: توحيد جودة المخرجات عبر الفريق؛ تقليل الاعتماد على برومبتات "
            "طويلة؛ قابلية نقل المهارات بين بيئات متوافقة؛ فرصة بيع حزم مهارات "
            "لقطاعات (امتثال، تعليم، تجارة)؛ يُكمّل نماذج Codex الأحدث."
        ),
        "caps": (
            "القدرات الأساسية: Skills in Codex؛ حزم تعليمات؛ نصوص اختيارية؛ إنشاء "
            "بلغة طبيعية؛ مشاركة فريق/مجتمع؛ معيار Agent Skills؛ اقتراحات مهارات "
            "جاهزة؛ GitHub؛ 23 ديسمبر 2025؛ GPT-5.2-Codex."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «10 مهارات Codex لقطاعك» — كتابة، اختبار، "
            "وتسليم مستودع GitHub خاص — خلال 8–14 يومًا بـ1480–5920 دولار لبنك "
            "تقني أو شركة برمجيات."
        ),
        "money_title": "💡 كيف تربح من OpenAI Skills in Codex Arabic؟",
        "money": [
            "<strong>مكتبة 10 مهارات Codex مخصّصة لقطاع العميل:</strong> 8–14 يومًا — 1480–5920 دولار/مشروع.",
            "<strong>اشتراك ربع سنوي: تحديث المهارات مع تغيّر السياسات:</strong> — 380–1520 دولار/ربع.",
            "<strong>ورشة «من برومبت طويل إلى مهارة قابلة للبيع»:</strong> — 52–208 دولار/مقعد.",
            "<strong>حزمة مهارات عربية جاهزة (مراجعة كود، توثيق API، أمان):</strong> — 68–272 دولار.",
        ],
        "tags": ["OpenAI", "Codex", "Agent Skills", "Developers", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "OpenAI Prebuilt Agents API Arabic: ثلاثة وكلاء جاهزون — تشخيص CI "
            "ومراجعة كود وفحص أمان من تجربة هندسية داخلية!"
        ),
        "lead": (
            "«فريقنا بناه داخليًا — والآن يمكنك تخصيصه». في 23 ديسمبر 2025، أضافت "
            "<strong>OpenAI</strong> إلى نسخة <strong>Agents API</strong> التجريبية "
            "ثلاثة وكلاء مُسبَق البناء ضمن <strong>OpenAI Prebuilt Agents API "
            "Arabic</strong>: وكيل <strong>تشخيص CI</strong> يتتبّع الاختبارات المتقطعة "
            "ويُسرّع إصلاح الأنابيب، ووكيل <strong>مراجعة الكود</strong> المستوحى من "
            "ما تستخدمه فرق OpenAI الهندسية لطلبات الدمج، ووكيل <strong>مراجعة أمان</strong> "
            "يركّز على الثغرات الشائعة قبل الإنتاج. الفكرة: البدء من وصفة مُختبرة "
            "ثم تكييفها بسياسات شركتك وأدواتك بدل بناء وكيل من الصفر. يُكمّل الإعلان "
            "إطلاق <strong>Skills in Codex</strong> و<strong>GPT-5.2-Codex</strong> "
            "لتشكيل منظومة تطوير وكيلية متكاملة. للوكالات العربية التي تدعم فرق "
            "تقنية: بِع «بوابة جودة وكلاء» تجمع المراجعات الثلاث في سير عمل واحد "
            "عبر Slack أو GitHub."
        ),
        "why": (
            "لماذا يهمّك: وقت أقل لإثبات القيمة؛ وصفات مستمدة من إنتاج حقيقي؛ "
            "قابلية التخصيص عبر API؛ يُحسّن جودة الشيفرة والأمان على نطاق الفريق؛ "
            "يتماشى مع اتجاه «وكلاء جاهزون + مهارات»."
        ),
        "caps": (
            "القدرات الأساسية: Agents API beta؛ وكلاء مُسبَقون؛ تشخيص CI؛ مراجعة PR؛ "
            "مراجعة أمان؛ قابلية التخصيص؛ تكامل أدوات؛ 23 ديسمبر 2025؛ يكمّل Codex "
            "Skills؛ مناسب لفرق DevOps والأمن."
        ),
        "creators": (
            "للمبدعين العرب: تطبيق «حزمة الوكلاء الثلاثة» على مستودع العميل مع "
            "سياسات عربية — خلال 7–12 يومًا بـ1320–5280 دولار لشركة ناشئة أو بنك "
            "تقني."
        ),
        "money_title": "💡 كيف تربح من OpenAI Prebuilt Agents API Arabic؟",
        "money": [
            "<strong>دمج الوكلاء الثلاثة في CI/CD مع سياسات عربية:</strong> 7–12 يومًا — 1320–5280 دولار/عميل.",
            "<strong>اشتراك شهري: ضبط التنبيهات وتقارير الجودة:</strong> — 265–1060 دولار/فريق/شهر.",
            "<strong>ورشة «وكلاء جاهزون بدل إعادة الاختراع» لمهندسي المنصّات:</strong> — 48–192 دولار/مقعد.",
            "<strong>دليل عربي لتخصيص وكيل مراجعة الأمان حسب قطاعك:</strong> — 55–220 دولار.",
        ],
        "tags": ["OpenAI", "Agents API", "CI", "Security", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 24 ديسمبر 2026 | 04 مساءً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌆 نشرة AI المسائية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 24 ديسمبر 2026</span>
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
          📰 #{EDITION_NUM} — 24 ديسمبر 2026 — 04 مساءً (UTC)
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