---
version: 1
slug: "index-html"
primary_target: "index.html"
related_targets: ["CSS/style.css","javascript/script.js"]
---

## Scope and mode

Surface: the one-page portfolio (`index.html`, with `CSS/style.css` and `javascript/script.js`). Mode: **Persuade**: the visitor decides whether to shortlist Haikal and acts (résumé, email, phone/WhatsApp, LinkedIn).

## Audience, job, action, proof, constraints

- Malaysian recruiters/HR (skim, then résumé or email), technical hiring managers (open one or two case studies), regional/remote employers (need short Malaysian context).
- Proof: scope (about 150 users, HQ + 8 sites, IT and OT), twelve sanitised case studies (wording unchanged), the public IT Hub demo, PETRONAS results.
- Must keep: all twelve case studies and their wording; phone number and WhatsApp public. Photo and theme switch optional.
- Plain HTML/CSS/JS on GitHub Pages; no build step.

## Chosen direction

The canon, chosen by the user over the roll: a clean, conventional résumé-profile page held to GOV.UK-level clarity. Memorable moment: everything about him is legible at a glance, and any case study opens in place without leaving the page.

## Unresolved

- Whether the earlier analytics projects stay (kept for now as a short note).

## Direction contract

THESIS: A résumé-profile page played straight: the person, his scope and his work as calm labelled lists, readable in 30 seconds and deep on demand. It refuses the dev-portfolio template the old site wore: terminal prompt, mono labels, stat tiles, pill clouds, glass header, numbered eyebrows.

OWN-WORLD: White ground; ink #141c31, the navy of the portrait's backdrop; one link blue in the same hue; navy-tinted greys; 1px rules. No cards, shadows, pills or gradients. One family, Schibsted Grotesk 400/600/700, tabular figures for dates. Parts: label-column/content-column rows, disclosure rows with a drawn chevron, one solid ink button and one outline button, underlined links, a strong focus ring. Dark follows the system and turns the page into the portrait's navy.

STORY: Within seconds the visitor sees who he is, the scope he carries and how to reach him. Technical readers open any of the twelve case studies in place. Everyone ends at a contact list where each method is one tap.

FIRST VIEWPORT: Desktop: a 60rem centred column. The label column holds the round portrait; the content column holds the name (about 52px, bold), role and location lines, the scope sentence at about 22px, then [Download résumé] [Email me] with LinkedIn, GitHub and WhatsApp as plain links. "Selected work" and its first rows start above the fold. Mobile: same order stacked, buttons inside the first screen.

FORM: the canon card (category standard), chosen by the user over the roll; not on the grounded list. seed: 1cc0ac66b0619867. Craft bar: résumé-profile sites + GOV.UK clarity. Signature interaction: case studies open in place with an eased height reveal and an "Open all" control; printing gives a full CV with every case study open.

FINISH: unreviewed and undocumented is unfinished; this build ends with the finish review, the verdict, DESIGN.md, and every shipping raster carrying its provenance
