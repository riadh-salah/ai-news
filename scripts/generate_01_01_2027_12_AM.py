#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 397-01-01-2027 -- 12-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 397
FILE_STEM = f"{EDITION_NUM}-01-01-2027 -- 12-AM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "xAI Grok 5 Beta Arabic · River AI River-1-Base Arabic · "
    "Anthropic Claude Opus 5.6 Arabic · NVIDIA Dory2.0 Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من xAI Grok 5 Beta Arabic الذي يُعلِن عن نموذج بـ1.8 تريليون معامل ويجمع بين هندسة الشيبات ومحاكاة المركبات وCodeBench بأقل من نصف تكلفة المنافسين، "
    "إلى River AI River-1-Base Arabic أوزان مفتوحة بـ2.66 تريليون معامل ونافذة مليون رمز دُرّبتها فريق من أربعة أشخاص في ستين يومًا، "
    "ومن Anthropic Claude Opus 5.6 Arabic رائد البرمجة والتحليل بنفس سعر السلف وبـSonnet 5.6 كافتراضي للخطة المجانية، "
    "إلى NVIDIA Dory2.0 Arabic نموذج حلقي بأربعة مليارات معامل يتفوق على نماذج أضخم بتكرار الطبقات — "
    "أربع قصص ليلية في أول يناير 2027 لمن يريد فهم موجة العام الجديد ويحوّلها إلى دخل استشاري واضح!"
)

