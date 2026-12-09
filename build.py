"""
Builds the static site. Edit the content below, then run:  python3 build.py
Output goes into this folder (index.html, experience.html, projects.html, projects/*.html).
No dependencies beyond Python 3.
"""
import html, json, os, re

NAME = "Avinash Kottakota"
EMAIL = "AviKingWorks@gmail.com"
GITHUB = "https://github.com/Avicado21"
LINKEDIN = "https://www.linkedin.com/in/avinash-kottakota"
RESUME = "assets/Kottakota_Resume.pdf"          # drop your PDF here
DESCRIPTION = "Avinash Kottakota: CS and Data Science at Pitt, AI/ML engineer at the AWS Cloud Innovation Center."

# ---------------------------------------------------------------- HOME
BIO = [
    "I'm a senior in the University of Pittsburgh's David C. Frederick Honors College, studying "
    "Computer Science and Data Science (B.S. expected May 2027). I work as an AI/ML engineer at "
    "Pitt's AWS Cloud Innovation Center, where I built "
    "<a href='projects/canvas-olc-insights.html'>Canvas OLC Insights</a>, an AI course-review tool "
    "now in production for Pitt EDGE.",

    "Most of my work is applied AI: agent pipelines on AWS, measuring model output against human "
    "judgment, and self-hosting open-weight models on research GPUs. I write mostly Python, "
    "TypeScript, SQL, and C, and build on Lambda, Step Functions, DynamoDB, and Bedrock.",

    "I'm also a TA and peer tutor for Pitt's intro CS and theory courses, and the sole developer of "
    "the flight simulator for Pitt's rocketry club. "
    "When I'm not building something, I like to draw, play video games, and work out. "
    "If you're working on something in these areas, I'd be glad to talk.",
]

# ---------------------------------------------------------------- PRESS / VIDEO
VIDEO_ID = "ZKsMwNyFt4c"     # Pitt Digital's video on Canvas OLC Insights
ARTICLE = "https://www.digital.pitt.edu/news/success-stories/hours-minutes-pitt-cic-builds-ai-reviewer-online-course-quality"

# ---------------------------------------------------------------- GALLERY (files in assets/img/gallery/)
GALLERY = [
    dict(file="hacktoberfest-whiteboard.jpg", alt="Avi standing next to a whiteboard sketch of the Wardrobe Wizard app flow",
         caption="Sketching Wardrobe Wizard's screens and wizard animation stages at the start of the MLH Hacktoberfest Hack Day.", date="October 2026"),
    dict(file="hacktoberfest.jpg", alt="Avi and his teammate holding prizes in front of a winner slide",
         caption="Wardrobe Wizard takes Best Open-Source AI Project at the MLH Hacktoberfest Hack Day.", date="October 2026"),
    dict(file="bny-hackathon.jpg", alt="Avi and two teammates holding up a laptop showing their project",
         caption="Showing LivingSpaces with my teammates at the BNY Emerging Innovators Hackathon.", date="October 2026"),
    dict(file="pattan-summit.jpg", alt="Avi giving a thumbs up next to a PaTTAN banner",
         caption="At the PaTTAN Data Literacy Action Summit, where I led a breakout session for K–12 teachers.", date="October 2026"),
    dict(file="cic-team.jpg", alt="Avi and three fellow interns posing by a Pitt Cloud Innovation Center banner",
         caption="With fellow interns at the Pitt Cloud Innovation Center.", date="Summer 2026"),
    dict(file="cic-desk.jpg", alt="Avi at his desk, working on a course review scorecard",
         caption="At my desk at the CIC, working through the OLC Quality Scorecard.", date="Summer 2026"),
]

