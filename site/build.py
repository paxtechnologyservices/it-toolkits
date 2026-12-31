#!/usr/bin/env python3
"""Static site generator for toolkits.paxtechnologyservices.com (GitHub Pages main /docs)."""

import os
import shutil
from pathlib import Path
from datetime import date

ROOT = Path(__file__).resolve().parent.parent
STATIC = ROOT / "site" / "static"
DOCS = ROOT / "docs"
DOMAIN = "https://toolkits.paxtechnologyservices.com"
STORE = "https://paxtechservices.gumroad.com"
TODAY = "2026-12-18"

def gumroad(slug: str, campaign: str = "wave1") -> str:
    return f"{STORE}/l/{slug}?utm_source=toolkits-site&utm_medium=web&utm_campaign={campaign}"

def layout(title: str, description: str, path: str, body_html: str) -> str:
    canonical = f"{DOMAIN}{path}"
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title} | PTS IT Toolkits</title>
  <meta name="description" content="{description}">
  <link rel="canonical" href="{canonical}">
  <link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="/assets/css/site.css">
  <meta property="og:title" content="{title} | PTS IT Toolkits">
  <meta property="og:description" content="{description}">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="{DOMAIN}/assets/img/cover-wave1-complete-1280x720.png">
</head>
<body>
<header class="site-header">
  <div class="wrap bar">
    <a class="brand" href="/">
      <img src="/assets/img/pts-logo.png" alt="PTS logo">
      <span>PTS IT Toolkits</span>
    </a>
    <nav class="nav" aria-label="Primary">
      <a href="/it-rfp-template/">RFP Template</a>
      <a href="/it-sow-template/">SOW Template</a>
      <a href="/it-vendor-governance-toolkit/">Vendor QBR</a>
      <a href="/ai-vendor-due-diligence/">AI Due Diligence</a>
      <a href="/ai-readiness-assessment/">AI Readiness</a>
      <a href="/articles/weight-it-rfp-scorecard/">Articles</a>
      <a class="btn" href="{gumroad('it-vendor-procurement-suite', 'nav')}">Get the Suite</a>
    </nav>
  </div>
</header>
<main>
{body_html}
</main>
<footer class="site-footer">
  <div class="wrap row">
    <div>PTS (@paxtechservices)  |  Editable IT Governance, Procurement &amp; AI Due Diligence Toolkits</div>
    <div style="display:flex;gap:1.1rem;flex-wrap:wrap">
      <a href="https://paxtechnologyservices.com">Advisory Site</a>
      <a href="https://agents.paxtechnologyservices.com">Agent Security Notes</a>
      <a href="{STORE}">Gumroad Store</a>
      <a href="/sitemap.xml">Sitemap</a>
    </div>
  </div>
</footer>
</body>
</html>
"""

def home_page() -> str:
    return f"""
<section class="hero">
  <div class="wrap">
    <p class="kicker">PTS B2B IT Governance &amp; Procurement Toolkits</p>
    <h1>Working Excel, Word &amp; PowerPoint toolkits for IT leaders.</h1>
    <p class="lead">Built for CIOs, IT Directors, PMO Leads, and Procurement Managers who need consulting-grade scoring models, buyer-protective SOW clauses, QBR scorecards, and AI vendor due diligence files ready for Monday morning.</p>
    <div class="actions">
      <a class="btn" href="#wave-1-pricing">Explore Wave 1 Suite ($39 to $249)</a>
      <a class="btn btn-ghost" href="#free-checklists">Download Free Checklists ($0)</a>
    </div>
  </div>
</section>

<section class="section" id="free-checklists">
  <div class="wrap">
    <p class="kicker">Start Free ($0)</p>
    <h2>Free Practitioner Checklists</h2>
    <p>Test our practical approach before buying the full editable suite. Both PDFs are 2-page desk references built for immediate pre-signature reviews.</p>
    <div class="grid grid-2">
      <article class="card">
        <img class="cover" src="/assets/img/cover-free-sow-checklist-1280x720.png" alt="12-Point IT SOW Red-Flag Checklist cover">
        <span class="pill">FREE PDF</span>
        <h3>12-Point IT SOW Red-Flag Checklist</h3>
        <p>Catch silent deemed acceptance, missing holdbacks, AI training clauses, and auto-renewal traps in 15 minutes before signing any vendor SOW.</p>
        <div class="actions" style="margin-top:auto">
          <a class="btn" href="{gumroad('it-sow-red-flag-checklist', 'home-free')}">Download Free PDF</a>
          <a class="btn btn-ghost" href="/it-sow-template/">See SOW Kit</a>
        </div>
      </article>
      <article class="card">
        <img class="cover" src="/assets/img/cover-free-ai-dd-checklist-1280x720.png" alt="20-Question AI Vendor Due Diligence Checklist cover">
        <span class="pill">FREE PDF</span>
        <h3>20-Question AI Vendor Due Diligence Checklist</h3>
        <p>Evaluate AI SaaS tools, copilots, and LLM vendors across 5 risk pillars with 6 non-negotiable Hard-Stop controls before connecting company data.</p>
        <div class="actions" style="margin-top:auto">
          <a class="btn" href="{gumroad('ai-vendor-due-diligence-checklist', 'home-free')}">Download Free PDF</a>
          <a class="btn btn-ghost" href="/ai-vendor-due-diligence/">See AI Scorecard</a>
        </div>
      </article>
    </div>
  </div>
</section>

