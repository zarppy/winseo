#!/usr/bin/env python3
"""
Build Poomphan (Win) Chanvittayanuchit, PhD — SEO + AEO/GEO static portfolio site.
Generates all 5 HTML pages, JSON-LD structured data, 5 Markdown twins, /llms.txt,
/sitemap.xml, /robots.txt, /_headers, and /README.md from one canonical data source.

Usage:
  python3 build_site.py --base-url https://poomphanwin.com
"""

import argparse
import html
import json
import os
from datetime import date
from urllib.parse import urlparse

SITE_DIR = os.path.dirname(os.path.abspath(__file__))
LASTMOD = "2026-12-10"
DATE_CREATED_ISO = "2026-12-09T09:00:00+11:00"
LASTMOD_ISO = "2026-12-10T18:55:00+11:00"
GA_ID = "G-67HP9667DY"

PERSON_NAME = "Poomphan (Win) Chanvittayanuchit, PhD"
SHORT_NAME = "Win Chanvittayanuchit, PhD"
EMAIL = "poomphan.win@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/poomphan-win-chan-989162135/"
ORCID_ID = "0000-0002-5302-4722"
ORCID_URL = "https://orcid.org/0000-0002-5302-4722"
UNIMELB_SGEAS = "https://sgeas.unimelb.edu.au/research/renewable-energy/people"
UNIMELB_MCF = "https://www.unimelb.edu.au/climate/collaboration/mcf-academy"
GSITE_LEGACY = "https://sites.google.com/view/poomphan-win-chanvittayanuchit"

URLS = {
    "e01": "https://united4efficiency.org/wp-content/uploads/2016/09/Efficient_lighting_market_baselines_and_assessment_February-2016.pdf",
    "e02": "https://united4efficiency.org/wp-content/uploads/2016/09/SEA-Lamp-Sampling-Report_Final-report_May2015_final-for-web.pdf",
    "e03": "https://united4efficiency.org/wp-content/uploads/2016/09/Product_Selection_and_Procurement_February-2016.pdf",
    "e04": "https://www.iiec.org/news/649-asean-regional-lighting-market-assessment",
    "aemo_wdr": "https://www.aemo.com.au/consultations/current-and-closed-consultations/wdr-baseline-methodology-consultation-enelx-proposals",
}

NAV = [
    ("Home", "/"),
    ("Experience", "/experience/"),
    ("Publications", "/publications/"),
    ("Education", "/education/"),
    ("FAQ", "/faq/"),
]

FAQS = [
    (
        "What areas of energy markets, modelling and programme delivery does Win specialise in?",
        "Win specialises in Australian National Electricity Market (NEM) and New Zealand electricity markets, PLEXOS capacity expansion and granular dispatch modelling, Projected Assessment of System Adequacy (PASA) systems testing, Virtual Power Plant (VPP) and demand response commercial operations, regulatory baseline reform, and ASEAN and Pacific clean energy programme delivery.",
    ),
    (
        "What modelling, data and portfolio-tracking tools does Win use?",
        "His technical toolkit covers PLEXOS, Python (NemPy and OpenISP), GAMS, SQL (PostgreSQL), R, Excel and VBA, NEMSight, High Performance Computing (HPC), AEMO Market Management System (MMS) and Integrated System Plan (ISP) datasets, Salesforce E-CRM, Jira, Confluence, WindPRO, WAsP and GIS.",
    ),
    (
        "What international development and regional energy experience does Win bring?",
        "Based at the International Institute for Energy Conservation (IIEC) Asia-Pacific headquarters in Bangkok from April 2014 to September 2016, Win personally delivered regional energy-efficiency programmes across eight ASEAN countries (Cambodia, Indonesia, Lao PDR, Myanmar, Malaysia, the Philippines, Singapore and Viet Nam) alongside Pacific island initiatives. He contributed to project and funding proposals, managed technical-study budgets, managed more than eight local consultants across projects, approved technical deliverables, recommended payments, developed working partnerships with teams at the Electricity Generating Authority of Thailand (EGAT), and served as a UNEP delegate at United Nations regional forums.",
    ),
    (
        "Where is Win based and what roles or locations is he open to?",
        "Win is based in Melbourne, Victoria, Australia. Fluent in English and native in Thai, he is open to senior-mid electricity market modelling, energy advisory, technical programme management and regional energy transition leadership roles across Australia and Bangkok, Thailand.",
    ),
    (
        "How can recruiters, hiring panels or research collaborators contact Win?",
        "Email poomphan.win@gmail.com directly or connect on LinkedIn at linkedin.com/in/poomphan-win-chan-989162135.",
    ),
]


def json_ld_script(obj) -> str:
    return '<script type="application/ld+json">\n' + json.dumps(obj, indent=2, ensure_ascii=False) + "\n</script>"


def person_schema(base_url: str, *, include_context: bool = True) -> dict:
    obj = {}
    if include_context:
        obj["@context"] = "https://schema.org"
    obj.update({
        "@type": "Person",
        "@id": f"{base_url}/#person",
        "name": "Poomphan (Win) Chanvittayanuchit",
        "alternateName": ["Win Chanvittayanuchit", "Poomphan Chanvittayanuchit", "Win Chan"],
        "honorificSuffix": "PhD",
        "jobTitle": "Energy Market Modelling Specialist and Clean Energy Programme Leader",
        "description": (
            "Engineering-trained energy specialist, electricity market modeller and clean energy programme leader "
            "with a PhD in Climate and Energy and over ten years of research, international consulting and "
            "commercial energy experience across Australia, New Zealand, Southeast Asia and the Pacific."
        ),
        "url": f"{base_url}/",
        "image": f"{base_url}/assets/img/uncc-bangkok-unep-delegate-panel.jpg",
        "email": f"mailto:{EMAIL}",
        "identifier": {
            "@type": "PropertyValue",
            "propertyID": "ORCID",
            "value": ORCID_ID,
            "url": ORCID_URL,
        },
        "sameAs": [
            LINKEDIN,
            ORCID_URL,
            UNIMELB_SGEAS,
            UNIMELB_MCF,
            URLS["e01"],
            URLS["e03"],
            URLS["aemo_wdr"],
        ],
        "homeLocation": {
            "@type": "Place",
            "name": "Melbourne, Victoria, Australia",
        },
        "knowsLanguage": ["English", "Thai"],
        "knowsAbout": [
            "National Electricity Market (NEM)",
            "PLEXOS Energy Market Modelling",
            "Capacity Expansion and Granular Dispatch Modelling",
            "Projected Assessment of System Adequacy (PASA)",
            "Virtual Power Plants (VPP)",
            "Demand Response and Distributed Energy Resources (DER)",
            "Frequency Control Ancillary Services (FCAS)",
            "Wholesale Demand Response Mechanism (WDRM)",
            "ASEAN and Pacific Clean Energy Policy",
            "International Development Programme Management",
        ],
        "alumniOf": [
            {"@type": "CollegeOrUniversity", "name": "University of Melbourne"},
            {"@type": "CollegeOrUniversity", "name": "University of Dundee"},
            {"@type": "CollegeOrUniversity", "name": "Kasetsart University"},
        ],
        "hasCredential": [
            {
                "@type": "EducationalOccupationalCredential",
                "name": "PhD in Science (Climate and Energy)",
                "recognizedBy": {"@type": "CollegeOrUniversity", "name": "University of Melbourne"},
            },
            {
                "@type": "EducationalOccupationalCredential",
                "name": "MSc Renewable Energy and Environmental Modelling (Distinction)",
                "recognizedBy": {"@type": "CollegeOrUniversity", "name": "University of Dundee"},
            },
            {
                "@type": "EducationalOccupationalCredential",
                "name": "BEng Industrial Engineering",
                "recognizedBy": {"@type": "CollegeOrUniversity", "name": "Kasetsart University"},
            },
            {
                "@type": "EducationalOccupationalCredential",
                "name": "Certified Skilled Engineer",
                "recognizedBy": {"@type": "Organization", "name": "Engineers Australia"},
            },
        ],
    })
    return obj


