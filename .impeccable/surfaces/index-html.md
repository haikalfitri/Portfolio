---
version: 1
slug: "index-html"
primary_target: "index.html"
related_targets: ["CSS/style.css","javascript/script.js"]
---

## Scope and mode

Surface: the one-page portfolio (`index.html`, with `CSS/style.css` and `javascript/script.js`). Mode: **Persuade**: the visitor decides whether to shortlist Haikal and acts (resume, email, phone/WhatsApp, LinkedIn).

## Audience, job, action, proof, constraints

- Malaysian recruiters/HR (skim, then resume or email), technical hiring managers (open one or two case studies), regional/remote employers (need short Malaysian context).
- Proof: scope (about 150 users, HQ + 8 sites, IT and OT), twelve sanitised case studies (wording unchanged), the public IT Hub demo, PETRONAS results.
- Must keep: all twelve case studies and their wording; phone number and WhatsApp public. Photo and theme switch optional.
- Plain HTML/CSS/JS on GitHub Pages; no build step.

## Chosen direction

The canon, chosen by the user over the roll: a clean, conventional resume-profile page held to GOV.UK-level clarity. Memorable moment: everything about him is legible at a glance, and any case study opens in place without leaving the page.

## Unresolved

- Whether the earlier analytics projects stay (kept for now as a short note).

## Direction contract

THESIS: A resume-profile page played straight: the person, his scope and his work as calm labelled lists, readable in 30 seconds and deep on demand. It refuses the dev-portfolio template the old site wore: terminal prompt, mono labels, stat tiles, pill clouds, glass header, numbered eyebrows.

OWN-WORLD: White ground; ink #141c31, the navy of the portrait's backdrop; one link blue in the same hue; navy-tinted greys; 1px rules. No cards, shadows, pills or gradients. One family, Schibsted Grotesk 400/600/700, tabular figures for dates. Parts: label-column/content-column rows, disclosure rows with a drawn chevron, one solid ink button and one outline button, underlined links, a strong focus ring. Dark follows the system and turns the page into the portrait's navy.

STORY: Within seconds the visitor sees who he is, the scope he carries and how to reach him. Technical readers open any of the twelve case studies in place. Everyone ends at a contact list where each method is one tap.

FIRST VIEWPORT: Desktop: a 60rem centred column. The label column holds the round portrait and, under it, a static contents list (GOV.UK pattern: plain links to the sections, no sticky bar). The content column holds the name (about 52px, bold), the role line with Cypark glossed ("a renewable-energy company"), the location line, the scope sentence at about 22px, then [Download resume] [Email me] with Resume in Word, LinkedIn, GitHub, WhatsApp and the phone number as plain links, then a short bio (IT/OT, standards, a year at PETRONAS, glossed). "Selected work" and its first two rows start above the fold at 1440×900. Mobile: the same order stacked, so the buttons and links sit inside the first screen (390×664 with browser chrome); the contents list follows the bio.

FORM: the canon card (category standard), chosen by the user over the roll; not on the grounded list. seed:1cc0ac66b0619867. Craft bar: resume-profile sites + GOV.UK clarity. Signature interaction: case studies open in place with an eased height reveal and an "Open all" control; printing gives a full CV (profile with a contact line, experience, skills, education, contact) followed by every case study open, from a new page.

FINISH: unreviewed and undocumented is unfinished; this build ends with the finish review, the verdict, DESIGN.md, and every shipping raster carrying its provenance

## Amendments

- 2026-12-10, after finish review round 1 (disposition: fix); revised 2026-12-17 after the adversarial triage of that review. Contract changes, each from a confirmed finding:
  - The column is built at 60rem, as written above. It was 59rem; at 60rem the role line with the Cypark gloss fits on one line at 1440 and most desktop widths. Where it does not (below about 976px, and at 1024px, where the label column widens), it breaks into balanced lines, so no word is left alone (corrected 2026-12-18: the verdict pass found "company" alone on a second line at 954–974px and at 1024px). Widths are layout widths; where scrollbars take space, both ranges move up by the scrollbar width.
  - The role line glosses Cypark, the bio carries the IT/OT sentence, and the link row gains the phone number. PRODUCT.md principle 5 keeps the phone close; regional readers need to know what Cypark is.
  - A static contents list goes in the label column under the portrait, where it adds no height, and after the bio on phones. It is not a header and not sticky. The page runs 6 to 10 screens, and "hard to skim" is on the user's avoid list.
  - The bio moves after the buttons and links in the source, at every width, so an action is visible in the first screen of a phone with browser chrome. A source move rather than a phone-only reorder: phones show the desktop order, and screen readers read what is shown.
  - Print puts the CV parts first and the case studies after them, from a new page.
