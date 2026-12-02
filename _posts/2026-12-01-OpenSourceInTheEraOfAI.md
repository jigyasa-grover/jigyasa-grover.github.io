---
layout: post
type: blog
title: "Merge Conflict: Open Source in the Era of AI"
date: 2026-12-01 08:00:00 +0000
last_modified_at: 2026-12-03
comments: true
og_image: "/assets/images/opt/open-source-ai-era-cover.jpg"
og_image_alt: "Merge Conflict: Open Source in the Era of AI, hand-drawn wax crayon and colored-pencil editorial caricature of Jigyasa Grover with her teal latte cup surrounded by sketched carmine and teal git branches, fluttering pull-request pages, and paper airplanes"
redirect_from:
  - /open-source-in-the-era-of-ai/
---

![Merge Conflict: Open Source in the Era of AI, hand-drawn wax crayon and colored-pencil editorial caricature of Jigyasa Grover with her teal latte cup surrounded by sketched carmine and teal git branches, fluttering pull-request pages, and paper airplanes](/assets/images/opt/open-source-ai-era-cover.jpg){: width="1600" height="900" class="ed-light-art" fetchpriority="high"}

> In 2015, the friction of reading source code, mailing lists, and CI logs served as open source's built-in proof-of-work filter. In 2026, generative AI drove code production toward zero cost while human review stayed scarce, turning diagnosis, verification, and restraint into open source's real currency.
{: .ed-lead-thesis}

