# AGENTS.md — AI Maintainer & Contributor Guide

This repository powers **[jigyasa-grover.github.io](https://jigyasa-grover.github.io/)** — the official personal website, technical journal, and inbound collaboration hub of **Jigyasa Grover**.

## 1. Repository Layout

- `index.html`: Flagship homepage (`/`).
- `_pages/`: All standalone route templates and machine-readable GEO/WebMCP endpoints (`404.html`, `about.html`, `advisory.html`, `blog.html`, `experience.html`, `highlights.html`, `links.html`, `partnerships.html`, `press.html`, `projects.html`, `publications.html`, `speaking.html`, `teaching.html`, `work-with-me.html`, `llms.txt`, `well-known-llms.txt`, `llms-full.txt`, `agent-context.json`). Every file in `_pages/` declares an explicit `permalink:`.
- `_data/`: Single source of truth YAML datasets:
  - `identity.yml`: Canonical `Person` entity (`#person`), short/medium bios, career roles, education, booking links (`Intro`, `Passionfroot`, `Naano`, `8x`), and `sameAs` profile URLs.
  - `navigation.yml`: Header and footer menus.
  - `pillars.yml`: Six collaboration pillars surfaced on `/` and `/work-with-me/`.
  - `partnerships.yml`: Developer sponsorship surfaces, Full-Stack Launch Bundle comparison matrix, and partnership brief checklist rendered on `/partnerships/`.
  - `courses.yml`: LinkedIn Learning / Udacity courses, live corporate workshops, engagement modes, 6-domain production capability matrix, and `training_clients`.
  - `learning_tracks.yml`: Curated end-to-end production AI/ML reading & repo tracks rendered on `/blog/` and `/projects/`.
  - `speaking.yml`: Featured Google I/O keynote, signature talk abstracts, and conference appearances.
  - `projects.yml`: Featured and archival engineering systems and open-source repos.
  - `github.yml`: Public GitHub profile metrics, achievements, organizations, and pinned upstream FOSS / course repos.
  - `publications.yml`: *Sculpting Data for ML* monograph, Springer chapters, ACM papers, and editorial reviewing.
  - `recognition.yml`: 14× awards, media features, visual highlights gallery (with per-photo `focal` coordinates), and brand partners.
  - `updates.yml`: Curated high-profile press, award, keynote & career milestones (2017–2026).
  - `social_feed.yml`: Unified LinkedIn, X (Twitter), Instagram, and YouTube feed rendered on `/`, `/highlights/`, and `/partnerships/`.
  - `testimonials.yml`: Verified verbatim reviews and platform ratings (`Intro`, `LinkedIn Learning`, `Goodreads`) rendered via `_includes/testimonials-grid.html`.
  - `posts_meta.yml`: Curated summaries, categories, and tags for the 36 indexed technical & open-source articles.
  - `faqs.yml`: Structured Q&A blocks rendered visually via `_includes/faq-section.html` and injected into `FAQPage` JSON-LD via `_includes/schema-graph.html`.
- `_posts/`: Preserved Markdown technical articles & self-hosted historical WordPress archive (`permalink: /:title/`; 36 indexed essays + 57 `archival: true, noindex: true, sitemap: false` early 2015–2017 entries + `/archive/`).
- `_includes/post-md/`: Auto-generated GFM full-article Markdown twins synced from `_posts/` via `python3 scripts/sync_markdown_twins.py` (never hand-edit directly; edit `_posts/*.md` and re-sync).
- `_layouts/` & `_includes/`: Semantic HTML5 layouts (`default.html`, `page.html`, `post.html`), SEO/OpenGraph head tags (`head-seo.html`), connected JSON-LD entity graph (`schema-graph.html`), header/footer, booking platforms, testimonials grid, and contact form.
- `_sass/` & `assets/css/style.scss`: Editorial design system (`_tokens.scss`, `_base.scss`, `_layout.scss`, `_components.scss`, `_post.scss`, `_syntax.scss`).
- `assets/js/site.js`: Progressive-enhancement vanilla JS (theme toggle, mobile nav, post TOC & code copy buttons, blog search/filter, validated anti-spam inquiry form, and W3C WebMCP `document.modelContext` tool registration).
- `assets/images/`: Web-optimized photography (`opt/`) and high-resolution downloadable press portraits (`press/`).
- `images/`: Legacy static image directory retained strictly at `/images/...` so existing blog posts and external backlinks never 404.
- `scripts/audit_site.py`: Zero-dependency Python 3 build & SEO/GEO verification suite.
- `scripts/sync_markdown_twins.py`: Syncs `_posts/*.md` into clean GFM partials under `_includes/post-md/` for `index.md` agent/reader endpoints.

## 2. Hard Invariants (Never Violate)

1. **Preserve Permalinks & Static Root Files**:
   - Never break `permalink: /:title/` for `_posts/`, `/about`, `/ads.txt`, `/robots.txt`, `/llms.txt`, `/.well-known/llms.txt`, `/llms-full.txt`, `/agent-context.json`, or `jekyll-redirect-from` aliases (`/collaborate/`, `/contact/`, `/workshops/`, `/courses/`, `/projectsDepricated/`).
   - Never delete or rename files inside `images/` referenced by historical posts.
2. **Data-First Updates**:
   - Update biographical facts, courses, speaking appearances, awards, or corporate training partners in `_data/*.yml` rather than duplicating prose across templates—this keeps HTML pages, JSON-LD `@graph`, `/llms.txt`, `/llms-full.txt`, and `/agent-context.json` automatically synchronized.
3. **Design System & Editorial Prose Discipline**:
   - Place layout, spacing, and component styling in `_sass/_layout.scss` or `_sass/_components.scss` rather than inline `style="..."` attributes (inline `object-position` is reserved strictly for per-photo focal cropping).
   - Avoid unspaced prose em dashes (`word—word`) in headlines, bios, leads, and YAML copy; use crisp human punctuation (commas, colons, periods, or parentheses) instead.
4. **Mandatory Verification Before Commit**:
   - Always run `make audit` (or `bundle exec jekyll build --trace && python3 scripts/audit_site.py`) and confirm **0 errors** before committing.
5. **Commit Message Convention**:
   - Always format commit messages as `<type>(<scope>): <lowercase concise summary>` (allowed types: `feat`, `fix`, `polish`, `content`, `style`, `docs`, `chore`), e.g., `feat(seo): add IndexNow automation & sitemap lastmod` or `polish(home): streamline hero copy`.

## 3. Blog Writing, Technical Figures & Diagrams (Jigyasa Voice × Zhuang Liu Lab Standard)

Reuse the globally installed **`zlab-paper-craft` plugin** (`~/.gemini/config/plugins/zlab-paper-craft/`) rather than copying guide files into this repository. It fuses Jigyasa Grover's authentic voice with Zhuang Liu Lab @ Princeton's [Writing Guide](https://github.com/zlab-princeton-internal/writing-guide) and [Figure & Table Guide](https://github.com/zlab-princeton-internal/figure-guide) (CC BY 4.0; ref post: `https://x.com/liuzhuang1234/status/2133331389726736708`, Dec 16, 2026) via three skills:

- **`jigyasa-writing-craft` skill (default for `_posts/`):** Calibrates prose and visuals to **Register R2 (Technical Blog & OSS Deep Dives)**, or **R1** when adapting academic/SSRN writeups.
  - **Voice Signatures (Keep):** Conflict-first opener (`G.3`), 1-line dual-side practitioner credibility, at most one coined mental model per essay (`G.1`), **signature single trailing emoji on blog post `title:`** (keep `seo_title` plain text for SERPs/LLMs and keep body prose clean), radical epistemic humility with explicit limitations and closed/failed paths (`G.5`, `S.6`, `S.7`), short parallel contrast thesis lines (`G.2`), and zero AI clichés or self-praise (`L.6`, `L.2`: no `delve`, `underscore`, `tapestry`, `paramount`, `multifaceted`, `pivotal`, `realm`, `novel`, `critical`, `great`, `groundbreaking`).
  - **Audited Drift Guardrails:** Cap prose dashes at `<= 4` per essay (`F.2`, with zero unspaced `word—word` em dashes anywhere per Hard Invariant #3); follow dense 25–35 word mechanism sentences with 6–12 word takeaways (`L.4`); keep one point per paragraph (`S.1`); avoid H4 headings and lone H3 subsections (`S.12`); keep hyphenation consistent (`F.1`), format `e.g.,` and `i.e.,` with trailing commas (`L.10`), and run a final typo check on every title and caption (`L.3`).
- **`paper-writing` skill (`G`–`D` & `LLM.1`):** When reviewing or auditing an existing draft in `_posts/`, run the deterministic linter first and propose **minimal, rule-coded edits** (`[F.2]`, `[L.4]`, `[S.12]`, `[L.2]`, `[L.10]`) instead of silently rewriting Jigyasa's prose unless explicitly asked to edit in place.
- **`paper-figures` skill (Blog-Native B1 Editorial Rule Plates & Tables):**
  - **Standalone Scan Rule:** A reader scanning only the key figures, tables, and detailed captions must grasp the core claims without reading body prose.
  - **B1 Editorial Rule Plate Framing (Financial Times / Stripe Press × Zhuang Liu Lab, Register R2):** Technical diagrams and charts sit **directly on the warm archival paper canvas (`#FAF8F5` light / `#121210` dark)** inside `.ed-plate` (`border-top: 2px solid var(--ink-primary)`, `border-bottom: 1px solid var(--rule-strong)`, `padding: 0.95rem 0 1.2rem`) with a left-aligned `Newsreader` `.ed-plate__title` and hairline divider. **Zero outer card box, zero drop shadows, zero colored left/top accent bars on sub-boxes, zero nested pastel card walls, and zero ALL-CAPS micro-eyebrows.** (Reserve Arial + `#1b76d2` / `#483e8c` strictly for R1 LaTeX/arXiv academic papers.)
  - **1:1 CSS Pixel Coordinate System (`viewBox="0 0 750 H"`):** Author every blog SVG at the exact `750px` desktop `.post-prose` column width with tight flush horizontal alignment (`0px` double-padding) so body copy renders at a crisp `11–12.5px` (1:1 CSS pixels) rather than downscaling.
  - **Typography & Color-Blind-Safe Palette (`_sass/_tokens.scss`):**
    - **Fonts:** `Newsreader` (`--font-serif`) for plate titles and hero metrics, `Plus Jakarta Sans` (`--font-sans`) for labels, ticks, legends, and cells, and `--font-mono` for code identifiers, flags, PR/issue refs, and timestamps.
    - **Restrained Ink Discipline (max 2 semantic inks + Obsidian/Stone per figure):** Pine Teal (`--verified: #1B4D44`) for primary / after / fix; Warm Stone (`--ink-muted: #5F5B53`, subtle fill `#F2EFE9`) for baseline / before / static; Editorial Carmine (`--accent: #9A1B38`) for alerts, cliffs, and regression gaps; Antique Brass (`--brass: #8F5706`, bright `#D99B26`) for thresholds; Obsidian Ink (`--ink-primary: #141413`, dark terminal readout `#171715` / `#24221F` dark mode). **Never use cold Material blue (`#1b76d2`), generic purple (`#483e8c`), or red-green pairs on blog visuals.**
  - **Inline SVG Embedding & Dark Mode:** Store canonical standalone SVGs in `assets/images/opt/<name>.svg` with embedded light-mode `<style>` fallbacks (`#FAF8F5` `.zfig-bg`) and `.zfig-*` scoped classes (never `<title>` inside inline `<svg>`; use `role="img" aria-label="..."`). Render them inside posts via `{% include figure-svg.html file="<name>.svg" title="..." alt="..." caption="..." %}` so Google Fonts and `[data-theme="dark"]` CSS tokens inherit natively. Run `python3 scripts/sync_markdown_twins.py` to mirror canonical SVGs into `_includes/svg/` and emit clean image links in `_includes/post-md/`.
  - **Slide Decks & Multi-Slide Walkthroughs (`.ed-deck`):** Never dump multiple presentation slide `<img>` tags inside a single `<p>` (which triggers portrait photo-triptych cropping). Wrap slide images inside `<div class="ed-deck" data-deck-title="...">` so `assets/js/site.js` progressively enhances them into a B1 uncropped 16:9 interactive slide viewer (`Prev`/`Next`, keyboard `←`/`→`, expandable 2-column 16:9 contact sheet, and synced full-screen lightbox) while preserving clean GFM image twins and a stacked no-JS fallback.
  - **Plots & Benchmarks:** Landscape aspect ratio, crisp **L-axes** (bottom + left only, clean top headroom so 100% lines/labels never touch a top frame), manual round ticks, faint warm dashed gridlines (`var(--rule-light)` / `var(--rule-strong)`), flat sharp unrounded bars, borderless canvas-masked callouts (`.zfig-mask`), clean units (`47.3 s`, not `47318.7 ms`), and borderless inline legends.
  - **Architecture, Triage & Comparison Diagrams:** Prototype **3–4 side-by-side HTML/SVG layout options** (`build_4up_html`) before polishing; prefer crisp open ink nodes (`rx="2"`), short sharp `#141413` orthogonal arrows, **pure booktabs horizontal-rule ledgers** for readouts/outcomes/comparisons instead of pastel sub-cards, and high-contrast dark terminal blocks (`#171715`) only for final synthesized outputs.
  - **Tables (Kaiming He / MAE Style):** Zero vertical lines, crisp horizontal header/footer rules, generous row spacing, `tabular-nums`, sentence-case headers, wrapping first-column labels (`min-width`/`max-width`, never `white-space: nowrap`), selective best-value bolding, and detailed captions below floats.
- **SEO, AEO, GEO & Agentic Indexing Standard (Every Indexed Post in `_posts/`):**
  Write and wire every flagship essay so traditional search engines (SEO), answer engines / AI Overviews (AEO), generative LLMs (GEO), and coding agents (`Claude Code`, `Cursor`, `Codex`, `Antigravity`) can index, chunk, and cite Jigyasa accurately without hallucinations:
  - **SEO (Search Visibility & Enforced `audit_site.py` Budgets):** Keep `seo_title` in `_data/posts_meta.yml` strictly `<= 68` chars (query-first + concrete payoff) and `summary` (meta description) `<= 165` chars (`110–165` on standalone pages). Use one `<h1>`, descriptive search-intent `##`/`###` headings (never vague `"Part 2"`), `last_modified_at: YYYY-MM-DD`, `og_image` + `og_image_alt` (with dimensions in `_data/og_images.yml`), non-empty `alt` / `aria-label` on every image/SVG, and 3–4 `related:` internal links.
  - **AEO (Answer Engine & Passage Extraction):** Place a self-contained **40–60 word `.ed-lead-thesis` blockquote** (or concise answer-first thesis) immediately after the conflict opener so answer engines and `SpeakableSpecification` (`h1`, `.post-summary-box`, `.faq-item__answer`) can extract a clean direct answer. Begin every major `##` section with a standalone 1–2 sentence claim that reads clearly when retrieved out of context as a RAG chunk (avoid pronoun-only openers like `"This brings us to..."`). Pair with scannable booktabs Markdown tables and **3–6 practitioner `faqs:`** in `_data/posts_meta.yml` (which auto-render visible Q&As and `FAQPage` JSON-LD).
  - **GEO (LLM Citation & Entity Grounding):** Populate `entities:` (`name`, schema `@type`, canonical `sameAs` URL) and `citations:` (primary papers, official docs, upstream PRs/issues) in `_data/posts_meta.yml` to wire `BlogPosting.about` and `BlogPosting.citation` into the canonical `#person` knowledge graph. Favor first-party measured benchmarks, exact software/hardware versions, month/year dates, and one named mental model over vague adjectives so LLMs preferentially cite the essay as primary evidence.
  - **Agentic Discovery (`text/markdown`, `llms.txt`, `SKILL.md` & WebMCP):** Always run `python3 scripts/sync_markdown_twins.py` so `/<slug>.md` / `/<slug>/index.md` (`<link rel="alternate" type="text/markdown">` and `BlogPosting.encoding`) stays in clean GFM with serialized tables and figure captions. Keep `_data/*.yml` as the single source of truth so `/llms.txt`, `/llms-full.txt`, `/agents.md`, `/agent-context.json`, `/.well-known/ard.json`, `/schemamap.xml`, `/feeds/schema-items.jsonl`, and `/api/v1/` stay synchronized, and link `repo_url:` / `skill_url:` whenever shipping code or Agent Skills (`SKILL.md`).
- **Post Authoring & Lint Workflow:**
  1. Edit canonical post source in `_posts/*.md` (never hand-edit `_includes/post-md/*.md`) and update `_data/posts_meta.yml` (`seo_title`, `summary`, `tags`, `entities`, `citations`, `faqs`, `related`, `md_url`, `repo_url` / `skill_url`).
  2. Re-sync Markdown twins & inline SVGs: `python3 scripts/sync_markdown_twins.py`
  3. Lint the clean Markdown twin (avoids HTML/BEM `--` false positives in `_posts/*.md`):
     `python3 ~/.gemini/config/plugins/zlab-paper-craft/skills/paper-writing/scripts/lint_paper.py _includes/post-md/<slug>.md --mode markdown`
  4. Verify full site build, SEO/GEO/JSON-LD, and link checks (`make audit`) before committing.
