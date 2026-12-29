"""Builds the resume PDFs in public/.

  Aaron_Mendez_Resume.pdf          engineer version (IC / tech lead roles)
  private/Aaron_Mendez_Resume_Founder.pdf  founder version (CTO roles), local only, not deployed

Usage (needs Python 3.10+ and reportlab):
    python3 -m venv .venv && .venv/bin/pip install reportlab
    .venv/bin/python scripts/build_resume.py

Every claim here was checked against the code in ~/Desktop/digitol and
~/Desktop/hustle/evv (Dec 2026). Keep it that way.
"""

from pathlib import Path

from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import KeepTogether, Paragraph, SimpleDocTemplate

PUBLIC = Path(__file__).resolve().parent.parent / "public"
(PUBLIC.parent / "private").mkdir(exist_ok=True)
FONTS = "/System/Library/Fonts/Supplemental"
pdfmetrics.registerFont(TTFont("Arial", f"{FONTS}/Arial.ttf"))
pdfmetrics.registerFont(TTFont("Arial-Bold", f"{FONTS}/Arial Bold.ttf"))
pdfmetrics.registerFontFamily("Arial", normal="Arial", bold="Arial-Bold")

BLUE = "#1a5fd0"
SIZE = 9.9
LEAD = 11.8

body = ParagraphStyle("body", fontName="Arial", fontSize=SIZE, leading=LEAD)
bullet = ParagraphStyle("bullet", parent=body, leftIndent=8, firstLineIndent=-8)
name = ParagraphStyle("name", parent=body, fontName="Arial-Bold", fontSize=13, leading=17, spaceAfter=4)
head = ParagraphStyle("head", parent=body, fontName="Arial-Bold", fontSize=12.5, leading=15, spaceBefore=8, spaceAfter=2)
entry = ParagraphStyle("entry", parent=body, fontName="Arial-Bold", spaceBefore=4)


def link(url: str, text: str | None = None) -> str:
	return f'<a href="{url}" color="{BLUE}">{text or url}</a>'


def job(title: str, when: str, bullets: list[str]):
	return KeepTogether([Paragraph(title, entry), Paragraph(when, body), *[Paragraph(f"• {b}", bullet) for b in bullets]])


def project(title: str, bullets: list[str]):
	return KeepTogether([Paragraph(title, entry), *[Paragraph(f"• {b}", bullet) for b in bullets]])


DIGITOL_CORE = [
	f"Co-founded {link('https://digitol.io', 'digitol.io')}: multi-tenant, HIPAA-aligned assisted living SaaS (eMAR, med pass, "
	"narcotic counts, care schedules, incidents, staffing, compliance), live in a handful of Michigan facilities.",
	"Architected serverless AWS in Terraform (3 envs): TypeScript/Express on Lambda, Step Functions, EventBridge, "
	"S3/CloudFront, MySQL (PlanetScale) via Prisma; 500+ REST endpoints.",
	"Shipped AI document capture with OpenAI vision: photos of Rx labels and intake packets become pre-filled records "
	"with per-field confidence scores and caregiver sign-off.",
	"Built RBAC (9 roles + per-facility permissions), PII masking with audited unmask, audit logging, Stripe subscription "
	"billing, an invoice engine, and an automated staffing coverage-gap engine.",
]

VARIANTS = {
	"engineer": {
		"file": "Aaron_Mendez_Resume.pdf",
		"headline": "Senior Full-Stack Engineer · Tech Lead",
		"digitol_title": "Digitol Inc — Co-Founder &amp; Lead Engineer",
		"digitol_bullets": DIGITOL_CORE
		+ ["Led a small engineering team (standups, planning, architecture); also led fundraising as co-founder."],
	},
	"founder": {
		"file": "../private/Aaron_Mendez_Resume_Founder.pdf",
		"headline": "CTO / Founding Engineer / Full-Stack Engineer",
		"digitol_title": "Digitol Inc — CTO, Co-Founder",
		"digitol_bullets": DIGITOL_CORE
		+ ["Led investor meetings and closed funding; led the engineering team, ran standups and set the roadmap."],
	},
}