def person_ref(base_url: str) -> dict:
    return {
        "@type": "Person",
        "@id": f"{base_url}/#person",
        "name": "Poomphan (Win) Chanvittayanuchit",
        "url": f"{base_url}/",
    }


def breadcrumb_schema(base_url: str, page_name: str, page_path: str) -> dict:
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{base_url}/"},
            {"@type": "ListItem", "position": 2, "name": page_name, "item": f"{base_url}{page_path}"},
        ],
    }


def faq_schema() -> dict:
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": a},
            }
            for q, a in FAQS
        ],
    }


def render_page(
    *,
    base_url: str,
    rel_root: str,
    path: str,
    md_twin_href: str,
    title: str,
    description: str,
    schemas: list,
    active_nav: str,
    body_html: str,
) -> str:
    canonical = f"{base_url}{path}"
    og_img = f"{base_url}/assets/img/uncc-bangkok-unep-delegate-panel.jpg"

    nav_items = []
    for label, href in NAV:
        rel_href = f"{rel_root}{href.lstrip('/')}" if href != "/" else (rel_root or "./")
        aria = ' aria-current="page"' if href == active_nav else ""
        nav_items.append(f'<li><a href="{rel_href}"{aria}>{html.escape(label)}</a></li>')

    schemas_html = "\n  ".join(json_ld_script(s) for s in schemas)

    return f"""<!DOCTYPE html>
<html lang="en-AU">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)}</title>
  <meta name="description" content="{html.escape(description)}">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <link rel="canonical" href="{html.escape(canonical)}">
  <link rel="alternate" type="text/markdown" href="{html.escape(md_twin_href)}">
  <link rel="icon" type="image/png" href="{rel_root}assets/img/pw-monogram.png">
  <meta property="og:type" content="profile">
  <meta property="og:site_name" content="{html.escape(PERSON_NAME)}">
  <meta property="og:title" content="{html.escape(title)}">
  <meta property="og:description" content="{html.escape(description)}">
  <meta property="og:url" content="{html.escape(canonical)}">
  <meta property="og:image" content="{html.escape(og_img)}">
  <meta property="og:locale" content="en_AU">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{html.escape(title)}">
  <meta name="twitter:description" content="{html.escape(description)}">
  <meta name="twitter:image" content="{html.escape(og_img)}">
  <link rel="stylesheet" href="{rel_root}assets/css/style.css">
  <!-- Google Analytics (existing GA4 property preserved) -->
  <script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script>
  <script>
    window.dataLayer = window.dataLayer || [];
    function gtag(){{dataLayer.push(arguments);}}
    gtag('js', new Date());
    gtag('config', '{GA_ID}');
  </script>
  {schemas_html}
</head>
<body>
  <a class="skip-link" href="#main-content">Skip to main content</a>
  <header class="site-header">
    <div class="wrap header-inner">
      <a class="brand" href="{rel_root or './'}">
        <img src="{rel_root}assets/img/pw-monogram.png" alt="PW monogram" width="30" height="24">
        <span>{html.escape(PERSON_NAME)}</span>
      </a>
      <nav aria-label="Primary navigation">
        <ul class="site-nav">
          {''.join(nav_items)}
        </ul>
      </nav>
    </div>
  </header>

  <main id="main-content" class="wrap">
{body_html}
  </main>

  <footer class="site-footer">
    <div class="wrap footer-inner">
      <div>
        <strong>{html.escape(PERSON_NAME)}</strong><br>
        Melbourne, VIC, Australia | English (Fluent), Thai (Native) | Available for Australia and Bangkok roles
      </div>
      <div class="footer-links">
        <a href="mailto:{EMAIL}">{EMAIL}</a>
        <a href="{LINKEDIN}" rel="me noopener noreferrer" target="_blank">LinkedIn</a>
        <a href="{ORCID_URL}" rel="me noopener noreferrer" target="_blank">ORCID</a>
        <a href="{rel_root}llms.txt">llms.txt</a>
        <a href="{html.escape(md_twin_href)}">Markdown twin</a>
      </div>
    </div>
  </footer>
</body>
</html>
"""


