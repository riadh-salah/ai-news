#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 336-11-12-2026 -- 04-PM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 336
FILE_STEM = f"{EDITION_NUM}-11-12-2026 -- 04-PM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "SoftBank AGENTIC STAR Arabic · Tetrate Agent Router Enterprise Arabic · "
    "Atlassian Rovo Agents Scenarios Arabic · Sierra Agent OS 2 Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من SoftBank AGENTIC STAR Arabic الذي أطلقته سوفت بنك في 11 ديسمبر 2025 كمنصة "
    "SaaS لإدارة وكلاء المؤسسة عبر أكثر من 80 أداة وذاكرة طويلة وبيئة افتراضية معزولة "
    "لكل محادثة، إلى Tetrate Agent Router Enterprise Arabic الذي يخرج وكيلك من «جحيم "
    "النموذج الأولي» عبر بوابة LLM وMCP موحّدة وتقييمات تُثبت الجاهزية، ومن Atlassian "
    "Rovo Agents Scenarios Arabic الذي يُقسّم وكيلك إلى مسارات ذكية في Slack وبوابة "
    "الخدمة دون تضخم عدد الوكلاء، إلى Sierra Agent OS 2 Arabic الذي يُحوّل خدمة العملاء "
    "إلى وكيل واحد على كل القنوات — محادثة، صوت، بريد، SMS وChatGPT — وتسعيرًا "
    "على النتيجة لا على الاستهلاك — أربع قصص مسائية في 11 ديسمبر 2026 لمن يريد "
    "دخلًا من تشغيل الوكلاء وبيع الثقة والدعم الذكي!"
)

