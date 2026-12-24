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
  - **Voice Signatures (Keep):** Conflict-first opener (`G.3`), 1-line dual-side practitioner credibility, at most one coined mental model per essay (`G.1`), radical epistemic humility with explicit limitations and closed/failed paths (`G.5`, `S.6`, `S.7`), short parallel contrast thesis lines (`G.2`), and zero AI clichés or self-praise (`L.6`, `L.2`: no `delve`, `underscore`, `tapestry`, `paramount`, `multifaceted`, `pivotal`, `realm`, `novel`, `critical`, `great`, `groundbreaking`).
  - **Audited Drift Guardrails:** Cap prose dashes at `<= 4` per essay (`F.2`, with zero unspaced `word—word` em dashes anywhere per Hard Invariant #3); follow dense 25–35 word mechanism sentences with 6–12 word takeaways (`L.4`); keep one point per paragraph (`S.1`); avoid H4 headings and lone H3 subsections (`S.12`); keep hyphenation consistent (`F.1`), format `e.g.,` and `i.e.,` with trailing commas (`L.10`), and run a final typo check on every title and caption (`L.3`).
- **`paper-writing` skill (`G`–`D` & `LLM.1`):** When reviewing or auditing an existing draft in `_posts/`, run the deterministic linter first and propose **minimal, rule-coded edits** (`[F.2]`, `[L.4]`, `[S.12]`, `[L.2]`, `[L.10]`) instead of silently rewriting Jigyasa's prose unless explicitly asked to edit in place.
- **`paper-figures` skill (Charts, Architecture Diagrams & Tables):**
  - **Standalone Scan Rule:** A reader scanning only the key figures, tables, and detailed captions must grasp the core claims without reading body prose.
  - **Plots & Benchmarks:** Use `zlab_plot_style.py` for matplotlib charts: color-blind-safe palette (`#1b76d2` blue, `#483e8c` purple, `#dc8969` coral-orange, `#5c6670` neutral slate; **never red-green**), landscape aspect ratio, manual round ticks (never half-integers for integer counts), faint dashed grid (`#b0b0b0`), readable Arial/Helvetica labels matched to caption size, clean units (`47.3 s`, not `47318.7 ms`), and crisp vector `.svg`/`.pdf` output (reserve `.jpg`/`.png` for screenshots, photos, and editorial illustrations).
  - **Architecture & System Diagrams:** Render **3–4 side-by-side HTML/SVG layout options** (`build_4up_html`) before polishing; enforce clean academic style (pure black `#000` ink, thin borders, short sharp borderless arrows, regular-weight Arial/Helvetica, tight text-to-box fit, no drop shadows or ALL-CAPS micro-eyebrows). Export clean `.svg` for web posts (or exact-bbox vector `.pdf` via `html_to_vector_pdf.py` for papers/slides). Reserve `.ed-card` components for editorial callouts, timelines, and photo plates rather than technical architecture diagrams.
  - **Tables (Kaiming He / MAE Style):** Prefer zero vertical lines, crisp horizontal header/footer rules, generous row spacing, aligned numeric columns, sentence-case headers, selective best-value bolding, and detailed captions below floats.
- **Post Authoring & Lint Workflow:**
  1. Edit canonical post source in `_posts/*.md` (never hand-edit `_includes/post-md/*.md`).
  2. Re-sync Markdown twins: `python3 scripts/sync_markdown_twins.py`
  3. Lint the clean Markdown twin (avoids HTML/BEM `--` false positives in `_posts/*.md`):
     `python3 ~/.gemini/config/plugins/zlab-paper-craft/skills/paper-writing/scripts/lint_paper.py _includes/post-md/<slug>.md --mode markdown`
  4. Verify full site build & checks (`make audit`) before committing.