# ---------------------------------------------------------------- EXPERIENCE
EXPERIENCE = [
    dict(id="cic", org="AWS Cloud Innovation Center (Pitt)", role="AI/ML Engineer",
         dates="2026 – Present", where="Pittsburgh, PA",
         intro="I build open-source AI tools on AWS for university partners, working with the "
               "center's team and an AWS Solutions Architect.",
         bullets=[
            "Developed and published <a href='projects/canvas-olc-insights.html'>Canvas OLC Insights</a>, "
            "a serverless pipeline (Lambda, Step Functions, DynamoDB, API Gateway, Cognito, Bedrock via "
            "Pydantic AI) with a React frontend, cutting a 2–4 hour manual course review to about "
            "3 minutes across 50 rubric objectives. It is now in production for Pitt EDGE.",
            "Measured agent output against human reviewers, reaching Cohen's kappa 0.21 (50% exact "
            "match) against human–AI collaborative scoring, the tool's target benchmark, across 6 courses.",
            "Met weekly with Pitt Digital and EDGE executives and led demos, culminating in a final "
            "presentation to about 20 educators and executives.",
            "Contributed to an exploratory contract-review prototype for a university partner.",
            "Led a breakout session at the PaTTAN Data Literacy Action Summit for about 42 Pennsylvania "
            "K–12 teachers on applying data science across classroom subjects.",
            "Proposed and deployed an EC2-hosted Minecraft server for all 14 CIC interns, with shell "
            "scripts that spin it up and shut it down to control cost.",
         ]),
    dict(id="ta", org="Pitt School of Computing and Information",
         role="Undergraduate Teaching Assistant & Peer Tutor", dates="2025 – Present", where="Pittsburgh, PA",
         intro="I teach recitations and tutor across Pitt's intro programming and theory sequence.",
         bullets=[
            "Lead weekly recitation sections of 40+ enrolled students, rotating each semester across "
            "Intro to Computing, Intro to Computing for Humanities, Data Structures 1, and Discrete Structures.",
            "Hold about 10 hours a week of office hours and spend about 10 more preparing review "
            "material and working through assignments in advance.",
            "Tutor undergraduates across the same courses, with up to 20 hours a week of open appointments.",
            "Certified Tutor, The Association for the Coaching & Tutoring Profession (2026).",
         ]),
    dict(id="soar", org="Society of Aeronautics and Rocketry (SOAR)", role="Flight Simulator Lead",
         dates="2025 – Present", where="University of Pittsburgh",
         intro="I'm the sole developer of the club's rocket flight simulator.",
         bullets=[
            "Own the <a href='projects/soar-flight-simulator.html'>simulator</a> end to end: design, "
            "implementation, and validation.",
            "Built a CSV-driven pipeline that processes recorded flight data to compute flight metrics, "
            "including apogee.",
            "Presented the simulator and its methodology to the Principal EE of SOAR's avionics division.",
         ]),
    dict(id="pine", org="Township of Pine, Pine Community Center", role="Camp Experience Coordinator",
         dates="Summer 2025", where="Pine Township, PA",
         intro=None,
         bullets=["Coordinated camp activities for a group of 20–30 third graders over a 14-week season."]),
    dict(id="vorp", org="Vorp Bioengineering Lab", role="High School Research Assistant",
         dates="Jul – Aug 2023", where=None,
         intro=None,
         bullets=["Built a MATLAB tool for mapping MRI images, and explored a machine-learning approach "
                  "to slice mapping."]),
    dict(id="codeninjas", org="Code Ninjas Wexford", role="Code Sensei",
         dates="Aug – Dec 2022", where="Wexford, PA",
         intro=None,
         bullets=["Taught 5–10 kids per weekend shift (about 20 at birthday parties) to code in beginner "
                  "languages and in Minecraft and Roblox."]),
]