HERO_SUB = (
    "مساء مقدّمي الخدمات وقادة العمليات: اليابان تدخل سوق الوكلاء المؤسسية بقوة، "
    "والحوكمة أصبحت منتجًا يُباع قبل النموذج، وAtlassian يجعل الوكيل الواحد يتعدد "
    "الوجوه، وSierra يعلّمك نموذج ربح «أدفع عند الحل». أربع أخبار عالمية مع صندوق "
    "ذهبي لكل خبر — نثر عربي يشدّ الانتباه من أول سطر وأفكار عملية للخليج ومصر "
    "والمغرب."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "SoftBank AGENTIC STAR Arabic: منصة يابانية لإدارة وكلاء المؤسسة — "
            "80+ أداة، ذاكرة طويلة، MCP، وعزل أمني لكل محادثة!"
        ),
        "lead": (
            "«نريد وكيلًا يُنجز تقرير السوق ويُعدّ العرض قبل الاجتماع — لكن لا نريد "
            "أن يمسّ بيانات قسم آخر». في 11 ديسمبر 2025، بدأت <strong>SoftBank</strong> "
            "تقديم <strong>SoftBank AGENTIC STAR Arabic</strong>: منصة <strong>SaaS</strong> "
            "للبناء والتشغيل المركزي لوكلاء المؤسسة يفهمون أهداف العمل ويُكملون المهام "
            "بشكل شبه مستقل، مع إيقاف عند خطوات تحتاج موافقة بشرية مثل كلمات المرور. "
            "المنصة تدعم أكثر من <strong>80 أداة</strong> — بحث ويب، مستندات، جداول، "
            "عروض، صور، فيديو، وحتى تطوير تطبيقات — ووكلاء يختارون الأداة المناسبة "
            "لكل خطوة. كل محادثة تعمل في <strong>بيئة افتراضية معزولة</strong> مع "
            "حواجز متعددة الطبقات وصلاحيات حسب الدور؛ وتُخزَّن تفاعلات الشركة في "
            "<strong>ذاكرة طويلة</strong> آمنة يتعلّم منها الوكيل مع الوقت. الدعم "
            "الكامل لـ <strong>MCP</strong> يسهّل ربط أنظمة داخلية ووكلاء متعددة، "
            "مع نماذج إضافية (تخصيص، اتصال خارجي، قاعدة تطوير) تُتاح تدريجيًا حتى "
            "مارس 2026. سوفت بنك تستخدم المنصة داخليًا مع أكثر من 500 موظّف."
        ),
        "why": (
            "لماذا يهمّك: مرجع آسيوي قوي لشركات عربية تبحث بدائل عن حلول أمريكية فقط؛ "
            "نموذج «منصة + أدوات جاهزة» يقلّل وقت الإطلاق؛ العزل لكل جلسة يلبي مخاوف "
            "الامتثال؛ فرصة شركاء تنفيذ لبيع نماذج SaaS أو تخصيص على بنية العميل؛ "
            "مناسب لقطاعات استشارات وبحوث تسويق تحتاج تقارير وعروض أسرع."
        ),
        "caps": (
            "القدرات الأساسية: AGENTIC STAR؛ SaaS؛ 80+ tools؛ ذاكرة طويلة؛ MCP؛ "
            "عزل افتراضي؛ حواجز؛ موافقة بشرية؛ CLI وواجهة ويب؛ نماذج تخصيص؛ "
            "إدارة مركزية للوكلاء."
        ),
        "creators": (
            "للمبدعين العرب: عرض «وكيل بحث وعرض قطاعي» — ضبط ذاكرة + 5 قوالب عربية "
            "+ تدريب يومان بـ820–6560 دولار + 205–820 دولار/شهر لمراجعة السياسات يخدم "
            "مكاتب استشارات وعلاقات مستثمرين في دبي والرياض."
        ),
        "money_title": "💡 كيف تربح من SoftBank AGENTIC STAR Arabic؟",
        "money": [
            "<strong>تهيئة منصة + 2 وكلاء قطاعيين + ذاكرة + حواجز:</strong> 11–24 يومًا — 820–6560 دولار/عميل.",
            "<strong>مراجعة أدوات وذاكرة وتحديث السياسات شهريًا:</strong> — 205–820 دولار/عميل/شهر.",
            "<strong>حزمة 10 قوالب مهام (بحث، عرض، جدول، متابعة):</strong> — 60–240 دولار/حزمة.",
            "<strong>ورشة «وكلاء مؤسسية مع MCP» بالعربية:</strong> — 48–192 دولار/مقعد.",
        ],
        "tags": ["SoftBank", "AGENTIC STAR", "MCP", "Enterprise", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "Tetrate Agent Router Enterprise Arabic: بوابة واحدة للنماذج والأدوات — "
            "خروج الوكيل من النموذج الأولي بثقة قابلة للإثبات!"
        ),
        "lead": (
            "«كل فريق يبني وكيلًا بمفتاح API مختلف — وعند العطل لا نعرف من أين نبدأ». "
            "في 10 ديسمبر 2025، أعلنت <strong>Tetrate</strong> الإتاحة العامة لـ "
            "<strong>Tetrate Agent Router Enterprise Arabic</strong> مبنية على "
            "<strong>Envoy AI Gateway</strong>: بوابة مؤسسية مُدارة كمثيل مخصّص تُوحّد "
            "وصول النماذج عبر <strong>كتالوج مركزي</strong> ونقطة نهاية واحدة و"
            "<strong>fallback</strong> تلقائي بين المزوّدين، مع دعم <strong>BYOK</strong> "
            "للحفاظ على عقودك الحالية. طبقة <strong>MCP Gateway</strong> تقدّم كتالوج "
            "أدوات مُحكومًا (Slack وGitHub وSalesforce وWorkspace وغيرها) مع ملفات "
            "تصفية دقيقة لكل وكيل. <strong>حواجز الذكاء</strong> تقلّل الهلوسة وتسريب "
            "البيانات؛ ولوحات التقييم والمقاييس تُعرّف متى يكون الوكيل «جاهزًا للإنتاج» "
            "بدل الاعتماد على الحدس — وهو ما تسميه Tetrate «جاهزية الوكيل»."
        ),
        "why": (
            "لماذا يهمّك: منتج مثالي لفرق عربية تبني عشرات الوكلاء وتريد حوكمة دون "
            "إبطاء المطورين؛ يقلّل تكلفة إعادة الاختبار المكرّر؛ فرصة استشاري أمان "
            "وعمليات لبيع «شهادة جاهزية»؛ مناسب لبنوك واتصالات تخشى تسرّب البيانات "
            "عبر أدوات MCP؛ يكمّل مشاريع الوكلاء التي بنيتها بالفعل دون استبدالها."
        ),
        "caps": (
            "القدرات الأساسية: Agent Router Enterprise؛ LLM Gateway؛ MCP Gateway؛ "
            "كتالوج نماذج؛ fallback؛ BYOK؛ حواجز؛ تقييمات؛ لوحات جاهزية؛ "
            "مثيل مؤسسي مُدار."
        ),
        "creators": (
            "للمبدعين العرب: باقة «بوابة وكلاء آمنة» — كتالوج نماذج + 3 ملفات MCP "
            "+ مقاييس جاهزية + تدريب بـ780–6240 دولار + 195–780 دولار/شهر للمراجعة "
            "يخدم بنوك رقمية وشركات اتصالات في المنطقة."
        ),
        "money_title": "💡 كيف تربح من Tetrate Agent Router Enterprise Arabic؟",
        "money": [
            "<strong>نشر بوابة + كتالوج نماذج + MCP profiles + حواجز:</strong> 10–22 يومًا — 780–6240 دولار/عميل.",
            "<strong>مراجعة جاهزية وتقارير showback شهريًا:</strong> — 195–780 دولار/عميل/شهر.",
            "<strong>تدقيق جاهزية قبل إطلاق وكيل جديد:</strong> — 65–260 دولار/وكيل.",
            "<strong>ورشة «من API مبعثر إلى بوابة واحدة»:</strong> — 42–168 دولار/مقعد.",
        ],
        "tags": ["Tetrate", "Agent Router", "MCP", "Gateway", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "Atlassian Rovo Agents Scenarios Arabic: وكيل واحد ومسارات متعددة — "
            "Slack وبوابة JSM وتعاون حتى 40 مسؤولًا!"
        ),
        "lead": (
            "«بنينا خمسة وكلاء IT لأن التعليمات أصبحت طويلة جدًا — والصيانة كابوس». "
            "في ديسمبر 2025، أطلقت <strong>Atlassian</strong> ميزة <strong>Scenarios</strong> "
            "ضمن <strong>Atlassian Rovo Agents Scenarios Arabic</strong>: تقسيم وكيل واحد "
            "إلى مسارات مركّزة — إن سأل المستخدم عن إعادة كلمة المرور فمسار، وعن جهاز "
            "جديد فمسار آخر — كل مسار بمصادر معرفة وأدوات خاصة. يقلّل ذلك «انتشار "
            "الوكلاء» ويحسّن الدقة والسرعة. التحديثات المرافقة تشمل حتى <strong>40 "
            "مسؤولًا وتعاونًا</strong> بأدوار (مالك، admin، collaborator)، و<strong>Slack</strong> "
            "مباشرة، وويدجت في <strong>بوابة Jira Service Management</strong>، وإنشاء "
            "طلبات JSM من المحادثة، و<strong>عرض تشخيص</strong> في Rovo Chat لفهم قرارات "
            "الوكيل، وتحليلات استخدام تجريبية. تكامل <strong>Rovo MCP Server</strong> مع "
            "ChatGPT يجلب سياق Jira وConfluence إلى محادثات خارجية."
        ),
        "why": (
            "لماذا يهمّك: منطق «وكيل واحد ذكي» أنسب لفرق عربية صغيرة؛ يقلّل تكلفة "
            "الصيانة مقارنة بعشر وكلاء منفصلة؛ فرصة شركاء Atlassian لبيع سيناريوهات "
            "جاهزة (HR، IT، مشاريع)؛ مناسب لشركات تقنية تستخدم Jira أصلًا؛ يحسّن دعم "
            "العملاء العرب عبر البوابة دون بناء chatbot من الصفر."
        ),
        "caps": (
            "القدرات الأساسية: Scenarios؛ مسار افتراضي؛ محفّزات؛ معرفة مخصّصة؛ "
            "Slack؛ JSM portal؛ إنشاء طلبات؛ Debug View؛ تعاون 40 مستخدمًا؛ "
            "Rovo MCP؛ تحليلات beta."
        ),
        "creators": (
            "للمبدعين العرب: حزمة «وكيل IT بثلاثة سيناريوهات» — كلمات مرور، أجهزة، "
            "برمجيات + تدريب نصف يوم بـ680–5440 دولار + 170–680 دولار/شهر لتحديث "
            "المحفّزات يخدم شركات SaaS ومصانع برمجيات في القاهرة وعمّان."
        ),
        "money_title": "💡 كيف تربح من Atlassian Rovo Agents Scenarios Arabic؟",
        "money": [
            "<strong>تصميم وكيل + 4 سيناريوهات + ربط JSM/Slack:</strong> 8–18 يومًا — 680–5440 دولار/عميل.",
            "<strong>صيانة سيناريوهات وتحليل تشخيص شهريًا:</strong> — 170–680 دولار/عميل/شهر.",
            "<strong>قالب سيناريو (مثل onboarding موظّف):</strong> — 52–208 دولار/قالب.",
            "<strong>ورشة «مسار واحد لكل نية مستخدم»:</strong> — 38–152 دولار/مقعد.",
        ],
        "tags": ["Atlassian", "Rovo", "Scenarios", "JSM", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "Sierra Agent OS 2 Arabic: وكيل خدمة عملاء واحد لكل القنوات — "
            "ذاكرة موحّدة، Live Assist، وتسعير على النتيجة!"
        ),
        "lead": (
            "«العميل اتصل ثم راسلنا وكرّر قصته ثلاث مرات — وأنتم تحسبون التكلفة لكل "
            "دقيقة». في نوفمبر 2025، طوّرت <strong>Sierra</strong> "
            "<strong>Sierra Agent OS 2 Arabic</strong>: نظام تشغيل لبناء وكيل شركة "
            "واحد يُنشر في المحادثة والصوت والبريد و<strong>SMS</strong> ومركز الاتصال "
            "وحتى داخل <strong>ChatGPT</strong> — من اكتشاف المنتج إلى ما بعد البيع. "
            "طبقة <strong>ADP</strong> تدمج المحادثات غير المهيكلة مع بيانات الفوترة "
            "والمخزون والسياسات لتمنح الوكيل «ذاكرة علاقة» حقيقية. <strong>Live Assist</strong> "
            "يُغذّي الموظّف البشري بإجابات فورية وخطوات مقترحة دون أن يفقد الإنسان "
            "اللمسة. نموذج الأعمال الشهير: الدفع عند <strong>حل المشكلة تلقائيًا</strong> "
            "— وغالبًا دون رسوم عند التحويل لبشري — ما يجعل ROI واضحًا لعلامات تجزئة "
            "عربية كبرى تريد دعمًا 24/7 بالعربية."
        ),
        "why": (
            "لماذا يهمّك: يُعلّم نموذج ربح «نتيجة لا توكن» قابل للتطبيق في عروضك "
            "الاستشارية؛ مناسب للتجارة الإلكترونية والاتصالات والتأمين في المنطقة؛ "
            "الصوت بالذكاء الاصطناعي يقلّل تكلفة المكالمة التقليدية؛ فرصة وكالات "
            "تجربة عملاء لبيع تصميم سياسات وتدريب Live Assist؛ يكمّل منصات دعم "
            "محلية دون استبدالها فورًا."
        ),
        "caps": (
            "القدرات الأساسية: Agent OS 2؛ قنوات متعددة؛ ChatGPT؛ ADP memory؛ "
            "Live Assist؛ صوت محسّن؛ تسعير outcome-based؛ تجزئة مؤسسات كبرى؛ "
            "حلول إرجاع واشتراكات."
        ),
        "creators": (
            "للمبدعين العرب: عرض «وكيل دعم عربي متعدد القنوات» — خريطة نوايا + 20 "
            "سيناريو + قياس deflection بـ900–7200 دولار + 225–900 دولار/شهر لتحسين "
            "الحوار يخدم متاجر إلكترونية واشتراكات رقمية في الخليج."
        ),
        "money_title": "💡 كيف تربح من Sierra Agent OS 2 Arabic؟",
        "money": [
            "<strong>تصميم وكيل + سياسات + 25 نية + تكامل مركز اتصال:</strong> 14–28 يومًا — 900–7200 دولار/عميل.",
            "<strong>تحسين حوار ومراجعة Live Assist شهريًا:</strong> — 225–900 دولار/عميل/شهر.",
            "<strong>حزمة 15 ردًّا جاهزًا بالعربية الفصحى واللهجة الخليجية:</strong> — 70–280 دولار/حزمة.",
            "<strong>ندوة «تسعير الدعم على النتيجة لا على الدقائق»:</strong> — 50–200 دولار/مقعد.",
        ],
        "tags": ["Sierra", "Agent OS", "Live Assist", "CX", "Arabic"],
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
        "أحدث أخبار الذكاء الاصطناعي العالمية بالعربية — SoftBank AGENTIC STAR Arabic، "
        "Tetrate Agent Router Enterprise Arabic، Atlassian Rovo Agents Scenarios Arabic، "
        "Sierra Agent OS 2 Arabic، وأفكار لتحقيق الدخل من AI"
    )
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="{desc}">
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 11 ديسمبر 2026 | 04 مساءً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌆 نشرة AI المسائية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 11 ديسمبر 2026</span>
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
          📰 #{EDITION_NUM} — 11 ديسمبر 2026 — 4 مساءً (UTC)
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