def build_all(base_url: str):
    base_url = base_url.rstrip("/")
    base_path = urlparse(base_url).path.rstrip("/")

    # 1. HOME PAGE (/)
    home_body = f"""    <section class="hero" aria-labelledby="hero-title">
      <div>
        <h1 id="hero-title">{html.escape(PERSON_NAME)}</h1>
        <p class="hero-sub">Electricity Market Modelling Specialist, Energy Systems Advisor and Clean Energy Programme Leader</p>
        <div class="hero-lead">
          <p style="margin:0;">Engineering-trained energy specialist with a PhD in Climate and Energy and more than ten years of broad research, international consulting and commercial energy experience across Australia, New Zealand, Southeast Asia and the Pacific. Connects PLEXOS, Python, SQL and R market modelling with live Virtual Power Plant operations, regulatory reform and international development programme governance.</p>
        </div>
        <div class="hero-actions">
          <a class="btn btn-primary" href="mailto:{EMAIL}">Email {EMAIL}</a>
          <a class="btn btn-secondary" href="{LINKEDIN}" rel="me noopener noreferrer" target="_blank">View LinkedIn profile</a>
          <a class="btn btn-secondary" href="experience/">Read full career record</a>
        </div>
      </div>
      <figure class="hero-figure">
        <img src="assets/img/uncc-bangkok-unep-delegate-panel.jpg" alt="Poomphan Win Chanvittayanuchit participating as a UNEP delegate at the United Nations Conference Centre in Bangkok" width="800" height="450">
        <figcaption>Participating as a UNEP delegate at a United Nations regional energy-efficiency forum at the United Nations Conference Centre, Bangkok.</figcaption>
      </figure>
    </section>

    <div class="proof-strip" aria-label="Selected verified career milestones">
      <div class="proof-item">
        <div class="proof-val">50 MW to &gt;300 MW</div>
        <div class="proof-label">Helped expand active demand response and DER portfolio at Enel X ANZ, supporting approximately A$11 million in recurring annual revenue.</div>
      </div>
      <div class="proof-item">
        <div class="proof-val">8 ASEAN Countries + Pacific</div>
        <div class="proof-label">Personally delivered IIEC regional clean-energy programmes from Bangkok while managing more than eight local consultants across projects.</div>
      </div>
      <div class="proof-item">
        <div class="proof-val">PhD | PLEXOS, Python, PASA</div>
        <div class="proof-label">Integrated AEMO ISP capacity expansion, granular dispatch modelling and PASA systems testing for high-renewables NEM reliability.</div>
      </div>
    </div>

    <section aria-labelledby="cap-heading">
      <h2 id="cap-heading">Core capabilities</h2>
      <div class="cap-grid">
        <div class="cap-block">
          <h3>Electricity market modelling and system reliability</h3>
          <p>Builds and reviews long-term capacity expansion, five-minute dispatch and Projected Assessment of System Adequacy (PASA) models in PLEXOS, Python (NemPy and OpenISP), GAMS, SQL and R using AEMO Integrated System Plan (ISP) and Market Management System (MMS) datasets.</p>
        </div>
        <div class="cap-block">
          <h3>Commercial VPP operations and regulatory reform</h3>
          <p>Managed market-facing Virtual Power Plant (VPP) and demand response portfolios across Australia's National Electricity Market (NEM) and New Zealand. Led analysts in a large-scale Wholesale Demand Response Mechanism (WDRM) baseline methodology study producing quantitative evidence that informed Wholesale Demand Response reform.</p>
        </div>
        <div class="cap-block">
          <h3>International development and programme governance</h3>
          <p>Contributed to project and funding proposals, developed Terms of Reference (TOR), scopes of work, timelines and budget requirements, managed technical-study budgets, evaluated local consultants, participated in contract drafting, approved technical deliverables and recommended payments across ASEAN and the Pacific.</p>
        </div>
        <div class="cap-block">
          <h3>Utility coordination, data governance and mentoring</h3>
          <p>Engaged directly with AEMO, Distribution Network Service Providers (DNSPs), Metering Data Providers (MDPs) and teams at the Electricity Generating Authority of Thailand (EGAT), conducted site eligibility and suitability assessments including data centres, built automated Python, SQL (PostgreSQL) and R workflows, and mentored analysts.</p>
        </div>
      </div>
    </section>

    <section aria-labelledby="ev-heading">
      <h2 id="ev-heading">Verified public evidence</h2>
      <ul class="evidence-list">
        <li>
          <span class="ev-tag">UNEP U4E | Feb 2016</span>
          <div class="ev-body">
            <a href="{URLS['e01']}" rel="noopener noreferrer" target="_blank">Efficient Lighting Market Baselines and Assessment</a>
            <p>Acknowledged technical contributor (page 3 acknowledgement, IIEC). Public technical guidance for national lighting market baselines.</p>
          </div>
        </li>
        <li>
          <span class="ev-tag">UNEP U4E | Feb 2016</span>
          <div class="ev-body">
            <a href="{URLS['e03']}" rel="noopener noreferrer" target="_blank">Product Selection and Procurement for Lamp Performance Testing</a>
            <p>Acknowledged technical contributor (page 3 acknowledgement, IIEC). Technical and procurement inputs for lamp performance testing.</p>
          </div>
        </li>
        <li>
          <span class="ev-tag">AEMO Consultation</span>
          <div class="ev-body">
            <a href="{URLS['aemo_wdr']}" rel="noopener noreferrer" target="_blank">Wholesale Demand Response Baseline Methodology Consultation (Enel X Proposals)</a>
            <p>Led analysts in the quantitative baseline methodology study contributing technical evidence to AEMO consultations informing Wholesale Demand Response reform.</p>
          </div>
        </li>
        <li>
          <span class="ev-tag">IIEC / UNEP | 2015–2016</span>
          <div class="ev-body">
            <a href="{URLS['e02']}" rel="noopener noreferrer" target="_blank">Southeast Asia Lamp Sampling Report</a> and <a href="{URLS['e04']}" rel="noopener noreferrer" target="_blank">ASEAN Regional Lighting Market Assessment (ASEAN SHINE / PAMA)</a>
            <p>Supported IIEC's UNEP-commissioned regional deliverables covering lamp sampling across six Southeast Asian countries and Policy Assessment Model for ASEAN (PAMA) forecasting to 2030.</p>
          </div>
        </li>
      </ul>
      <p style="margin-top:1rem;"><a href="publications/">View complete publications and attribution register</a></p>
    </section>

    <section aria-labelledby="forums-heading">
      <h2 id="forums-heading">Regional representation</h2>
      <div class="gallery-pair">
        <figure class="photo-card">
          <img src="assets/img/asean-energy-efficiency-delegates-bangkok.jpg" alt="ASEAN member state delegates and regional energy efficiency partners gathered with ASEAN flags in Bangkok" width="1280" height="720" loading="lazy">
          <figcaption>Participating as a UNEP delegate alongside ASEAN member state representatives and Australian Government partners at a regional lighting efficiency forum in Bangkok.</figcaption>
        </figure>
        <figure class="photo-card">
          <img src="assets/img/uncc-bangkok-unep-delegate-panel.jpg" alt="Poomphan Win Chanvittayanuchit speaking at a microphone during a United Nations regional energy workshop in Bangkok" width="800" height="450" loading="lazy">
          <figcaption>Presenting and participating in technical discussions at the United Nations Conference Centre, Bangkok, engaging government agencies and development partners across Asia and the Pacific.</figcaption>
        </figure>
      </div>
    </section>

    <section aria-labelledby="faq-home-heading">
      <h2 id="faq-home-heading">Common questions</h2>
      <div class="faq-list">
        {"".join(f'<div class="faq-item"><h3>{html.escape(q)}</h3><p>{html.escape(a)}</p></div>' for q, a in FAQS[:3])}
      </div>
      <p style="margin-top:1rem;"><a href="faq/">Read all frequently asked questions and availability details</a></p>
    </section>"""

    home_html = render_page(
        base_url=base_url,
        rel_root="",
        path="/",
        md_twin_href=f"{base_path}/index.md",
        title="Poomphan (Win) Chanvittayanuchit, PhD | Energy Markets",
        description=(
            "Poomphan (Win) Chanvittayanuchit, PhD: electricity market modeller (PLEXOS, NEM, PASA) and clean energy "
            "programme leader across Australia, ASEAN and the Pacific."
        ),
        schemas=[
            {
                "@context": "https://schema.org",
                "@type": "WebSite",
                "name": PERSON_NAME,
                "url": f"{base_url}/",
                "inLanguage": "en-AU",
            },
            {
                "@context": "https://schema.org",
                "@type": "ProfilePage",
                "name": PERSON_NAME,
                "url": f"{base_url}/",
                "dateCreated": DATE_CREATED_ISO,
                "dateModified": LASTMOD_ISO,
                "mainEntity": person_schema(base_url, include_context=False),
            },
            faq_schema(),
        ],
        active_nav="/",
        body_html=home_body,
    )

    home_md = f"""# {PERSON_NAME}

> Electricity Market Modelling Specialist, Energy Systems Advisor and Clean Energy Programme Leader across Australia, New Zealand, Southeast Asia and the Pacific.

Melbourne, VIC, Australia | Email: {EMAIL} | LinkedIn: {LINKEDIN} | ORCID: {ORCID_URL} | English (Fluent), Thai (Native)

## Summary

Engineering-trained energy specialist with a PhD in Climate and Energy and more than ten years of broad research, international consulting and commercial energy experience across Australia, New Zealand, Southeast Asia and the Pacific. Connects PLEXOS, Python, SQL and R market modelling with live Virtual Power Plant operations, regulatory reform and international development programme governance.

## Selected Verified Milestones

- **50 MW to >300 MW active portfolio:** Helped expand active demand response and Distributed Energy Resources (DER) capacity at Enel X ANZ across the Australian NEM and New Zealand, supporting approximately A$11 million in recurring annual revenue.
- **8 ASEAN countries and Pacific island initiatives:** Personally delivered IIEC regional clean-energy programmes from Bangkok (Cambodia, Indonesia, Lao PDR, Myanmar, Malaysia, the Philippines, Singapore and Viet Nam) while managing more than eight local consultants across projects.
- **PhD, PLEXOS, Python and PASA:** Integrated AEMO Integrated System Plan (ISP) capacity expansion, granular dispatch modelling and Projected Assessment of System Adequacy (PASA) systems testing for high-renewables NEM reliability.

## Core Capabilities

- **Electricity market modelling and system reliability:** Long-term capacity expansion, five-minute dispatch and PASA systems testing in PLEXOS, Python (NemPy and OpenISP), GAMS, SQL and R using AEMO ISP and MMS datasets.
- **Commercial VPP operations and regulatory reform:** Market-facing VPP and demand response portfolios across the NEM and New Zealand; led analysts in a large-scale Wholesale Demand Response Mechanism (WDRM) baseline methodology study informing Wholesale Demand Response reform.
- **International development and programme governance:** Project and funding proposal contributions, Terms of Reference (TOR), scopes of work, technical-study budgets, local consultant evaluation, contract drafting participation, deliverable approvals, payment recommendations, UNEP delegation and development partner reporting.
- **Utility coordination, data governance and mentoring:** Direct engagement with AEMO, DNSPs, MDPs and EGAT teams; site eligibility and suitability assessments including data centres; automated Python, SQL (PostgreSQL) and R workflows; analyst mentoring.

## Verified Public Evidence

- [Efficient Lighting Market Baselines and Assessment (UNEP U4E, Feb 2016)]({URLS['e01']}): Acknowledged technical contributor (page 3 acknowledgement, IIEC).
- [Product Selection and Procurement for Lamp Performance Testing (UNEP U4E, Feb 2016)]({URLS['e03']}): Acknowledged technical contributor (page 3 acknowledgement, IIEC).
- [AEMO WDR Baseline Methodology Consultation (Enel X Proposals)]({URLS['aemo_wdr']}): Led quantitative analysis contributing technical evidence informing Wholesale Demand Response reform.
- [Southeast Asia Lamp Sampling Report (IIEC/UNEP, May 2015)]({URLS['e02']}): Supported IIEC's UNEP-commissioned six-country deliverable.
- [ASEAN Regional Lighting Market Assessment / PAMA (IIEC/UNEP)]({URLS['e04']}): Contributed to ASEAN SHINE institutional lighting market assessment and 2030 forecasting.

## Pages

- [Full Career Experience]({base_url}/experience/index.md)
- [Publications and Attribution Register]({base_url}/publications/index.md)
- [Education, Credentials and Languages]({base_url}/education/index.md)
- [Frequently Asked Questions and Availability]({base_url}/faq/index.md)
"""

    # 2. EXPERIENCE PAGE (/experience/)
    exp_body = """    <div class="breadcrumb"><a href="../">Home</a> / Experience</div>
    <h1>Professional experience</h1>
    <p class="page-intro">Chronological career record aligned strictly with verified employment dates, roles and scope across Australia, New Zealand, Southeast Asia, the Pacific and Europe.</p>

    <section aria-label="Employment history">
      <article class="role">
        <div class="role-head">
          <h3>VPP Program Manager</h3>
          <span class="role-meta">November 2023 – August 2026 | Melbourne, VIC, Australia</span>
        </div>
        <div class="role-org">Enel X ANZ</div>
        <ul class="clean-list">
          <li>Managed market-facing operational and commercial performance for Virtual Power Plant (VPP) and Distributed Energy Resources (DER) portfolios across Australia's National Electricity Market (NEM) and New Zealand, helping expand active demand response and DER capacity from 50 MW to more than 300 MW and supporting approximately A$11 million in recurring annual revenue.</li>
          <li>Led analysts in a large-scale Wholesale Demand Response Mechanism (WDRM) baseline methodology study, evaluating alternative analytical approaches and producing quantitative evidence for Australian Energy Market Operator (AEMO) consultations that informed Wholesale Demand Response reform.</li>
          <li>Contributed to Firming Capacity programme development and implementation across Sales, Engineering, Product, Business Analytics and Operations, engaging directly with AEMO, Distribution Network Service Providers (DNSPs) and Metering Data Providers (MDPs), conducting site eligibility and suitability assessments including data centres, and coordinating registration and operational readiness alongside customer Power Purchase Agreement (PPA) design inputs involving the New South Wales Long-Term Energy Service Agreement (LTESA) framework.</li>
          <li>Supervised and mentored two analysts building Python, SQL (PostgreSQL) and R forecasting, validation and decision-support workflows over AEMO Market Management System (MMS) and interval metering data, and improved settlement calculations and Finance reconciliation using Salesforce E-CRM extracts.</li>
          <li>Helped migrate automated Frequency Control Ancillary Services (FCAS) offer capability from a legacy system to Enel X's proprietary platform with global Product teams, developers, Engineering and operational users, tracking requirements, user acceptance testing and documentation in Jira and Confluence.</li>
        </ul>
      </article>

      <article class="role">
        <div class="role-head">
          <h3>Energy Researcher</h3>
          <span class="role-meta">July 2022 – November 2023 | Melbourne, VIC, Australia</span>
        </div>
        <div class="role-org">University of Melbourne</div>
        <ul class="clean-list">
          <li>Integrated long-term capacity expansion scenarios with granular dispatch modelling and Projected Assessment of System Adequacy (PASA) systems testing in PLEXOS, GAMS and Python (NemPy and OpenISP) using AEMO Integrated System Plan (ISP) assumptions.</li>
          <li>Evaluated generation investment, energy storage, demand flexibility and transmission constraints across high-renewables NEM scenarios to quantify power system reliability and affordability impacts under a Faculty of Science research grant.</li>
        </ul>
      </article>

      <article class="role">
        <div class="role-head">
          <h3>Research Assistant, Energy Transition Hub</h3>
          <span class="role-meta">January 2018 – January 2019 | Melbourne, VIC, Australia</span>
        </div>
        <div class="role-org">University of Melbourne</div>
        <ul class="clean-list">
          <li>Conducted Distributed Energy Resources (DER) research for the Energy Transition Hub, a joint University of Melbourne and Australian National University (ANU) initiative.</li>
          <li>Organised and moderated energy-sector seminars with the Climate and Energy College and facilitated an Australia and European Union knowledge-sharing programme across research, policy and industry stakeholders.</li>
        </ul>
      </article>

      <article class="role">
        <div class="role-head">
          <h3>Energy Specialist</h3>
          <span class="role-meta">April 2014 – September 2016 | Bangkok, Thailand</span>
        </div>
        <div class="role-org">International Institute for Energy Conservation (IIEC)</div>
        <ul class="clean-list">
          <li>Delivered regional energy-efficiency and market-transformation programmes from IIEC's Asia-Pacific headquarters in Bangkok, personally working across eight ASEAN countries (Cambodia, Indonesia, Lao PDR, Myanmar, Malaysia, the Philippines, Singapore and Viet Nam) alongside Pacific island country initiatives.</li>
          <li>Contributed to drafting project and funding proposals supporting resource mobilisation, developed Terms of Reference (TOR), scopes of work, implementation timelines and budget requirements, and built an Excel and VBA techno-economic assessment tool.</li>
          <li>Managed technical-study budgets and expenditure covering local consultant engagements, travel and study activities, while managing more than eight local consultants across projects during IIEC tenure, evaluating consultants, participating in drafting consultant contracts, approving technical deliverables and recommending payments.</li>
          <li>Served as a UNEP delegate at United Nations regional forums, developed working partnerships with teams at the Electricity Generating Authority of Thailand (EGAT) and national ministries, prepared development partner project reports and deliverable updates (with UNEP, the World Bank, Deutsche Gesellschaft für Internationale Zusammenarbeit (GIZ) and the Australian Government), and facilitated a Pacific workshop in Australia with industry experts and Australian Government representatives.</li>
        </ul>
      </article>

      <article class="role">
        <div class="role-head">
          <h3>Energy Storage Intern and Wind Analyst Intern</h3>
          <span class="role-meta">April 2013 – December 2013 | United Kingdom and Italy</span>
        </div>
        <div class="role-org">Johnson Matthey Battery Systems (UK) and Entropya (Italy)</div>
        <ul class="clean-list">
          <li>Researched lithium-ion battery markets and renewable-energy technology suitability at Johnson Matthey Battery Systems, contributing to regional demonstration-site concepts.</li>
          <li>Analysed meteorological mast datasets at Entropya using WindPRO, WAsP and Geographic Information Systems (GIS) to model terrain and wind conditions, estimate energy yield and assess turbine layouts for customer reports and research.</li>
        </ul>
      </article>

      <article class="role">
        <div class="role-head">
          <h3>Process Engineer</h3>
          <span class="role-meta">April 2009 – September 2011 | Thailand</span>
        </div>
        <div class="role-org">EssilorLuxottica Manufacturing</div>
        <ul class="clean-list">
          <li>Led Lean and Kaizen continuous-improvement projects in high-volume manufacturing, coordinating engineering design, external vendors and cross-functional teams to improve safety, ergonomics and productivity.</li>
          <li>Worked with external contractors to deliver the award-winning Rack Lifter (subsequently shared as global best practice) and Online Lab Result projects, alongside early-career exposure to SCADA monitoring and PLC configuration.</li>
        </ul>
      </article>
    </section>"""

    exp_html = render_page(
        base_url=base_url,
        rel_root="../",
        path="/experience/",
        md_twin_href=f"{base_path}/experience/index.md",
        title="Experience | Poomphan (Win) Chanvittayanuchit, PhD",
        description=(
            "Career history of Poomphan (Win) Chanvittayanuchit, PhD across Enel X ANZ, University of Melbourne, "
            "IIEC Bangkok, Johnson Matthey, Entropya and EssilorLuxottica."
        ),
        schemas=[
            {
                "@context": "https://schema.org",
                "@type": "WebPage",
                "name": "Professional Experience | Poomphan (Win) Chanvittayanuchit, PhD",
                "url": f"{base_url}/experience/",
                "dateCreated": DATE_CREATED_ISO,
                "dateModified": LASTMOD_ISO,
                "about": person_ref(base_url),
            },
            breadcrumb_schema(base_url, "Experience", "/experience/"),
        ],
        active_nav="/experience/",
        body_html=exp_body,
    )

    exp_md = """# Professional Experience — Poomphan (Win) Chanvittayanuchit, PhD

## VPP Program Manager | Enel X ANZ
*Melbourne, VIC, Australia | November 2023 – August 2026*

- Managed market-facing operational and commercial performance for Virtual Power Plant (VPP) and Distributed Energy Resources (DER) portfolios across Australia's National Electricity Market (NEM) and New Zealand, helping expand active demand response and DER capacity from 50 MW to more than 300 MW and supporting approximately A$11 million in recurring annual revenue.
- Led analysts in a large-scale Wholesale Demand Response Mechanism (WDRM) baseline methodology study, evaluating alternative analytical approaches and producing quantitative evidence for Australian Energy Market Operator (AEMO) consultations that informed Wholesale Demand Response reform.
- Contributed to Firming Capacity programme development and implementation across Sales, Engineering, Product, Business Analytics and Operations, engaging directly with AEMO, Distribution Network Service Providers (DNSPs) and Metering Data Providers (MDPs), conducting site eligibility and suitability assessments including data centres, and coordinating registration and operational readiness alongside customer Power Purchase Agreement (PPA) design inputs involving the New South Wales Long-Term Energy Service Agreement (LTESA) framework.
- Supervised and mentored two analysts building Python, SQL (PostgreSQL) and R forecasting, validation and decision-support workflows over AEMO Market Management System (MMS) and interval metering data, and improved settlement calculations and Finance reconciliation using Salesforce E-CRM extracts.
- Helped migrate automated Frequency Control Ancillary Services (FCAS) offer capability from a legacy system to Enel X's proprietary platform with global Product teams, developers, Engineering and operational users, tracking requirements, user acceptance testing and documentation in Jira and Confluence.

## Energy Researcher | University of Melbourne
*Melbourne, VIC, Australia | July 2022 – November 2023*

- Integrated long-term capacity expansion scenarios with granular dispatch modelling and Projected Assessment of System Adequacy (PASA) systems testing in PLEXOS, GAMS and Python (NemPy and OpenISP) using AEMO Integrated System Plan (ISP) assumptions.
- Evaluated generation investment, energy storage, demand flexibility and transmission constraints across high-renewables NEM scenarios to quantify power system reliability and affordability impacts under a Faculty of Science research grant.

## Research Assistant, Energy Transition Hub | University of Melbourne
*Melbourne, VIC, Australia | January 2018 – January 2019*

- Conducted Distributed Energy Resources (DER) research for the Energy Transition Hub, a joint University of Melbourne and Australian National University (ANU) initiative.
- Organised and moderated energy-sector seminars with the Climate and Energy College and facilitated an Australia and European Union knowledge-sharing programme across research, policy and industry stakeholders.

## Energy Specialist | International Institute for Energy Conservation (IIEC)
*Bangkok, Thailand | April 2014 – September 2016*

- Delivered regional energy-efficiency and market-transformation programmes from IIEC's Asia-Pacific headquarters in Bangkok, personally working across eight ASEAN countries (Cambodia, Indonesia, Lao PDR, Myanmar, Malaysia, the Philippines, Singapore and Viet Nam) alongside Pacific island country initiatives.
- Contributed to drafting project and funding proposals supporting resource mobilisation, developed Terms of Reference (TOR), scopes of work, implementation timelines and budget requirements, and built an Excel and VBA techno-economic assessment tool.
- Managed technical-study budgets and expenditure covering local consultant engagements, travel and study activities, while managing more than eight local consultants across projects during IIEC tenure, evaluating consultants, participating in drafting consultant contracts, approving technical deliverables and recommending payments.
- Served as a UNEP delegate at United Nations regional forums, developed working partnerships with teams at the Electricity Generating Authority of Thailand (EGAT) and national ministries, prepared development partner project reports and deliverable updates (with UNEP, the World Bank, GIZ and the Australian Government), and facilitated a Pacific workshop in Australia with industry experts and Australian Government representatives.

## Energy Storage Intern and Wind Analyst Intern
*Johnson Matthey Battery Systems (United Kingdom) and Entropya (Italy) | April 2013 – December 2013*

- Researched lithium-ion battery markets and renewable-energy technology suitability at Johnson Matthey Battery Systems, contributing to regional demonstration-site concepts.
- Analysed meteorological mast datasets at Entropya using WindPRO, WAsP and Geographic Information Systems (GIS) to model terrain and wind conditions, estimate energy yield and assess turbine layouts for customer reports and research.

## Process Engineer | EssilorLuxottica Manufacturing
*Thailand | April 2009 – September 2011*

- Led Lean and Kaizen continuous-improvement projects in high-volume manufacturing, coordinating engineering design, external vendors and cross-functional teams to improve safety, ergonomics and productivity.
- Worked with external contractors to deliver the award-winning Rack Lifter (subsequently shared as global best practice) and Online Lab Result projects, alongside early-career exposure to SCADA monitoring and PLC configuration.
"""

    # 3. PUBLICATIONS & EVIDENCE PAGE (/publications/)
    pub_body = f"""    <div class="breadcrumb"><a href="../">Home</a> / Publications and Evidence</div>
    <h1>Publications, policy evidence and research</h1>
    <p class="page-intro">Publicly verifiable publications, regulatory consultations and doctoral research, distinguishing named technical acknowledgements from institutional deliverables supported.</p>

    <section aria-labelledby="ack-heading">
      <h2 id="ack-heading">Acknowledged technical contributor (UNEP United for Efficiency)</h2>
      <ul class="evidence-list">
        <li>
          <span class="ev-tag">February 2016</span>
          <div class="ev-body">
            <a href="{URLS['e01']}" rel="noopener noreferrer" target="_blank">Efficient Lighting Market Baselines and Assessment</a>
            <p>Published by UNEP United for Efficiency (U4E). Page 3 acknowledges Win Chan of IIEC as a technical contributor (not named author).</p>
          </div>
        </li>
        <li>
          <span class="ev-tag">February 2016</span>
          <div class="ev-body">
            <a href="{URLS['e03']}" rel="noopener noreferrer" target="_blank">Product Selection and Procurement for Lamp Performance Testing</a>
            <p>Published by UNEP United for Efficiency (U4E). Page 3 explicitly acknowledges Poomphan Chanvittayanuchit of IIEC as a technical contributor (not named author).</p>
          </div>
        </li>
      </ul>
    </section>

    <section aria-labelledby="inst-heading">
      <h2 id="inst-heading">Supported IIEC and UNEP institutional deliverables</h2>
      <ul class="evidence-list">
        <li>
          <span class="ev-tag">May 2015</span>
          <div class="ev-body">
            <a href="{URLS['e02']}" rel="noopener noreferrer" target="_blank">Southeast Asia Lamp Sampling Report</a>
            <p>IIEC institutional deliverable prepared for UNEP covering Cambodia, Indonesia, Lao PDR, the Philippines, Thailand and Viet Nam.</p>
          </div>
        </li>
        <li>
          <span class="ev-tag">2016</span>
          <div class="ev-body">
            <a href="{URLS['e04']}" rel="noopener noreferrer" target="_blank">ASEAN Regional Lighting Market Assessment and Policy Assessment Model for ASEAN (PAMA)</a>
            <p>UNEP-commissioned initiative under the ASEAN Standards Harmonization Initiative for Energy Efficiency (ASEAN SHINE) assessing all ASEAN member states and forecasting lighting stocks and shipments to 2030.</p>
          </div>
        </li>
        <li>
          <span class="ev-tag">2015</span>
          <div class="ev-body">
            <strong>Pacific Efficient Lighting Strategy (PELS)</strong>
            <p>UNEP and Pacific Community (SPC) regional initiative; supported working group, steering committee and regional technical workshop activities.</p>
          </div>
        </li>
      </ul>
    </section>

    <section aria-labelledby="reg-heading">
      <h2 id="reg-heading">Australian electricity market consultation and doctoral thesis</h2>
      <ul class="evidence-list">
        <li>
          <span class="ev-tag">AEMO Consultation</span>
          <div class="ev-body">
            <a href="{URLS['aemo_wdr']}" rel="noopener noreferrer" target="_blank">Wholesale Demand Response Baseline Methodology Consultation (Enel X Proposals)</a>
            <p>Led analysts in a large-scale Wholesale Demand Response Mechanism baseline methodology study producing quantitative evidence that informed Wholesale Demand Response reform.</p>
          </div>
        </li>
        <li>
          <span class="ev-tag">PhD Thesis | 2023</span>
          <div class="ev-body">
            <strong>Quantifying the Impact of Demand Response in the Australian National Electricity Market</strong>
            <p>PhD in Science (Climate and Energy), University of Melbourne. Investigated demand response and DER integration in Australian electricity market dispatch modelling, examining system reliability, wholesale prices and affordability under high renewable penetration.</p>
          </div>
        </li>
      </ul>
    </section>

    <section aria-labelledby="profiles-heading">
      <h2 id="profiles-heading">Academic and institutional profiles</h2>
      <ul class="evidence-list">
        <li>
          <span class="ev-tag">ORCID</span>
          <div class="ev-body">
            <a href="{ORCID_URL}" rel="me noopener noreferrer" target="_blank">ORCID: {ORCID_ID}</a>
            <p>Persistent researcher identifier linking academic outputs and affiliations.</p>
          </div>
        </li>
        <li>
          <span class="ev-tag">University of Melbourne</span>
          <div class="ev-body">
            <a href="{UNIMELB_SGEAS}" rel="noopener noreferrer" target="_blank">Renewable Energy Research Group (School of Geography, Earth and Atmospheric Sciences)</a> and <a href="{UNIMELB_MCF}" rel="noopener noreferrer" target="_blank">Melbourne Climate Futures (MCF) Academy</a>
            <p>University of Melbourne institutional research profiles.</p>
          </div>
        </li>
      </ul>
    </section>"""

    pub_html = render_page(
        base_url=base_url,
        rel_root="../",
        path="/publications/",
        md_twin_href=f"{base_path}/publications/index.md",
        title="Publications & Evidence | Win Chanvittayanuchit, PhD",
        description=(
            "Public UNEP U4E acknowledgements, IIEC/UNEP ASEAN lighting deliverables, AEMO Wholesale Demand "
            "Response consultation evidence and University of Melbourne PhD thesis."
        ),
        schemas=[
            {
                "@context": "https://schema.org",
                "@type": "CollectionPage",
                "name": "Publications, Policy Evidence and Research | Poomphan (Win) Chanvittayanuchit, PhD",
                "url": f"{base_url}/publications/",
                "dateCreated": DATE_CREATED_ISO,
                "dateModified": LASTMOD_ISO,
                "about": person_ref(base_url),
            },
            breadcrumb_schema(base_url, "Publications", "/publications/"),
        ],
        active_nav="/publications/",
        body_html=pub_body,
    )

    pub_md = f"""# Publications, Policy Evidence and Research — Poomphan (Win) Chanvittayanuchit, PhD

## Acknowledged Technical Contributor (UNEP United for Efficiency)

- [Efficient Lighting Market Baselines and Assessment (Feb 2016)]({URLS['e01']}): UNEP U4E publication; page 3 acknowledges Win Chan of IIEC as a technical contributor (not named author).
- [Product Selection and Procurement for Lamp Performance Testing (Feb 2016)]({URLS['e03']}): UNEP U4E publication; page 3 explicitly acknowledges Poomphan Chanvittayanuchit of IIEC as a technical contributor (not named author).

## Supported IIEC and UNEP Institutional Deliverables

- [Southeast Asia Lamp Sampling Report (May 2015)]({URLS['e02']}): IIEC institutional deliverable prepared for UNEP covering Cambodia, Indonesia, Lao PDR, the Philippines, Thailand and Viet Nam.
- [ASEAN Regional Lighting Market Assessment and PAMA (2016)]({URLS['e04']}): UNEP-commissioned initiative under ASEAN SHINE assessing all ASEAN member states and forecasting lighting stocks and shipments to 2030.
- **Pacific Efficient Lighting Strategy (PELS) (2015):** UNEP and Pacific Community (SPC) regional initiative; supported working group, steering committee and regional technical workshop activities.

## Australian Electricity Market Consultation and Doctoral Thesis

- [AEMO WDR Baseline Methodology Consultation — Enel X Proposals]({URLS['aemo_wdr']}): Led analysts in a large-scale Wholesale Demand Response Mechanism baseline methodology study producing quantitative evidence that informed Wholesale Demand Response reform.
- **Quantifying the Impact of Demand Response in the Australian National Electricity Market (PhD Thesis, University of Melbourne, 2023):** Investigated demand response and DER integration in Australian electricity market dispatch modelling, examining system reliability, wholesale prices and affordability under high renewable penetration.

## Academic and Institutional Profiles

- [ORCID: {ORCID_ID}]({ORCID_URL})
- [University of Melbourne — Renewable Energy Research Group (SGEAS)]({UNIMELB_SGEAS})
- [Melbourne Climate Futures (MCF) Academy]({UNIMELB_MCF})
"""

    # 4. EDUCATION PAGE (/education/)
    edu_body = """    <div class="breadcrumb"><a href="../">Home</a> / Education and Credentials</div>
    <h1>Education, credentials and languages</h1>
    <p class="page-intro">Academic qualifications in climate and energy systems, renewable energy modelling and industrial engineering, paired with professional credentials and bilingual fluency.</p>

    <section aria-labelledby="deg-heading">
      <h2 id="deg-heading">Academic qualifications</h2>
      <article class="role">
        <div class="role-head">
          <h3>PhD in Science (Climate and Energy)</h3>
          <span class="role-meta">2017 – 2023 | Melbourne, Australia</span>
        </div>
        <div class="role-org">University of Melbourne</div>
        <p>Integrated demand response and Distributed Energy Resources (DER) into Australian National Electricity Market dispatch modelling to evaluate wholesale price volatility, system reliability and electricity affordability under high renewable penetration. Awarded the Australian Postgraduate Award Scholarship, a University of Melbourne Faculty of Science research grant, and the Albert Shimmins Grant (2023).</p>
      </article>

      <article class="role">
        <div class="role-head">
          <h3>MSc Renewable Energy and Environmental Modelling (with Distinction)</h3>
          <span class="role-meta">2012 – 2013 | Dundee, United Kingdom</span>
        </div>
        <div class="role-org">University of Dundee</div>
        <p>Dissertation examined the integration of energy storage into telecommunications base transceiver stations following an industry placement with Johnson Matthey Battery Systems.</p>
      </article>

      <article class="role">
        <div class="role-head">
          <h3>BEng Industrial Engineering</h3>
          <span class="role-meta">2005 – 2009 | Bangkok, Thailand</span>
        </div>
        <div class="role-org">Kasetsart University</div>
        <p>Undergraduate industrial engineering foundation covering systems optimisation, operational modelling and manufacturing process improvement.</p>
      </article>
    </section>

    <section aria-labelledby="cred-heading">
      <h2 id="cred-heading">Credentials, awards and languages</h2>
      <ul class="clean-list">
        <li><strong>Engineering credential:</strong> Certified Skilled Engineer, Engineers Australia</li>
        <li><strong>Industry recognition:</strong> Best Continuous Improvement Project of the Year (Best Kaizen) and Best Suggestion of the Year, EssilorLuxottica Manufacturing</li>
        <li><strong>Languages:</strong> English (Fluent), Thai (Native / Fluent)</li>
        <li><strong>Locations:</strong> Based in Melbourne, Victoria, Australia, and open to opportunities across Australia and Bangkok, Thailand</li>
      </ul>
    </section>"""

    edu_html = render_page(
        base_url=base_url,
        rel_root="../",
        path="/education/",
        md_twin_href=f"{base_path}/education/index.md",
        title="Education & Credentials | Win Chanvittayanuchit, PhD",
        description=(
            "Qualifications of Poomphan (Win) Chanvittayanuchit, PhD: University of Melbourne PhD, Dundee MSc "
            "(Distinction), Kasetsart BEng and Engineers Australia credential."
        ),
        schemas=[
            {
                "@context": "https://schema.org",
                "@type": "WebPage",
                "name": "Education and Credentials | Poomphan (Win) Chanvittayanuchit, PhD",
                "url": f"{base_url}/education/",
                "dateCreated": DATE_CREATED_ISO,
                "dateModified": LASTMOD_ISO,
                "about": person_ref(base_url),
            },
            breadcrumb_schema(base_url, "Education", "/education/"),
        ],
        active_nav="/education/",
        body_html=edu_body,
    )

    edu_md = """# Education, Credentials and Languages — Poomphan (Win) Chanvittayanuchit, PhD

## Academic Qualifications

- **PhD in Science (Climate and Energy)** | University of Melbourne, Australia (2017 – 2023): Integrated demand response and Distributed Energy Resources (DER) into Australian National Electricity Market dispatch modelling to evaluate wholesale price volatility, system reliability and affordability under high renewable penetration. Awarded the Australian Postgraduate Award Scholarship, a University of Melbourne Faculty of Science research grant, and the Albert Shimmins Grant (2023).
- **MSc Renewable Energy and Environmental Modelling (with Distinction)** | University of Dundee, United Kingdom (2012 – 2013): Dissertation examined the integration of energy storage into telecommunications base transceiver stations following an industry placement with Johnson Matthey Battery Systems.
- **BEng Industrial Engineering** | Kasetsart University, Thailand (2005 – 2009): Systems optimisation, operational modelling and industrial engineering foundation.

## Credentials, Awards and Languages

- **Engineering credential:** Certified Skilled Engineer, Engineers Australia
- **Industry awards:** Best Continuous Improvement Project of the Year (Best Kaizen) and Best Suggestion of the Year, EssilorLuxottica Manufacturing
- **Languages:** English (Fluent), Thai (Native / Fluent)
- **Locations:** Melbourne, Victoria, Australia; open to opportunities across Australia and Bangkok, Thailand
"""

    # 5. FAQ PAGE (/faq/)
    faq_body = f"""    <div class="breadcrumb"><a href="../">Home</a> / Frequently Asked Questions</div>
    <h1>Frequently asked questions and availability</h1>
    <p class="page-intro">Direct, factual answers covering technical capabilities, modelling platforms, regional programme scope, languages and contact details.</p>

    <section aria-label="Questions and answers">
      <div class="faq-list">
        {"".join(f'<div class="faq-item"><h3>{html.escape(q)}</h3><p>{html.escape(a)}</p></div>' for q, a in FAQS)}
      </div>
    </section>

    <section aria-labelledby="contact-direct">
      <h2 id="contact-direct">Direct contact</h2>
      <p>For senior-mid opportunities in electricity market modelling, energy advisory, technical programme management or regional energy transition leadership across Australia or Southeast Asia:</p>
      <div class="hero-actions">
        <a class="btn btn-primary" href="mailto:{EMAIL}">Email {EMAIL}</a>
        <a class="btn btn-secondary" href="{LINKEDIN}" rel="me noopener noreferrer" target="_blank">Connect on LinkedIn</a>
      </div>
    </section>"""

    faq_html = render_page(
        base_url=base_url,
        rel_root="../",
        path="/faq/",
        md_twin_href=f"{base_path}/faq/index.md",
        title="FAQ & Availability | Win Chanvittayanuchit, PhD",
        description=(
            "FAQs about Poomphan (Win) Chanvittayanuchit, PhD: NEM and PLEXOS modelling, ASEAN/Pacific programme "
            "delivery, English/Thai fluency, locations and contact."
        ),
        schemas=[
            faq_schema(),
            breadcrumb_schema(base_url, "FAQ", "/faq/"),
        ],
        active_nav="/faq/",
        body_html=faq_body,
    )

    faq_md = "# Frequently Asked Questions — Poomphan (Win) Chanvittayanuchit, PhD\n\n" + "\n\n".join(
        f"## {q}\n\n{a}" for q, a in FAQS
    ) + "\n"

    # Write all HTML and Markdown twins
    files = {
        "index.html": home_html,
        "index.md": home_md,
        "experience/index.html": exp_html,
        "experience/index.md": exp_md,
        "publications/index.html": pub_html,
        "publications/index.md": pub_md,
        "education/index.html": edu_html,
        "education/index.md": edu_md,
        "faq/index.html": faq_html,
        "faq/index.md": faq_md,
    }

    for rel_path, content in files.items():
        full = os.path.join(SITE_DIR, rel_path)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w", encoding="utf-8") as f:
            f.write(content)

    # /llms.txt (llms.txt v2 spec pointing cleanly to all Markdown twins)
    llms_txt = f"""# {PERSON_NAME}

> Electricity Market Modelling Specialist, Energy Systems Advisor and Clean Energy Programme Leader (PhD, University of Melbourne) working across Australia, New Zealand, Southeast Asia and the Pacific.

## Core Pages (Markdown Twins)

- [Overview and Core Capabilities]({base_url}/index.md): Entity profile, verified milestones, capabilities and public evidence links
- [Professional Experience]({base_url}/experience/index.md): Chronological employment record across Enel X ANZ, University of Melbourne, IIEC Bangkok, Johnson Matthey, Entropya and EssilorLuxottica
- [Publications and Attribution Register]({base_url}/publications/index.md): Publicly verifiable UNEP U4E technical acknowledgements, IIEC/UNEP ASEAN deliverables, AEMO consultation evidence and PhD thesis
- [Education, Credentials and Languages]({base_url}/education/index.md): PhD (Melbourne), MSc Distinction (Dundee), BEng (Kasetsart), Engineers Australia credential, English and Thai fluency
- [Frequently Asked Questions and Availability]({base_url}/faq/index.md): Direct Q&A on modelling platforms, regional scope, work locations and contact details

## Contact

- Email: {EMAIL}
- LinkedIn: {LINKEDIN}
- ORCID: {ORCID_URL}
- University of Melbourne (SGEAS): {UNIMELB_SGEAS}
- Melbourne Climate Futures Academy: {UNIMELB_MCF}
"""
    with open(os.path.join(SITE_DIR, "llms.txt"), "w", encoding="utf-8") as f:
        f.write(llms_txt)

    # /sitemap.xml
    page_paths = ["/", "/experience/", "/publications/", "/education/", "/faq/"]
    sitemap_entries = "\n".join(
        f"  <url>\n    <loc>{base_url}{p}</loc>\n    <lastmod>{LASTMOD}</lastmod>\n    <priority>{'1.0' if p == '/' else '0.8'}</priority>\n  </url>"
        for p in page_paths
    )
    sitemap_xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{sitemap_entries}
