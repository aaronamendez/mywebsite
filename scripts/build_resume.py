"""Builds public/Aaron_Mendez_Resume.pdf.

Usage (needs Python 3.10+ and reportlab):
    python3 -m venv .venv && .venv/bin/pip install reportlab
    .venv/bin/python scripts/build_resume.py
"""

from pathlib import Path

from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import KeepTogether, Paragraph, SimpleDocTemplate, Spacer

OUT = Path(__file__).resolve().parent.parent / "public" / "Aaron_Mendez_Resume.pdf"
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
	return KeepTogether(
		[Paragraph(title, entry), Paragraph(when, body), *[Paragraph(f"• {b}", bullet) for b in bullets]]
	)


def project(title: str, bullets: list[str]):
	return KeepTogether([Paragraph(title, entry), *[Paragraph(f"• {b}", bullet) for b in bullets]])


story = [
	Paragraph("Aaron Mendez", name),
	Paragraph("CTO / Founding Engineer / Full-Stack Engineer", body),
	Paragraph("Utah | (917) 553-2969 | aaronamendez1@gmail.com", body),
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
	Paragraph("<b>Frontend:</b> React, Next.js, Redux, TypeScript, Tailwind, Vite, Webpack, Cypress, Jest, Playwright", body),
	Paragraph("<b>Backend:</b> Node.js, Express, PostgreSQL, MySQL, Prisma, GraphQL, Docker, AWS (Terraform), Git", body),
	Paragraph("<b>AI:</b> Claude (Anthropic API, Agent SDK), OpenAI, multi-agent pipelines, MediaPipe, AWS Rekognition", body),
	Paragraph("<b>Tools:</b> Figma, Vercel, Netlify, Heroku, Stripe, Agile, HIPAA, Data Structures &amp; Algorithms, Architecture", body),
	Paragraph("EXPERIENCE", head),
	job(
		"Digitol Inc — CTO, Co-Founder",
		"Apr 2024 – Present · Remote",
		[
			f"Co-founded Digitol and built {link('https://digitol.io', 'digitol.io')} from scratch: HIPAA-compliant assisted living software (eMAR, "
			"care plans, incidents, staffing, compliance), in production across a handful of Michigan facilities.",
			"Worked directly with facility operators to shape the product; owned the entire stack: React (Vite), "
			"Node.js, PostgreSQL, AWS (Terraform).",
			"Integrated AI (ChatGPT) for report automation and secure document generation, plus AI capture that "
			"turns photos of Rx labels and intake packets into pre-filled records with human sign-off.",
			"Built a custom invoice engine, billing automation, audit logging, PII masking and RBAC.",
			"Led investor meetings, closed funding, ran standups, and built internal tooling + marketing page.",
		],
	),
	job(
		"Korr — Software Engineer",
		"Nov 2023 – Apr 2024 · New York, NY (Hybrid)",
		[
			"Contributed to InsurTech product development with strong backend focus.",
			"Enhanced product stability through modularization and scalable architecture.",
		],
	),
	job(
		f"Clover (Fiserv) — Software Engineer",
		"Jan 2023 – Nov 2023 · New Jersey, United States (Hybrid)",
		[
			"Built internal tooling in the Web Infrastructure Core Foundation team.",
			"Shipped production-grade infrastructure components for multiple engineering teams.",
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
		[
			"Reported to CEO during scaling of the Nuggs brand; reduced ops costs and supported hiring for key roles.",
		],
	),
	Paragraph("PROJECTS", head),
	project(
		f"{link('https://castvela.com', 'Castvela')} — Founder, Full-Stack Engineer · {link('https://castvela.com', 'castvela.com')}",
		[
			"Marketplace matching indie studios with Twitch, YouTube and Kick streamers via key and paid campaigns.",
			"Studio verification via Steam page code or domain email; streamer sign-in via platform OAuth.",
			"Stripe escrow released on studio approval; per-streamer keys with live-stream checks; AI clip editing.",
		],
	),
	project(
		f"{link('https://evvai.vercel.app/', 'evvAI')} — Creator, Full-Stack Engineer · {link('https://evvai.vercel.app/', 'evvai.vercel.app')}",
		[
			"Medicaid presence verification; approved for a pilot with one of Arizona's largest care homes.",
			"Kiosk check-ins: live snapshot, geofence, passkey-bound devices, MediaPipe + Rekognition.",
			"SHA-256 hash chain with signed nightly seals; 837P claims scoring with Claude review.",
		],
	),
	project(
		f"{link('https://underdogdevs.dev', 'underdogdevs.dev')} — Full-Stack Developer",
		[
			"Replaced Okta with Auth0 across stack, cutting auth costs by 30%.",
			"Led engineering meetings, reviewed PRs, shipped new feature roadmap with stakeholders.",
		],
	),
	Paragraph("EDUCATION", head),
	Paragraph("<b>BloomTech (formerly Lambda School) — Full Stack Web Development</b>", body),
	Paragraph("Oct 2021 – Apr 2022 • Led 80+ student study group and hosted weekly tech talks.", body),
]

doc = SimpleDocTemplate(
	str(OUT),
	pagesize=letter,
	leftMargin=0.85 * inch,
	rightMargin=0.85 * inch,
	topMargin=0.45 * inch,
	bottomMargin=0.4 * inch,
	title="Aaron Mendez — Resume",
	author="Aaron Mendez",
)
doc.build(story)
print(f"wrote {OUT} ({doc.page} page{'s' if doc.page != 1 else ''})")