# ---------------------------------------------------------------- PROJECTS (newest first)
# links: list of (label, url). Only real URLs; leave empty rather than linking to "#".
PROJECTS = [
    dict(slug="pptxtractionxl", title="pptxtractionXL",
         subtitle="LLM concept extraction from lecture slides", date="Fall 2026",
         context="CS Capstone, team lead, 3-person team",
         summary="A two-pass pipeline that reads lecture slides with text and vision models and labels the "
                 "concepts they teach. It reached 0.62 F1 against human annotators across 168 lectures.",
         body="pptxtractionXL extracts the concepts taught in a lecture deck. A text pass and a vision pass "
              "each propose concepts, and the pipeline keeps what they agree on, writing BIO/CoNLL annotations. "
              "We self-hosted and benchmarked seven open-weight models (7B to 31B) with vLLM on L40S and "
              "Blackwell GPUs through SLURM. The final pipeline reached 0.62 mean F1 against human annotators "
              "(computed per lecture deck, then averaged) across 168 lectures in nine computer science courses. Along the way I traced a structured-output setting the server "
              "was silently ignoring, and added 68 automated tests.",
         stack="Python, vLLM, SLURM, Gemma 4 31B (text pass), Qwen3-VL-30B (vision pass)",
         thumb="pptxtractionxl.png", list_thumb="pptxtractionxl-thumb.png", thumb_alt="A sample lecture slide on virtual memory with extracted concepts highlighted: green where the annotator agrees, amber where only the pipeline tagged a term, dashed where the pipeline missed one",
         figures=[("pptxtractionxl-pipeline.png", "How it works: a text pass and a vision pass read each lecture, and a concept is kept only when both agree."),
                  ("pptxtractionxl-ablation.png", "Ablation: how far F1 falls when each part of the pipeline is removed.")],
         links=[]),
    dict(slug="wardrobe-wizard", title="Wardrobe Wizard",
         subtitle="1st Place, Best Open-Source AI Project, MLH Hacktoberfest Hack Day", date="October 2026",
         context="Hackathon, 2-person team",
         summary="Digitizes your wardrobe and asks a Gemma 4 agent for outfits based on how pieces work "
                 "together, the week's weather, and your style. Built in a weekend.",
         body="Wardrobe Wizard turns a closet into a digital wardrobe, shown as real photos or in a pixelated "
              "style, and hands it to Drip the Wizard, a Google Gemma 4 agent that recommends outfits. "
              "Recommendations weigh how cohesive the pieces look together, the weather for the week, and "
              "personal style. A teammate and I built it at the MLH Hacktoberfest Hack Day at Pitt, hosted "
              "by PittCSC, where it won first place in the Best Open-Source AI Project track.",
         stack="Google Gemma 4",
         thumb="wardrobe-wizard.jpg", thumb_alt="Wardrobe Wizard's weekly planner: a pixel-art closet, a seven-day outfit grid with weather, and the wizard's tip",
         links=[("GitHub", "https://github.com/Brett550/WardrobeWizard")]),
    dict(slug="livingspaces", title="LivingSpaces",
         subtitle="BNY Emerging Innovators Hackathon", date="October 2026",
         context="Hackathon, 3-person team, outside the official competition track",
         summary="Helps roommates manage shared furniture and utilities, with an AI agent that answers questions "
                 "about both. Built outside the competition track and pitched to BNY leadership.",
         body="LivingSpaces is an all-in-one tool for managing household expenses with roommates. You scan and "
              "upload shared furniture and record how its cost was split, so deciding who keeps what at move-out "
              "is easy. It also tracks monthly utilities, and Chad, an agent powered by Claude Sonnet 5.5, answers "
              "questions about your furniture and bills. Two teammates and I built it at the BNY Emerging "
              "Innovators Hackathon, outside the official competition track. We worked in "
              "feedback from BNY analysts, then gave a Shark Tank style pitch to BNY leadership, which won us headphones.",
         stack="Claude Sonnet 5.5 on Amazon Bedrock",
         thumb="livingspaces.jpg", thumb_alt="LivingSpaces: Chad the roommate helper, a 3D room of shared furniture, and a bills and splits panel, with demo data",
         links=[]),
    dict(slug="canvas-olc-insights", title="Canvas OLC Insights",
         subtitle="AI course-quality review, in production for Pitt EDGE", date="2026",
         context="AWS Cloud Innovation Center (Pitt)",
         summary="Reviews online courses against a 50-objective quality rubric, cutting a 2–4 hour manual "
                 "review to about 3 minutes. Open source and in production at Pitt.",
         body="Reviewing an online course against Pitt's 50-objective quality rubric used to take a person "
              "two to four hours. Canvas OLC Insights gathers the evidence from the course and drafts the "
              "review in about three minutes, for a human reviewer to check. It runs serverless on AWS: Step "
              "Functions orchestrates Lambda functions, DynamoDB stores results, API Gateway and Cognito handle "
              "access, and Claude Sonnet 4.6 on Bedrock scores each objective through Pydantic AI, with Claude Haiku 4.5 writing an improvement plan once a review is finalized. The frontend is React and TypeScript. "
              "Against human–AI collaborative scoring, its target benchmark, it reached Cohen's kappa 0.21 "
              "(50% exact match) across six courses. It is MIT-licensed and in production for Pitt EDGE.",
         stack="Python, AWS Lambda, Step Functions, DynamoDB, S3, API Gateway, Cognito, CloudFront, Bedrock (Claude Sonnet 4.6, Claude Haiku 4.5), Pydantic AI, React, TypeScript",
         thumb="canvas-olc-insights.jpg", thumb_alt="The review screen: a rubric objective with the AI's analysis, key findings, suggested score, and confirm buttons",
         figures=[("canvas-olc-insights-architecture.png", "AWS architecture. Click to open full size.")],
         list_thumb="canvas-olc-insights-thumb.jpg",
         links=[("GitHub", "https://github.com/pitt-cic/Canvas-OLC-Insights"),
                ("Article", ARTICLE),
                ("Video", "https://www.youtube.com/watch?v=" + VIDEO_ID)]),
    dict(slug="pointyhat", title="PointyHat",
         subtitle="Serverless AI hat search on AWS", date="Summer 2026",
         context="Personal proof of concept",
         summary="Step Functions orchestrates eight Lambdas, with a clarification step that asks the user "
                 "before searching and Bedrock vision for outfit photos. I picked the search approach by benchmark.",
         body="PointyHat finds hats from a description or an outfit photo. Step Functions orchestrates eight "
              "Lambda functions, including a human-in-the-loop step that asks a clarifying question before "
              "searching, and Bedrock vision analyzes outfit photos. I benchmarked three search approaches "
              "across five test queries and chose Brave Search with urllib, which averaged about 20 seconds "
              "with 14 of 15 results rated highly relevant. It deploys with AWS CDK.",
         stack="AWS Step Functions, Lambda, API Gateway, DynamoDB, S3, CloudFront, Bedrock (Claude Sonnet 4.5), CDK, Docker, Logfire, Brave Search API",
         thumb="pointyhat-architecture.png", thumb_alt="",
         figures=[("pointyhat-architecture.png", "AWS architecture. Click to open full size.")],
         links=[("GitHub", "https://github.com/Avicado21/pointyHat")]),
    dict(slug="secure-file-sharing", title="Secure File Sharing System",
         subtitle="Cryptography and Network Security (CS 1653)", date="Spring 2026",
         context="Course project, 6-person team",
         summary="A file-sharing system built to resist eavesdropping, tampering, impersonation, and replay. "
                 "I led the resource server. 98/100 on the implementation phase.",
         body="On a six-person team, I led development of the resource server for a file-sharing system "
              "designed against an active attacker. It uses role-based access control over encrypted sessions "
              "(RSA-3072 and AES-256-GCM), signed challenge-response, and sequence-numbered messages to defend "
              "against eavesdropping, tampering, impersonation, and replay. The server stores only files that "
              "clients have already encrypted. The project scored 98/100 on its implementation phase.",
         stack="Python, RSA-3072, AES-256-GCM",
         thumb="secure-file-sharing-hero.svg", thumb_alt="Diagram of a client and resource server connected by an encrypted channel, with the attacks the design defends against",
         links=[]),
    dict(slug="soar-flight-simulator", title="SOAR Flight Simulator",
         subtitle="Rocket flight simulation for Pitt's rocketry club", date="2025 – Present",
         context="Society of Aeronautics and Rocketry, sole developer",
         summary="Processes recorded flight data to compute flight metrics such as apogee. I own design, "
                 "implementation, and validation.",
         body="I'm the sole developer of the flight simulator for the Society of Aeronautics and Rocketry at "
              "Pitt, responsible for its design, implementation, and validation. A CSV-driven pipeline processes "
              "recorded flight data and computes flight metrics, including apogee. I presented the simulator and "
              "its methodology to the Principal EE of SOAR's avionics division.",
         stack="Python, Pygame, and the standard library (csv, math, random, time)",
         thumb="soar-flight-simulator-hero.svg", thumb_alt="Illustration of a rocket flight path with sampled data points and the apogee marked",
         links=[]),
]