<section class="section" id="wave-1-pricing">
  <div class="wrap">
    <p class="kicker">Wave 1 Flagship Release</p>
    <h2>PTS IT Vendor &amp; Procurement Suite</h2>
    <p>Choose the edition that matches your current project. Every spreadsheet ships with live formulas verified error-free and filled realistic examples alongside blank ready-to-use tabs.</p>
    <div class="grid grid-3">
      <article class="card">
        <span class="pill">ENTRY</span>
        <h3>Vendor Selection Starter</h3>
        <div class="price">$39</div>
        <p>For an IT lead running a single vendor selection or RFP this month.</p>
        <ul>
          <li>Weighted RFP Scoring Matrix + 3-Yr TCO + 40-Q Bank (.xlsx)</li>
          <li>Editable Enterprise IT RFP Template (.docx)</li>
          <li>12-Point IT SOW Red-Flag Checklist (.pdf)</li>
        </ul>
        <a class="btn btn-ghost" style="margin-top:auto" href="{gumroad('it-vendor-selection-starter', 'home-tier')}">Get Starter ($39)</a>
      </article>
      <article class="card featured">
        <span class="pill">MOST POPULAR</span>
        <h3>Complete Suite</h3>
        <div class="price">$99</div>
        <p>Full end-to-end vendor lifecycle: selection, contracting, QBR governance, and AI due diligence.</p>
        <ul>
          <li>All 3 Excel models (415 live formulas across 14 tabs)</li>
          <li>All 3 Word templates (RFP, Master SOW + Redline Guide, Change Order &amp; Exit Pack)</li>
          <li>10-Slide Executive RFP Sign-Off &amp; QBR Deck (.pptx)</li>
          <li>Both Free Practitioner Checklists (.pdf)</li>
        </ul>
        <a class="btn" style="margin-top:auto" href="{gumroad('it-vendor-procurement-suite', 'home-tier')}">Get Complete Suite ($99)</a>
      </article>
      <article class="card">
        <span class="pill">ORGANIZATION LICENSE</span>
        <h3>Team Edition</h3>
        <div class="price">$249</div>
        <p>Internal sharing license across IT, Procurement, PMO, Security, Finance, and Legal.</p>
        <ul>
          <li>All 9 working files from the Complete Suite</li>
          <li>Perpetual single-organization Team License (.pdf)</li>
          <li>Store on SharePoint, Google Drive, or Confluence for unlimited internal staff</li>
        </ul>
        <a class="btn btn-ghost" style="margin-top:auto" href="{gumroad('it-vendor-procurement-suite-team', 'home-tier')}">Get Team License ($249)</a>
      </article>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <p class="kicker">Toolkit Modules</p>
    <h2>Explore Each Wave 1 Module</h2>
    <div class="grid grid-2">
      <div class="card">
        <h3><a href="/it-rfp-template/">IT RFP Template &amp; Weighted Scoring Matrix</a></h3>
        <p>24 weighted criteria, 5 mandatory pass/fail gates, 3-Year TCO comparison, 40-question bank, and editable Enterprise RFP shell.</p>
      </div>
      <div class="card">
        <h3><a href="/it-sow-template/">Master IT SOW Template &amp; Redline Guide</a></h3>
        <p>Buyer-protective SOW with 20% acceptance holdbacks, chronic SLA breach exits, AI zero-training clauses, and a 10-clause negotiation fallback table.</p>
      </div>
      <div class="card">
        <h3><a href="/it-vendor-governance-toolkit/">Vendor Governance, QBR &amp; SLA Tracker</a></h3>
        <p>Vendor tiering matrix, monthly SLA breach &amp; service credit calculator, live TODAY() renewal notice calendar, RAID log, and 10-slide QBR deck.</p>
      </div>
      <div class="card">
        <h3><a href="/ai-vendor-due-diligence/">AI Vendor Due Diligence Scorecard</a></h3>
        <p>21-point weighted AI vendor risk model across 5 domains with automatic Hard-Stop NO-GO / Conditional / GO scoring and Remediation Log.</p>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <p class="kicker">Practitioner Guides</p>
    <h2>Latest Articles</h2>
    <div class="grid grid-2">
      <article class="card">
        <span class="pill">SMALL BUSINESS SECURITY</span>
        <h3><a href="/articles/security-policy-review-2027/">6 security policy checks to start 2027 with</a></h3>
        <p>Review policy owners, user access, backups, supplier payment changes and staff acknowledgments.</p>
      </article>
      <article class="card">
        <span class="pill">PROCUREMENT &amp; RFP</span>
        <h3><a href="/articles/weight-it-rfp-scorecard/">How to weight an IT RFP scorecard so the loudest sales team doesn't win</a></h3>
        <p>Why mandatory pass/fail gates, pre-locked category weights, and 3-Year TCO math beat polished vendor demos every time.</p>
      </article>
      <article class="card">
        <span class="pill">SOW &amp; CONTRACTING</span>
        <h3><a href="/articles/9-sow-clauses-it-teams-exposed/">9 SOW clauses that leave IT teams exposed when a vendor slips</a></h3>
        <p>A clause-by-clause breakdown of silent acceptance, missing holdbacks, AI training traps, and exact redline language to protect delivery.</p>
      </article>
    </div>
  </div>
</section>