</urlset>
"""
    with open(os.path.join(SITE_DIR, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(sitemap_xml)

    # /robots.txt
    robots_txt = f"""User-agent: *
Allow: /

Sitemap: {base_url}/sitemap.xml
"""
    with open(os.path.join(SITE_DIR, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(robots_txt)

    # /_headers (Cloudflare Pages security & clean markdown headers)
    headers_txt = """/*
  X-Content-Type-Options: nosniff
  X-Frame-Options: DENY
  Referrer-Policy: strict-origin-when-cross-origin

/*.md
  Content-Type: text/markdown; charset=utf-8
  Cache-Control: public, max-age=3600

/llms.txt
  Content-Type: text/plain; charset=utf-8
  Cache-Control: public, max-age=3600

/assets/*
  Cache-Control: public, max-age=604800
"""
    with open(os.path.join(SITE_DIR, "_headers"), "w", encoding="utf-8") as f:
        f.write(headers_txt)

    # /README.md (deployment + Search Console + domain swap guide)
    readme_md = f"""# {PERSON_NAME} — Path B SEO + AEO/GEO Static Portfolio

Static, zero-framework portfolio site built for fast Core Web Vitals, technical SEO, and AI search discoverability (AEO/GEO), aligned 100% with the canonical `knowledge/` career records (`2026-12-09`).

## What Is Included
- **5 semantic HTML5 pages:** `/`, `/experience/`, `/publications/`, `/education/`, `/faq/`
- **5 matching Markdown twins:** `/index.md`, `/experience/index.md`, `/publications/index.md`, `/education/index.md`, `/faq/index.md` advertised via `<link rel="alternate" type="text/markdown">`
- **Structured data (JSON-LD in `<head>`):** `Person`, `ProfilePage`, `WebSite`, `CollectionPage`, `BreadcrumbList`, `FAQPage` — strictly matching visible copy (zero cloaking)
- **Machine-readable feeds:** `/llms.txt`, `/sitemap.xml`, `/robots.txt`, `/_headers`
- **Analytics preserved:** Existing GA4 measurement ID `{GA_ID}`
- **Verified real photos:** Original UNCC Bangkok UNEP delegate panel photo, ASEAN delegates photo, and PW monogram favicon in `assets/img/`

## Step 1: Set Your Final Live Domain (1 Command)
Before deploying, regenerate canonical URLs, `sitemap.xml`, `robots.txt`, `llms.txt`, and JSON-LD with your real URL (either your custom domain or Cloudflare/GitHub Pages subdomain):

```bash
python3 build_site.py --base-url https://YOUR-DOMAIN-HERE
```

## Step 2: Deploy Free in 2 Minutes
- **Cloudflare Pages (Recommended — supports `_headers` automatically):**
  1. Go to Cloudflare Dashboard → **Workers & Pages** → **Create** → **Pages** → **Upload assets** (or connect a GitHub repo).
  2. Drag and drop this `portfolio_site/` folder (excluding `build_site.py` if preferred, or deploy directly).
  3. Attach a custom personal brand domain (e.g. `poomphanwin.com` or `winchan.energy`) under **Custom domains**.
- **GitHub Pages (Alternative):**
  1. Push this folder to a GitHub repository (e.g. `username.github.io`) and enable **Settings → Pages → Deploy from branch**.

## Step 3: Post-Launch SEO & AEO/GEO Checklist
1. Verify your domain in **Google Search Console** and submit `https://YOUR-DOMAIN/sitemap.xml`.
2. Run **Google Rich Results Test** on `/` and `/faq/` to confirm valid `Person`, `ProfilePage`, `BreadcrumbList`, and `FAQPage` schemas.
3. Update the `Website` link on your LinkedIn profile and future CVs (and add a brief banner link on your legacy Google Site pointing visitors to the new domain).
4. After 4–8 weeks, review Google Search Console queries and refresh headings/FAQs for real impressions not yet answered clearly on the page.
"""
    with open(os.path.join(SITE_DIR, "README.md"), "w", encoding="utf-8") as f:
        f.write(readme_md)

    # /.nojekyll (prevents GitHub Pages Jekyll from altering .md twins or skipping files)
    with open(os.path.join(SITE_DIR, ".nojekyll"), "w", encoding="utf-8") as f:
        f.write("")

    print(f"Built site cleanly for base_url={base_url} ({len(files)} page/twin files + .nojekyll, llms.txt, sitemap.xml, robots.txt, _headers, README.md)")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-url", default="https://poomphanwin.com", help="Canonical base URL without trailing slash")
    args = parser.parse_args()
    build_all(args.base_url)