# ================================================================ RENDERING
def esc(s): return html.escape(s, quote=True)
def strip_tags(s): return re.sub(r"<!--.*?-->|<[^>]+>", "", s)

ICON = {
    "linkedin": "bi-linkedin", "github": "bi-github", "resume": "bi-file-earmark-person", "search": "bi-search",
}

def head(title, prefix, desc=DESCRIPTION):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="icon" href="{prefix}assets/img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:ital,wght@0,400;0,500;0,700;0,800;1,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.min.css">
<link rel="stylesheet" href="{prefix}assets/css/style.css">
</head>
<body data-root="{prefix}">
<a class="skip" href="#main">Skip to content</a>
"""

def header(prefix, current):
    def nav(label, href, key):
        cur = ' aria-current="page"' if key == current else ""
        return f'<a href="{prefix}{href}"{cur}>{label}</a>'
    return f"""<header class="bar">
  <div class="bar-inner">
    <a class="logo" href="{prefix}index.html">{esc(NAME)}</a>
    <nav class="nav" aria-label="Main">
      {nav("Home","index.html","home")}
      {nav("Experience","experience.html","experience")}
      {nav("Projects","projects.html","projects")}
      {nav("Gallery","gallery.html","gallery")}
    </nav>
    <div class="tools">
      <a href="{LINKEDIN}" aria-label="LinkedIn" title="LinkedIn"><i class="bi {ICON['linkedin']}"></i></a>
      <a href="{GITHUB}" aria-label="GitHub" title="GitHub"><i class="bi {ICON['github']}"></i></a>
      <a href="{prefix}{RESUME}" aria-label="Resume (PDF)" title="Resume (PDF)"><i class="bi {ICON['resume']}"></i></a>
      <button type="button" class="search-open" aria-label="Search the site" title="Search (press /)"><i class="bi {ICON['search']}"></i></button>
    </div>
  </div>