Last November, I clicked *Create pull request* on [`huggingface/transformers`](https://github.com/huggingface/transformers/pull/50267) to submit a three-line Cloud TPU speedup. Right beneath **What does this PR do?** in the pull-request template sat a stark **Code Agent Policy**: the repository was overwhelmed by agent-written PRs and issue comments, first-time contributors were barred from submitting code-agent PRs, and autonomous `"OpenClaw"`-style agents were asked not to open PRs or issues at all.

Eleven years earlier, at 1:00 AM on May 2, 2015 in India, I had refreshed Google Melange, seen my name next to a **Google Summer of Code** project for **FOSSASIA**, and woken up my family to celebrate. Back then, maintainers hunted for newcomers willing to wrestle with a broken build. Today, maintainers erect barricades just to find the humans inside their queues.

![May 2015 Google Summer of Code Melange acceptance listing Jigyasa Grover for FOSSASIA's sQuick project in Pharo](/assets/images/opt/oss-ai-melange-2015-card.jpg){: width="1984" height="654" class="ed-light-art" loading="lazy"}

*May 2015 on Google Melange: sQuick under FOSSASIA with mentors Sean DeNigris and Martin Bähr, back when maintainers hunted for newcomers willing to debug a live Smalltalk image.*

I have spent the decade since on both sides of the merge button: as a GSoC student and Pharo Consortium org admin, PyCon US Financial Aid Co-Chair, Linux Foundation program committee member, Google Developer Advisory Board member, and an AI tech lead shipping large-scale ML and agentic workflows in industry alongside upstream Hugging Face and PyTorch work. What is straining open source today is not bad AI syntax; frontier coding agents often emit cleaner boilerplate than a tired engineer at midnight.

The structural fault line is a **Throughput Asymmetry**: writing a plausible diff now costs pennies, while reviewing, testing, and maintaining it for five years still demands scarce human judgment. Opening a PR and reviewing one have always pulled in opposite directions. AI turned that quiet tension into an open merge conflict.

<figure class="ed-figure">
  <div class="ed-card ed-card--accent">
    <div class="ed-header">
      <div class="ed-eyebrow">2015 to 2026 Across Both Sides</div>
      <div class="ed-title">Building Code vs. Stewarding Communities</div>
    </div>
    <div class="ed-tl-legend">
      <span class="ed-tl-key ed-tl-key--build">Shipping Code &amp; Hardware Traces</span>
      <span class="ed-tl-key ed-tl-key--steward">Mentoring, Reviewing &amp; Governance</span>
    </div>
    <ul class="ed-tl-grid">
      <li class="ed-tl-col">
        <div class="ed-tl-era">2015–16</div>
        <div class="ed-tl-track ed-tl-track--build"><strong>2× GSoC (FOSSASIA)</strong> sQuick in Pharo, <code>loklak_server</code> (86 PRs/issues), Learn Smalltalk in Y Minutes.</div>
        <div class="ed-tl-track ed-tl-track--steward"><strong>GCI Mentor</strong> Reviewed teenage first-timers across FOSSASIA and Learn IT, Girl!.</div>
      </li>
      <li class="ed-tl-col">
        <div class="ed-tl-era">2017–19</div>
        <div class="ed-tl-track ed-tl-track--build"><strong>Research Porting</strong> Ported <code>cormas/cormas</code> (IRD Paris) &amp; <code>hashkat/hashkat</code> (NRC Canada).</div>
        <div class="ed-tl-track ed-tl-track--steward"><strong>Pharo Org Admin</strong> Ran Pharo GSoC cohort; Red Hat OSS Award; Open Source 101 keynote.</div>
      </li>
      <li class="ed-tl-col">
        <div class="ed-tl-era">2020–23</div>
        <div class="ed-tl-track ed-tl-track--build"><strong>Arctic Code Vault &amp; Production ML</strong> 2020 pre-LLM GitHub archive; billion-scale ML ranking systems.</div>
        <div class="ed-tl-track ed-tl-track--steward"><strong>PyCon US Co-Chair</strong> 3 yrs Financial Aid Co-Chair; co-authored <em>Sculpting Data for ML</em>.</div>
      </li>
      <li class="ed-tl-col">
        <div class="ed-tl-era">2024–26</div>
        <div class="ed-tl-track ed-tl-track--build"><strong>HF &amp; PyTorch</strong> Merged <code>peft#4099</code>; profiled <code>torch_tpu#6127</code> &amp; <code>transformers#50267</code>.</div>
        <div class="ed-tl-track ed-tl-track--steward"><strong>AI &amp; OSS Governance</strong> Org-wide AI tech lead; LF PCs, Google gDAB, LeadDev OSS writing.</div>
      </li>
    </ul>
  </div>
  <figcaption class="ed-caption">From 2015 to 2026 on both sides of the merge button: 245+ upstream PRs and issues alongside a decade of mentoring and governance.</figcaption>
</figure>

---

## 1. What Friction Quietly Protected

If your first programming experience included an agent that maps a 200-file repo in four seconds, it is easy to forget how much raw friction entering open source once demanded.

In late 2014, as an undergrad at Delhi Technological University, I self-taught Git from [*Pro Git*](https://git-scm.com/book/en/v2) and wandered into [Pharo](https://pharo.org/) and [FOSSASIA](https://fossasia.org/). Learning a live Smalltalk VM meant idling in `#pharo` IRC across time zones, reading [*Pharo by Example*](https://books.pharo.org/pharo-by-example/), and learning from mentors **Sean P. DeNigris** and **Martin Bähr (`eMBee`)**. Sean's note from [March 2015](https://jigyasa-grover.github.io/starting-with-smalltalk-pharo-spec/) stuck with me:

> "You have in your hands, not a programming language, but a live, dynamic, turtles-all-the-way-down environment... if you put in enough time and effort to actually think in it, it will help you program better in any language you use."
>
> — Sean P. DeNigris, [March 2015](https://jigyasa-grover.github.io/starting-with-smalltalk-pharo-spec/)

Every step required mechanical grit. Building sQuick in GSoC 2015 meant waiting two days for email approval on **CI Inria** just to hand-edit Jenkins shell scripts, alongside authoring [Learn Smalltalk in Y Minutes](https://learnxinyminutes.com/smalltalk/). Returning in 2016 with **Michael Peter Christen** on [`loklak/loklak_server`](https://github.com/loklak/loklak_server) (86 PRs and issues), I spent Community Bonding patching onboarding docs so the next student would not lose a week to local setup.

![Original August 2015 Jenkins Execute Shell build configuration on ci.inria.fr for Pharo continuous integration](/assets/images/wp-archive/2015/screenshot-from-2015-08-08-163906-13196ca9.png){: width="1200" height="686" class="ed-light-art" loading="lazy"}

*August 2015: hand-editing Jenkins shell scripts on `ci.inria.fr` after waiting two days for email approval. Tedious, and almost impossible to spam.*

That friction quietly did two essential jobs. First, wrestling with CI logs and live object images forced real apprenticeship. Second, it acted as an **implicit spam filter**: nobody survived three weeks of mailing lists and broken builds without genuine intent.

Because maintainers could trust that intent, they invested back generously. Months after GSoC 2015, FOSSASIA invited me to mentor teenagers in **Google Code-In**. Reviewing a student's hand-written patch on `fossasia/gci15.fossasia.org`, I could see exactly where their mental model slipped. Their effort was legible, turning review time into an investment in a person rather than a tax on my evening.

![Original January 2016 GitHub pull request thread on fossasia/gci15.fossasia.org #340 showing mentor jig08 merging a Google Code-In student's commit and exchanging thank-you notes](/assets/images/wp-archive/2016/screenshot-from-2016-01-08-221240-08f4dd8b.png){: width="1200" height="686" class="ed-light-art" loading="lazy"}

*January 2016 (`fossasia/gci15.fossasia.org#340`): legible human effort made mentoring energizing rather than forensic.*

Those early commits compounded across years of research porting, administering Pharo's GSoC cohort, and standing on stage at Red Hat Summit and the Google Mentor Summit.

![Jigyasa Grover on stage at Red Hat Summit 2017 in Boston receiving the Red Hat Women in Open Source Academic Award](/assets/images/wp-archive/2017/18341720_1338373192975886_9037540316727938953_n-cae680e6.jpg){: width="530" height="663" loading="lazy"} ![October 2017 Google Summer of Code Mentor Summit Pharo Consortium badge stacked with Former Student, GCI Mentor, Org Admin, and Tabs ribbons alongside gSoc(ks)](/assets/images/opt/oss-ai-gsoc-mentor-summit-2017.jpg){: width="896" height="897" loading="lazy"}

*First (May 2017): Red Hat Women in Open Source Academic Award in Boston. Second (Oct 2017): Pharo Org Admin badge and ribbons at the Google Mentor Summit, when a thoughtful written proposal still served as credible proof of readiness.*

That whole flywheel rested on one unspoken bargain: **effort created signal, and signal earned mentorship.** Over the last two years, generative AI snapped that bargain in half.

---

## 2. The 2025–2026 Rupture: Throughput Asymmetry

When generating a plausible 300-line pull request takes twenty seconds, the cost symmetry between writing code and verifying it breaks down.

<figure class="ed-figure">
  <div class="ed-card ed-card--accent">
    <div class="ed-header">
      <div class="ed-eyebrow">Structural Divergence</div>
      <div class="ed-title">Throughput Asymmetry: Authoring Cost vs. Review Capacity</div>
      <p class="ed-sub">Machine code generation fell roughly two orders of magnitude in unit cost while human review bandwidth remained flat.</p>
    </div>
    <div class="ed-asym-grid">
      <div class="ed-asym-panel ed-asym-panel--2015">
        <div class="ed-asym-era">2015 · Friction-Gated Symmetry</div>
        <div class="ed-meter-row">
          <div class="ed-meter-meta"><strong>Authoring effort per PR</strong><span class="ed-meter-val">High sweat (days–weeks)</span></div>
          <div class="ed-meter-track"><div class="ed-meter-fill ed-meter-fill--2015-auth"></div></div>
        </div>
        <div class="ed-meter-row">
          <div class="ed-meter-meta"><strong>Maintainer queue load</strong><span class="ed-meter-val ed-meter-val--verified">Balanced capacity</span></div>
          <div class="ed-meter-track"><div class="ed-meter-fill ed-meter-fill--2015-rev"></div></div>
        </div>
        <div class="ed-asym-badge">Supply-side friction pre-filtered noise before triage</div>
      </div>
      <div class="ed-asym-panel ed-asym-panel--2026">
        <div class="ed-asym-era">2026 · Agent-Accelerated Asymmetry</div>
        <div class="ed-meter-row">
          <div class="ed-meter-meta"><strong>Authoring cost per PR</strong><span class="ed-meter-val ed-meter-val--accent">Near-zero (seconds)</span></div>
          <div class="ed-meter-track"><div class="ed-meter-fill ed-meter-fill--2026-auth"></div></div>
        </div>
        <div class="ed-meter-row">
          <div class="ed-meter-meta"><strong>Incoming queue + audit debt</strong><span class="ed-meter-val ed-meter-val--accent">Overflow beyond capacity</span></div>
          <div class="ed-meter-track">
            <div class="ed-meter-fill ed-meter-fill--2026-cap"></div>
            <div class="ed-meter-fill ed-meter-fill--2026-debt"></div>
          </div>
        </div>
        <div class="ed-asym-badge ed-asym-badge--danger">Solid teal: fixed volunteer hours · Striped: unpaid verification debt</div>
      </div>
    </div>
    <div class="ed-asym-callout"><strong>The Fault Line:</strong> When producing a syntactically clean diff approaches zero cost, every unverified submission externalizes forensic debugging cost onto volunteer maintainers.</div>
  </div>
  <figcaption class="ed-caption">Illustrative divergence model: zero-cost authoring supply colliding with fixed maintainer hours.</figcaption>
</figure>

Independent 2026 telemetry confirms the squeeze. [GitHub Octoverse 2026](https://github.blog/news-insights/octoverse/octoverse-commits-pushes-reach-new-highs-in-2026-as-developers-build-with-agents/) recorded 34.3 billion commits and 1.3 billion merged PRs **across public and private repositories** in the 12 months ending September 2026, with agents initiating over 40% of pull requests by September (up from 17% in March). Private enterprise repos drive much of that volume, yet public open-source queues absorbed the spillover directly.

In parallel, [Linux Foundation Research (October 2026)](https://www.linuxfoundation.org/research/oss-development-gen-ai-era-2026) documented **19% to 52% time savings** across development tasks (up to 52% on code authoring), colliding with slower review cycles and a surge in estimated "AI slop." Only **45%** of surveyed projects had a formal AI policy (35% permitting AI-assisted contributions with rules, 10% banning them), leaving **55%** without formal guardrails.

<figure class="ed-figure">
  <div class="ed-card">
    <div class="ed-header">
      <div class="ed-eyebrow">Verified 2026 Telemetry</div>
      <div class="ed-title">Open Source Under Throughput Asymmetry</div>
    </div>
    <ul class="ed-kpi-grid">
      <li class="ed-kpi-cell">
        <div class="ed-kpi-val">&gt;40%</div>
        <div class="ed-kpi-label">GitHub PRs initiated by agents</div>
        <div class="ed-kpi-scope">Sept 2026, public + private repos (up from 17% in Mar).</div>
      </li>
      <li class="ed-kpi-cell">
        <div class="ed-kpi-val">25–31%</div>
        <div class="ed-kpi-label">Incoming OSS PRs estimated as slop</div>
        <div class="ed-kpi-scope">LF Research: 25% across all repos, 31% on large (50+ dev) repos.</div>
      </li>
      <li class="ed-kpi-cell">
        <div class="ed-kpi-val">64%</div>
        <div class="ed-kpi-label">Large-project maintainers report longer reviews</div>
        <div class="ed-kpi-scope">50+ contributor projects; 55% of projects lack an AI policy.</div>
      </li>
      <li class="ed-kpi-cell">
        <div class="ed-kpi-val">&lt;5%</div>
        <div class="ed-kpi-label">curl security bug-bounty reports valid</div>
        <div class="ed-kpi-scope">Down from ~15% before ending its 7-yr HackerOne bounty.</div>
      </li>
    </ul>
  </div>
  <figcaption class="ed-caption">Sources: <a href="https://github.blog/news-insights/octoverse/octoverse-commits-pushes-reach-new-highs-in-2026-as-developers-build-with-agents/">GitHub Octoverse 2026</a>, <a href="https://www.linuxfoundation.org/research/oss-development-gen-ai-era-2026">Linux Foundation Research</a> (Oct 2026), and <a href="https://daniel.haxx.se/blog/2026/01/26/the-end-of-the-curl-bug-bounty/">Daniel Stenberg on curl</a> (Jan 2026).</figcaption>
</figure>

We survived a dress rehearsal six years ago. During **Hacktoberfest 2020**, free t-shirt incentives triggered a global flood of trivial README PRs until DigitalOcean switched from default opt-out to opt-in (`hacktoberfest` topic or `hacktoberfest-accepted` label). Coding agents did not invent misaligned incentives; they industrialized Hacktoberfest 100× year-round.

Not every project breaks at the same speed. Using Nadia Eghbal's taxonomy from [*Working in Public*](https://stripe.press/book/working-in-public), **Stadiums** (millions of users backed by one to three core maintainers, such as `curl`, `tldraw`, `Hono`, and `Ghostty`) crack first. Corporate **Federations** can fund triage staff and CI automation; small **Clubs** rely on shared social context. Solo-maintained Stadiums sit directly in the blast radius.

Reviewing an unverified agent diff from a stranger is harder than reviewing a beginner's bug. A beginner's mistake exposes the exact conceptual gap you can teach into. An agent diff hides broken invariants behind fluent prose and tests that sometimes mock away the very edge case they claim to verify.

Sincere newcomers pay the price too. Put what an honest contributor feels beside what an exhausted reviewer sees in 2026:

<figure class="ed-figure">
  <div class="ed-conflict" role="group" aria-label="Illustrative merge conflict between an honest contributor and an overwhelmed maintainer">
    <div class="ed-conflict__marker ed-conflict__marker--contrib">&lt;&lt;&lt;&lt;&lt;&lt;&lt; contributor</div>
    <p class="ed-conflict__body ed-conflict__body--contrib">I read the codebase for two weeks, reproduced the bug on real hardware, and wrote this patch myself. Could you take a look?</p>
    <div class="ed-conflict__marker ed-conflict__marker--div">=======</div>
    <p class="ed-conflict__body ed-conflict__body--maint">I have more open PRs than weekend hours, and this diff reads identically to twenty generated ones I closed last month.</p>
    <div class="ed-conflict__marker ed-conflict__marker--maint">&gt;&gt;&gt;&gt;&gt;&gt;&gt; maintainer</div>
  </div>
  <figcaption class="ed-caption">An illustrative composite of the two voices heard across open source in 2026, not a quote from a single thread.</figcaption>
</figure>

Neither side is wrong. AI did not make contributing cheaper for honest newcomers; it made **being believed** more expensive. A thoughtful first patch from a 19-year-old in India now looks, on the surface, identical to a nine-second prompt output.

Across 2026, prominent maintainers across every layer of the stack moved away from default-open queues. When `tldraw` closed external PRs, Steve Ruiz asked the defining question: *"If writing the code is the easy part, why would I want someone else to write it?"* When Godot updated its policy on June 30, it drew a nuanced human line: banning vibe coding, large AI diffs, and AI-written issue prose while permitting disclosed minor assistance like autocomplete or regex.

<figure class="ed-figure">
  <div class="ed-card">
    <div class="ed-header">
      <div class="ed-eyebrow">2026 Ecosystem Policy Shift</div>
      <div class="ed-title">Six Projects, One Direction: From Default-Open to Explicit Trust</div>
    </div>
    <ul class="ed-resp-grid">
      <li class="ed-resp-card">
        <div class="ed-resp-head"><strong><a href="https://daniel.haxx.se/blog/2026/01/26/the-end-of-the-curl-bug-bounty/">curl</a></strong><span class="ed-resp-date">Q1 · Jan 2026</span></div>
        <div>Retired its 7-yr HackerOne bounty (&gt;$100K paid, 87 real flaws) after valid security reports fell under 5%.</div>
      </li>
      <li class="ed-resp-card">
        <div class="ed-resp-head"><strong><a href="https://tldraw.dev/blog/stay-away-from-my-trash">tldraw</a></strong><span class="ed-resp-date">Q1 · Jan 2026</span></div>
        <div>Auto-closed external pull requests to halt low-context agent loops from draining reviewer focus.</div>
      </li>
      <li class="ed-resp-card">
        <div class="ed-resp-head"><strong><a href="https://github.com/mitchellh/vouch">Ghostty</a></strong><span class="ed-resp-date">Q1 · Jan–Feb 2026</span></div>
        <div>Shipped strict <a href="https://github.com/ghostty-org/ghostty/blob/main/AI_POLICY.md"><code>AI_POLICY.md</code></a> in Jan, then launched deterministic <code>VOUCHED.td</code> gating in Feb.</div>
      </li>
      <li class="ed-resp-card">
        <div class="ed-resp-head"><strong><a href="https://ladybird.org/posts/changing-how-we-develop-ladybird/">Ladybird</a></strong><span class="ed-resp-date">Q2 · Jun 2026</span></div>
        <div>Closed public pull requests to safeguard browser security review bandwidth ahead of alpha.</div>
      </li>
      <li class="ed-resp-card">
        <div class="ed-resp-head"><strong><a href="https://godotengine.org/article/contribution-policy-2026/">Godot</a></strong><span class="ed-resp-date">Q2 · Jun 2026</span></div>
        <div>Banned vibe coding and AI-generated prose while permitting disclosed minor uses (autocomplete, regex).</div>
      </li>
      <li class="ed-resp-card">
        <div class="ed-resp-head"><strong><a href="https://github.com/honojs/hono">Hono</a></strong><span class="ed-resp-date">Q4 · Oct 2026</span></div>
        <div>Restricted PR creation to project collaborators after exploding PR volume swamped maintainer triage.</div>
      </li>
    </ul>
    <div class="ed-resp-banner">
      <blockquote>“This is not an anti-AI stance. This is an anti-idiot stance.”</blockquote>
      <div class="ed-resp-cite"><strong>Mitchell Hashimoto</strong>, creator of Ghostty and <code>mitchellh/vouch</code>. Ghostty's maintainers use AI daily; what broke was drive-by diffs shipped with zero human accountability.</div>
    </div>
  </div>
  <figcaption class="ed-caption">From curl and tldraw in Q1 through Ghostty's shift from prose policy to Vouch code, maintainers converged on explicit trust gates.</figcaption>
</figure>

Maintainers reached for blunt language out of genuine exhaustion after thousands of unvetted submissions. Still, seasoned stewards owe the ecosystem a calmer distinction: permanent cynicism toward strangers burns the exact apprenticeship ladder that built our own careers.

### The Positive Ledger (and Why “Synthetic Ping-Pong” Fails)

Focusing only on defense misses half the story. Used deliberately, models are already lifting real weight off maintainers when pointed at deterministic verification rather than prose theater:

- **Targeted triage appetite vs. burnout reality:** In the [October 2026 Linux Foundation survey](https://www.linuxfoundation.org/research/oss-development-gen-ai-era-2026), developers reported **up to 52% code-authoring time savings** alongside **78% openness to using GenAI for issue tracking and code-review tagging**, even as maintainer burnout overtook code quality as the `#1` worry on large repositories.
- **Autonomous defense finding real zero-days:** Against curl's wave of fake vulnerability reports sits genuine AI security defense. Google Project Zero and DeepMind's [Big Sleep](https://projectzero.google/2024/10/from-naptime-to-big-sleep.html) agent found an exploitable stack buffer underflow in an unreleased SQLite branch that continuous fuzzing via [OSS-Fuzz](https://github.com/google/oss-fuzz) missed, letting maintainers patch it the same day.
- **Why “Synthetic Ping-Pong” wastes everyone's time:** Where AI *fails* maintainers is symmetric prose combat. When a contributor's agent opens a 400-line diff, a repository's review bot posts 12 surface nitpicks, and the contributor's agent auto-patches them in ten seconds, both sides burn compute while zero human mental model is transferred. AI pays off upstream only when anchored to deterministic truth: regression bisection, CVE backport verification, and fuzz-harness synthesis.

### The GSoC Mirror: 2015–2026

Nowhere is the human squeeze clearer than in **Google Summer of Code**. Comparing only 2015 to 2026 leaves an obvious objection: in **2022**, Google expanded GSoC beyond university students to **all open-source newcomers aged 18+**. Did eligibility growth cause the flood?

Official [Google Open Source Blog](https://opensource.googleblog.com/) statistics settle the question. Proposals *fell* to 5,155 in 2022 after eligibility expanded, grew modestly in 2023–2024, and then hit a **2.59× vertical cliff in a single year** in 2025. Worse, volunteer mentor capacity peaked at **2,800+ in 2024** and **dropped roughly 29% (~800 volunteers lost)** over the next two cycles right as proposals surged past 23,000, pushing the load from **~3.3 proposals per mentor to ~11.7**.

<figure class="ed-figure">
  <div class="ed-card ed-card--accent">
    <div class="ed-header">
      <div class="ed-eyebrow">Official Google Open Source Blog Data (2015–2026)</div>
      <div class="ed-title">GSoC Proposals Hit a 2.6× Cliff While Mentors Fell 29%</div>
      <p class="ed-sub">Expanding eligibility to 18+ non-students in 2022 did not trigger the surge; agentic drafting in 2025–2026 drove proposals to 11.7× per mentor.</p>
    </div>
    <div class="ed-gsoc-legend">
      <div class="ed-gsoc-keys">
        <span class="ed-tl-key ed-tl-key--build">Proposals submitted</span>
        <span class="ed-tl-key ed-tl-key--steward">Volunteer mentors &amp; admins</span>
      </div>
      <span>Note: 2017–2021 omitted across axis break</span>
    </div>
    <div class="ed-gsoc-grid" role="group" aria-label="GSoC proposals, accepted contributors, volunteer mentors, and proposals per mentor ratio from 2015 to 2026">
      <div class="ed-gsoc-col">
        <div class="ed-gsoc-stage">
          <span class="ed-gsoc-count">6,409</span>
          <div class="ed-gsoc-bar ed-gsoc-bar--2015"></div>
        </div>
        <div class="ed-gsoc-year">2015</div>
        <div class="ed-gsoc-tag">Students only</div>
        <div class="ed-gsoc-foot">
          <span class="ed-gsoc-mentors">1,903 mentors</span>
          <span class="ed-gsoc-accepted">1,051 accepted</span>
          <span class="ed-gsoc-ratio">~3.4 / mentor</span>
        </div>
      </div>
      <div class="ed-gsoc-col">
        <div class="ed-gsoc-stage">
          <span class="ed-gsoc-count">7,543</span>
          <div class="ed-gsoc-bar ed-gsoc-bar--2016"></div>
        </div>
        <div class="ed-gsoc-year">2016</div>
        <div class="ed-gsoc-tag">Pre-LLM baseline</div>
        <div class="ed-gsoc-foot">
          <span class="ed-gsoc-mentors">2,524 mentors</span>
          <span class="ed-gsoc-accepted">1,206 accepted</span>
          <span class="ed-gsoc-ratio">~3.0 / mentor</span>
        </div>
      </div>
      <div class="ed-gsoc-break" aria-hidden="true"></div>
      <div class="ed-gsoc-col">
        <div class="ed-gsoc-stage">
          <span class="ed-gsoc-count">5,155</span>
          <div class="ed-gsoc-bar ed-gsoc-bar--2022"></div>
        </div>
        <div class="ed-gsoc-year">2022</div>
        <div class="ed-gsoc-tag">18+ opened (fell)</div>
        <div class="ed-gsoc-foot">
          <span class="ed-gsoc-mentors">1,882 mentors</span>
          <span class="ed-gsoc-accepted">1,209 accepted</span>
          <span class="ed-gsoc-ratio">~2.7 / mentor</span>
        </div>
      </div>
      <div class="ed-gsoc-col">
        <div class="ed-gsoc-stage">
          <span class="ed-gsoc-count">7,723</span>
          <div class="ed-gsoc-bar ed-gsoc-bar--2023"></div>
        </div>
        <div class="ed-gsoc-year">2023</div>
        <div class="ed-gsoc-tag">Early LLM era</div>
        <div class="ed-gsoc-foot">
          <span class="ed-gsoc-mentors">2,400+ mentors</span>
          <span class="ed-gsoc-accepted">967 accepted</span>
          <span class="ed-gsoc-ratio">~3.2 / mentor</span>
        </div>
      </div>
      <div class="ed-gsoc-col">
        <div class="ed-gsoc-stage">
          <span class="ed-gsoc-count">9,107</span>
          <div class="ed-gsoc-bar ed-gsoc-bar--2024"></div>
        </div>
        <div class="ed-gsoc-year">2024</div>
        <div class="ed-gsoc-tag ed-gsoc-tag--verified">Mentor peak</div>
        <div class="ed-gsoc-foot">
          <span class="ed-gsoc-mentors">2,800+ mentors</span>
          <span class="ed-gsoc-accepted">1,220 accepted</span>
          <span class="ed-gsoc-ratio">~3.3 / mentor</span>
        </div>
      </div>
      <div class="ed-gsoc-col ed-gsoc-col--cliff">
        <div class="ed-gsoc-stage">
          <span class="ed-gsoc-count">23,559</span>
          <div class="ed-gsoc-bar ed-gsoc-bar--2025"></div>
        </div>
        <div class="ed-gsoc-year">2025</div>
        <div class="ed-gsoc-tag ed-gsoc-tag--accent">2.6× AI cliff</div>
        <div class="ed-gsoc-foot">
          <span class="ed-gsoc-mentors">2,100+ mentors</span>
          <span class="ed-gsoc-accepted">1,280 accepted</span>
          <span class="ed-gsoc-ratio">~11.2 / mentor</span>
        </div>
      </div>
      <div class="ed-gsoc-col ed-gsoc-col--cliff">
        <div class="ed-gsoc-stage">
          <span class="ed-gsoc-count">23,371</span>
          <div class="ed-gsoc-bar ed-gsoc-bar--2026"></div>
        </div>
        <div class="ed-gsoc-year">2026</div>
        <div class="ed-gsoc-tag ed-gsoc-tag--accent">Mentors −29%</div>
        <div class="ed-gsoc-foot">
          <span class="ed-gsoc-mentors">2,000+ mentors</span>
          <span class="ed-gsoc-accepted">1,141 accepted</span>
          <span class="ed-gsoc-ratio">~11.7 / mentor</span>
        </div>
      </div>
    </div>
  </div>
  <figcaption class="ed-caption">Source: <a href="https://opensource.googleblog.com/">Google Open Source Blog</a> GSoC annual statistics (2015–2026). Note 2017–2021 omitted; 2023–2026 mentor counts published as floor estimates.</figcaption>
</figure>

In October 2026, researchers from Oregon State University, VCU, and Google published [*"Mentorship, Interrupted"*](https://arxiv.org/abs/2610.38167) (`arXiv:2610.38167`), detailing three fractures across mentor interviews and GSoC mailing lists: glossy proposals stopped proving readiness; interviewed mentors estimated **20% to 30% extra review time** even on disclosed AI patches; and organizations pulled core codebases out of spam-prone tracks (as [Wagtail excluded Wagtail core](https://wagtail.org/gsoc-apply) from GSoC). Meanwhile, coding agents quietly hollowed out the **`good first issue`** label, clearing 15-line starter bugs in twenty seconds and burning the stepping stone meant for genuine learners.

---

## 3. High-Signal Open Source in Practice: Profiling PyTorch on Cloud TPUs

When native PyTorch TPU support ([`torch_tpu`](https://github.com/google-pytorch/torch_tpu)) was open-sourced at PyTorch Conference 2026, I ported a standard Hugging Face `transformers` + `peft` LoRA fine-tuning loop (`Qwen/Qwen2.5-0.5B-Instruct`) onto a Cloud TPU `v6e-1` VM. Ask most coding agents for a PyTorch TPU script today and training-cutoff drift shows up immediately: they emit legacy `torch_xla` boilerplate or internal `PrivateUse1` hooks like `torch.tpu.is_available()`.

Even after fixing imports, my baseline script ran with zero exceptions while losing **2,537× against compiled steady state** (`47,318.7 ms/step` mean across six steps versus `18.6 ms/step`). Under `torch.compile(backend="tpu", dynamic=False)`, ragged sequence lengths from `padding=True` triggered five consecutive 44 to 77 second cold StableHLO XLA recompilations. Bucketing sequences to 128-multiples and keeping scalar `loss.item()` logging off the loop dropped eager execution to `456.5 ms/step`, still paying **12 hidden `transformers` host syncs** (two `aten::_local_scalar_dense` boolean readbacks per forward pass). Eliminating those 12 library syncs cut eager latency **2.06×** to `221.5 ms/step`, and cached static-shape `torch.compile(backend="tpu", dynamic=False)` reached **`18.6 ms/step` in post-warmup steady state** (11.9× faster than clean eager once one-time bucket compilation is amortized).

<figure class="ed-figure">
  <div class="ed-card ed-card--verified">
    <div class="ed-header">
      <div class="ed-eyebrow">Cloud TPU v6e-1 · Qwen2.5-0.5B LoRA</div>
      <div class="ed-title">Where the 47.3 Seconds Actually Went (Log-Scaled Waterfall)</div>
      <p class="ed-sub">Step-by-step latency drop from ragged XLA recompile thrash to static-shape compiled steady state on <code>torch_tpu 0.2.0</code>.</p>
    </div>
    <div class="ed-wf-list">
      <div class="ed-wf-stage">
        <div class="ed-wf-label"><strong>1. Ragged XLA compile thrash</strong> <span><code>padding=True</code> · 5 cold compiles (44–77s)</span></div>
        <div class="ed-wf-bar-wrap">
          <div class="ed-wf-bar-head"><span>6-step mean with recompiles</span> <span>47,318.7 ms/step</span></div>
          <div class="ed-wf-track"><div class="ed-wf-fill ed-wf-fill--s1"></div></div>
        </div>
      </div>
      <div class="ed-wf-delta">↓ −99.0% (103.7×) · Static 128-tile bucketing + remove loop <code>loss.item()</code></div>
      <div class="ed-wf-stage">
        <div class="ed-wf-label"><strong>2. Bucketed eager</strong> <span>128-tile shapes · 12 hidden HF syncs remain</span></div>
        <div class="ed-wf-bar-wrap">
          <div class="ed-wf-bar-head"><span>Eager baseline</span> <span>456.5 ms/step</span></div>
          <div class="ed-wf-track"><div class="ed-wf-fill ed-wf-fill--s2"></div></div>
        </div>
      </div>
      <div class="ed-wf-delta">↓ 2.06× faster · Short-circuit 12 <code>transformers</code> SDPA host syncs</div>
      <div class="ed-wf-stage">
        <div class="ed-wf-label"><strong>3. Eager, zero host syncs</strong> <span><code>transformers#50267</code> / TorchTPU Doctor patch</span></div>
        <div class="ed-wf-bar-wrap">
          <div class="ed-wf-bar-head"><span>Clean eager debugging</span> <span>221.5 ms/step</span></div>
          <div class="ed-wf-track"><div class="ed-wf-fill ed-wf-fill--s3"></div></div>
        </div>
      </div>
      <div class="ed-wf-delta">↓ 11.9× faster · Cached <code>torch.compile(backend="tpu")</code></div>
      <div class="ed-wf-stage ed-wf-stage--best">
        <div class="ed-wf-label"><strong>4. Compiled steady state</strong> <span>Amortized post-warmup · 2,537× vs. stage 1</span></div>
        <div class="ed-wf-bar-wrap">
          <div class="ed-wf-bar-head"><span>Production steady state</span> <span>18.6 ms/step</span></div>
          <div class="ed-wf-track"><div class="ed-wf-fill ed-wf-fill--s4"></div></div>
        </div>
      </div>
    </div>
  </div>
  <figcaption class="ed-caption">Measured on Cloud TPU <code>v6e-1</code> (<code>torch_tpu 0.2.0</code>). Full notebook and AST scanner in <a href="https://jigyasa-grover.github.io/TorchTPUDoctor/">TorchTPU Doctor</a>.</figcaption>
</figure>

Untangling that waterfall produced three distinct upstream outcomes that illustrate what earns trust today:

### Patching a Verified Bug (`huggingface/peft#4099`)

Tracing execution showed `peft.utils.other.infer_device()` walked a hardcoded vendor allowlist (`cuda`, `mps`, `mlu`, `xpu`, `npu`) and fell back to `'cpu'` on TPU VMs. I opened [`huggingface/peft#4099`](https://github.com/huggingface/peft/pull/4099) (linked to tracking issue [`#4101`](https://github.com/huggingface/peft/issues/4101)) adding `torch.accelerator` routing and unit tests. Narrow (+33 lines, 2 files), hardware-verified, and backed by 10 passing checks, it merged cleanly.

![Live GitHub screenshot of merged pull request huggingface/peft #4099 adding torch.accelerator TPU backend support to infer_device with 10 passing checks](/assets/images/opt/oss-ai-hf-peft-4099.png){: width="1600" height="1002" class="ed-light-art" loading="lazy"}

*November 2026 (`huggingface/peft#4099`): narrow, hardware-verified upstream bug fix (+33 lines, 2 files, 10 checks passing) merged into `huggingface:main`.*

### Filing Reproducible Traces Even When Closed (`google-pytorch/torch_tpu#6127`)

Instrumenting PyTorch's dispatcher with `TorchDispatchMode` caught two TPU-to-CPU boolean syncs (`aten::_local_scalar_dense`) per eager forward pass inside `transformers.masking_utils._ignore_causal_mask_sdpa`, documented with full stack traces in [`google-pytorch/torch_tpu#6127`](https://github.com/google-pytorch/torch_tpu/issues/6127).

The issue cleanly resolved as **`Closed as not planned`**: in the thread discussion, maintainer `yilingyuan` confirmed eager Python control-flow syncs are documented expected behavior (`torch.compile` is the intended zero-sync path) and `peft.infer_device()` belonged on Hugging Face's side. Clean hardware traces gave both teams a definitive boundary call in minutes.

![Cropped view of google-pytorch/torch_tpu issue #6127 showing the Closed as not planned status alongside TorchDispatchMode stack traces](/assets/images/opt/oss-ai-torch-tpu-6127-trace.png){: width="1140" height="808" class="ed-light-art" loading="lazy"}

*November 2026 (`google-pytorch/torch_tpu#6127`): reproducible hardware traces leading to a clean `Closed as not planned` boundary confirmation.*

### Knowing When Not to Merge (`huggingface/transformers#50267`)

I also opened [`huggingface/transformers#50267`](https://github.com/huggingface/transformers/pull/50267) showing the 2.06× eager speedup (`456.5 ms` → `221.5 ms/step`, dropping the 12 `transformers` syncs across 6 bucketed steps to 0). Highlighted in carmine below is Hugging Face's **Code Agent Policy** sitting directly inside the PR template.

Once maintainers confirmed `torch.compile(backend="tpu")` is the intended zero-sync contract, we closed `#50267` without merging. I kept the eager debugging patch inside [TorchTPU Doctor](https://jigyasa-grover.github.io/TorchTPUDoctor/) rather than adding special-case complexity to `transformers` core, and shipped a drop-in `SKILL.md` so coding agents stop emitting stale `torch_xla` idioms.

![Annotated view of closed pull request huggingface/transformers #50267 highlighting Hugging Face Transformers' official Code Agent Policy beneath the benchmark summary](/assets/images/opt/oss-ai-hf-transformers-50267-callout.png){: width="1568" height="1052" class="ed-light-art" loading="lazy"}

*November 2026 (`huggingface/transformers#50267`): measured +3 / -1 benchmark findings closed cleanly once maintainers confirmed the compiler contract, alongside Transformers' official Code Agent Policy.*

In 2015, success meant stacking merged PRs. In 2026, **a cleanly closed PR backed by real profiler traces is just as healthy as a merged one**, because it clarifies library boundaries without inflating maintenance debt.

<figure class="ed-figure">
  <div class="ed-card ed-card--verified">
    <div class="ed-header">
      <div class="ed-eyebrow">What Earns Trust</div>
      <div class="ed-title">The New Currency of Open Source</div>
    </div>
    <div class="ed-currency-wrap">
      <table class="ed-currency-table">
        <thead>
          <tr>
            <th>Dimension</th>
            <th>2015 · Friction-Gated</th>
            <th>2026 · Verification-Gated</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td>Proof of work</td>
            <td data-label="2015 · Friction-Gated">Diff volume &amp; green CI checks</td>
            <td data-label="2026 · Verification-Gated">Reproducible traces, benchmarks &amp; restraint</td>
          </tr>
          <tr>
            <td>Bottleneck</td>
            <td data-label="2015 · Friction-Gated">Writing syntax &amp; local setup</td>
            <td data-label="2026 · Verification-Gated">Review bandwidth &amp; invariant verification</td>
          </tr>
          <tr>
            <td>Trust model</td>
            <td data-label="2015 · Friction-Gated">Implicit (“trust and verify”)</td>
            <td data-label="2026 · Verification-Gated">Explicit (vouching, issue-first, CI gates)</td>
          </tr>
          <tr>
            <td>Repo audience</td>
            <td data-label="2015 · Friction-Gated">Human contributors</td>
            <td data-label="2026 · Verification-Gated">Humans &amp; coding agents</td>
          </tr>
          <tr>
            <td>Scope of “open”</td>
            <td data-label="2015 · Friction-Gated">Source code &amp; OSI licenses</td>
            <td data-label="2026 · Verification-Gated">Code, weights, datasets, evals &amp; provenance</td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
  <figcaption class="ed-caption">How trust signals, bottlenecks, and openness itself evolved between 2015 and 2026.</figcaption>
</figure>

---

## 4. Open Weights, Supply Chains, and the Pretraining Ouroboros

Hugging Face crossed [3 million public models](https://huggingface.co/models) in August 2026, proving open infrastructure now spans weights, datasets, adapters, and evals. Calling every downloadable checkpoint “open source” blurs three distinct legal tiers:

1. **Custom-licensed open weights:** Meta's Llama (with its 700M MAU cap) and Google's Gemma (custom Terms of Use) are powerful engineering artifacts, yet sit outside OSI approval.
2. **OSI-licensed open weights:** DeepSeek (MIT) and most Qwen 2.5/3 checkpoints (Apache 2.0) ship under permissive licenses while withholding full training corpora.
3. **Full Open Source AI:** Projects like [AllenAI OLMo](https://github.com/allenai/OLMo), [LLM360](https://www.llm360.ai/), and Switzerland's [Apertus](https://huggingface.co/swiss-ai) publish code, weights, and open data curation pipelines together.

Even the Open Source Initiative's [OSAID 1.0](https://opensource.org/ai/) drew sharp pushback. Because OSAID requires *"Data Information"* rather than downloadable raw training corpora, voices across the Free Software Foundation, Debian circles, and Signal president Meredith Whittaker warned it risks legitimizing corporate "openwashing."

### Model Hygiene and Slopsquatting Supply Chains

Attack surfaces expanded alongside weights and agent tooling. Replacing arbitrary-code `pickle` checkpoints with [`safetensors`](https://github.com/safetensors/safetensors) and auditing poisoned LoRA adapters are now baseline model hygiene. On the package layer, Python Software Foundation developer-in-residence [Seth Larson](https://sethmlarson.dev/) coined [slopsquatting](https://socket.dev/blog/slopsquatting-how-ai-hallucinations-are-fueling-a-new-class-of-supply-chain-attacks) to describe a new supply-chain threat: when coding agents repeatedly hallucinate nonexistent PyPI or npm package names, attackers preemptively register those phantom packages and wait for automated installs to execute malware.

### Clean-Room Rewrites, Copyright Uncertainty, and EU CRA

Traditional software licenses are cracking simultaneously. In 2016, I hand-typed an LGPL 2.1 header above my `loklak` harvester like signing a shared ledger. In March 2026, decade-long [`chardet`](https://github.com/chardet/chardet/releases/tag/7.0.0) maintainer **Dan Blanchard** rewrote the LGPL Python library in five days using Claude Code to clear CPython standard-library inclusion hurdles, cited a JPlag `1.3%` maximum similarity (`0.04%` average), and relicensed `chardet 7.0.0` under MIT and then `0BSD`. Original author **Mark Pilgrim**, absent from the internet since 2011, broke fifteen years of silence to file [Issue #327](https://github.com/chardet/chardet/issues/327) (*"No right to relicense this project"*).

A traditional legal clean room isolates people who read the original code from people who write the replacement. As Pilgrim's objection underscored, AI breaks that firewall twice: the maintainer directing the rewrite already knows the LGPL codebase, and an LLM pretrained on public GitHub already encodes the LGPL corpus in its weights *even if you never paste a single line of original source into the prompt*.

Behind `chardet` sits an unresolved liability squeeze: under current [U.S. Copyright Office guidance](https://www.copyright.gov/ai/), purely AI-generated code lacks human copyrightability, clouding what a Developer Certificate of Origin (`Signed-off-by`) or Apache CLA actually warrants when 80% of a PR came from a frontier model. At the exact same moment, the **EU Cyber Resilience Act (CRA)** phases in strict vulnerability-reporting and SBOM accountability for commercial products shipping open-source components, tightening enterprise pressure on volunteer foundations just as provenance grows fuzzier.

### The Pretraining Ouroboros

Notice how Section 3 and Section 4 collide. Why did frontier coding agents hallucinate stale `torch_xla` idioms when writing native `torch_tpu` scripts? Because models only generalize across APIs backed by abundant public human debugging traces, issues, and idiomatic PRs.

If high-craft Stadium maintainers lock external contributions while >40% of remaining public repository diffs become unvetted synthetic output, **frontier AI labs poison and starve their own future pretraining corpus of novel human systems engineering.** Funding real upstream verification is not corporate charity for AI labs; it is self-preservation against model collapse.

---

## 5. Architecture for the Verification Era

### The Barbell Bifurcation and the Private-Fork Threat

The deepest structural shift of 2026 is not PR spam; it is what happens to open-source demand when an agent generates a tailored 400-line helper in thirty seconds. Open source is splitting into a **barbell**:

- **Commodity wrappers shrink:** Thin glue libraries and micro-packages are increasingly inlined rather than installed via `pip` or `npm`.
- **Hard-to-verify infrastructure becomes 10× more vital:** Compilers, cryptographic engines, browsers, databases, accelerator backends like `torch_tpu`, and public eval suites cannot be casually vibe-coded. Their moat is years of edge-case testing, hardware certification, and formal invariants.

There is a sharper counter-thesis hiding inside Steve Ruiz's question (*"If writing code is easy, why take outside PRs?"*). If coding agents also make it trivial for companies to maintain **private AI-rebased forks** instead of waiting weeks for upstream review, AI threatens not just PR quality, but the *incentive to upstream fixes at all*. Shared patches dry up and ecosystems fracture into private copies unless upstream review stays fast and predictable.

### Proof of Verification Replaces Diff Volume

Green contribution graphs and raw PR counts are finished as proxies for depth. Building [Proof of Work](https://jigyasa-grover.github.io/ProofOfWork/) to grade coding practicums from debugging process confirmed it: shipping working code has never been easier and never meant less. Trust now follows **verification artifacts**: minimal reproductions, hardware traces, differential tests, and **Pass<sup>k</sup>** reliability suites (the probability all *k* consecutive runs succeed) written *before* opening a PR.

The bright side is huge. Throughput asymmetry only bites when a *human* is the verifier. Wherever a machine checks the work (strict types, fuzzers, differential tests, proof assistants like [Lean](https://lean-lang.org/)), generating ten patches is cheap and rejecting nine is cheaper still.

### Explicit Trust, the Global English Paradox, and the 2030 Maintainer Cliff

Default-open pull request queues are not returning. Yet tightening gates carelessly exposes three structural blind spots that most policy essays miss:

<figure class="ed-figure">
  <div class="ed-card ed-card--accent">
    <div class="ed-header">
      <div class="ed-eyebrow">Three Blind Spots</div>
      <div class="ed-title">Where Naive AI Bans Backfire</div>
    </div>
    <ul class="ed-trio-grid">
      <li class="ed-trio-card">
        <span class="ed-trio-num">01 · Inclusion Filter</span>
        <div class="ed-trio-title">The Global English Paradox</div>
        <div>Representation was already skewed (14% women, 4% non-binary in LF DEI data) while India, Brazil, and Nigeria now drive massive developer growth. Banning “AI-polished prose” disproportionately flags non-native engineers who simply edit grammar. <strong>Gate on reproducible technical evidence, not prose policing.</strong></div>
      </li>
      <li class="ed-trio-card">
        <span class="ed-trio-num">02 · Security Illusion</span>
        <div class="ed-trio-title">Vouch’s XZ-Scale Persona Gap</div>
        <div>Explicit vouching (<code>mitchellh/vouch</code>) stops drive-by slop cold, yet cannot block an adversary running autonomous personas that land months of helpful test PRs across 50 repos to earn vouch tokens before slipping in a backdoor. Social trust still needs deterministic supply-chain checks underneath.</div>
      </li>
      <li class="ed-trio-card">
        <span class="ed-trio-num">03 · Pipeline Collapse</span>
        <div class="ed-trio-title">The 2030 Senior Maintainer Cliff</div>
        <div>AI is hollowing out <code>good first issue</code> tickets in open source and junior engineering tasks inside tech companies simultaneously. Structured bridges like GSoC and <a href="https://www.outreachy.org/">Outreachy</a> cannot survive unless projects swap trivial coding ramps for verification-first onboarding.</div>
      </li>
    </ul>
  </div>
  <figcaption class="ed-caption">Why effective open-source governance pairs inclusive technical evidence with hardened supply chains and deliberate mentorship ramps.</figcaption>
</figure>

To fix all three without burning out core stewards, projects need a concrete **3-Tier Repro-First Contribution Funnel**:

<figure class="ed-figure">
  <div class="ed-card ed-card--accent">
    <div class="ed-header">
      <div class="ed-eyebrow">Stealable Maintainer Operating Model</div>
      <div class="ed-title">The 3-Tier Repro-First Contribution Funnel</div>
    </div>
    <ol class="ed-funnel-grid">
      <li class="ed-funnel-step">
        <div class="ed-funnel-tier">Tier 0 · Machine Gate</div>
        <div class="ed-funnel-title">Automated Repro CI</div>
        <div class="ed-funnel-body">Every submission must attach a containerized failing test, profiler trace, or schema check before entering a human inbox.</div>
        <div class="ed-funnel-gate">Gate: Hermetic zero-secret sandbox</div>
      </li>
      <li class="ed-funnel-step ed-funnel-step--t1">
        <div class="ed-funnel-tier">Tier 1 · Open Entry Ramp</div>
        <div class="ed-funnel-title">Verification-Only Work</div>
        <div class="ed-funnel-body">Newcomers earn trust through minimal bug reproductions, hardware traces, test cases, and adversarial reviews of agent diffs.</div>
        <div class="ed-funnel-gate">Gate: Public evidence builds trust</div>
      </li>
      <li class="ed-funnel-step ed-funnel-step--t2">
        <div class="ed-funnel-tier">Tier 2 · Vouched Lane</div>
        <div class="ed-funnel-title">Core &amp; Architectural PRs</div>
        <div class="ed-funnel-body">Contributors with proven Tier 1 verification records unlock core feature PRs, vouch tokens, and maintainer mentorship.</div>
        <div class="ed-funnel-gate">Gate: Focused human review</div>
      </li>
    </ol>
  </div>
  <figcaption class="ed-caption">Keep the entry ramp wide open on verification while protecting core architectural review bandwidth.</figcaption>
</figure>

**Closing the Tier 0 CI Loophole:** Experienced maintainers will rightly spot two hazards inside Tier 0. First, running untrusted external code in repository CI opens `pull_request` remote-code-execution and crypto-mining risks (`pwn requests`), which is why GitHub holds first-time fork workflows for manual approval. Second, executing benchmarks and fuzzers on 10,000 free agent PRs simply trades *maintainer burnout* for *CI minute and GPU bankruptcy*. Tier 0 only scales when gated by **hermetic zero-secret sandboxes**, **reproducible local attestation logs** (where the contributor's machine bears the compute cost before maintainer-approved CI runs), or **foundation- and lab-sponsored runner pools**.

### The Tailwind Paradox and Maintainer-First Economics

In January 2026, Adam Wathan disclosed in [`tailwindlabs/tailwindcss.com#2388`](https://github.com/tailwindlabs/tailwindcss.com/pull/2388) that Tailwind Labs had laid off **75% of its engineering team**. Despite record npm downloads, docs traffic fell ~40% and revenue ~80% as developers asked LLMs instead of visiting Tailwind's site.

Crucially, PR `#2388` *was* a request asking Tailwind to add **`/llms.txt`**, which Wathan **rejected** because making docs easier for LLMs to scrape accelerates the exact funnel collapse threatening the company.

That defines the **Tailwind Paradox**. For **volunteer and foundation projects** without a doc-ad funnel, publishing `AGENTS.md`, `SKILL.md`, and `llms.txt` is pure upside because it stops agents from hallucinating stale APIs. For **commercial OSS companies** funded through documentation traffic, unmonetized `llms.txt` severs customer acquisition; sustainability has to move into paid MCP servers, enterprise governance, hosted tiers, or usage-linked licensing.

<figure class="ed-figure">
  <div class="ed-card">
    <div class="ed-header">
      <div class="ed-eyebrow">Practitioner Framework</div>
      <div class="ed-title">2×2 Maintainer Governance Matrix for the AI Era</div>
    </div>
    <div class="ed-matrix-frame">
      <div class="ed-matrix-xhead">
        <div class="ed-matrix-corner">Goal ↓ / Team →</div>
        <div class="ed-matrix-xlabel">Lean Maintainer Team (1–3 Core)</div>
        <div class="ed-matrix-xlabel">Distributed / Funded Organization</div>
      </div>
      <div class="ed-matrix-rowwrap">
        <div class="ed-matrix-ylabel">Queue &amp; Threat Defense</div>
        <div class="ed-matrix-cell">
          <div class="ed-matrix-axis-mobile">Lean Team · High Defense</div>
          <div class="ed-matrix-top"><strong>Stadiums (1–3 Maintainers)</strong><span class="ed-matrix-pill">Vouch / Issue-First</span></div>
          <div class="ed-matrix-ex">curl, tldraw, Hono, Ghostty</div>
          <div class="ed-matrix-body">
            <p class="ed-matrix-row"><strong>Risk:</strong> Burnout from drive-by diffs.</p>
            <p class="ed-matrix-row"><strong>Playbook:</strong> Require approved issue before PRs; adopt <code>VOUCHED.td</code>; auto-close unlinked diffs.</p>
          </div>
        </div>
        <div class="ed-matrix-cell">
          <div class="ed-matrix-axis-mobile">Funded Org · High Defense</div>
          <div class="ed-matrix-top"><strong>Security-Critical Infra</strong><span class="ed-matrix-pill">Maintainer-Only + Fuzz</span></div>
          <div class="ed-matrix-ex">Ladybird, crypto, parsers, kernels</div>
          <div class="ed-matrix-body">
            <p class="ed-matrix-row"><strong>Risk:</strong> Subtle backdoors or XZ-scale personas.</p>
            <p class="ed-matrix-row"><strong>Playbook:</strong> Restrict external PRs; pair human review with OSS-Fuzz/Big Sleep &amp; signed provenance.</p>
          </div>
        </div>
      </div>
      <div class="ed-matrix-rowwrap">
        <div class="ed-matrix-ylabel ed-matrix-ylabel--teal">Scale &amp; Onboarding</div>
        <div class="ed-matrix-cell">
          <div class="ed-matrix-axis-mobile">Lean Team · Onboarding Focus</div>
          <div class="ed-matrix-top"><strong>Learning Communities</strong><span class="ed-matrix-pill ed-matrix-pill--teal">Review-as-Onboarding</span></div>
          <div class="ed-matrix-ex">GSoC orgs, Processing, Outreachy</div>
          <div class="ed-matrix-body">
            <p class="ed-matrix-row"><strong>Risk:</strong> Agents burning <code>good first issue</code> ramps.</p>
            <p class="ed-matrix-row"><strong>Playbook:</strong> Turn <code>AGENTS.md</code> into a mentor; grade newcomers on live bug triage &amp; PR reviews.</p>
          </div>
        </div>
        <div class="ed-matrix-cell">
          <div class="ed-matrix-axis-mobile">Funded Org · Scale &amp; Velocity</div>
          <div class="ed-matrix-top"><strong>Corporate Federations</strong><span class="ed-matrix-pill ed-matrix-pill--teal">Machine-Verifier CI</span></div>
          <div class="ed-matrix-ex">PyTorch, Hugging Face, Kubernetes</div>
          <div class="ed-matrix-body">
            <p class="ed-matrix-row"><strong>Risk:</strong> Plausible diffs hiding perf/HW cliffs.</p>
            <p class="ed-matrix-row"><strong>Playbook:</strong> Enforce benchmark CI, agent-policy PR templates, and <code>SKILL.md</code> contracts.</p>
          </div>
        </div>
      </div>
    </div>
  </div>
  <figcaption class="ed-caption">Match contribution gates to maintainer bandwidth and primary objective rather than copying another repo's policy wholesale.</figcaption>
</figure>

### `AGENTS.md` Is `robots.txt`, Not a Firewall

Ignoring coding agents leaves well-intentioned tools guessing from outdated training weights. The Processing Foundation's `AGENTS.md` rewrite ([`processing/processing4#1453`](https://github.com/processing/processing4/pull/1453)) models a smarter path: instructing interactive assistants (`Claude Code`, `Cursor`, `Codex`, `Gemini`) to pause, summarize `CONTRIBUTING.md`, and guide the contributor through reproducing the bug before touching code.

Be clear-eyed about enforcement, though: **`AGENTS.md` is `robots.txt` for cooperative builders, not a security firewall against autonomous `OpenClaw`-style bounty bots.** Cooperative assistants obey repository contracts; bad actors ignore them. Pair the 8-rule contributor contract below with hard CI and vouch checks underneath:

<figure class="ed-figure">
  <div class="ed-code-card">
    <div class="ed-code-card__bar">
      <span>AGENTS.md · Cooperative Repository Contract</span>
      <span>8 Rules · Drop-In Template</span>
    </div>
    <pre><code># AGENTS.md — Repository Contract for Coding Agents
1. STOP before editing code: summarize CONTRIBUTING.md and ask which
   open issue the human reproduced locally.
2. NEVER open a PR or issue comment autonomously without explicit human
   review of every line.
3. Require a minimal failing test or hardware/profiler trace before
   proposing any bug or performance fix.
4. Preserve public APIs and runtime contracts; do not add workarounds
   without maintainer sign-off.
5. Do not loosen assertions or mock away invariants to make CI pass.
6. Run the local test, lint, and typecheck suite and paste exact output.
7. Disclose substantive AI assistance honestly; the human author owns
   every line and all follow-up review.
8. If the contributor is new, guide them through reproducing the issue
   rather than writing the final patch for them.</code></pre>
  </div>
  <figcaption class="ed-caption">Cooperative agent contract for volunteer and foundation repos; pair with automated CI gates to catch non-compliant bots.</figcaption>
</figure>

### What Enterprise AI Leaders and Frontier Labs Owe Upstream

Most of this conversation lectures individual developers and volunteer maintainers while letting the largest beneficiaries off the hook: **enterprises and frontier AI labs**.

Working inside large-scale production ML organizations, you see the downstream reality firsthand: internal AI coding tools accelerate velocity against open-source dependencies and internal forks every hour of the day. If your organization deploys coding agents that bypass upstream documentation while expecting volunteer Stadium maintainers to shoulder security triage and EU CRA supply-chain compliance for free, that free-riding is a direct strategic risk. Four concrete moves separate responsible AI leaders from extractive ones:

1. **Audit internal performance incentives and ban raw external PRs:** Strip raw external PR or commit counts out of engineering performance packets so junior hires never feel pressured to spam public repos for "OSS impact," and make submitting unverified agent diffs upstream an internal engineering violation.
2. **Upstream clean fixes from internal AI-rebased forks:** When internal agents fix a real bug or hardware regression in a forked dependency, allocate explicit team sprint hours to turn that patch into a clean, minimal upstream reproduction rather than letting private forks drift permanently.
3. **Tie AI budgets directly to maintenance funding:** Join the [Open Source Pledge](https://opensourcepledge.com/) (USD 2,000+ per developer per year paid transparently to maintainers) or co-fund public-good infrastructure modeled on Germany's [Sovereign Tech Agency](https://www.sovereign.tech/) (€60M+ invested across foundational open infrastructure).
4. **Fund upstream verification compute and open evals:** Frontier labs whose models train on public code should contribute shared open evaluation suites, continuous fuzzing compute, and GPU/TPU CI runner grants directly to volunteer ecosystems.

---

## Closing Thought

Every so often I still think back to that 1:00 AM phone call in May 2015, and to the mentors who gave up their unpaid evenings to review clumsy Smalltalk and Java patches from a college student they had never met.

None of them reviewed my commits because they were short on keystrokes; any one of them could have written my entire summer project faster alone. They showed up because **open source was never just a factory for free syntax.** It was a commons built on curiosity, mutual trust, and growing the next generation of builders.

<figure class="ed-figure">
  <div class="ed-card ed-card--verified">
    <div class="ed-header">
      <div class="ed-eyebrow">Both Branches, Merged</div>
      <div class="ed-title">How to Resolve the Conflict Today</div>
    </div>
    <div class="ed-playbook-grid">
      <div class="ed-play-col">
        <h4>branch: contributor (if you open PRs)</h4>
        <ul>
          <li><strong>Reproduce first:</strong> bring failing tests, hardware traces, or profiler numbers before proposing a diff.</li>
          <li><strong>Respect the house rules:</strong> read <code>CONTRIBUTING.md</code> and <code>AGENTS.md</code>; accept clean closures gracefully.</li>
          <li><strong>Own every line:</strong> use any AI tool you like, but understand the invariant and answer review questions yourself.</li>
        </ul>
      </div>
      <div class="ed-play-col ed-play-col--maint">
        <h4>branch: maintainer (if you review PRs)</h4>
        <ul>
          <li><strong>Gate on evidence, not prose:</strong> verify reproductions and tests instead of policing non-native English grammar.</li>
          <li><strong>Keep an entry ramp open:</strong> swap <code>good first issue</code> trivia for code-review onboarding and clear agent contracts.</li>
          <li><strong>Automate mechanical triage:</strong> deploy strict typechecks, fuzzers, and sandboxed CI verifiers so humans review architecture.</li>
        </ul>
      </div>
    </div>
    <div class="ed-merge-stem" aria-hidden="true"></div>
    <div class="ed-merge-commit">
      <span class="ed-merge-pill">git merge --no-ff</span>
      <span><strong>Resolved on main:</strong> Zero-cost syntax checked by deterministic machines, guided by human stewardship — keeping the door open for the next newcomer.</span>
    </div>
  </div>
  <figcaption class="ed-caption">Practical discipline uniting both sides of the merge button.</figcaption>
</figure>

Somewhere in a GitHub queue tonight, a nervous 19-year-old has re-read their diff three times, verified every test locally, and is hovering over *Create pull request*. Whether open source still works a decade from now comes down to one concrete test: can we build verification gates strong enough to stop the flood without closing the door on them?

---

*Whether you maintain an open-source project, mentor GSoC cohorts, or lead enterprise AI engineering, I would love to compare notes on what works in your repositories. Reach out on [LinkedIn](https://www.linkedin.com/in/jigyasa-grover/), [X](https://x.com/jigyasa_grover), or [GitHub](https://github.com/jigyasa-grover).*