<section class="section" id="wave-2-pricing">
  <div class="wrap">
    <p class="kicker">Wave 2 Suite ($0 to $249)</p>
    <h2>PTS AI Readiness &amp; Governance Toolkit</h2>
    <p>Baseline enterprise AI maturity across 6 pillars, rank pilots by 3-year ROI and risk, block shadow AI, and brief the board with 9 working Excel, Word, and PowerPoint files (266 live Excel formulas).</p>
    <div class="grid grid-3">
      <article class="card">
        <img class="cover" src="/assets/img/cover-wave2-starter-1280x720.png" alt="PTS AI Readiness Starter Kit cover">
        <span class="pill">$49 STARTER</span>
        <h3>AI Readiness Starter Kit</h3>
        <p>6-Pillar 30-Indicator Readiness Assessment (.xlsx, 126 formulas), Editable Acceptable AI Use Policy (.docx), and 15-Point Self-Check PDF.</p>
        <div class="actions">
          <a class="btn" href="{gumroad('ai-readiness-starter', 'wave2')}">Get Starter ($49)</a>
          <a class="btn btn-ghost" href="/ai-readiness-assessment/">Details</a>
        </div>
      </article>
      <article class="card">
        <img class="cover" src="/assets/img/cover-wave2-complete-1280x720.png" alt="PTS AI Readiness and Governance Toolkit Complete cover">
        <span class="pill">$99 COMPLETE</span>
        <h3>AI Readiness &amp; Governance Toolkit</h3>
        <p>All 9 working files: Readiness Model, Use-Case ROI &amp; 3-Year TCO Calculator, AI System Inventory &amp; NIST/ISO 42001 Risk Register, AUP, Charter, DPIA Pack, and 10-Slide Board Deck.</p>
        <div class="actions">
          <a class="btn" href="{gumroad('ai-readiness-governance-toolkit', 'wave2')}">Get Complete ($99)</a>
          <a class="btn btn-ghost" href="/ai-governance-policy-toolkit/">Details</a>
        </div>
      </article>
      <article class="card">
        <img class="cover" src="/assets/img/cover-wave2-team-1280x720.png" alt="PTS AI Readiness and Governance Toolkit Team cover">
        <span class="pill">$249 TEAM LICENSE</span>
        <h3>Team &amp; Organization License</h3>
        <p>All 9 Complete Edition files plus TEAM-LICENSE.pdf for perpetual internal sharing across IT, Security, Legal, Privacy, Data, and PMO.</p>
        <div class="actions">
          <a class="btn" href="{gumroad('ai-readiness-governance-toolkit-team', 'wave2')}">Get Team ($249)</a>
          <a class="btn btn-ghost" href="/articles/ai-readiness-for-it-teams/">Read Guide</a>
        </div>
      </article>
    </div>
    <div class="grid grid-2" style="margin-top:1.25rem">
      <article class="card">
        <img class="cover" src="/assets/img/cover-free-ai-readiness-check-1280x720.png" alt="15-Point AI Readiness Self-Check cover">
        <span class="pill">FREE PDF ($0)</span>
        <h3>15-Point AI Readiness Self-Check</h3>
        <p>Run this 15-minute diagnostic across Strategy, Data, DLP, Zero-Training DPAs, and Human Oversight before your first pilot.</p>
        <div class="actions">
          <a class="btn" href="{gumroad('ai-readiness-self-check', 'wave2-free')}">Download Free PDF ($0)</a>
        </div>
      </article>
      <article class="card">
        <img class="cover" src="/assets/img/cover-free-ai-guardrails-checklist-1280x720.png" alt="12-Point AI Policy and Shadow AI Checklist cover">
        <span class="pill">FREE PDF ($0)</span>
        <h3>12-Point AI Policy &amp; Shadow AI Checklist</h3>
        <p>Quarterly operational audit covering DNS/proxy shadow AI discovery, browser extension allowlists, DLP block rules, and SIEM logging.</p>
        <div class="actions">
          <a class="btn" href="{gumroad('ai-policy-shadow-ai-checklist', 'wave2-free')}">Download Free PDF ($0)</a>
        </div>
      </article>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <p class="kicker">Coming Next</p>
    <h2>Wave 3 on the PTS B2B Roadmap</h2>
    <div class="grid grid-2">
      <div class="card">
        <span class="pill">WAVE 3 (PLANNED)</span>
        <h3>PMO, Digital Transformation &amp; Executive Dashboards</h3>
        <p>Programme governance playbooks, RAID logs, steering committee packs, and multi-project executive KPI dashboards.</p>
      </div>
      <div class="card">
        <span class="pill">PRACTITIONER GUIDES</span>
        <h3>New: AI Readiness for IT Teams</h3>
        <p>How to score 6 readiness pillars, close SharePoint oversharing and DLP red gates, and pick a safe 60-user Wave 1 pilot cohort.</p>
        <div class="actions">
          <a class="btn btn-ghost" href="/articles/ai-readiness-for-it-teams/">Read the Guide</a>
        </div>
      </div>
    </div>
  </div>
</section>
"""

def landing_page(kicker: str, title: str, lead: str, bullets: list, table_headers: list, table_rows: list, free_slug: str, free_label: str, paid_slug: str, paid_label: str) -> str:
    li_html = "".join(f"<li>{b}</li>" for b in bullets)
    th_html = "".join(f"<th>{h}</th>" for h in table_headers)
    tr_html = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>" for row in table_rows)
    return f"""
<section class="hero">
  <div class="wrap-narrow">
    <p class="kicker">{kicker}</p>
    <h1>{title}</h1>
    <p class="lead">{lead}</p>
    <div class="actions">
      <a class="btn" href="{gumroad(paid_slug, 'landing')}">{paid_label}</a>
      <a class="btn btn-ghost" href="{gumroad(free_slug, 'landing-free')}">{free_label}</a>
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap-narrow article-body">
    <h2>What Makes This Toolkit Consulting-Grade</h2>
    <ul>{li_html}</ul>
    <h2>Inside the Working Files</h2>
    <table class="data-table">
      <thead><tr>{th_html}</tr></thead>
      <tbody>{tr_html}</tbody>
    </table>
    <div class="callout">
      <p><strong>Need customization or an advisory review of your active RFP or SOW?</strong> PTS also supports IT leadership teams directly at <a href="https://paxtechnologyservices.com">paxtechnologyservices.com</a>.</p>
    </div>
  </div>
</section>
"""

def article_1() -> str:
    return f"""