</header>
"""

SEARCH_UI = """<div class="search" id="search" role="dialog" aria-modal="true" aria-label="Search" hidden>
  <div class="search-inner">
    <div class="search-row">
      <i class="bi bi-search" aria-hidden="true"></i>
      <input id="search-input" type="search" placeholder="Search projects and experience" autocomplete="off" aria-label="Search">
      <button type="button" class="search-close" aria-label="Close search">Close</button>
    </div>
    <ol class="search-results" id="search-results"></ol>
  </div>
</div>
"""

def foot(prefix, extra_js=()):
    js = "".join(f'<script src="{prefix}assets/js/{f}"></script>\n' for f in ("search-index.js", "search.js", *extra_js))
    return SEARCH_UI + js + "</body>\n</html>\n"

def write(path, s):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    open(path, "w", encoding="utf-8").write(s)

def fix_links(s, prefix):
    # content links are written relative to the site root; adjust for nested pages
    return re.sub(r"href='(?!https?:|mailto:|#)([^']+)'", lambda m: f"href='{prefix}{m.group(1)}'", s)

def build():
    # ---- home
    bio = "\n".join(f"      <p>{p}</p>" for p in BIO)
    write("index.html", head(NAME, "") + header("", "home") + f"""<main id="main" class="home">
  <img class="portrait" src="assets/img/headshot.jpg" onerror="this.onerror=null;this.src='assets/img/headshot-placeholder.svg'" alt="Portrait of {esc(NAME)}" width="220" height="220">
  <h1 class="home-name">{esc(NAME)}</h1>
  <div class="bio">
{bio}
  </div>
  <hr>
  <ul class="pills" aria-label="Contact">
    <li><a class="pill" href="mailto:{EMAIL}"><i class="bi bi-envelope" aria-hidden="true"></i>Email</a></li>
    <li><a class="pill" href="{GITHUB}"><i class="bi bi-github" aria-hidden="true"></i>GitHub</a></li>
    <li><a class="pill" href="{LINKEDIN}"><i class="bi bi-linkedin" aria-hidden="true"></i>LinkedIn</a></li>
    <li><a class="pill" href="{RESUME}"><i class="bi bi-file-earmark-person" aria-hidden="true"></i>Resume</a></li>
  </ul>
  <figure class="video">
    <div class="video-frame" data-video="{VIDEO_ID}">
      <a class="video-play" href="https://www.youtube.com/watch?v={VIDEO_ID}" aria-label="Play Pitt Digital's video about Canvas OLC Insights">
        <img src="assets/img/video-poster.jpg" alt="" width="1280" height="739" loading="lazy">
        <span class="play-btn" aria-hidden="true"><i class="bi bi-play-fill"></i></span>
      </a>
    </div>
    <figcaption>Pitt Digital's video on how I built Canvas OLC Insights. <a href="{ARTICLE}">Read the full story</a>.</figcaption>
  </figure>
</main>
""" + foot("", ("video.js",)))

    # ---- gallery
    figs = []
    for i, g in enumerate(GALLERY):
        date = f' <em>{esc(g["date"])}</em>' if g["date"] else ""
        figs.append(f"""  <figure class="shot">
    <button type="button" class="shot-open" data-i="{i}" aria-label="View larger: {esc(g['caption'])}"><img src="assets/img/gallery/{g['file']}" alt="{esc(g['alt'])}" loading="lazy"></button>
    <figcaption>{esc(g['caption'])}{date}</figcaption>
  </figure>""")
    write("gallery.html", head(f"Gallery | {NAME}", "") + header("", "gallery") + f"""<main id="main" class="gallery">
  <h1 class="page-title">Gallery</h1>
  <div class="shots">
{chr(10).join(figs)}
  </div>
