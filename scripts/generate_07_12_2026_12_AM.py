#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 322-07-12-2026 -- 12-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 322
FILE_STEM = f"{EDITION_NUM}-07-12-2026 -- 12-AM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "GPT-6.2 Cyber Arabic · MedGemma 2 Arabic · "
    "MAI Transcribe 2.5 Arabic · Muse Charm Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من GPT-6.2 Cyber Arabic الذي يصل عبر OpenAI API وCodex وAmazon Bedrock لحماية الشركات من هجمات الذكاء الاصطناعي، "
    "إلى MedGemma 2 Arabic المفتوح الذي يعمل على الهاتف بلا إنترنت، ومن MAI Transcribe 2.5 Arabic الذي يُفهم لهجاتك "
    "بـ0.10 دولار للساعة، إلى Muse Charm Arabic الجهاز بحجم الميدالية بـ299 دولارًا يحمل وكيل Muse في جيبك — "
    "أربع قصص ليلية في 7 ديسمبر 2026 لمن يريد دخلًا من الأمن السيبراني والصحة الرقمية والتفريغ الصوتي والأجهزة الذكية!"
)

HERO_SUB = (
    "فجر الوكلاء التي تدافع وتسمع وتنطق: OpenAI تطلق نسخة سيبرانية من جيل 6.2، وGoogle تفتح MedGemma للمطورين العرب، "
    "وMicrosoft تُرخص التفريغ بسعر دولة نامية، وMeta تبيع Charm كمفتاح AI شخصي. أربع أخبار عالمية مع صندوق ذهبي لكل خبر — "
    "عناوين تُشعل الفضول وفقرات تُبقيك ممسكًا بالخيط حتى النهاية."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": "GPT-6.2 Cyber Arabic: درع ذكاء اصطناعي على AWS — حماية مؤسسية بلا فريق أمن ضخم!",
        "lead": (
            "«المهاجمون يستخدمون نماذجًا أسرع من فريقنا». في 1 ديسمبر 2026، أعلنت <strong>OpenAI</strong> مع <strong>AWS</strong> في re:Invent "
            "عن <strong>GPT-6.2 Cyber Arabic</strong> — نموذج متخصص في الأمن السيبراني ضمن جيل GPT-6.2، متاح لعملاء AWS المؤهلين عبر "
            "<strong>OpenAI API</strong> و<strong>Codex</strong>، مع وصول <strong>Amazon Bedrock</strong> «قريبًا». الهدف: تحليل الثغرات، "
            "مراجعة السجلات، وصياغة استجابات حادث بسرعة يصعب على فرق بشرية وحدهم مواكبتها. للشركات العربية في البنوك والاتصالات: "
            "PoC أمني ذكي دون انتظار بناء نموذج خاص من الصفر."
        ),
        "why": (
            "لماذا يهمّك: الهجمات المُولّدة بالذكاء الاصطناعي تتضاعف؛ Bedrock وCodex يُسرّعان الدمج مع أنظمتكم؛ "
            "الامتثال يتطلب سجلات واضحة؛ السوق الخليجية تدفع لمزودي أمن مُدارة."
        ),
        "caps": (
            "القدرات الأساسية: تحليل تهديدات؛ مراجعة كود أمني؛ تكامل AWS؛ وصول API وCodex؛ تخصص سيبراني؛ مسار Bedrock."
        ),
        "creators": (
            "للمبدعين العرب: مكتب «مركز عمليات أمن بالذكاء الاصطناعي» — من يُسلّم سياسة استخدام + 5 playbooks حوادث + تدريب SOC "
            "بـ1500–12000 دولار إعدادًا + 375–1500 دولار/شهر للمراقبة يخدم بنوك وشركات ناشئة تقنية."
        ),
        "money_title": "💡 كيف تربح من GPT-6.2 Cyber Arabic؟",
        "money": [
            "<strong>تقييم أمن + PoC على Bedrock/API:</strong> 12–25 يومًا — 1500–12000 دولار/عميل.",
            "<strong>صيانة playbooks ومراجعة سجلات شهريًا:</strong> — 375–1500 دولار/عميل/شهر.",
            "<strong>حزمة 10 قوالب تحليل حادث (تسريب، تصيد، برمجيات فدية):</strong> — 70–280 دولار/حزمة.",
            "<strong>ورش «أول محاكاة هجوم ذكي في يوم واحد»:</strong> — 50–200 دولار/مقعد.",
        ],
        "tags": ["OpenAI", "GPT-6.2 Cyber", "AWS", "Bedrock", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": "MedGemma 2 Arabic: نموذج صحة مفتوح على الهاتف — عيادات ومعامل بلا سيرفرات باهظة!",
        "lead": (
            "«أريد ذكاءً طبيًا يعمل في القرية بلا إنترنت مستقر». في 3 ديسمبر 2026، أطلقت <strong>Google</strong> "
            "<strong>MedGemma 2 Arabic</strong> مبنيًا على Gemma 4: نسخة <strong>26B</strong> MoE تُفعّل نحو 4B معامل عند التشغيل "
            "للخوادم، ونسخة <strong>E4B</strong> تعمل بالكامل على الهواتف والأجهزة اللوحية. النموذج يدعم استدعاء الأدوات، وتحميله مجاني "
            "ضمن شروط Health AI Developer Foundations — مع أكثر من 10 ملايين تنزيل لعائلة MedGemma وألف نموذج مشتق. "
            "فرصة للمطورين العرب في التليميديسن والتأمين والتعليم الطبي."
        ),
        "why": (
            "لماذا يهمّك: الصحة الرقمية في المغرب والأردن ومصر تحتاج حلولًا محلية؛ العمل دون اتصال يُقلّل التكلفة؛ "
            "الأوزان المفتوحة تسمح بتخصيص بالعربية؛ الامتثال أسهل عند الاستضافة الذاتية."
        ),
        "caps": (
            "القدرات الأساسية: MoE 26B؛ E4B للأجهزة؛ استدعاء أدوات؛ تحميل مجاني؛ تخصص صحي؛ مجتمع مطورين ضخم."
        ),
        "creators": (
            "للمبدعين العرب: استوديو «تطبيق صحة محلي» — من يُضبط MedGemma على بيانات عربية مُجهّزة + واجهة مريض + تقارير "
            "بـ1800–14400 دولار + 450–1800 دولار/شهر للتحديث يخدم مستشفيات خاصة وعيادات وشركات تأمين."
        ),
        "money_title": "💡 كيف تربح من MedGemma 2 Arabic؟",
        "money": [
            "<strong>نموذج مُضبّط + تطبيق ويب/جوال للترياج:</strong> 15–30 يومًا — 1800–14400 دولار/عميل.",
            "<strong>تحديث معرفة ومراجعة امتثال شهريًا:</strong> — 450–1800 دولار/عميل/شهر.",
            "<strong>حزمة 6 سيناريوهات (وصفة، متابعة مزمن، تثقيف):</strong> — 65–260 دولار/حزمة.",
            "<strong>ورش «أول مساعد صحي محلي على اللابتوب»:</strong> — 48–192 دولار/مقعد.",
        ],
        "tags": ["Google", "MedGemma 2", "Health", "Open", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": "MAI Transcribe 2.5 Arabic: تفريغ 65 لغة بسعر ساعة واحدة — بودكاست وتقارير واجتماعات بلا عنق زجاجة!",
        "lead": (
            "«المترجم الفوري يكلف أكثر من الحدث نفسه». في 3 ديسمبر 2026، طرحت <strong>Microsoft</strong> "
            "<strong>MAI Transcribe 2.5 Arabic</strong> على <strong>Microsoft Foundry</strong> و<strong>OpenRouter</strong> و<strong>Vercel</strong>: "
            "تفريغ صوت إلى نص بـ<strong>65 لغة</strong>، مع حتى <strong>10,000 كلمة مفتاحية</strong> مخصصة لاصطلاحات علامتك أو لهجتك، "
            "بسعر ترويجي <strong>0.10 دولار للساعة</strong> من الصوت. للمبدعين العرب: حوّل محتوى يوتيوب وندوات Zoom ومكالمات دعم "
            "إلى مقالات وSEO وقواعد معرفة خلال دقائق — ثم بِع الخدمة للشركات والإعلام."
        ),
        "why": (
            "لماذا يهمّك: العربية + الإنجليزية + الفرنسية في سوق واحد؛ السعر الترويجي يهزم المنافسين؛ الكلمات المفتاحية "
            "تُحسّن دقة الأسماء التجارية؛ التكامل مع Foundry يُسرّع المنتجات المؤسسية."
        ),
        "caps": (
            "القدرات الأساسية: 65 لغة؛ كلمات مفتاحية مخصصة؛ 0.10 دولار/ساعة؛ Foundry وOpenRouter؛ دقة محسّنة؛ حجم ساعات كبير."
        ),
        "creators": (
            "للمبدعين العرب: وكالة «تفريغ ذكي» — من يُسلّم خط أنابيب (رفع → تفريغ → تلخيص → نشر) + قاموس لهجة "
            "بـ720–6480 دولار + 180–720 دولار/شهر لصيانة القواميس يخدم إعلام ومحامين ومؤتمرات."
        ),
        "money_title": "💡 كيف تربح من MAI Transcribe 2.5 Arabic؟",
        "money": [
            "<strong>خط تفريغ + تلخيص + نشر تلقائي لقناة عميل:</strong> 7–14 يومًا — 720–6480 دولار/عميل.",
            "<strong>تحديث قاموس مصطلحات ومراقبة جودة شهريًا:</strong> — 180–720 دولار/عميل/شهر.",
            "<strong>باقة 20 حلقة بودكاست مُفهرسة:</strong> — 55–220 دولار/باقة.",
            "<strong>ورش «محتوى مكتوب من صوتك في ساعتين»:</strong> — 38–152 دولار/مقعد.",
        ],
        "tags": ["Microsoft", "MAI Transcribe", "Speech", "Foundry", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": "Muse Charm Arabic: وكيل Muse بحجم الميدالية بـ299 دولارًا — تجارة شخصية تبدأ من جيبك!",
        "lead": (
            "«أريد مساعدًا يرافقني دون أن أفتح الهاتف كل ثانية». في 3 ديسمبر 2026، أطلقت <strong>Meta</strong> "
            "<strong>Muse Charm Arabic</strong> في الولايات المتحدة: جهاز بحجم <strong>ميدالية</strong> بشاشة صغيرة وزر بصمة وأزرار كاميرا، "
            "يعمل مع وكيل <strong>Muse</strong> الشخصي مقابل <strong>299 دولارًا</strong> مع <strong>12 شهرًا</strong> من بيانات "
            "<strong>Verizon 5G</strong>. يُباع عبر متاجر Meta Lab وتطبيق Muse — خطوة Meta نحو الأجهزة التي تحمل الذكاء الاصطناعي "
            "خارج الشاشة. للتجار والمؤثرين العرب في أمريكا: فرصة بيع ودعم وتخصيص تجارب Charm محلية."
        ),
        "why": (
            "لماذا يهمّك: الأجهزة الشخصية تفتح قناة دخل جديدة؛ الاشتراك المدمج يُبسّط التسعير؛ الكاميرا والصوت يُتيحان تجارة "
            "سياقية؛ السوق العربي في أمريكا جاهز لخدمات إعداد وشرح."
        ),
        "caps": (
            "القدرات الأساسية: شكل ميدالية؛ Muse مدمج؛ 5G سنة؛ بصمة وأمان؛ كاميرات؛ بيع أمريكي أولًا."
        ),
        "creators": (
            "للمبدعين العرب: متجر «إعداد Charm + تدريب Muse» — من يُسلّم ربط حساب + 15 أمر صوتي (تسوق، تذكير، ملخص يوم) "
            "+ دعم شهر أول بـ890–7120 دولار + 220–880 دولار/شهر للصيانة يخدم عائلات ومقاولين ومؤثرين."
        ),
        "money_title": "💡 كيف تربح من Muse Charm Arabic؟",
        "money": [
            "<strong>إعداد جهاز + سيناريوهات صوت + تدريب عائلي:</strong> 3–8 أيام — 890–7120 دولار/عميل.",
            "<strong>تحديث أوامر ومراجعة خصوصية شهريًا:</strong> — 220–880 دولار/عميل/شهر.",
            "<strong>حزمة 10 أوامر جاهزة (سفر، تسوق، صحة):</strong> — 52–208 دولار/حزمة.",
            "<strong>ورش «أول يوم مع Charm دون إرباك»:</strong> — 42–168 دولار/مقعد.",
        ],
        "tags": ["Meta", "Muse Charm", "Wearable", "Agent", "Arabic"],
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
        "أحدث أخبار الذكاء الاصطناعي العالمية بالعربية — GPT-6.2 Cyber Arabic، MedGemma 2 Arabic، "
        "MAI Transcribe 2.5 Arabic، Muse Charm Arabic، وأفكار لتحقيق الدخل من AI"
    )
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="{desc}">
  <title>أخبار الذكاء الاصطناعي — #322 | 7 ديسمبر 2026 | 12 منتصف الليل</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌙 نشرة AI العالمية · #322</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 7 ديسمبر 2026</span>
        <span>🕛 12 منتصف الليل (UTC)</span>
        <span>📰 4 أخبار عالمية</span>
        <span>🔢 الإصدار 322</span>
      </div>
    </header>
{body}

    <footer class="site-footer">
      <p>نشرة أخبار الذكاء الاصطناعي العالمية — إصدار 322-07-12-2026 -- 12-AM</p>
      <p style="margin-top: 0.5rem;"><a href="index.html">← جميع الإصدارات</a></p>
    </footer>

  </div>

</body>
</html>
"""


HTML = build_html()

INDEX_ENTRY = f"""      <li>
        <a href="{FILE_STEM}.html">
          📰 #{EDITION_NUM} — 7 ديسمبر 2026 — 12 منتصف الليل (UTC)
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