<article class="hero">
  <div class="wrap-narrow">
    <p class="kicker">Procurement &amp; RFP Guide  |  PTS</p>
    <h1>How to weight an IT RFP scorecard so the loudest sales team doesn't win</h1>
    <p class="lead">Most IT RFPs fail before proposals arrive because teams treat every requirement equally, let evaluators adjust weights after slick demos, and compare Year 1 quotes instead of 3-Year Total Cost of Ownership.</p>
  </div>
</article>
<section class="section">
  <div class="wrap-narrow article-body">
    <h2>1. Separate Mandatory Pass/Fail Gates from Weighted Scores</h2>
    <p>Never let a flashy UI or a 15% Year-1 discount compensate for a missing SOC 2 Type II report or a contract clause that trains shared AI models on your data. Put non-negotiables in a separate Pass/Fail Gate table. Any single FAIL disqualifies the bid automatically before commercial negotiation begins.</p>
    <table class="data-table">
      <thead><tr><th>Gate ID</th><th>Mandatory Requirement</th><th>Result on FAIL</th></tr></thead>
      <tbody>
        <tr><td>G1</td><td>Current SOC 2 Type II or ISO 27001 report under NDA</td><td>Automatic Disqualification</td></tr>
        <tr><td>G2</td><td>Regional data residency lock (including backups)</td><td>Automatic Disqualification</td></tr>
        <tr><td>G3</td><td>Contractual ban on training shared AI models on client data</td><td>Automatic Disqualification</td></tr>
        <tr><td>G4</td><td>Minimum $5M cyber liability insurance + standard DPA</td><td>Automatic Disqualification</td></tr>
        <tr><td>G5</td><td>Enterprise SSO (SAML 2.0 / OIDC) included without surcharge</td><td>Automatic Disqualification</td></tr>
      </tbody>
    </table>

    <h2>2. Lock Category Weights Before Issuing the RFP</h2>
    <p>In enterprise IT selections, technical fit, security, and commercial sustainability should carry at least 60% of the score. Sharing high-level category weights in the RFP forces vendors to answer the hard operational questions instead of padding proposals with marketing slides.</p>
    <table class="data-table">
      <thead><tr><th>Category</th><th>Recommended Weight</th><th>Why It Matters</th></tr></thead>
      <tbody>
        <tr><td>Technical Architecture &amp; Fit</td><td>23%</td><td>API quality, integrations, DR (RPO/RTO), and data portability</td></tr>
        <tr><td>Security &amp; Compliance</td><td>20%</td><td>Encryption, RBAC, breach SLA, and pen-test rigor</td></tr>
        <tr><td>Commercial &amp; Contract Terms</td><td>19%</td><td>3-Year TCO, renewal cap (&lt;=4%), milestone holdbacks, exit terms</td></tr>
        <tr><td>Implementation &amp; Delivery</td><td>17%</td><td>Named delivery leads, migration rollback plan, verified references</td></tr>
        <tr><td>SLA &amp; Support Operations</td><td>15%</td><td>Uptime guarantee, P1 response, meaningful service credits, QBRs</td></tr>
        <tr><td>Vendor Viability &amp; AI Fit</td><td>6%</td><td>Financial health, roadmap clarity, AI governance controls</td></tr>
      </tbody>
    </table>

    <h2>3. Model 3-Year TCO to Expose the Year-1 Bait</h2>
    <p>In our filled 3-vendor example inside the PTS Weighted Scoring Matrix, the vendor with the lowest Year-1 base license quote ($82,000) ends up being the <strong>most expensive</strong> over 36 months ($424,301 vs. $385,674) once you include their $600/month SSO surcharge, custom integration fee, and 12% uncapped annual escalations.</p>

    <div class="callout">
      <p><strong>Get the ready-to-use Excel scoring model &amp; RFP template:</strong> Download the <a href="{gumroad('it-sow-red-flag-checklist', 'article1-free')}">Free 12-Point SOW Red-Flag Checklist</a>, or grab the <a href="{gumroad('it-vendor-selection-starter', 'article1-paid')}">Vendor Selection Starter ($39)</a> or <a href="{gumroad('it-vendor-procurement-suite', 'article1-complete')}">Complete IT Vendor &amp; Procurement Suite ($99)</a> with 234 live formulas and a 40-question IT RFP bank.</p>
    </div>
  </div>
</article>
"""

def article_2() -> str:
    return f"""
<article class="hero">
  <div class="wrap-narrow">
    <p class="kicker">SOW &amp; Contracting Guide  |  PTS</p>
    <h1>9 SOW clauses that leave IT teams exposed when a vendor slips</h1>
    <p class="lead">Vendor paper is drafted to protect vendor revenue when schedules slip. Before signing your next implementation or managed services Statement of Work, check these nine clauses and apply buyer-protective redlines.</p>
  </div>
