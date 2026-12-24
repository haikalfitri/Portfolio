"""Generate Haikal-Fitri-Resume.docx using python-docx."""

from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.shared import Pt, RGBColor, Cm

OUTPUT = Path(__file__).parent / "assets" / "Haikal-Fitri-Resume.docx"

PRIMARY = RGBColor(0x0F, 0x4C, 0x75)
ACCENT = RGBColor(0x32, 0x82, 0xB8)
MUTED = RGBColor(0x55, 0x55, 0x55)
BLACK = RGBColor(0, 0, 0)


def set_run(run, *, size=None, bold=None, italic=None, color=None, font="Calibri"):
    run.font.name = font
    if size is not None:
        run.font.size = Pt(size)
    if bold is not None:
        run.bold = bold
    if italic is not None:
        run.italic = italic
    if color is not None:
        run.font.color.rgb = color


def add_paragraph(doc, text="", *, size=10.5, bold=False, italic=False,
                  color=BLACK, align=None, space_after=2, space_before=0):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.space_before = Pt(space_before)
    if align is not None:
        p.alignment = align
    if text:
        run = p.add_run(text)
        set_run(run, size=size, bold=bold, italic=italic, color=color)
    return p


def add_bottom_border(paragraph, color_hex="3282B8", size="6"):
    p_pr = paragraph._p.get_or_add_pPr()
    pbdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), size)
    bottom.set(qn("w:space"), "1")
    bottom.set(qn("w:color"), color_hex)
    pbdr.append(bottom)
    p_pr.append(pbdr)