</main>
<dialog class="lightbox" id="lightbox" aria-label="Photo viewer">
  <button type="button" class="lb-close" aria-label="Close">Close</button>
  <button type="button" class="lb-nav lb-prev" aria-label="Previous photo"><i class="bi bi-chevron-left"></i></button>
  <figure><img id="lb-img" alt=""><figcaption id="lb-cap"></figcaption></figure>
  <button type="button" class="lb-nav lb-next" aria-label="Next photo"><i class="bi bi-chevron-right"></i></button>
</dialog>
""" + foot("", ("gallery.js",)))

    # ---- experience
    entries, toc = [], []
    for e in EXPERIENCE:
        where = f" <span class='where'>{esc(e['where'])}</span>" if e.get("where") else ""
        intro = f"\n    <p>{e['intro']}</p>" if e.get("intro") else ""
        bl = "\n".join(f"      <li>{b}</li>" for b in e["bullets"])
        entries.append(f"""  <section class="job" id="{e['id']}">
    <h2>{esc(e['org'])}</h2>
    <p class="role"><strong>{esc(e['role'])}</strong></p>
    <p class="dates"><em>{esc(e['dates'])}</em>{where}</p>{intro}
    <ul>
{bl}
    </ul>
  </section>""")
        toc.append(f'      <li><a href="#{e["id"]}">{esc(e["org"])}</a></li>')
    write("experience.html", head(f"Experience | {NAME}", "") + header("", "experience") + f"""<div class="with-toc">
<main id="main" class="experience">
  <h1 class="page-title">Experience</h1>
{chr(10).join(entries)}
</main>
<aside class="toc" aria-label="On this page">
  <p class="toc-title">On this page</p>
  <ol>
{chr(10).join(toc)}
  </ol>
</aside>
</div>
""" + foot("", ("toc.js",)))

    # ---- projects listing
    rows = []
    for p in PROJECTS:
        date = f'<p class="row-date"><em>{esc(p["date"])}</em></p>' if p["date"] else ""
        rows.append(f"""  <article class="row">
    <a class="thumb" href="projects/{p['slug']}.html" tabindex="-1" aria-hidden="true"><img src="assets/img/projects/{thumb_file(p)}" alt="" width="295" height="160" loading="lazy"{' class="contain"' if is_fig_thumb(p) else ''}></a>
    <div>
      <h2><a href="projects/{p['slug']}.html">{esc(p['title'])}</a></h2>
      <p class="row-sub">{esc(p['subtitle'])}</p>
      {date}
      <p>{esc(p['summary'])}</p>
    </div>
  </article>""")
    write("projects.html", head(f"Projects | {NAME}", "") + header("", "projects") + f"""<main id="main" class="projects">
  <h1 class="page-title">Projects</h1>
{chr(10).join(rows)}
</main>
""" + foot(""))

    # ---- project detail pages
    for p in PROJECTS:
        pre = "../"
        pills = "".join(f'<li><a class="pill" href="{esc(u)}"><i class="bi {pill_icon(l)}" aria-hidden="true"></i>{esc(l)}</a></li>'
                        for l, u in p["links"])
        pills = f'\n  <ul class="pills left" aria-label="Links">{pills}</ul>' if pills else ""
        pub = f'\n  <p class="published">Published <em>{esc(p["date"])}</em></p>' if p["date"] else ""
        stack = f'\n  <p class="stack"><span>Built with</span> {esc(p["stack"])}</p>' if p["stack"] else ""
        write(f"projects/{p['slug']}.html", head(f"{p['title']} | {NAME}", pre, p["summary"]) + header(pre, "projects") + f"""<main id="main" class="detail">
  <p class="back"><a href="../projects.html">All projects</a></p>
  <h1>{esc(p['title'])}</h1>
  <p class="detail-sub">{esc(p['subtitle'])}</p>{pub}{pills}
{detail_top(p)}
  <p class="context">{esc(p['context'])}</p>
  <p>{fix_links(p['body'], pre)}</p>{stack}{arch_fig(p)}
