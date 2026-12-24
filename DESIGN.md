---
name: Haikal Fitri Portfolio
description: A one-page résumé profile in navy ink and one link blue, set in labelled rows with 1px rules.
colors:
  ink: "#141c31"
  ink-dark: "#eef1f7"
  button-hover: "#26314f"
  button-hover-dark: "#c9d3e8"
  link: "#1f4cc4"
  link-dark: "#9fbaff"
  link-hover: "#153a9c"
  link-hover-dark: "#c6d6ff"
  selection: "#d7e1ff"
  selection-dark: "#2d4a8f"
  bg: "#ffffff"
  bg-dark: "#141c31"
  ink-2: "#384056"
  ink-2-dark: "#c9cfdc"
  muted: "#596075"
  muted-dark: "#a2aabd"
  rule: "#dde1ea"
  rule-dark: "#2c3651"
  rule-strong: "#a9b0c0"
  rule-strong-dark: "#56617f"
  tint: "#f4f6fa"
  tint-dark: "#1a2340"
  scrollbar: "#7f8699"
  scrollbar-dark: "#6e7a99"
  ink-print: "#000000"
  ink-2-print: "#222222"
  muted-print: "#444444"
  rule-print: "#bbbbbb"
  rule-strong-print: "#888888"
typography:
  display:
    fontFamily: "Schibsted Grotesk, Schibsted Fallback, system-ui, sans-serif"
    fontSize: "3.25rem"
    fontWeight: 700
    lineHeight: 1.05
    letterSpacing: "-0.025em"
  headline:
    fontFamily: "Schibsted Grotesk, Schibsted Fallback, system-ui, sans-serif"
    fontSize: "1.75rem"
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: "-0.015em"
  lead:
    fontFamily: "Schibsted Grotesk, Schibsted Fallback, system-ui, sans-serif"
    fontSize: "1.375rem"
    fontWeight: 400
    lineHeight: 1.45
  title:
    fontFamily: "Schibsted Grotesk, Schibsted Fallback, system-ui, sans-serif"
    fontSize: "1.1875rem"
    fontWeight: 600
    lineHeight: 1.35
  body-strong:
    fontFamily: "Schibsted Grotesk, Schibsted Fallback, system-ui, sans-serif"
    fontSize: "1.0625rem"
    fontWeight: 600
    lineHeight: 1.4
  body:
    fontFamily: "Schibsted Grotesk, Schibsted Fallback, system-ui, sans-serif"
    fontSize: "1.0625rem"
    fontWeight: 400
    lineHeight: 1.6
  label:
    fontFamily: "Schibsted Grotesk, Schibsted Fallback, system-ui, sans-serif"
    fontSize: "0.9375rem"
    fontWeight: 400
    lineHeight: 1.5
    fontFeature: '"tnum"'
  label-strong:
    fontFamily: "Schibsted Grotesk, Schibsted Fallback, system-ui, sans-serif"
    fontSize: "0.9375rem"
    fontWeight: 600
    lineHeight: 1.5
rounded:
  button: "0.375rem"
  circle: "50%"
spacing:
  column-max: "60rem"
  gutter: "clamp(1.25rem, 4vw, 2.5rem)"
  label: "10rem"
  label-wide: "12rem"
  gap: "2rem"
  gap-wide: "3rem"
  section-top: "clamp(2.5rem, 4vw, 2.75rem)"
  section-bottom: "clamp(2.75rem, 4.5vw, 3.5rem)"
  entry: "2rem"
  case-row: "1.125rem"
  row: "0.875rem"