def add_section_heading(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    run = p.add_run(text.upper())
    set_run(run, size=11.5, bold=True, color=PRIMARY)
    add_bottom_border(p)
    return p


def add_bullet(doc, runs):
    """runs is a list of (text, {bold, italic, color, size}) tuples."""
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_after = Pt(1)
    p.paragraph_format.left_indent = Cm(0.6)
    for text, opts in runs:
        run = p.add_run(text)
        set_run(
            run,
            size=opts.get("size", 10),
            bold=opts.get("bold", False),
            italic=opts.get("italic", False),
            color=opts.get("color", BLACK),
        )
    return p


def add_bullet_text(doc, text):
    return add_bullet(doc, [(text, {"size": 10})])


def add_role(doc, title, meta):
    p_title = add_paragraph(doc, title, size=10.5, bold=True, color=BLACK, space_after=0)
    p_meta = add_paragraph(doc, meta, size=10, italic=True, color=MUTED, space_after=3)
    return p_title, p_meta


def add_skill_line(doc, label, value):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(2)
    run_label = p.add_run(f"{label}: ")
    set_run(run_label, size=10, bold=True, color=PRIMARY)
    run_value = p.add_run(value)
    set_run(run_value, size=10, color=BLACK)


def build(doc):
    # Margins
    for section in doc.sections:
        section.left_margin = Cm(1.6)
        section.right_margin = Cm(1.6)
        section.top_margin = Cm(1.4)
        section.bottom_margin = Cm(1.4)

    # Header
    add_paragraph(
        doc,
        "Muhammad Haikal Fitri Bin Hassim @ Husain",
        size=20,
        bold=True,
        color=PRIMARY,
        space_after=2,
    )
    add_paragraph(
        doc,
        "Engineer, Digital Infrastructure Support",
        size=11.5,
        color=ACCENT,
        space_after=4,
    )
    add_paragraph(
        doc,
        "+60 111 449 1024  |  haikalfitri.hassim@gmail.com  |  linkedin.com/in/muhdhaikalfitri",
        size=9.5,
        color=MUTED,
        space_after=2,
    )
    header_loc = add_paragraph(
        doc,
        "Kajang, Malaysia (willing to relocate)  |  haikalfitri.github.io/Portfolio",
        size=9.5,
        color=MUTED,
        space_after=4,
    )
    add_bottom_border(header_loc)

    # Profile
    add_section_heading(doc, "Profile")
    add_paragraph(
        doc,
        "Digital infrastructure engineer supporting about 150 users at an HQ and eight sites. Looks after the network, "
        "Proxmox servers, Microsoft 365, endpoint security and the systems the plants run on, such as SCADA and the "
        "weighbridge. Works to ISO/IEC 27001:2022 and CIS Benchmarks and automates routine IT work with PowerShell "
        "and Python. Before this, a year as a Business / System Analyst at PETRONAS.",
        size=10,
    )

    # Experience
    add_section_heading(doc, "Experience")

    add_role(doc, "Engineer, Digital Infrastructure Support", "Cypark Sdn Bhd  ·  2025 – Present")
    for item in [
        "Support about 150 users across HQ and eight sites, from laptop faults and software issues to Proxmox servers and backups; manage IT vendors.",
        "Manage the weighbridge system at the Ladang Tanah Merah waste-to-energy plant to avoid operational downtime.",
        "Maintain HPE and Aruba switching, VLAN segmentation and network documentation across HQ and remote "
        "sites, and configure Palo Alto (PAN-OS) firewall rules.",
        "Led the Splashtop remote access rollout to around 90 endpoints, covering almost all of HQ and the sites.",
        "Support OT/SCADA vulnerability assessments, and investigate incidents to find the root cause.",
        "Deployed ISO/IEC 27001:2022-aligned Intune and Defender for Endpoint policies with the implementation "
        "vendor; helped build them, ran UAT and resolve enrolment issues.",
        "Oversee the Intune enrolment project across HQ and the sites.",
        "Wrote a 137-control PowerShell audit script that checks critical workstations, such as the weighbridge and "
        "SCADA systems, against CIS Benchmarks and ISO 27001:2022.",
        "Built a PowerShell suite for onboarding, cleanup and disk monitoring; automate workflows with Power Automate.",
        "Building a Cloudflare web platform that takes about 20 paper and PDF forms, the asset inventory and a "
        "ticket system online for about 100 users, with Microsoft 365 sign-in, Graph data retrieval and email approvals.",
        "Built AI skills that turn notes into incident reports, security alerts, downtime notices and meeting minutes, "
        "and skills that help other staff work faster; estimated 80% fewer man-hours on these documents.",
        "Administer Microsoft 365, Entra ID and SharePoint: identity, Conditional Access, licensing and workspaces.",
        "Automated overseas access: staff who travel apply and can sign in from abroad for their trip dates only.",
        "Evaluate vendor proposals for site security and monitoring systems, weighing capex against "
        "managed-service options and flagging SLA and exit-clause risks.",
    ]:
        add_bullet_text(doc, item)

    add_role(doc, "Business / System Analyst (GEES)", "PETRONAS Carigali Sdn Bhd  ·  Jul 2023 – Jul 2024")
    for item in [
        "Analysed and reported on process flows for a Lean Six Sigma fuel-recoupment project, contributing to "
        "a 70% reduction in lead time and about 4,000 man-hours saved.",
        "Managed reporting for the Vessel Tracking System (VTS), contributing to a 25% lead-time improvement "
        "and about 71,280 man-hours saved.",
        "Led data integration for the Marine Intelligence System (MARSIS) to unify logistics data sources.",
        "Took part in User Acceptance Testing (UAT) of digital logistics tools before production rollout.",
    ]:
        add_bullet_text(doc, item)

    add_role(doc, "Web Developer Intern", "UiTM Technoventure  ·  Sep 2022 – Jan 2023")
    for item in [
        "Built web pages and forms with HTML, CSS and PHP, and managed the MySQL database for an internal web application.",
    ]:
        add_bullet_text(doc, item)

    # Education
    add_section_heading(doc, "Education")
    add_role(
        doc,
        "Bachelor of Information Systems (Hons.) — Intelligent Systems Engineering",
        "Universiti Teknologi MARA (UiTM) Shah Alam  ·  2019 – 2023  ·  CGPA 3.59 (First Class)",
    )
    add_role(
        doc,
        "Malaysian Matriculation Programme",
        "Kolej Matrikulasi Kelantan  ·  2018 – 2019  ·  CGPA 3.13",
    )

    # Technical Skills
    add_section_heading(doc, "Technical Skills")
    add_skill_line(
        doc,
        "Infrastructure",
        "Proxmox, HPE / Aruba Switching, VLAN Design, Palo Alto PAN-OS, pfSense, Wireshark, "
        "Remote Access (Splashtop), SCADA / OT Networks, Cloudflare, AWS (introductory)",
    )
    add_skill_line(
        doc,
        "Microsoft Platform",
        "Microsoft 365 Admin, Entra ID, Conditional Access, Intune, Defender for Endpoint, "
        "SharePoint, Power Automate, Microsoft Graph",
    )
    add_skill_line(
        doc,
        "Security and Compliance",
        "ISO/IEC 27001:2022, CIS Benchmarks, PDPA, Incident Response, Endpoint Hardening",
    )
    add_skill_line(
        doc,
        "Automation and Data",
        "PowerShell, Python, SQL, Git, Power BI, Excel, HTML / CSS / JavaScript",
    )

    # Personal Projects
    add_section_heading(doc, "Personal Projects")
    add_bullet(
        doc,
        [
            ("PC Health and Crash Analyzer", {"size": 10, "bold": True}),
            (
                " — Python/tkinter desktop tool packaged with PyInstaller for USB deployment; reads hardware specs "
                "and Event Logs, detects BSODs and hanging apps, checks Windows Update and BitLocker, and exports CSV/PDF.",
                {"size": 10},
            ),
        ],
    )
    add_bullet(
        doc,
        [
            ("Twitter Sentiment Analysis of Open Distance Learning (ODL)", {"size": 10, "bold": True}),
            (" — NLP, Pandas, RapidMiner, Power BI.", {"size": 10}),
        ],
    )

    # Certifications
    add_section_heading(doc, "Certifications")
    for item in [
        "2024  ·  PETRONAS Lean Six Sigma Yellow Belt.",
        "2024  ·  PETRONAS Citizen Analytics Certificate.",
    ]:
        add_bullet_text(doc, item)

    # References
    add_section_heading(doc, "References")
    add_paragraph(doc, "Available on request.", size=10)


def main():
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    doc = Document()
    build(doc)
    doc.save(OUTPUT)
    print(f"Wrote {OUTPUT}")


if __name__ == "__main__":
    main()