</article>
<section class="section">
  <div class="wrap-narrow article-body">
    <h2>The 9 Clauses That Create Delivery &amp; Budget Exposure</h2>
    <table class="data-table">
      <thead><tr><th>Clause</th><th>The Hidden Trap</th><th>Buyer-Protective Redline</th></tr></thead>
      <tbody>
        <tr><td>1. Silent Deemed Acceptance</td><td>Auto-accepts deliverables if your team misses a 5-day review window.</td><td>15 business day UAT window; silence never equals acceptance.</td></tr>
        <tr><td>2. Zero Milestone Holdback</td><td>100% paid on calendar dates removes leverage before production cutover.</td><td>Hold back 15% to 20% until 30 days of stable production operation.</td></tr>
        <tr><td>3. Vague Deliverables</td><td>"Assist with migration" lets vendors bill extra to actually finish it.</td><td>Objective Deliverables Matrix with explicit pass/fail test criteria.</td></tr>
        <tr><td>4. Uncapped T&amp;M Overruns</td><td>Casual Slack or email requests trigger surprise retroactive invoices.</td><td>Require signed Change Order with locked rates before work begins.</td></tr>
        <tr><td>5. Bait-and-Switch Staffing</td><td>Senior architects pitch the deal; junior staff execute Day 1.</td><td>Name Key Personnel; require 20-day notice and unbilled overlap for swaps.</td></tr>
        <tr><td>6. Exclusive SLA Credits</td><td>Small credits as "sole remedy" trap you in a chronically broken contract.</td><td>Add chronic breach exit right: 3 breaches in 6 months = exit for cause.</td></tr>
        <tr><td>7. AI Data Training Rights</td><td>"Service improvement" lets vendors train shared models on your prompts.</td><td>Explicit contractual zero-training clause + 30-day sub-processor notice.</td></tr>
        <tr><td>8. Vendor Retains Custom IP</td><td>Vendor claims scripts and integrations you paid to build.</td><td>Client owns 100% of custom deliverables; perpetual license to background tools.</td></tr>
        <tr><td>9. Missing Exit Assistance</td><td>Incumbent slow-walks data export or charges punitive rates at offboarding.</td><td>60 to 90 days transition assistance at locked rates + free open-format export.</td></tr>
      </tbody>
    </table>

    <h2>Sample Clause You Can Paste Into Your Next SOW</h2>
    <div class="code-clause">
      <strong>Acceptance Testing &amp; No Deemed Acceptance:</strong> Client shall have fifteen (15) business days following formal written delivery of each Deliverable to test it against the Objective Acceptance Criteria. Silence or failure to respond by Client shall never constitute automatic acceptance. Twenty percent (20%) of total SOW fees shall be held back until Client signs the Final Acceptance Certificate following thirty (30) consecutive days of stable production operation with zero P1 or P2 defects.
    </div>

    <div class="callout">
      <p><strong>Run this check before your next signature:</strong> Grab the <a href="{gumroad('it-sow-red-flag-checklist', 'article2-free')}">Free 12-Point IT SOW Red-Flag Checklist (PDF)</a>, or unlock the full editable <strong>Master IT SOW Template + 10-Clause Redline &amp; Fallback Guide</strong> inside the <a href="{gumroad('it-vendor-procurement-suite', 'article2-complete')}">PTS IT Vendor &amp; Procurement Suite ($99)</a>.</p>
    </div>
  </div>
</article>
"""


def article_3() -> str:
    return f"""
<article class="section">
  <div class="wrap prose">
    <p class="kicker">PTS Practitioner Guide  |  AI Readiness &amp; Governance</p>
    <h1>AI readiness for IT teams: a practical assessment before the first pilot</h1>
    <p class="lead">Most enterprise AI pilots stall for one of two reasons: IT unlocks copilots before fixing SharePoint oversharing and DLP, or leadership buys licenses with no baseline KPI to prove ROI at Day 60. Here is the 6-pillar readiness check PTS uses before any pilot goes live.</p>

    <h2>1. The 6 Readiness Pillars (and the 2 That Fail Most Often)</h2>
    <p>Across mid-market and enterprise IT assessments, Strategy and Architecture rarely block a pilot. The two pillars that repeatedly score NO-GO are <strong>Data Readiness</strong> (unlabeled Tier 1/2 files and broad SharePoint permissions) and <strong>People &amp; Policy</strong> (no signed Acceptable AI Use Policy or prompt hygiene training).</p>
    <table>
      <thead><tr><th>Pillar</th><th>Weight</th><th>Typical Baseline</th><th>Target</th><th>Non-Negotiable Pre-Pilot Gate</th></tr></thead>
      <tbody>
        <tr><td>Strategy &amp; Business Value</td><td>15%</td><td>2.80 / 5</td><td>4.00</td><td>Written 90-day pilot KPI and Day-60 kill threshold</td></tr>
        <tr><td>Data Readiness &amp; Classification</td><td>20%</td><td>2.20 / 5</td><td>3.80</td><td>Tier 1/2 labels applied; Finance/HR SharePoint audited</td></tr>
        <tr><td>Security, Privacy &amp; Access</td><td>20%</td><td>2.80 / 5</td><td>4.40</td><td>SSO/MFA, zero-training DPA, browser DLP in block mode</td></tr>
        <tr><td>Governance, Policy &amp; Compliance</td><td>20%</td><td>2.60 / 5</td><td>4.20</td><td>Published Acceptable AI Use Policy + central AI Inventory</td></tr>
        <tr><td>Architecture &amp; Integration</td><td>15%</td><td>3.00 / 5</td><td>4.20</td><td>Central enterprise tenant (no personal API keys) + SIEM logs</td></tr>
        <tr><td>People, Training &amp; Change</td><td>10%</td><td>2.40 / 5</td><td>4.00</td><td>30-min prompt hygiene &amp; human-in-the-loop review training</td></tr>
      </tbody>
    </table>

    <h2>2. Run a 30-Day Guardrail Sprint Before Indexing Internal Data</h2>
    <p>You do not need a 12-month governance program before launching your first pilot. A focused 30-day sprint closes the six red gates: publish a concise Acceptable AI Use Policy, flip browser DLP from audit to block for unapproved consumer AI domains, remediate SharePoint oversharing on executive/HR/finance sites, and launch a central AI System Inventory.</p>

    <h2>3. Start With High-Value, Low-Risk Internal Cohorts</h2>
    <p>Pick departments that already have clean documentation and mature review habits. In our worked benchmark, IT Service Desk ticket triage and Engineering PR review deliver 517.5% 3-year ROI with a 2.9-month payback while keeping customer-facing, autonomous-refund, and HR-ranking use cases firmly blocked until High-Risk controls mature.</p>

    <div class="cta-box">
      <h3>Download the Free 15-Point AI Readiness Self-Check ($0)</h3>
      <p>Run the 15-minute diagnostic with your IT, Security, Data, and Legal leads before signing any AI pilot contract.</p>
      <div class="actions">
        <a class="btn" href="{gumroad('ai-readiness-self-check', 'article3')}">Download Free Self-Check ($0)</a>
        <a class="btn btn-ghost" href="{gumroad('ai-readiness-governance-toolkit', 'article3')}">Get Complete Wave 2 Toolkit ($99)</a>
      </div>
    </div>
  </div>
