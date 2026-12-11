#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 335-11-12-2026 -- 08-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 335
FILE_STEM = f"{EDITION_NUM}-11-12-2026 -- 08-AM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Glean Autonomous Agents Arabic · Couchbase Capella AI Services Arabic · "
    "Solace Agent Mesh Enterprise Arabic · OpenAI Codex Skills Experimental Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من Glean Autonomous Agents Arabic الذي يخطط لنفسه ويُقيّم نفسه داخل سياق شركتك "
    "الكامل قبل أن تنهي جملة الطلب، إلى Couchbase Capella AI Services Arabic الذي "
    "يُجمّع البيانات والنماذج والوكلاء و«الحواجز» في منصة واحدة جاهزة للإنتاج، "
    "ومن Solace Agent Mesh Enterprise Arabic الذي يُنسّق أساطيل وكلاء في الزمن الحقيقي "
    "عبر Slack وTeams دون أن تنهار التكاليف، إلى OpenAI Codex Skills Experimental Arabic "
    "الذي يُحوّل خبرة فريقك إلى حزم SKILL.md تتشاركها مع GPT-5.2 في سطر الأوامر — "
    "أربع قصص صباحية في 11 ديسمبر 2026 لمن يريد دخلًا من الوكلاء المستقلة والمنصات "
    "الموحّدة والمهارات القابلة للبيع!"
)

