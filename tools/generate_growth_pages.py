from __future__ import annotations

import html
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BASE = "https://misebear.github.io/pitchflow-landing"
PLAY = "https://play.google.com/store/apps/details?id=com.pitchflow.vocal"


PAGES = [
    {
        "path": "ko/30-second-vocal-check/index.html",
        "lang": "ko",
        "title": "30초 보컬 체크: 한 소절로 오늘의 음정 확인하기 | PitchFlow",
        "description": "익숙한 한 소절을 30초 동안 부르고 음정 정확도, cent 편차, 현재 음역과 다음 연습을 확인하는 방법입니다.",
        "heading": "노래 연습 전 30초, 오늘의 음정부터 확인하세요",
        "intro": "긴 연습을 시작하기 전에 익숙한 후렴 한 줄을 편하게 불러보세요. PitchFlow는 음정 중심과 흔들림을 보여주고 바로 이어서 할 연습을 제안합니다.",
        "steps": ["편한 음역의 한 소절을 고릅니다.", "마이크 권한을 허용하고 30초 체크를 시작합니다.", "결과의 정확도와 cent 편차를 확인합니다.", "제안된 3분 훈련으로 바로 이어갑니다."],
        "faq": [("노래를 녹음해 서버로 보내나요?", "핵심 음정 분석은 기기 안에서 처리됩니다."), ("30초보다 짧아도 되나요?", "안정적인 결과를 위해 최소 8초 이상, 가능하면 30초를 권장합니다.")],
        "campaign": "ko_30s_check_v150",
        "related": [("cent가 무엇인지 알아보기", "../pitch-cent-guide/"), ("음정 흔들림 연습법", "../singing-pitch-practice/")],
    },
    {
        "path": "ko/pitch-cent-guide/index.html",
        "lang": "ko",
        "title": "음정의 cent란? +10 cent와 -10 cent 읽는 법 | PitchFlow",
        "description": "보컬 연습에서 cent 편차가 뜻하는 것과 음이 높거나 낮을 때 결과를 읽는 방법을 간단히 설명합니다.",
        "heading": "+10 cent는 얼마나 높은 음일까요?",
        "intro": "cent는 반음보다 더 작은 음정 차이를 나타내는 단위입니다. 100 cent가 반음 하나이며, 양수는 기준보다 높고 음수는 낮다는 뜻입니다.",
        "steps": ["먼저 기준 음을 2~3초 듣습니다.", "편한 모음으로 같은 음을 냅니다.", "양수면 힘을 덜고, 음수면 호흡 지지를 유지해 다시 시도합니다.", "숫자 하나보다 여러 번의 흐름이 안정되는지 확인합니다."],
        "faq": [("0 cent만 정확한 음인가요?", "실제 보컬 연습에서는 작은 움직임이 자연스럽습니다. 한 숫자보다 중심과 흐름을 함께 보세요."), ("cent 값은 의료 지표인가요?", "아닙니다. 음정 연습을 위한 음악적 편차입니다.")],
        "campaign": "ko_cent_guide_v150",
        "related": [("30초 체크 시작법", "../30-second-vocal-check/"), ("음정 흔들림 줄이기", "../singing-pitch-practice/")],
    },
    {
        "path": "ko/singing-pitch-practice/index.html",
        "lang": "ko",
        "title": "노래할 때 음정이 흔들리는 이유와 3분 연습 | PitchFlow",
        "description": "보컬 음정이 흔들릴 때 기준 음, 짧은 프레이즈, 반복 체크로 3분 동안 연습하는 순서입니다.",
        "heading": "음정이 흔들릴 때는 한 음과 한 소절로 줄여보세요",
        "intro": "처음부터 노래 전체를 반복하면 흔들린 지점을 찾기 어렵습니다. 기준 음 하나와 짧은 프레이즈로 나누면 변화를 더 쉽게 확인할 수 있습니다.",
        "steps": ["기준 음을 10초 동안 편하게 유지합니다.", "도-미-솔처럼 짧은 단계 훈련을 반복합니다.", "노래의 한 소절만 다시 부릅니다.", "첫 체크와 두 번째 체크의 중심 음정을 비교합니다."],
        "faq": [("고음을 계속 반복해도 되나요?", "목이 불편하거나 쉰 느낌이 나면 즉시 쉬고 편한 음역으로 낮추세요."), ("점수가 바로 오르지 않으면 실패인가요?", "아닙니다. 같은 조건에서 중심이 덜 흔들리는지가 더 중요한 연습 신호입니다.")],
        "campaign": "ko_pitch_practice_v150",
        "related": [("30초 체크 시작법", "../30-second-vocal-check/"), ("cent 읽는 법", "../pitch-cent-guide/")],
    },
    {
        "path": "en/30-second-vocal-check/index.html",
        "lang": "en",
        "title": "Free 30-Second Vocal Pitch Check | PitchFlow",
        "description": "Sing one comfortable line and review pitch accuracy, cent deviation, vocal range, and one next practice step on Android.",
        "heading": "Check today’s pitch with one comfortable line",
        "intro": "PitchFlow turns a short vocal phrase into a simple practice starting point. The analysis runs on your device and leads directly to a focused exercise.",
        "steps": ["Choose one familiar line in a comfortable range.", "Start the 30-second check and sing naturally.", "Review accuracy, cent movement, and range.", "Continue with the recommended three-minute practice."],
        "faq": [("Is my voice uploaded?", "Core pitch analysis runs on the device."), ("Is this a medical voice test?", "No. PitchFlow provides music-practice and vocal-wellness reference signals, not a diagnosis.")],
        "campaign": "en_30s_check_v150",
        "related": [("Korean guide", "../../ko/30-second-vocal-check/")],
    },
    {
        "path": "pt-br/verificador-vocal-30-segundos/index.html",
        "lang": "pt-BR",
        "title": "Teste vocal gratuito de 30 segundos | PitchFlow",
        "description": "Cante uma frase confortável e veja precisão de afinação, desvio em cents, extensão e o próximo exercício no Android.",
        "heading": "Confira sua afinação de hoje em 30 segundos",
        "intro": "Cante uma frase conhecida em uma região confortável. O PitchFlow mostra o centro da afinação e indica um exercício curto para continuar.",
        "steps": ["Escolha uma frase curta e confortável.", "Inicie a checagem de 30 segundos.", "Veja precisão, cents e extensão atual.", "Continue com o treino recomendado de três minutos."],
        "faq": [("Minha voz é enviada para um servidor?", "A análise principal de afinação acontece no aparelho."), ("É um diagnóstico médico?", "Não. Os indicadores servem apenas como referência para a prática vocal.")],
        "campaign": "ptbr_30s_check_v150",
        "related": [("English guide", "../../en/30-second-vocal-check/")],
    },
    {
        "path": "hi/30-second-vocal-check/index.html",
        "lang": "hi",
        "title": "मुफ़्त 30 सेकंड वोकल पिच जांच | PitchFlow",
        "description": "एक आरामदायक पंक्ति गाएं और Android पर पिच सटीकता, cent अंतर, वोकल रेंज और अगला अभ्यास देखें।",
        "heading": "एक पंक्ति गाकर आज की पिच जांचें",
        "intro": "PitchFlow छोटी वोकल पंक्ति से पिच का केंद्र और अगला आसान अभ्यास दिखाता है। मुख्य विश्लेषण आपके डिवाइस पर होता है।",
        "steps": ["आरामदायक रेंज की जानी-पहचानी पंक्ति चुनें।", "30 सेकंड जांच शुरू करें।", "सटीकता, cent अंतर और रेंज देखें।", "सुझाया गया तीन मिनट का अभ्यास जारी रखें।"],
        "faq": [("क्या मेरी आवाज़ अपलोड होती है?", "मुख्य पिच विश्लेषण डिवाइस पर होता है।"), ("क्या यह मेडिकल जांच है?", "नहीं। यह संगीत अभ्यास के लिए संदर्भ देता है, निदान नहीं।")],
        "campaign": "hi_30s_check_v150",
        "related": [("English guide", "../../en/30-second-vocal-check/")],
    },
]