</article>
"""

def article_security_policy() -> str:
    import html
    import markdown

    source = (ROOT / "site" / "security-policy-review-2027.md").read_text(encoding="utf-8").strip()
    parts = source.split("\n\n", 1)
    rendered = markdown.markdown(parts[1], extensions=["tables"])
    rendered = rendered.replace("<table>", '<div style="overflow-x:auto"><table>').replace("</table>", "</table></div>")
    return f"""
<article class="section">
  <div class="wrap prose">
    <p class="kicker">PTS Practitioner Guide  |  Small Business Security</p>
    <h1>6 security policy checks to start 2027 with</h1>
    <p class="lead">{html.escape(parts[0])}</p>
    {rendered}
    <div class="cta-box">
      <h3>Small Business Security Policy Templates ($49)</h3>
      <p>Start with editable policies and track reviews, staff acknowledgments and gaps in one workbook.</p>
      <div class="actions">
        <a class="btn" href="{gumroad('security-policy-templates', 'security-policy-review-2027').replace('&', '&amp;')}">View Security Policy Templates ($49)</a>
      </div>
    </div>
    <p>Related: <a href="/it-vendor-governance-toolkit/">IT vendor governance toolkit</a> and <a href="/ai-governance-policy-toolkit/">AI governance policy toolkit</a>.</p>
  </div>