HERO_SUB = (
    "صباح المشغّلين والمستشارين: الوكيل لم يعد يحتاج أن تكتب له كل خطوة، والبيانات "
    "لم تعد منفصلة عن الذكاء، والمهارة أصبحت ملفًا تُوزّعه كمنتج. أربع أخبار عالمية "
    "مع صندوق ذهبي لكل خبر — لغة تُشعل الفضول من العنوان، وخطط ربح يمكن عرضها على "
    "عميلك هذا الأسبوع."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "Glean Autonomous Agents Arabic: وكلاء تُفكّر وتُخطّط وحدها — "
            "وصف بالعربية يكفي لأتمتة المهام المعقّدة بثقة مؤسسية!"
        ),
        "lead": (
            "«اعرف لي كل ما يخص العميل X قبل الاجتماع — والوقت لا يسمح لفتح عشر "
            "أدوات». في 10 ديسمبر 2025، خلال <strong>Glean:LIVE Winter</strong>، أطلقت "
            "<strong>Glean</strong> <strong>Glean Autonomous Agents Arabic</strong>: جيل "
            "جديد من الوكلاء المبني على <strong>Enterprise Context</strong> الكامل — "
            "ذاكرة، موصلات، فهارس، ورسوم بيانية شخصية ومؤسسية. بدل رسم مسار ثابت "
            "خطوة بخطوة، تصف الهدف بلغة طبيعية فينفّذ الوكيل التخطيط التكيّفي، "
            "ويُعيد التفكير عند تغيّر السياق، ويطلب توضيحًا عند الغموض، ويعرض "
            "مسار تفكيره للمستخدم والمسؤول. الشركة تقيس تحسّنًا بنحو 10٪ في اكتمال "
            "الإجابات و12٪ في الاتساق مقارنة بالجيل السابق. مع <strong>Glean Protect</strong> "
            "تُحدَّد من يبني ومن يشغّل الوكلاء، ومصادر المعرفة المسموحة، والإجراءات "
            "المسموح بها عبر أكثر من 100 إجراء أصلي في Confluence وGitHub وGoogle "
            "Workspace وJira وMicrosoft 365 وSalesforce."
        ),
        "why": (
            "لماذا يهمّك: يُقرب أتمتة العمل المعقّد لفرق عربية بلا خبرة برمجية؛ يقلّل "
            "اعتماد المؤسسة على «بناء وكيل واحد يعرف كل شيء»؛ فرصة شركاء Glean لبيع "
            "حزم وكلاء قطاعية؛ يكمّل البحث المؤسسي بحلول تنفيذ من طرف لطرف؛ مناسب "
            "للوكالات التي تُحوّل إجراءات العميل إلى وكلاء مستقلة قابلة للصيانة."
        ),
        "caps": (
            "القدرات الأساسية: Auto mode؛ تخطيط تكيّفي؛ تقييم ذاتي؛ Enterprise Context؛ "
            "Glean Protect؛ 100+ actions؛ بدون كود؛ اكتمال أعلى؛ Work AI Institute؛ "
            "Connectors Dynamics 365."
        ),
        "creators": (
            "للمبدعين العرب: عرض «ثلاثة وكلاء مستقلة في أسبوع» — تحديد مصادر + سياسات "
            "+ 3 حالات استخدام (مبيعات، مشاريع، معرفة) + تدريب بـ760–6080 دولار + "
            "190–760 دولار/شهر للمراجعة يخدم شركات خدمات وتجزئة في الخليج ومصر."
        ),
        "money_title": "💡 كيف تربح من Glean Autonomous Agents Arabic؟",
        "money": [
            "<strong>تصميم 3 وكلاء مستقلة + حوكمة + تدريب:</strong> 10–22 يومًا — 760–6080 دولار/عميل.",
            "<strong>مراجعة أداء الوكلاء وتحديث الإجراءات شهريًا:</strong> — 190–760 دولار/عميل/شهر.",
            "<strong>دليل 20 هدفًا جاهزًا بالعربية لـ Auto mode:</strong> — 58–232 دولار/دليل.",
            "<strong>ورشة «من workflow ثابت إلى وكيل يُخطّط»:</strong> — 44–176 دولار/مقعد.",
        ],
        "tags": ["Glean", "Autonomous", "Agents", "Enterprise", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "Couchbase Capella AI Services Arabic: قاعدة بيانات وذكاء في منصة واحدة — "
            "Agent Catalog وحواجز قبل كل قرار وكيل!"
        ),
        "lead": (
            "«البيانات في Couchbase والنماذج في السحابة والوكلاء في أداة ثالثة — وكل "
            "فريق يُشير إلى مسؤول مختلف». في 10 ديسمبر 2025، أعلنت <strong>Couchbase</strong> "
            "عن <strong>Couchbase Capella AI Services Arabic</strong>: طبقة قدرات تمتد "
            "منصة <strong>Capella</strong> لتصبح منصة بيانات موحّدة لبناء ونشر وحوكمة "
            "تطبيقات الوكلاء في الإنتاج. تُدمج إدارة البيانات وتكامل النماذج وعمليات "
            "الوكلاء والحوكمة في دورة حياة واحدة — بأمان وأداء موثوقين. يمكن للمطورين "
            "وضع <strong>guardrails</strong> حول تفاعلات الذكاء الاصطناعي والتحقق من "
            "المخرجات مقابل بيانات المؤسسة وقواعد العمل قبل أي إجراء لاحق. يقدّم "
            "<strong>Agent Catalog</strong> مركز أدوات ومركز مطالبات و<strong>Agent Tracer</strong> "
            "لتتبع السلوك — فيُقيَّم الكود الوكيلي ونص المحادثة مع النموذج قبل اتخاذ "
            "القرار أو استدعاء أداة MCP."
        ),
        "why": (
            "لماذا يهمّك: يختصر تجميع مكدس الذكاء الاصطناعي لشركات عربية تستخدم "
            "Couchbase أصلًا؛ يقلّل مخاطر سلوك غير متوقع عبر التحقق قبل التنفيذ؛ "
            "فرصة شركاء قواعد البيانات لبيع «وكلاء جاهزة للإنتاج»؛ مناسب لقطاعات "
            "تجزئة واتصالات تعتمد بيانات لحظية؛ يكمّل اتجاه «منصة واحدة» بدل عشر أدوات."
        ),
        "caps": (
            "القدرات الأساسية: Capella AI Services؛ guardrails؛ Agent Catalog؛ Tool Hub؛ "
            "Prompt Hub؛ Agent Tracer؛ تكامل نماذج؛ حوكمة؛ إنتاج؛ تتبع قرارات MCP."
        ),
        "creators": (
            "للمبدعين العرب: باقة «وكيل Capella آمن» — نموذج واحد + كتالوج أدوات + "
            "تتبع + اختبار قبول بـ700–5600 دولار + 175–700 دولار/شهر للمراجعة يخدم "
            "شركات ناشئة وفينتك في المنطقة."
        ),
        "money_title": "💡 كيف تربح من Couchbase Capella AI Services Arabic؟",
        "money": [
            "<strong>إعداد Capella AI + كتالوج وكلاء + guardrails:</strong> 9–20 يومًا — 700–5600 دولار/عميل.",
            "<strong>تدقيق تتبع الوكلاء وتحديث المطالبات شهريًا:</strong> — 175–700 دولار/عميل/شهر.",
            "<strong>قالب وكيل دعم عملاء على بيانات حية:</strong> — 62–248 دولار/قالب.",
            "<strong>دورة «حوكمة وكلاء على Capella»:</strong> — 40–160 دولار/مقعد.",
        ],
        "tags": ["Couchbase", "Capella", "Agent Catalog", "Governance", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "Solace Agent Mesh Enterprise Arabic: شبكة وكلاء مفتوحة للمؤسسة — "
            "تنسيق فوري، بوابات Slack وTeams، ومراقبة شاملة!"
        ),
        "lead": (
            "«وكيل واحد يتعطل فينتهي اليوم كامل العمليات». في 2 ديسمبر 2025، في "
            "<strong>AWS re:Invent</strong>، أعلنت <strong>Solace</strong> الإتاحة العامة "
            "لـ <strong>Solace Agent Mesh Enterprise Arabic</strong>: منصة وكيلية مفتوحة "
            "لبناء ونشر وتشغيل تطبيقات مدعومة بالذكاء الاصطناعي — من وكيل واحد إلى "
            "حلول متعددة الوكلاء المنسّقة — تتفاعل في الزمن الحقيقي مع تطبيقات وبيانات "
            "المؤسسة. يتضمن <strong>Agent Builder</strong> بدون كود وبواجهة مدعومة "
            "بالذكاء الاصطناعي، و<strong>Dynamic Agent Orchestration</strong> يُقسّم "
            "المدخلات ويُسند المهام للوكلاء المناسبين، وموصلات SQL وAPI وMCP، وبوابات "
            "للمحادثة والويب وSlack وTeams وأتمتة العمليات عبر الأحداث. إدارة بيانات "
            "ذكية تُقلّل تكلفة الحوسبة اللغوية وتمرّر للنموذج المعلومات ذات الصلة فقط، "
            "مع رؤية كاملة لتدفقات العمل عبر عارض مدمج."
        ),
        "why": (
            "لماذا يهمّك: مهم لقطاعات عربية تعتمد أحداثًا لحظية (لوجستيات، بنوك، اتصالات)؛ "
            "يفصل التنسيق عن بناء الوكيل فيُسرّع الإنتاج؛ فرصة شركاء تكامل لبيع mesh "
            "جاهز؛ يدعم SSO وتفويضًا دقيقًا حسب دور المستخدم؛ يقلّل تكلفة تشغيل أساطيل "
            "الوكلاء عبر تصفية السياق."
        ),
        "caps": (
            "القدرات الأساسية: Agent Mesh Enterprise GA؛ orchestrator؛ no-code builder؛ "
            "MCP/SQL/API؛ gateways؛ RBAC؛ SSO؛ إدارة بيانات؛ مراقبة؛ توسّع POC→إنتاج."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «mesh لثلاثة وكلاء» — بوابة Teams + 3 مهام + "
            "لوحة مراقبة + تدريب بـ740–5920 دولار + 185–740 دولار/شهر للتشغيل يخدم "
            "مؤسسات لوجستية وطاقة في الخليج."
        ),
        "money_title": "💡 كيف تربح من Solace Agent Mesh Enterprise Arabic؟",
        "money": [
            "<strong>نشر mesh + 3 وكلاء + بوابات + مراقبة:</strong> 12–24 يومًا — 740–5920 دولار/عميل.",
            "<strong>مراجعة تدفقات وتكاليف نماذج شهريًا:</strong> — 185–740 دولار/عميل/شهر.",
            "<strong>قالب تنسيق «طلب → وكيل → نظام»:</strong> — 55–220 دولار/قالب.",
            "<strong>ورشة «وكلاء متعددة في الزمن الحقيقي»:</strong> — 46–184 دولار/مقعد.",
        ],
        "tags": ["Solace", "Agent Mesh", "MCP", "Realtime", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "OpenAI Codex Skills Experimental Arabic: مهارات في سطر الأوامر — "
            "SKILL.md وGPT-5.2 يُعيدان نفس الجودة في كل مهمة برمجية!"
        ),
        "lead": (
            "«كل مطوّر لديه AGENTS.md مختلف والنتيجة تتفاوت بين الجلسات». في منتصف "
            "ديسمبر 2025، أضافت <strong>OpenAI</strong> دعمًا تجريبيًا لـ "
            "<strong>OpenAI Codex Skills Experimental Arabic</strong> في <strong>Codex</strong> "
            "CLI — مهارات كاملة الاستيعاب في السياق تُكمّل <strong>AGENTS.md</strong> "
            "عبر «إفصاح تدريجي». المهارة مجلد يضم تعليمات وموارد وربما سكربتات "
            "تُعلّم الوكيل تنفيذ مهمة متخصصة بنفس المعيار. التفعيل عبر "
            "<code>codex --enable skills</code> ومجلد <code>~/.codex/skills</code>؛ "
            "ويتوافق مع قوة <strong>GPT-5.2</strong> في المهام الوكيلية الطويلة. "
            "الميزة تجريبية — مفيدة للفرق التي تريد تجميد «طريقة الفريق» في ملفات "
            "قابلة للمشاركة قبل أن تتحول إلى معيار مؤسسي أوسع."
        ),
        "why": (
            "لماذا يهمّك: يُحوّل معرفة المطور العربي إلى أصول قابلة للبيع داخل الفريق؛ "
            "يقلّل تباين جودة المخرجات بين المطورين؛ فرصة وكالات برمجيات لبيع حزم "
            "مهارات (مراجعة كود، مهاجرة، اختبارات)؛ يمهّد لتوحيد الممارسات مع "
            "اتجاه Skills المفتوح في السوق؛ منخفض التكلفة للبدء مقارنة بمنصات وكلاء كاملة."
        ),
        "caps": (
            "القدرات الأساسية: skills تجريبية؛ SKILL.md؛ Codex CLI؛ إفصاح تدريجي؛ "
            "GPT-5.2؛ ~/.codex/skills؛ تكامل AGENTS.md؛ مهام متخصصة؛ مشاركة داخل الفريق."
        ),
        "creators": (
            "للمبدعين العرب: استوديو «10 مهارات Codex» — مراجعة، هجرة، اختبار، نشر، "
            "وثائق + تدريب فرق بـ560–4480 دولار + 140–560 دولار/شهر لتحديث المهارات "
            "يخدم شركات ناشئة واستشارات تقنية."
        ),
        "money_title": "💡 كيف تربح من OpenAI Codex Skills Experimental Arabic؟",
        "money": [
            "<strong>تصميم 8 مهارات + هيكل مجلدات + تدريب:</strong> 5–14 يومًا — 560–4480 دولار/عميل.",
            "<strong>مراجعة مهارات وتحديث بعد كل إصدار Codex شهريًا:</strong> — 140–560 دولار/عميل/شهر.",
            "<strong>حزمة 5 مهارات (CI، مراجعة، هجرة، أمان، docs):</strong> — 50–200 دولار/حزمة.",
            "<strong>ندوة «من AGENTS.md إلى Skills قابلة للبيع»:</strong> — 36–144 دولار/مقعد.",
        ],
        "tags": ["OpenAI", "Codex", "Skills", "GPT-5.2", "Arabic"],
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
        "أحدث أخبار الذكاء الاصطناعي العالمية بالعربية — Glean Autonomous Agents Arabic، "
        "Couchbase Capella AI Services Arabic، Solace Agent Mesh Enterprise Arabic، "
        "OpenAI Codex Skills Experimental Arabic، وأفكار لتحقيق الدخل من AI"
    )
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="{desc}">
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 11 ديسمبر 2026 | 08 صباحاً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">☀️ نشرة AI الصباحية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 11 ديسمبر 2026</span>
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
          📰 #{EDITION_NUM} — 11 ديسمبر 2026 — 8 صباحًا (UTC)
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