</main>
""" + foot(pre))

    # ---- search index (urls relative to site root)
    idx = [dict(t="Home", u="index.html", d="", x=strip_tags(" ".join(BIO)) + " Video and article from Pitt Digital about Canvas OLC Insights."),
           dict(t="Gallery", u="gallery.html", d="", x=" ".join(g["caption"] for g in GALLERY))]
    for e in EXPERIENCE:
        idx.append(dict(t=f"{e['org']}: {e['role']}", u=f"experience.html#{e['id']}", d=e["dates"],
                        x=strip_tags(" ".join([e.get("intro") or ""] + e["bullets"]))))
    for p in PROJECTS:
        idx.append(dict(t=p["title"], u=f"projects/{p['slug']}.html", d=p["date"],
                        x=strip_tags(f"{p['subtitle']}. {p['body']} {p['stack']}")))
    write("assets/js/search-index.js", "window.SEARCH_INDEX = " + json.dumps(idx, ensure_ascii=False, indent=1) + ";\n")

    # ---- placeholder images (replace with real ones, same filenames or update the src)
    for p in PROJECTS:
        svg = f"assets/img/projects/{p['slug']}.svg"
        if p.get("thumb"):
            if os.path.exists(svg): os.remove(svg)
        else:
            write(svg, thumb_svg(p["title"]))
    write("assets/img/headshot-placeholder.svg", HEADSHOT_SVG)
    write("assets/img/favicon.svg", FAVICON_SVG)
    write(".nojekyll", "")
    print("built", len(PROJECTS), "projects,", len(EXPERIENCE), "experience entries")

def thumb_file(p):
    return p.get("list_thumb") or p.get("thumb") or f"{p['slug']}.svg"

def is_fig_thumb(p):
    return bool(p.get("thumb")) and p["thumb"] in [f for f, _ in p.get("figures", [])]

def detail_top(p):
    if is_fig_thumb(p):
        return ""          # the diagram is shown below as the architecture figure instead
    if p.get("thumb"):
        return (f'  <a class="detail-shot" href="../assets/img/projects/{p["thumb"]}">'
                f'<img class="detail-thumb" src="../assets/img/projects/{p["thumb"]}" alt="{esc(p.get("thumb_alt",""))}"></a>')
    return f'  <img class="detail-thumb placeholder" src="../assets/img/projects/{p["slug"]}.svg" alt="" width="760" height="412">'

def arch_fig(p):
    out = ""
    for f, cap in p.get("figures", []):
        src = f'../assets/img/projects/{f}'
        alt = f'{p["title"]}: ' + cap.replace(" Click to open full size.", "")
        out += (f'\n  <figure class="arch"><a href="{src}"><img src="{src}" alt="{esc(alt)}" loading="lazy"></a>'
                f'<figcaption>{esc(cap)}</figcaption></figure>')
    return out

def pill_icon(label):
    return {"GitHub": "bi-github", "Slides": "bi-easel", "Report": "bi-file-earmark-text",
            "Writeup": "bi-file-earmark-text", "Poster": "bi-image", "Video": "bi-play-btn",
            "Demo": "bi-box-arrow-up-right", "Notebook": "bi-journal-code"}.get(label, "bi-link-45deg")

def thumb_svg(title):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 590 320" role="img" aria-label="{esc(title)} placeholder">
<rect width="590" height="320" fill="#1f3346"/>
<rect x="0" y="300" width="590" height="20" fill="#c99a2e"/>
<text x="36" y="70" font-family="Schibsted Grotesk, Helvetica, Arial, sans-serif" font-size="34" font-weight="700" fill="#f3f5f7">{esc(title)}</text>
<text x="36" y="108" font-family="Schibsted Grotesk, Helvetica, Arial, sans-serif" font-size="18" fill="#a9b8c7">Replace with a screenshot</text>
</svg>
"""

HEADSHOT_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 220 220" role="img" aria-label="Headshot placeholder">
<rect width="220" height="220" fill="#1f3346"/>
<text x="110" y="132" text-anchor="middle" font-family="Schibsted Grotesk, Helvetica, Arial, sans-serif" font-size="72" font-weight="800" fill="#f3f5f7">AK</text>
</svg>
"""

FAVICON_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<rect width="64" height="64" rx="14" fill="#1f3346"/>
<rect x="12" y="50" width="40" height="5" fill="#c99a2e"/>
<text x="32" y="42" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="30" font-weight="800" fill="#f3f5f7">AK</text>
</svg>
"""

if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    build()