</article>
"""

def build():
    if DOCS.exists():
        shutil.rmtree(DOCS)
    DOCS.mkdir(parents=True)

    # Copy static assets to docs/assets/
    shutil.copytree(STATIC, DOCS / "assets")

    pages = [
        (
            "/",
            "PTS IT Toolkits",
            "Editable Excel, Word, and PowerPoint toolkits for IT vendor governance, RFP evaluation, SOW contracting, and AI vendor due diligence.",
            home_page(),
        ),
        (
            "/it-rfp-template/",
            "IT RFP Template & Weighted Scoring Matrix",
            "Enterprise IT RFP Word template paired with a 234-formula Excel weighted scoring matrix, mandatory pass/fail gates, 3-Year TCO model, and 40-question bank.",
            landing_page(
                "Wave 1 Module  |  Procurement & RFP",
                "Enterprise IT RFP Template & Weighted Scoring Matrix",
                "Stop letting slick vendor demos override security, SLA, and 3-Year TCO math. Score bids objectively with mandatory pass/fail gates and a 40-question IT RFP bank.",
                [
                    "24 pre-weighted IT criteria across 6 categories totaling 100% with automatic ranking and RAG formatting.",
                    "5 mandatory Pass/Fail gates (SOC 2, data residency, AI training opt-out, cyber insurance, SSO) that auto-disqualify non-compliant bids.",
                    "3-Year TCO Comparison tab exposing hidden implementation, SSO surcharges, renewal escalations, and exit costs.",
                    "Includes a realistic 3-vendor filled example plus a clean ready-to-use blank tab and editable Enterprise RFP Word shell.",
                ],
                ["Deliverable", "Format", "Edition"],
                [
                    ["PTS-IT-RFP-Weighted-Scoring-Matrix.xlsx", "Excel (5 tabs, 234 formulas)", "Starter ($39) & Complete ($99)"],
                    ["PTS-Enterprise-IT-RFP-Template.docx", "Editable Word (.docx)", "Starter ($39) & Complete ($99)"],
                    ["PTS-SOW-Red-Flag-Checklist-FREE.pdf", "2-Page Checklist (.pdf)", "Free / Starter / Complete"],
                ],
                "it-sow-red-flag-checklist", "Download Free SOW Checklist ($0)",
                "it-vendor-selection-starter", "Get Vendor Selection Starter ($39)",
            ),
        ),
        (
            "/it-sow-template/",
            "Master IT SOW Template & Redline Guide",
            "Buyer-protective IT Statement of Work Word template with 20% milestone holdbacks, SLA credits, AI data restrictions, and a 10-clause fallback negotiation guide.",
            landing_page(
                "Wave 1 Module  |  SOW & Contracting",
                "Master IT SOW Template & Clause-by-Clause Redline Guide",
                "Replace vague vendor paper with an editable IT Statement of Work built to protect delivery, budget, IP ownership, and exit leverage.",
                [
                    "Complete 11-section editable Master SOW covering deliverables, 15-day UAT, 20% acceptance holdbacks, and chronic SLA breach exits.",
                    "Built-in AI and data restrictions banning shared model training on client prompts, code, or configurations.",
                    "Appendix A: 10-clause Redline & Fallback Negotiation Guide mapping typical vendor pushback to safe fallbacks and walk-away red flags.",
                    "Paired with the Change Order Authorization Form, Milestone Acceptance Certificate, and 90-Day Vendor Exit Pack.",
                ],
                ["Deliverable", "Format", "Edition"],
                [
                    ["PTS-Master-IT-SOW-and-Redline-Guide.docx", "Editable Word (.docx)", "Complete ($99) & Team ($249)"],
                    ["PTS-Change-Order-and-Vendor-Exit-Pack.docx", "Editable Word (.docx)", "Complete ($99) & Team ($249)"],
                    ["PTS-SOW-Red-Flag-Checklist-FREE.pdf", "2-Page Checklist (.pdf)", "Free ($0)"],
                ],
                "it-sow-red-flag-checklist", "Download Free 12-Point SOW Checklist ($0)",
                "it-vendor-procurement-suite", "Get Complete Suite ($99)",
            ),
        ),
        (
            "/it-vendor-governance-toolkit/",
            "IT Vendor Governance, QBR & SLA Tracker",
            "Track vendor tiering, monthly SLA breaches, recoverable service credits, auto-renewal notice deadlines, and QBR scorecards in Excel and PowerPoint.",
            landing_page(
                "Wave 1 Module  |  Vendor Governance & QBR",
                "IT Vendor Governance, QBR & SLA Credit Tracker",
                "Run quarterly business reviews that actually enforce SLAs, recover service credits, and catch auto-renewal notice windows 120 days early.",
                [
                    "Executive Summary dashboard rolling up spend, Tier-1 count, SLA pass rate, recoverable credits, and urgent renewals automatically.",
                    "Vendor Tiering Matrix auto-assigning Tier 1 / 2 / 3 governance cadence by criticality, data sensitivity, and switching difficulty.",
                    "Monthly SLA & KPI Tracker with automatic Pass / At Risk / Breach flags and service credit dollar calculation.",
                    "Live Renewal Calendar using TODAY() formulas plus a 10-slide Executive RFP Sign-Off & QBR PowerPoint deck.",
                ],
                ["Deliverable", "Format", "Edition"],
                [
                    ["PTS-Vendor-Governance-QBR-SLA-Tracker.xlsx", "Excel (5 tabs, 123 formulas)", "Complete ($99) & Team ($249)"],
                    ["PTS-Vendor-Selection-and-QBR-Executive-Deck.pptx", "10-Slide Executive Deck (.pptx)", "Complete ($99) & Team ($249)"],
                    ["PTS-Change-Order-and-Vendor-Exit-Pack.docx", "Change Order & Exit Pack (.docx)", "Complete ($99) & Team ($249)"],
                ],
                "it-sow-red-flag-checklist", "Download Free SOW Checklist ($0)",
                "it-vendor-procurement-suite", "Get Complete Suite ($99)",
            ),
        ),
        (
            "/ai-vendor-due-diligence/",
            "AI Vendor Due Diligence Scorecard & Checklist",
            "Evaluate AI SaaS, copilots, and LLM vendors across 5 risk pillars with automated Hard-Stop NO-GO / Conditional / GO scoring in Excel.",
            landing_page(
                "Wave 1 Module  |  AI Vendor Risk",
                "AI Vendor Due Diligence Scorecard & 20-Question Checklist",
                "Assess AI copilots and LLM vendors systematically before connecting company data. Six non-negotiable Hard-Stop controls block risky deals automatically.",
                [
                    "5 weighted risk pillars: Data & Training Rights (25%), Security & Compliance (25%), Model Governance (20%), IP & Indemnity (15%), and Exit/Portability (15%).",
                    "Automated Go / Conditional Approval / No-Go formula logic with instant Hard-Stop disqualification.",
                    "Includes a realistic filled AI copilot evaluation example, blank ready-to-use tab, and Pre-Signature Remediation Log.",
                    "Free 2-page 20-Question AI Vendor Due Diligence PDF checklist available for instant download.",
                ],
                ["Deliverable", "Format", "Edition"],
                [
                    ["PTS-AI-Vendor-Due-Diligence-Scorecard.xlsx", "Excel (4 tabs, 58 formulas)", "Complete ($99) & Team ($249)"],
                    ["PTS-AI-Vendor-Due-Diligence-Checklist-FREE.pdf", "2-Page Checklist (.pdf)", "Free ($0)"],
                ],
                "ai-vendor-due-diligence-checklist", "Download Free 20-Question Checklist ($0)",
                "it-vendor-procurement-suite", "Get Complete Suite ($99)",
            ),
        ),
        (
            "/articles/weight-it-rfp-scorecard/",
            "How to weight an IT RFP scorecard so the loudest sales team doesn't win",
            "Why mandatory pass/fail gates, pre-locked category weights, and 3-Year TCO math beat polished vendor demos every time.",
            article_1(),
        ),
        (
            "/articles/9-sow-clauses-it-teams-exposed/",
            "9 SOW clauses that leave IT teams exposed when a vendor slips",
            "A clause-by-clause breakdown of silent acceptance, missing holdbacks, AI training traps, and practical redlines to protect IT delivery.",
            article_2(),
        ),
        (
            "/ai-readiness-assessment/",
            "AI Readiness Assessment & Use-Case ROI Toolkit (Excel, Word & PPTX)",
            "Score enterprise AI maturity across 6 pillars, rank pilots by 3-year ROI and risk, and present a 90-day remediation plan to leadership.",
            landing_page(
                "PTS Wave 2 Toolkit  |  AI Readiness & ROI",
                "AI Readiness Assessment & Use-Case ROI Prioritizer",
                "Replace vague AI strategy decks with live Excel maturity scoring, 3-year pilot TCO/ROI math, and a board-ready 10-slide steering presentation.",
                [
                    "30-Indicator 6-Pillar AI Readiness Assessment (.xlsx, 126 live formulas) with automated READY / CONDITIONAL / NO-GO verdicts.",
                    "Department Readiness Rollup and 30/60/90-day gap remediation cost and effort tracker.",
                    "12-Use-Case Weighted Prioritizer (.xlsx, 94 live formulas) with automated risk hard-stops.",
                    "3-Year AI Pilot TCO, Realized Productivity Value, Payback, and NPV Calculator.",
                    "10-Slide Executive Steering Committee Deck (.pptx) with native maturity and ROI charts.",
                ],
                ["Deliverable", "Format", "Key Capability"],
                [
                    ["PTS-AI-Readiness-Maturity-Assessment.xlsx", "Excel (4 tabs, 126 formulas)", "6-pillar maturity scoring, dept rollup, 90-day remediation plan"],
                    ["PTS-AI-Use-Case-ROI-and-Risk-Prioritizer.xlsx", "Excel (4 tabs, 94 formulas)", "12-use-case weighted matrix + 3-year TCO/ROI/NPV calculator"],
                    ["PTS-AI-Readiness-and-Governance-Executive-Deck.pptx", "PowerPoint (10 slides)", "Executive steering deck with native bar/column charts"],
                    ["PTS-AI-Readiness-Self-Check-FREE.pdf", "PDF (2 pages)", "15-point pre-pilot diagnostic with 6 red gates"],
                ],
                "ai-readiness-self-check", "Download Free 15-Point Self-Check ($0)",
                "ai-readiness-governance-toolkit", "Get Complete Wave 2 Toolkit ($99)",
            ),
        ),
        (
            "/ai-governance-policy-toolkit/",
            "AI Governance Policy, DPIA & NIST/ISO 42001 Risk Register Toolkit",
            "Editable Acceptable AI Use Policy, Governance Committee Charter, AI DPIA Worksheet, and live AI System Inventory & Shadow AI Risk Register.",
            landing_page(
                "PTS Wave 2 Toolkit  |  Policy, DPIA & Risk Register",
                "Enterprise AI Governance Policy, DPIA & Risk Register Pack",
                "Shut down unmanaged shadow AI and prepare for NIST AI RMF, ISO/IEC 42001, and EU AI Act audits with ready-to-edit Word and Excel files.",
                [
                    "Editable Enterprise Acceptable AI Use & Shadow AI Policy (.docx) with 4-tier data classification matrix.",
                    "AI Governance Committee Charter, RACI Matrix, 4-Stage Intake SOP, and Kill-Switch Protocol (.docx).",
                    "90-Day AI Pilot Charter, AI DPIA Worksheet, HITL Protocol, and 12-Point Go/No-Go Checklist (.docx).",
                    "Live AI System & Shadow AI Inventory (.xlsx, 46 formulas) mapped to 18 NIST AI RMF / ISO 42001 controls.",
                    "AI Incident, Hallucination & Model Drift Log plus perpetual Team License option ($249).",
                ],
                ["Deliverable", "Format", "Key Capability"],
                [
                    ["PTS-Enterprise-AI-Acceptable-Use-Policy.docx", "Word (.docx)", "4-tier data rules, prohibited uses, code/IP, 2-hr leak protocol"],
                    ["PTS-AI-Governance-Charter-and-Review-SOP.docx", "Word (.docx)", "Committee Charter, RACI matrix, 4-stage intake SOP, risk tiers"],
                    ["PTS-AI-Pilot-Charter-and-DPIA-Pack.docx", "Word (.docx)", "90-day Pilot Charter, AI DPIA worksheet, 12-pt Go/No-Go checklist"],
                    ["PTS-AI-System-Inventory-and-Risk-Register.xlsx", "Excel (4 tabs, 46 formulas)", "Shadow AI inventory, 18 NIST/ISO 42001 controls, incident log"],
                ],
                "ai-policy-shadow-ai-checklist", "Download Free 12-Point Guardrails Checklist ($0)",
                "ai-readiness-governance-toolkit-team", "Get Team Edition ($249)",
            ),
        ),
        (
            "/articles/ai-readiness-for-it-teams/",
            "AI readiness for IT teams: a practical assessment before the first pilot",
            "How IT and Security leaders score 6 readiness pillars, close SharePoint oversharing and DLP red gates, and pick a high-ROI Wave 1 pilot.",
            article_3(),
        ),
        (
            "/articles/security-policy-review-2027/",
            "6 security policy checks to start 2027 with",
            "Six practical checks to make sure your small business security policies match how your team works in 2027.",
            article_security_policy(),
        ),
    ]

    for route, title, desc, body in pages:
        rel = route.strip("/")
        target_dir = DOCS / rel if rel else DOCS
        target_dir.mkdir(parents=True, exist_ok=True)
        page_html = layout(title, desc, route, body)
        if route == "/articles/security-policy-review-2027/":
            page_html = page_html.replace(
                f"{DOMAIN}/assets/img/cover-wave1-complete-1280x720.png",
                f"{DOMAIN}/assets/img/cover-security-policy-templates-1280x720.png",
            )
        (target_dir / "index.html").write_text(page_html, encoding="utf-8")

    # CNAME
    (DOCS / "CNAME").write_text("toolkits.paxtechnologyservices.com\n", encoding="utf-8")

    # robots.txt
    (DOCS / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n",
        encoding="utf-8",
    )

    # sitemap.xml
    urls = "\n".join(
        f"  <url><loc>{DOMAIN}{route}</loc><lastmod>{"2026-12-31" if route in ("/", "/articles/security-policy-review-2027/") else TODAY}</lastmod></url>"
        for route, _, _, _ in pages
    )
    (DOCS / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n',
        encoding="utf-8",
    )
    # IndexNow key file
    idx_key = ROOT / "site" / "indexnow.key"
    if idx_key.exists():
        k = idx_key.read_text(encoding="utf-8").strip()
        if k:
            (DOCS / f"{k}.txt").write_text(k + "\n", encoding="utf-8")

    print(f"Built {len(pages)} pages + CNAME + robots.txt + sitemap.xml into {DOCS}")

if __name__ == "__main__":
    build()