components:
  button-primary:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.bg}"
    typography: "{typography.body-strong}"
    rounded: "{rounded.button}"
    padding: "0.625rem 1.25rem"
    height: "3rem"
  button-primary-hover:
    backgroundColor: "{colors.button-hover}"
    textColor: "{colors.bg}"
  button-secondary:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    typography: "{typography.body-strong}"
    rounded: "{rounded.button}"
    padding: "0.625rem 1.25rem"
    height: "3rem"
  button-secondary-hover:
    backgroundColor: "{colors.tint}"
    textColor: "{colors.ink}"
  text-button:
    textColor: "{colors.link}"
    typography: "{typography.body-strong}"
    height: "2.75rem"
  text-button-hover:
    textColor: "{colors.link-hover}"
  link:
    textColor: "{colors.link}"
  link-hover:
    textColor: "{colors.link-hover}"
  case-row:
    textColor: "{colors.ink}"
    typography: "{typography.title}"
    padding: "1.125rem 0"
  case-chevron:
    textColor: "{colors.ink-2}"
    rounded: "{rounded.circle}"
    size: "2rem"
  case-chevron-hover:
    backgroundColor: "{colors.tint}"
    textColor: "{colors.ink-2}"
  row-label:
    textColor: "{colors.muted}"
    typography: "{typography.label}"
  summary-row:
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    padding: "0.875rem 0"
  portrait:
    backgroundColor: "{colors.tint}"
    rounded: "{rounded.circle}"
    size: "7.5rem"
---

# Design System: Haikal Fitri Portfolio

## Overview

**Creative North Star: "The Labelled Record"**

The page is kept like a record. A narrow label column names each fact (a date, a skill area, a contact method, a group of case studies) and the content column beside it states the fact. Thin rules separate the rows. There are no cards or shadows, and the only saturated colour is the link blue.

It is a reading page at a calm density: one centred column of at most 60rem, 17px text on a 1.6 line height, and generous space above each section heading. One family, Schibsted Grotesk, sets everything at three weights. The structure is the conventional résumé profile (name, role, short bio, then work, experience, skills, education and contact as calm lists), chosen on purpose and played straight. The care goes into reading order, contrast, spacing and the surfaces the browser draws: selection, caret, scrollbar, focus ring and underline offset.

Light is the default. When the system is dark, the page takes the navy of the portrait's backdrop and every role keeps its job with a lighter value. There is no theme switch. On paper the page prints as a CV followed by every case study, open. It rejects the developer-portfolio costume the old site wore: terminal prompts, monospace labels, stat tiles, pill clouds, a glass header and numbered eyebrows.