def build(v: dict) -> None:
	story = [
		Paragraph("Aaron Mendez", name),
		Paragraph(v["headline"], body),
		Paragraph("Salt Lake City, UT · Open to remote | (917) 553-2969 | aaronamendez1@gmail.com", body),
		Paragraph(
			" | ".join(
				[
					link("https://github.com/aaronamendez", "GitHub"),
					link("https://www.linkedin.com/in/aaronamendeznyc/", "LinkedIn"),
					link("https://aaronamendez.com", "Website"),
				]
			),
			body,
		),
		Paragraph("TECHNICAL SKILLS", head),
		Paragraph("<b>Languages &amp; frontend:</b> TypeScript, JavaScript, React, Next.js, Redux, React Query, Tailwind, Vite", body),
		Paragraph("<b>Backend &amp; data:</b> Node.js, Express, MySQL (PlanetScale), PostgreSQL, Prisma, GraphQL, REST, Stripe", body),
		Paragraph("<b>Cloud &amp; security:</b> AWS (Lambda, Step Functions, S3, CloudFront), Terraform, Docker, Vercel, WebAuthn", body),
		Paragraph("<b>AI &amp; testing:</b> OpenAI, Claude API + Agent SDK, MediaPipe, Rekognition, Vitest, Jest, Playwright", body),
		Paragraph("EXPERIENCE", head),
		job(v["digitol_title"], "Apr 2024 – Present · Remote", v["digitol_bullets"]),
		job(
			"Korr (InsurTech) — Software Engineer",
			"Nov 2023 – Apr 2024 · New York, NY (Hybrid)",
			[
				"Helped rebuild the full frontend on a component-configuration system so the product scales across clients.",
				"Owned work well beyond the frontend, including data migration scripts, and helped scale them.",
			],
		),
		job(
			"Clover (Fiserv) — Software Engineer",
			"Jan 2023 – Nov 2023 · New Jersey (Hybrid)",
			[
				"Web Infrastructure team: cross-team problem solver for issues other teams couldn't resolve on their own.",
				"Built internal tooling and shipped production infrastructure components used by multiple engineering teams.",
			],
		),
		job(
			"TrustCheck — AI Detection Engineer (Part-time)",
			"2023 · Remote · Crypto wallet security, alongside Clover",
			[
				"Trained the detection AI behind TrustCheck's browser extension, which flags crypto wallet drainers.",
				"Studied attackers who slipped past our flags and turned their techniques into training data.",
				"Developed recognition patterns to catch future fake projects and cloned sites faster.",
			],
		),
		job(
			"Simulate (Series B) — Office Manager",
			"Jul 2019 – Oct 2021 · New York, NY",
			["Reported to CEO during scaling of the Nuggs brand; reduced ops costs and supported hiring for key roles."],
		),
		Paragraph("PROJECTS", head),
		project(
			f"{link('https://castvela.com', 'Castvela')} — Founder · {link('https://castvela.com', 'castvela.com')} · Pre-launch",
			[
				"Marketplace matching indie game studios with Twitch, YouTube and Kick streamers; waitlist open.",
				"Designed Steam-based studio verification, creator OAuth, and Stripe escrow released on approval.",
			],
		),
		project(
			f"{link('https://evvai.vercel.app/', 'evvAI')} — Creator · {link('https://evvai.vercel.app/', 'evvai.vercel.app')} · "
			"Next.js, Prisma, PlanetScale, Auth.js",
			[
				"Medicaid presence verification; approved for a pilot with one of Arizona's largest care homes.",
				"Kiosk check-ins: live snapshot, geofence, WebAuthn passkey-bound devices, MediaPipe + Rekognition.",
				"Append-only SHA-256 hash chain, HMAC-sealed nightly; 837P claims scoring with Claude review.",
			],
		),
		project(
			f"{link('https://underdogdevs.dev', 'underdogdevs.dev')} — Full-Stack Developer",
			["Replaced Okta with Auth0 across the stack, cutting auth costs 30%; led eng meetings and reviewed PRs."],
		),
		Paragraph("EDUCATION", head),
		Paragraph("<b>BloomTech (formerly Lambda School) — Full Stack Web Development</b>", body),
		Paragraph("Oct 2021 – Apr 2022 • Led 80+ student study group and hosted weekly tech talks.", body),
	]

	out = PUBLIC / v["file"]
	doc = SimpleDocTemplate(
		str(out),
		pagesize=letter,
		leftMargin=0.85 * inch,
		rightMargin=0.85 * inch,
		topMargin=0.45 * inch,
		bottomMargin=0.4 * inch,
		title="Aaron Mendez — Resume",
		author="Aaron Mendez",
	)
	doc.build(story)
	pages = doc.page
	print(f"wrote {out.name} ({pages} page{'s' if pages != 1 else ''})")
	if pages != 1:
		raise SystemExit(f"{out.name} is {pages} pages; trim it back to one.")


for variant in VARIANTS.values():
	build(variant)