HERO_SUB = (
    "ليلة المطوّرين ووكلاء التمويل وروّاد المحتوى: نموذج صاروخي بسعر تفاوضي، كنز أوزان مفتوح للتخصيص المحلي، "
    "تحديث Anthropic الذي يُبقي الفاتورة ثابتة ويُعزّز البرمجة، وحلقة NVIDIA التي تُعلّمك بيع «الجودة مقابل الحوسبة». "
    "أربع أخبار عالمية بأسلوب عربي جذّاب، مع صندوق ذهبي لكل خبر يُحوّل الخبر إلى خطة دخل قابلة للتنفيذ."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "xAI Grok 5 Beta Arabic: Grok 5 في بيتا من SpaceX Super Intelligence "
            "— 1.8 تريليون معامل وتسعير يتحدّى Opus على CodeBench!"
        ),
        "lead": (
            "«العميل يريد وكيل برمجة أسرع من الفريق البشري — لكن الفاتورة تُرهق الميزانية». "
            "في 31 ديسمبر 2026، أعلنت <strong>SpaceX Super Intelligence</strong> (العلامة التجارية الجديدة لـ<strong>xAI</strong>) "
            "عن <strong>Grok 5 Beta</strong> ضمن ملف <strong>xAI Grok 5 Beta Arabic</strong>: "
            "نموذج بُني على محوّل حلقي بـ<strong>1.8 تريليون معامل</strong>، "
            "دُرّب على نحو <strong>100 تريليون رمز</strong> عبر مئات الآلاف من وحدات المعالجة خلال أيام — "
            "مع نتائج داخلية قوية على <strong>CodeBench 4.1</strong> و<strong>HLE-Diamond</strong> "
            "وتسعير API يبدأ عند نحو <strong>2 دولار لكل مليون رمز مدخلات</strong> "
            "و<strong>6 دولارات للمخرجات</strong> مع خصم للبيتا. "
            "الشركة تستهدف هندسة الشيبات ومحاكاة المركبات والرياضيات والبحث المفتوح "
            "مع سياسة رفض أخف للمهام الشرعية في الأمن والطب الحيوي. "
            "لسرعة التنفيذ العربية: باكيج «تجربة Grok 5 للفرق الهندسية» قبل أن تمتلئ قائمة الانتظار."
        ),
        "why": (
            "لماذا يهمّك: يضغط أسعار وكلاء البرمجة؛ يفتح أفقًا لفرق الشيبات والسيارات؛ "
            "يتطلّب التحقق من معايير خارجية قبل العقود الطويلة؛ يمنح الوكالات قصة تكلفة جديدة؛ "
            "لا يُلغي الحاجة لحوكمة بياناتك الخاصة."
        ),
        "caps": (
            "القدرات الأساسية: Grok 5؛ xAI؛ SpaceX Super Intelligence؛ 1.8T معامل؛ "
            "CodeBench 4.1؛ HLE-Diamond؛ API بيتا؛ ديسمبر 2026؛ برمجة؛ هندسة."
        ),
        "creators": (
            "للمبدعين العرب: حزمة «إثبات قيمة Grok 5 لمدير تقنية» — POC برمجي + تقرير تكلفة — "
            "5–8 أيام بـ2400–9600 دولار."
        ),
        "money_title": "💡 كيف تربح من xAI Grok 5 Beta Arabic؟",
        "money": [
            "<strong>POC برمجة مع Grok 5 + تقرير TCO مقابل Opus وGPT:</strong> 5–8 أيام — 2400–9600 دولار/عميل.",
            "<strong>اشتراك شهري: مراقبة أسعار API ومقارنة معايير البرمجة:</strong> — 380–1520 دولار/شهر.",
            "<strong>ورشة «وكلاء برمجة 2027» لفرق الهندسة العربية:</strong> — 75–300 دولار/مقعد.",
            "<strong>قوالب طلب وصول بيتا Grok 5 بالعربية:</strong> — 45–180 دولار.",
        ],
        "tags": ["xAI", "Grok 5", "Coding", "API", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "River AI River-1-Base Arabic: 2.66 تريليون معامل مفتوح "
            "— أربعة مهندسين وستون يومًا يُعيدون تعريف «من يملك النموذج»!"
        ),
        "lead": (
            "«البنك يريد نموذجًا خاصًا — لكن تدريبًا كاملاً يبدو حلمًا بعيدًا». "
            "في 31 ديسمبر 2026، نشرت شركة <strong>River AI</strong> الأمريكية "
            "أوزان <strong>River-1-Base</strong> تحت اسم <strong>River AI River-1-Base Arabic</strong>: "
            "نموذج <strong>مزيج خبراء</strong> بـ<strong>2.66 تريليون معامل</strong> "
            "مع نحو <strong>52.8 مليار معامل نشط</strong> لكل رمز ونافذة سياق "
            "<strong>مليون رمز</strong>. الفريق — أربعة أشخاص فقط — "
            "درّب النموذج في حوالي <strong>ستين يومًا</strong> على آلاف من معالجات "
            "<strong>GB300</strong> بتكلفة إجمالية دون <strong>8 ملايين دولار</strong> "
            "كما أعلنت الشركة. الترخيص <strong>River Open Model License</strong> "
            "يسمح بالاستخدام التجاري والتقطير مع شروط تسمية بسيطة. "
            "<strong>Perplexity</strong> أعلنت عن خطط ما بعد التدريب والنشر — "
            "إشارة لموجة «ثانوي تدريب» عربية على أوزان ضخمة دون بناء من الصفر."
        ),
        "why": (
            "لماذا يهمّك: يُخفّض حاجز النماذج الخاصة؛ يحتاج بنية GPU جادة للنشر؛ "
            "يفتح خدمات fine-tuning وRAG مؤسسية؛ يتطلّب فهم الترخيص والتسمية؛ "
            "لا يستبدل امتثال البيانات المحلية."
        ),
        "caps": (
            "القدرات الأساسية: River-1-Base؛ River AI؛ MoE؛ 2.66T؛ مليون رمز؛ "
            "أوزان مفتوحة؛ GB300؛ ديسمبر 2026؛ ترخيص تجاري؛ تخصيص."
        ),
        "creators": (
            "للمبدعين العرب: مسار «نموذج River مخصّص لقطاعك» — بيانات + تقطير + نشر — "
            "14–21 يومًا بـ6800–27200 دولار."
        ),
        "money_title": "💡 كيف تربح من River AI River-1-Base Arabic؟",
        "money": [
            "<strong>تخصيص River-1-Base لقطاع (قانون/صحة/تمويل) + نشر داخلي:</strong> 14–21 يومًا — 6800–27200 دولار.",
            "<strong>تدقيق ترخيص وامتثال قبل الاستخدام التجاري:</strong> 3–5 أيام — 1800–7200 دولار.",
            "<strong>اشتراك ربع سنوي: تحديثات أوزان مفتوحة وخطط نشر:</strong> — 450–1800 دولار/ربع.",
            "<strong>دورة «بناء نموذج خاص دون تدريب من الصفر»:</strong> — 95–380 دولار/مقعد.",
        ],
        "tags": ["River AI", "Open Weights", "MoE", "Fine-tuning", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "Anthropic Claude Opus 5.6 Arabic: راية البرمجة الجديدة "
            "— نفس السعر وSonnet 5.6 يصبح افتراضيًا للخطة المجانية!"
        ),
        "lead": (
            "«المبرمج على الخطة المجانية يريد قوة Opus دون أن تنهار الميزانية». "
            "في 21 ديسمبر 2026، أطلقت <strong>Anthropic</strong> "
            "<strong>Claude Opus 5.6</strong> و<strong>Claude Sonnet 5.6</strong> "
            "ضمن حزمة <strong>Anthropic Claude Opus 5.6 Arabic</strong> "
            "بنفس تسعير الأجيال السابقة: "
            "نحو <strong>4 دولارات لكل مليون رمز مدخلات</strong> "
            "و<strong>20 دولارًا للمخرجات</strong> لـOpus، "
            "ونصف ذلك تقريبًا لـSonnet. "
            "Opus 5.6 يُظهر تحسّنًا على معايير مثل <strong>FrontierCode 2.0</strong> "
            "و<strong>Terminal-Bench 4.1</strong>، "
            "بينما أصبح <strong>Sonnet 5.6</strong> النموذج الافتراضي "
            "على الخطة المجانية في <strong>claude.ai</strong>. "
            "Anthropic تذكر أيضًا تقييد ما يتعلّمه النموذج الجديد "
            "عن بناء نماذج لغوية كبيرة — رسالة حوكمة تهم الجهات العربية المنظّمة. "
            "للوكالات: بيع «ترقية مسار البرمجة دون زيادة السعر» للعملاء الحاليين."
        ),
        "why": (
            "لماذا يهمّك: يُثبّت التكلفة مع قفزة قدرة؛ يُعزّز البرمجة للأفراد المجانيين؛ "
            "يفتح تدريبًا على Claude Code؛ يتطلّب ضبط سياسات البيانات؛ "
            "لا يحلّ مشاكل الامتثال الصناعي وحدَه."
        ),
        "caps": (
            "القدرات الأساسية: Claude Opus 5.6؛ Sonnet 5.6؛ Anthropic؛ FrontierCode؛ "
            "Terminal-Bench؛ تسعير ثابت؛ ديسمبر 2026؛ خطة مجانية؛ برمجة."
        ),
        "creators": (
            "للمبدعين العرب: برنامج «Claude Code للمؤسسة العربية» — سياسات + تدريب + قياس — "
            "10–14 يومًا بـ5200–20800 دولار."
        ),
        "money_title": "💡 كيف تربح من Anthropic Claude Opus 5.6 Arabic؟",
        "money": [
            "<strong>نشر Claude Code مؤسسي مع حوكمة بيانات:</strong> 10–14 يومًا — 5200–20800 دولار.",
            "<strong>تدقيق جاهزية Sonnet 5.6 للفرق التي تبدأ مجانًا:</strong> 4–6 أيام — 1600–6400 دولار.",
            "<strong>اشتراك شهري: مراقبة تكلفة الرموز وتقارير للإدارة:</strong> — 520–2080 دولار/شهر.",
            "<strong>قوالب عربية لسياسة استخدام Claude في البرمجة:</strong> — 55–220 دولار.",
        ],
        "tags": ["Anthropic", "Claude", "Opus 5.6", "Coding", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "NVIDIA Dory2.0 Arabic: أربعة مليارات معامل بحلقات ذكية "
            "— جودة نماذج أضخم بتكلفة حوسبة قابلة للتحكم!"
        ),
        "lead": (
            "«الجهاز الطرفي ضعيف — لكن العميل يريد إجابة دقيقة لا مختصرة بلا معنى». "
            "في ديسمبر 2026، أصدرت <strong>NVIDIA</strong> "
            "<strong>Dory2.0</strong> ضمن إطار <strong>NVIDIA Dory2.0 Arabic</strong>: "
            "نموذج لغوي بحجم <strong>4 مليارات معامل</strong> يعيد تمرير الرموز "
            "عبر كتلة طبقات مشتركة حتى <strong>أربع حلقات</strong> — "
            "فيختار المستخدم أو النظام التوازن بين السرعة والدقة. "
            "في اختبارات الشركة على <strong>13 معيارًا</strong>، "
            "يرتفع المتوسط من نحو <strong>43.3</strong> بحلقة واحدة "
            "إلى <strong>58.6</strong> بأربع حلقات — "
            "منافسًا نماذج أصغر بكثير من حيث العدد الإجمالي للمعاملات. "
            "تقنية <strong>التقطير الذاتي</strong> تُحسّن الحلقات الأقل دون معلم خارجي، "
            "والنص عند أقصى حلقات يصبح أقصر بحوالي <strong>44٪</strong> — "
            "مفيد لتطبيقات الدردشة الصوتية والروبوتات. "
            "للمطوّرين العرب: منتج «محرك قرار بحلقات» للبيع لفرق Edge وIoT."
        ),
        "why": (
            "لماذا يهمّك: يُقلّل تكلفة الاستدلال على الحافة؛ يمنح شريط تحكم للجودة؛ "
            "يناسب الأجهزة المحدودة؛ يحتاج ضبطًا في الإنتاج؛ "
            "لا يُغني عن نماذج كبيرة للمهام الأكثر تعقيدًا."
        ),
        "caps": (
            "القدرات الأساسية: NVIDIA؛ Dory2.0؛ نموذج حلقي؛ 4B معامل؛ "
            "حلقات متعددة؛ تقطير ذاتي؛ ديسمبر 2026؛ Edge؛ كفاءة."
        ),
        "creators": (
            "للمبدعين العرب: تكامل Dory2.0 في تطبيق Android أو Jetson — "
            "7–10 أيام بـ2800–11200 دولار."
        ),
        "money_title": "💡 كيف تربح من NVIDIA Dory2.0 Arabic؟",
        "money": [
            "<strong>دمج Dory2.0 على Jetson أو GPU مكتبي مع ضبط الحلقات:</strong> 7–10 أيام — 2800–11200 دولار.",
            "<strong>اختبار أداء مقابل نماذج سحابية لتطبيق محدد:</strong> 3–5 أيام — 1400–5600 دولار.",
            "<strong>دورة «استدلال بحلقات للمهندسين»:</strong> — 65–260 دولار/مقعد.",
            "<strong>اشتراك شهري: مراقبة زمن الاستجابة وجودة الإجابات:</strong> — 320–1280 دولار/شهر.",
        ],
        "tags": ["NVIDIA", "Dory2.0", "Edge AI", "Efficiency", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 1 يناير 2027 | 12 صباحًا</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌙 نشرة AI الليلية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 1 يناير 2027</span>
        <span>🌙 12 صباحًا (UTC)</span>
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
          📰 #{EDITION_NUM} — 1 يناير 2027 — 12 صباحًا (UTC)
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