**Key Characteristics:**
- One family, Schibsted Grotesk, at 400, 600 and 700, self-hosted with a metric-matched fallback.
- Navy ink (#141c31) taken from the portrait's backdrop, one link blue in the same hue, and greys tinted navy.
- Label-column rows and 1px rules, with no cards, shadows, pills or gradients.
- Underlined links, one solid button, one outline button and a 3px focus ring.
- Case studies open in place with one eased height reveal.
- The system picks light or dark, and print gives a CV.

## Colors

The palette is one navy hue. The ink, the link blue and every grey sit between hue 264 and 271 in OKLCH, so the page reads as navy on white, or pale ink on navy when the system is dark.

### Primary
- **Portrait Navy** (#141c31, `ink`): Headings and body text in light mode, and the fill of the solid button. It is the colour of the portrait's backdrop, and in dark mode it becomes the page itself (`bg-dark` holds the same value). 16.93:1 on white.
- **Frost** (#eef1f7, `ink-dark`): The dark-mode ink and the dark-mode fill of the solid button. 14.97:1 on Portrait Navy.
- **Dusk Navy** (#26314f, `button-hover`) and **Pale Steel** (#c9d3e8, `button-hover-dark`): The solid button under a pointer, in light and dark mode.

### Secondary
- **Cobalt** (#1f4cc4, `link`): Every link, the text buttons and their icons, the focus ring, the text caret and the tap highlight (Cobalt at 14%). 7.27:1 on white.
- **Deep Cobalt** (#153a9c, `link-hover`): Links and text buttons under a pointer, with the underline thickened to 2px.
- **Periwinkle** (#9fbaff, `link-dark`) and **Pale Periwinkle** (#c6d6ff, `link-hover-dark`): The same two roles in dark mode, 8.82:1 and 11.66:1 on Portrait Navy.
- **Ice Blue** (#d7e1ff, `selection`) and **Denim** (#2d4a8f, `selection-dark`): Selected text. The ink stays as the text colour.

### Neutral
- **Paper White** (#ffffff, `bg`): The light-mode page and the text on the solid button.
- **Slate** (#384056, `ink-2`) and **Pale Slate** (#c9cfdc, `ink-2-dark`): Secondary text: the bio, intros, case-study summaries, organisation lines, field names, the Contents title and the case-study chevrons. 10.31:1 and 10.84:1.
- **Navy Grey** (#596075, `muted`) and **Fog Grey** (#a2aabd, `muted-dark`): Labels and dates in the label column, the meta line under the role, notes, list markers and the footer. 6.26:1 and 7.27:1.
- **Hairline** (#dde1ea, `rule`) and **Hairline Navy** (#2c3651, `rule-dark`): The 1px rules that open each section and separate list rows.
- **Ring Grey** (#a9b0c0, `rule-strong`) and **Storm Grey** (#56617f, `rule-strong-dark`): The 1px ring around each case-study chevron, and the edge of the portrait in dark mode.
- **Mist** (#f4f6fa, `tint`) and **Midnight** (#1a2340, `tint-dark`): The hover fill of the outline button and the chevron ring, and the portrait's placeholder while the photo loads.
- **Pewter** (#7f8699, `scrollbar`) and **Dark Pewter** (#6e7a99, `scrollbar-dark`): The scrollbar thumb, on a track of the page colour.

The custom properties `--button`, `--button-ink` and `--focus` hold the same values as `ink`, `bg` and `link` in both themes and in print. Components use them, so the button and the focus ring can be retuned on their own. In print the palette turns to plain greys on white: Print Black (#000000, `ink-print`) for text and links, Print Grey (#222222, `ink-2-print`) and Print Label Grey (#444444, `muted-print`) for secondary text and labels, Print Rule (#bbbbbb, `rule-print`) for the rules, and Print Ring (#888888, `rule-strong-print`) for the portrait's edge when the page is printed from a dark-mode system.

### Named Rules
**The One Blue Rule.** Cobalt marks only what can be acted on: links, text buttons, the focus ring and the caret. Headings, labels, rules and the case-study chevrons stay navy or grey.

**The Navy Tint Rule.** Every grey carries the navy hue. A pure neutral grey appears only in print.

**The System Theme Rule.** The page follows the operating system's light or dark setting and has no switch. Dark mode keeps every role and swaps each token for its `-dark` counterpart, and text stays above 4.5:1 on both grounds.

## Typography

**Display Font:** Schibsted Grotesk (with Schibsted Fallback, then system-ui, sans-serif)
**Body Font:** Schibsted Grotesk (same stack)
**Label/Mono Font:** None. Labels use the same family, and there is no monospace.

**Character:** A plain, sturdy grotesque at three weights: bold for the name and section headings, semibold for titles, field names and buttons, and regular for running text and dates. It is self-hosted as one variable Latin woff2 (weights 400 to 900, upright only), preloaded and swapped in. The fallback is local Arial, Liberation Sans or Helvetica tuned to Schibsted's metrics (size-adjust 105.6%, ascent 92.5%, descent 24.4%), so the swap does not move the page.

### Hierarchy
- **Display** (700, `clamp(2.25rem, 1.6rem + 2.6vw, 3.25rem)`: 36px up to 400px wide, 52px from about 1015px; line-height 1.05; letter-spacing -0.025em): The name, once.
- **Headline** (700, `clamp(1.5rem, 1.3rem + 0.8vw, 1.75rem)`: 24px up to 400px wide, 28px from 900px; line-height 1.2; letter-spacing -0.015em): Section headings.
- **Lead** (400, `clamp(1.1875rem, 1.05rem + 0.6vw, 1.375rem)`: 19px up to about 367px wide, 22px from about 867px; line-height 1.45; up to 36em wide): The scope sentence under the name.
- **Title** (600, 1.1875rem / 19px; line-height 1.35, or 1.3 in case-study rows): Job titles, case-study titles and sub-headings. The role line under the name uses this size at 400 with a 1.4 line height.
- **Body strong** (600, 1.0625rem / 17px; line-height 1.4): Entry titles under Education and certifications, the case-study group headings and skill areas in the label column, project names under Earlier work, and button text. Line height varies with the context: 1.35 on group headings, 1.5 on skill areas, 1.6 on project names and 1.2 on buttons.
- **Body** (400, 1.0625rem / 17px; line-height 1.6, or 1.5 in case-study summaries): All running text. The bio, bullets, entry text and case-study fields stop at 64ch; summaries, intros and the earlier-work note at 62ch.
- **Label** (400, 0.9375rem / 15px; line-height 1.5): Dates and contact methods in the label column, set with tabular figures, and the meta line under the role. Notes, the copy status and the footer use the same size on the body line height.
- **Label strong** (600, 0.9375rem / 15px; line-height 1.5): Case-study field names and the Contents title, in Slate.

Text sizes step 15, 17 and 19px. Only the lead, the section headings and the name are fluid. Body to title is a small step (17 to 19px, 1.12:1), so the semibold weight does most of the work of separating a title from the text under it. Headings and the role line wrap in balanced lines; paragraphs, list items and field values use pretty wrapping.

### Named Rules
**The One Family Rule.** Schibsted Grotesk sets everything at 400, 600 and 700. No second face, no monospace, no italics (the font has none) and no uppercase or letter-spaced labels.

**The Tabular Dates Rule.** Text in the label column uses tabular figures, so date ranges line up from row to row.

## Layout

One centred column, with two-column rows inside it.

- **Column:** at most 60rem wide, with a gutter of `clamp(1.25rem, 4vw, 2.5rem)` on each side: 20px on phones, 40px from 1000px.
- **Rows:** below 46rem (736px) everything is one column, the label stacked above its content with 0.5rem between them. From 46rem a 10rem label column sits beside the content column, 2rem apart. From 64rem (1024px) the label column is 12rem and the gap 3rem; at 1440px wide that is 192px, 48px and 720px.
- **Sections:** each opens with a 1px rule, then `clamp(2.5rem, 4vw, 2.75rem)` above the heading and `clamp(2.75rem, 4.5vw, 3.5rem)` after the last row. Section headings and intros span the full column, and the rows sit under them.
- **Rhythm:** a section heading has 40 to 44px above it and 12px to its intro. Rows in scannable lists are padded 0.875rem (14px) top and bottom, and case-study rows 1.125rem (18px). Job and qualification entries are 2rem apart. Lines that belong to a title (organisation, summary, meta line) sit 0.125rem to 0.375rem under it.
- **Profile:** from 46rem the portrait and the Contents list share the label column, and the name, role, scope sentence, buttons, links and bio fill the content column. On phones the same order stacks, with Contents after the bio. The bio follows the buttons and links in the source at every width, so an action is on a phone's first screen.
- **Sticky group titles:** from 46rem each case-study group's title sticks 1.5rem below the top of the window while its rows scroll past. Nothing else is sticky.
- **Reading order:** source order is visual order, with one exception. In Experience the dates follow the job title in the source, so screen readers hear the title first, and the `order` property draws them in the label column, or above the title on phones.
- **Containers:** case-study fields and the earlier-work list switch to two columns when their own box is at least 34rem wide (field names in a 7.5rem column, 1.5rem from the values).
- **Print:** a 9.5pt base size and a 9rem label column with a 1.5rem gap. The CV parts print first (experience, skills, education and certifications, contact), then Selected work from a new page with every case study open. Buttons, link rows, Contents and chevrons are hidden, a contact line appears under the name and role, and links whose text is not their address print the address after the text.

### Named Rules
**The Label Column Rule.** Below each section's heading and intro, content sits in rows: what the fact is on the left (a date, an area, a contact method, a group), the fact on the right. On phones the label stacks above.

**The Hairline Rule.** A 1px rule opens every section and separates the rows of a list made for scanning (case studies, earlier work, skills, contact). Longer entries (jobs, qualifications) are separated by space alone.

## Elevation & Depth

The page is flat. There are no shadows and no raised or layered surfaces; hierarchy comes from weight, size, the label column and 1px rules. State shows as colour: a Mist fill under the pointer on the outline button and the chevron ring, Dusk Navy on the solid button, a darker blue and a thicker underline on links, and a 3px focus ring.

### Named Rules
**The Flat Page Rule.** Nothing casts a shadow and nothing sits on a card. A hover or focus state changes a colour, an underline or an outline, and nothing lifts or moves.

## Shapes

Square by default. Rules, rows and sections have square ends, and there are no containers to round. Two radii exist:

- Gently rounded corners (0.375rem, 6px) on the two buttons, and on the 1px frame that text buttons gain in Windows contrast themes.
- Full circles (50%) for the portrait (5rem on phones, 7.5rem from 46rem, 5.5rem in print) and the 2rem ring around each case-study chevron.

Icons are drawn line icons: a chevron, a copy icon and a download arrow, each with a 1.5px rendered stroke and round joins, in the colour of the text they sit with. The chevron and copy icons are CSS masks filled with `currentColor`, and the download arrow is inline SVG. In forced-colours mode the masked icons are painted in the system's text colours.

### Named Rules
**The Two Radii Rule.** A corner is square, rounded 0.375rem on a button, or fully round on the portrait and the chevron ring. Nothing else is rounded.

## Components

### Buttons
Plain and few: one solid and one outline, both in the profile.
- **Shape:** gently rounded corners (0.375rem), a 1px border, at least 3rem (48px) tall, padding 0.625rem 1.25rem, 17px semibold text on a 1.2 line height.
- **Primary (solid):** Portrait Navy fill and border with white text (`--button`, `--button-ink`), or Frost with navy text in dark mode. An optional 18px leading icon sits 0.5rem from the label. Used once, for Download résumé.
- **Secondary (outline):** transparent, with a 1px ink border and ink text. Used once, for Email me.
- **Hover / Focus:** on pointer devices the solid button's fill and border move to Dusk Navy (Pale Steel in dark mode) and the outline button fills with Mist, over 160ms ease-out. Keyboard focus shows the 3px Cobalt ring at a 3px offset.

### Text buttons
- **Style:** Cobalt semibold text with a 16px drawn icon, after the label (chevron) or before it (copy). No border or padding, at least 2.75rem (44px) tall.
- **Hover:** Deep Cobalt with a 2px underline at a 0.2em offset, like a link.
- **Use:** Open all / Close all beside the Selected work heading (the label flips and the chevron turns 180° on the reveal curve), and Copy address beside the email address in Contact, with a status line in Navy Grey ("Address copied"). Both appear only when the script can make them work.
- **Forced colours:** they gain a 1px frame in the system button colour, 0.375rem corners and 0.625rem side padding.

### Links
- **Style:** Cobalt with a 1px underline at a 0.2em offset, everywhere: in running text, in link rows and in lists.
- **Hover:** Deep Cobalt and a 2px underline, with no transition.
- **Link rows:** the profile's secondary contacts (the Word résumé, LinkedIn, GitHub, WhatsApp and the phone number) are plain links in a wrapping row, 1.5rem apart, with 0.5rem of padding above and below for a target about 43px tall.

### Navigation
- **Contents:** a static list of the five sections under a 15px semibold "Contents" title in Slate. From 46rem it sits in the label column under the portrait as a vertical list of 15px links, 0.25rem of padding each; on phones it follows the bio and wraps inline, 1.5rem apart. It is never sticky, and there is no header bar.
- **In-page links:** they scroll smoothly unless reduced motion is set, and a link to a case study opens it.

### Case-study rows (signature component)
The page's one authored interaction: each case study is a disclosure row that opens in place.
- **Closed:** a 1px Hairline above each row and below the last, and 1.125rem of padding top and bottom. The title (19px semibold, line-height 1.3) sits over a one-sentence summary in Slate (17px, line-height 1.5, up to 62ch). A 2rem circular ring (1px Ring Grey) holds a 16px chevron in Slate; it spans both lines on the right, 1.25rem from the text.
- **Hover:** the title underlines (1px) and the ring darkens to Slate with a Mist fill.
- **Open:** the body reveals with an eased height transition (380ms on `cubic-bezier(0.16, 1, 0.3, 1)`) and the chevron turns 180° on the same curve. With reduced motion, or in a browser without the needed support, it opens at once.
- **Body:** a list of labelled fields (Problem, My role, Approach, Outcome and Skills and tools, plus Context, Lessons and a few others where a study needs them), 0.875rem apart. Field names are Label strong in Slate, and values are body text up to 64ch. Skills and tools are comma-separated text. From a 34rem container the names sit in a 7.5rem column, 1.5rem from the values; narrower, they stack.
- **Groups:** rows are grouped under a semibold heading in the label column (Infrastructure and networks, for example), which sticks while its rows scroll. A line under a closed row can carry links that work without opening it, such as the IT Hub demo; it hides when the row opens.
- **Print:** every row prints open.

### Labelled rows and entries
- **Ruled lists** (Skills, Contact): a 1px Hairline above the list and between rows, and 0.875rem of padding. Skill areas are labelled in Body strong ink, contact methods in Label Navy Grey. Values are comma-separated text, a single link or a line of plain text.
- **Entries** (Experience, Education and certifications): the label column holds the dates (or a status, such as In progress) in Label Navy Grey with tabular figures. The content column holds a title (Title in Experience, Body strong elsewhere), an organisation line in Slate 0.125rem below it, and either bullets or a short line of text. Bullets are indented 1.125rem with Navy Grey markers, 0.5rem apart, up to 64ch. Entries are 2rem apart, without rules.

### Portrait
- A round photo crop: 5rem on phones, 7.5rem from 46rem, with Mist behind it while it loads. In dark mode it gains a 1px Storm Grey edge, because the photo's backdrop is the page colour.

## Do's and Don'ts

### Do:
- **Do** put new content in label-column rows: a 15px Navy Grey label on the left (tabular figures for dates), the content on the right, stacking below 46rem.
- **Do** separate scannable lists with 1px `rule` lines and longer entries with 2rem of space.
- **Do** underline every link (1px at a 0.2em offset, 2px under a pointer) and keep Cobalt for what can be acted on.
- **Do** use the `-dark` counterpart of every token in dark mode, and check text against 4.5:1 on both grounds.
- **Do** keep the 3px Cobalt focus ring at a 3px offset on every control, buttons at least 3rem tall and text buttons at least 2.75rem.
- **Do** keep motion to the case-study reveal (380ms on `cubic-bezier(0.16, 1, 0.3, 1)`), 160ms colour changes on hover and smooth in-page scrolling, and drop all of it under reduced motion.
- **Do** draw icons as line SVG with a 1.5px rendered stroke in `currentColor`.
- **Do** keep the print stylesheet in step with new sections: CV parts first, case studies open from a new page, addresses printed after links.

### Don't:
- **Don't** add cards, shadows, pills or gradients.
- **Don't** bring back the developer-portfolio costume: terminal prompts, monospace labels, stat tiles, pill clouds, a glass header, numbered eyebrows or any small label set above a heading.
- **Don't** add a second typeface, italics, or uppercase letter-spaced labels.
- **Don't** add a light/dark switch or choose a theme for the visitor; the system setting decides.
- **Don't** make the Contents list sticky or turn it into a header bar.
- **Don't** colour headings, labels or rules blue.
- **Don't** add a third button style or a second solid button; other actions are links or text buttons.
- **Don't** draw rules or borders thicker than 1px. The heavier lines belong to state: the 2px hover underline and the 3px focus ring.
- **Don't** round corners other than the buttons (0.375rem) and the circles of the portrait and the chevron ring.