def play_url(campaign: str) -> str:
    referrer = f"utm_source=landing&utm_medium=organic&utm_campaign={campaign}"
    from urllib.parse import quote_plus

    return f"{PLAY}&referrer={quote_plus(referrer)}"


def render(page: dict[str, object]) -> str:
    path = str(page["path"])
    depth = len(Path(path).parents) - 1
    prefix = "../" * depth
    canonical = f"{BASE}/{path.removesuffix('index.html')}"
    faq = page["faq"]
    graph = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "SoftwareApplication",
                "name": "PitchFlow",
                "operatingSystem": "Android",
                "applicationCategory": "MusicApplication",
                "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
                "downloadUrl": PLAY,
            },
            {
                "@type": "HowTo",
                "name": page["heading"],
                "step": [{"@type": "HowToStep", "text": step} for step in page["steps"]],
            },
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                    for q, a in faq
                ],
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "PitchFlow", "item": f"{BASE}/"},
                    {"@type": "ListItem", "position": 2, "name": page["heading"], "item": canonical},
                ],
            },
        ],
    }
    step_html = "".join(f"<li>{html.escape(step)}</li>" for step in page["steps"])
    faq_html = "".join(f"<h2>{html.escape(q)}</h2><p>{html.escape(a)}</p>" for q, a in faq)
    related_html = "".join(f'<a href="{href}">{html.escape(label)}</a>' for label, href in page["related"])
    return f"""<!doctype html>
<html lang="{page['lang']}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <title>{html.escape(str(page['title']))}</title>
  <meta name="description" content="{html.escape(str(page['description']))}">
  <link rel="canonical" href="{canonical}">
  <meta property="og:type" content="article">
  <meta property="og:title" content="{html.escape(str(page['title']))}">
  <meta property="og:description" content="{html.escape(str(page['description']))}">
  <meta property="og:url" content="{canonical}">
  <link rel="alternate" hreflang="ko" href="{BASE}/ko/30-second-vocal-check/">
  <link rel="alternate" hreflang="en" href="{BASE}/en/30-second-vocal-check/">
  <link rel="alternate" hreflang="pt-BR" href="{BASE}/pt-br/verificador-vocal-30-segundos/">
  <link rel="alternate" hreflang="hi" href="{BASE}/hi/30-second-vocal-check/">
  <link rel="alternate" hreflang="x-default" href="{BASE}/">
  <link rel="icon" href="{prefix}favicon.svg">
  <script type="application/ld+json">{json.dumps(graph, ensure_ascii=False)}</script>
  <style>
    :root{{--ink:#18222d;--cream:#f8f4eb;--card:#fff;--accent:#9a7956;--blue:#087ca7}}
    *{{box-sizing:border-box}} body{{margin:0;background:var(--cream);color:var(--ink);font:18px/1.72 system-ui,sans-serif}}
    main{{max-width:820px;margin:auto;padding:40px 22px 80px}} nav{{display:flex;justify-content:space-between;align-items:center;margin-bottom:64px}}
    a{{color:#075c7d}} .brand{{font-weight:800;text-decoration:none;color:var(--ink)}} h1{{font-size:clamp(38px,7vw,64px);line-height:1.12;letter-spacing:-.035em}}
    h2{{margin-top:38px}} .lead{{font-size:22px;color:#49535d}} .card{{background:var(--card);padding:26px;border-radius:22px;margin:30px 0}}
    .cta{{display:inline-block;background:var(--ink);color:white;text-decoration:none;padding:16px 22px;border-radius:14px;font-weight:750}}
    .related{{display:flex;gap:14px;flex-wrap:wrap;margin-top:40px}} footer{{margin-top:64px;color:#68727a;font-size:14px}}
  </style>
</head>
<body><main>
  <nav><a class="brand" href="{prefix}index.html">PitchFlow</a><a href="{prefix}index.html">Home</a></nav>
  <article>
    <h1>{html.escape(str(page['heading']))}</h1>
    <p class="lead">{html.escape(str(page['intro']))}</p>
    <div class="card"><ol>{step_html}</ol></div>
    <a class="cta" href="{html.escape(play_url(str(page['campaign'])))}">Google Play</a>
    <section>{faq_html}</section>
    <div class="related">{related_html}</div>
  </article>
  <footer>PitchFlow provides practice references, not medical diagnosis. Core pitch analysis runs on the device.</footer>
</main></body></html>
"""


def main() -> None:
    for page in PAGES:
        output = ROOT / str(page["path"])
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(render(page), encoding="utf-8")

    urls = [f"{BASE}/"] + [f"{BASE}/{str(page['path']).removesuffix('index.html')}" for page in PAGES]
    entries = "\n".join(
        f"  <url><loc>{url}</loc><lastmod>2026-08-25</lastmod><changefreq>monthly</changefreq><priority>{'1.0' if i == 0 else '0.8'}</priority></url>"
        for i, url in enumerate(urls)
    )
    sitemap = f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{entries}\n</urlset>\n'
    (ROOT / "sitemap.xml").write_text(sitemap, encoding="utf-8")


if __name__ == "__main__":
    main()
