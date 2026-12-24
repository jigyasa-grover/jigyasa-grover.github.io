---
layout: post
type: blog
title: "Merge Conflict: Open Source in the Era of AI"
date: 2026-12-01 08:00:00 +0000
last_modified_at: 2026-12-23
prose_read_mins: 23
comments: true
og_image: "/assets/images/opt/open-source-ai-era-cover.jpg"
og_image_alt: "Merge Conflict: Open Source in the Era of AI, hand-drawn wax crayon and colored-pencil editorial caricature of Jigyasa Grover with her teal latte cup surrounded by sketched carmine and teal git branches, fluttering pull-request pages, and paper airplanes"
redirect_from:
  - /open-source-in-the-era-of-ai/
---

<figure class="ed-figure">
  <div class="ed-art-frame">
    <img src="/assets/images/opt/open-source-ai-era-cover.jpg" width="1600" height="900" fetchpriority="high" alt="Merge Conflict: Open Source in the Era of AI, hand-drawn wax crayon and colored-pencil editorial caricature of Jigyasa Grover with her teal latte cup surrounded by sketched carmine and teal git branches, fluttering pull-request pages, and paper airplanes" />
  </div>
</figure>

In November 2026, I clicked *Create pull request* on [`huggingface/transformers`](https://github.com/huggingface/transformers/pull/50267) to submit a three-line Cloud TPU speedup. Inside the pull-request template sat a blunt **Code Agent Policy**: the repository was overwhelmed by agent-written PRs and issue comments, first-time contributors were barred from submitting code-agent PRs, and autonomous "OpenClaw"-like agents were asked not to open PRs or issues at all.

Eleven years earlier, at 1:00 AM in late April 2015 in India, I had refreshed Google Melange, seen my name next to a **Google Summer of Code** project for **FOSSASIA**, and called my sister and parents to celebrate. Back then, maintainers hunted for newcomers willing to wrestle with a broken build. Today, maintainers erect barricades just to find the humans inside their queues.

I have spent the decade since on both sides of the merge button, shipping upstream code and hardware traces while mentoring newcomers, chairing programs, and helping steward open-source communities. Frontier coding agents already emit cleaner boilerplate than a tired engineer at midnight. What is straining open source is **Throughput Asymmetry**: generating a plausible diff now costs pennies, while reviewing, testing, and maintaining it for five years still demands scarce human judgment. Opening a PR and reviewing one have always pulled in opposite directions. AI turned that quiet tension into an open merge conflict.

<figure class="ed-figure">
  <div class="ed-card">
    <div class="ed-header">
      <div class="ed-eyebrow">2015 to 2026 Across Both Sides</div>
      <div class="ed-title">Building Code vs. Stewarding Communities</div>
    </div>
    <div class="ed-tl-sheet">
      <div class="ed-tl-cols"><span class="ed-tl-colhead-era">Era</span> <span class="ed-tl-key ed-tl-key--build">Shipping Code &amp; Hardware Traces</span> <span class="ed-tl-key ed-tl-key--steward">Mentoring, Reviewing &amp; Governance</span></div>
      <ul class="ed-tl-ledger">
        <li class="ed-tl-row">
          <div class="ed-tl-era">2015–16</div>
          <div class="ed-tl-track ed-tl-track--build"><strong>2× GSoC (FOSSASIA)</strong> sQuick (Pharo), <a href="https://github.com/loklak/loklak_server"><code>loklak_server</code></a> (86 PRs/issues), Smalltalk in Y Minutes.</div>
          <div class="ed-tl-track ed-tl-track--steward"><strong>GCI Mentor</strong> Reviewed teenage first-timers across FOSSASIA and Learn IT, Girl!</div>
        </li>
        <li class="ed-tl-row">
          <div class="ed-tl-era">2017–19</div>
          <div class="ed-tl-track ed-tl-track--build"><strong>Research Internships</strong> <a href="https://github.com/hashkat/hashkat"><code>hashkat/hashkat</code></a> (NRC Canada) &amp; <a href="https://github.com/cormas/cormas"><code>cormas/cormas</code></a> (IRD Paris).</div>
          <div class="ed-tl-track ed-tl-track--steward"><strong>Pharo Org Admin</strong> Ran Pharo GSoC cohort; Red Hat OSS Award; Open Source 101 keynote.</div>
        </li>
        <li class="ed-tl-row">
          <div class="ed-tl-era">2020–23</div>
          <div class="ed-tl-track ed-tl-track--build"><strong>Arctic Code Vault &amp; Production ML</strong> 2020 pre-LLM GitHub archive; billion-scale ML ranking systems.</div>
          <div class="ed-tl-track ed-tl-track--steward"><strong>PyCon US Co-Chair</strong> 3 yrs Financial Aid Co-Chair; co-authored <em>Sculpting Data for ML</em>.</div>
        </li>
        <li class="ed-tl-row">
          <div class="ed-tl-era">2024–26</div>
          <div class="ed-tl-track ed-tl-track--build"><strong>HF &amp; PyTorch</strong> Merged <a href="https://github.com/huggingface/peft/pull/4099"><code>peft#4099</code></a>; profiled <a href="https://github.com/google-pytorch/torch_tpu/issues/6127"><code>torch_tpu#6127</code></a> &amp; <a href="https://github.com/huggingface/transformers/pull/50267"><code>transformers#50267</code></a>.</div>
          <div class="ed-tl-track ed-tl-track--steward"><strong>AI &amp; OSS Governance</strong> Org-wide AI tech lead; LF PCs, Google gDAB, LeadDev OSS writing.</div>
        </li>
      </ul>
    </div>
    <div class="ed-roadmap ed-roadmap--inset" role="region" aria-label="Key takeaways by audience">
      <div class="ed-roadmap__head"><span>Reader Guide</span><span class="ed-roadmap__sub">Jump by Role · 23 min prose + playbooks</span></div>
      <ul class="ed-roadmap__grid">
        <li class="ed-roadmap__item"><span class="ed-roadmap__role">01 · Contributors</span> <strong>Opening pull requests</strong> <span class="ed-roadmap__desc">Why traces, benchmarks, and knowing when <em>not</em> to merge outweigh diff volume.</span> <a href="#3-high-signal-open-source-in-practice-profiling-pytorch-on-cloud-tpus">Cloud TPU case study&nbsp;↓</a></li>
        <li class="ed-roadmap__item"><span class="ed-roadmap__role">02 · Maintainers &amp; Mentors</span> <strong>Stewarding repos</strong> <span class="ed-roadmap__desc">2027 mentorship readiness, 3-tier repro funnel, hermetic CI YAML, <code>AGENTS.md</code>, and 2×2 matrix.</span> <a href="#5-architecture-for-the-verification-era">Governance playbooks&nbsp;↓</a></li>
        <li class="ed-roadmap__item"><span class="ed-roadmap__role">03 · AI Leaders &amp; Labs</span> <strong>Leading AI teams</strong> <span class="ed-roadmap__desc">Private forks, the Tailwind Paradox, and funding upstream verification.</span> <a href="#what-enterprise-ai-leaders-and-frontier-labs-owe-upstream">Enterprise playbook&nbsp;↓</a></li>
      </ul>
    </div>
  </div>
  <figcaption class="ed-caption">From 2015 to 2026 on both sides of the merge button: 245+ upstream PRs and issues alongside a decade of mentoring and governance.</figcaption>
</figure>

---

## 1. What Friction Quietly Protected

If your first programming experience included an agent that maps a 200-file repo in four seconds, it is easy to forget how much raw friction entering open source once demanded.

In late 2014, as an undergrad at Delhi Technological University, I self-taught Git from [*Pro Git*](https://git-scm.com/book/en/v2) and wandered into [Pharo](https://pharo.org/) and [FOSSASIA](https://fossasia.org/). Learning a live Smalltalk VM meant idling in `#pharo` IRC across time zones, reading [*Pharo by Example*](https://books.pharo.org/pharo-by-example/), and learning from mentors **Sean P. DeNigris** and **Martin Bähr** (eMBee). Sean's note from [March 2015](/starting-with-smalltalk-pharo-spec/) stuck with me:

> "You have in your hands, not a programming language, but a live, dynamic, turtles-all-the-way-down environment... if you put in enough time and effort to actually think in it, it will help you program better in any language you use."
>
> — Sean P. DeNigris, [March 2015](/starting-with-smalltalk-pharo-spec/)

Every step required mechanical grit. Getting started practically began with dual-booting **Ubuntu** on a student laptop; even the dark Unity Chrome titlebar and orange back arrow in my archived screenshots give away the era. Building sQuick in GSoC 2015 meant waiting a day or two for email approval on **CI Inria** just to hand-edit Jenkins shell scripts and watch console logs crawl line by line.

That friction did two essential jobs. Wrestling with Linux dual-boots, CI logs, and live object images forced real apprenticeship, while also serving as an **implicit spam filter**: nobody survived three weeks of mailing lists and broken builds without genuine intent. Because maintainers could trust that intent, they invested back generously, and newcomers paid it forward. Months after GSoC 2015, reviewing a teenager's hand-written patch for **Google Code-In** on [`fossasia/gci15.fossasia.org#340`](https://github.com/fossasia/gci15.fossasia.org/pull/340), I could see exactly where their mental model slipped. Their effort was legible, turning review time into an investment in a person rather than a tax on my evening.

<figure class="ed-figure">
  <div class="ed-card">
    <div class="ed-header">
      <div class="ed-plate-meta">
        <div class="ed-eyebrow">Archival Workbench · 2015–2016</div>
        <span class="ed-plate-zoom">Click any screenshot to zoom</span>
      </div>
      <div class="ed-title">When Mechanical Friction Acted as Open Source’s Spam Filter</div>
    </div>
    <div class="ed-workbench-grid">
      <div class="ed-plate-item ed-plate-item--lead">
        <div class="ed-plate-shot">
          <img src="/assets/images/wp-archive/2015/acc-b7b6573c.png" width="945" height="346" class="ed-throwback" loading="lazy" alt="Original late-April 2015 Google Summer of Code Melange acceptance screenshot listing Jigyasa Grover for FOSSASIA's sQuick project in Pharo" />
        </div>
        <div class="ed-plate-label"><strong>Apr 2015 · Google Melange</strong> <span>sQuick under FOSSASIA with mentors Sean DeNigris and Martin Bähr.</span></div>
      </div>
      <div class="ed-plate-item">
        <div class="ed-plate-shot">
          <img src="/assets/images/wp-archive/2015/screenshot-from-2015-08-08-163906-13196ca9.png" width="1200" height="686" class="ed-throwback" loading="lazy" alt="Original August 2015 Ubuntu desktop screenshot of Jenkins Execute Shell build configuration on ci.inria.fr for Pharo continuous integration" />
        </div>
        <div class="ed-plate-label"><strong>Aug 2015 · Ubuntu &amp; Jenkins</strong> <span>Hand-editing <code>ci.inria.fr</code> shell builds after email approval.</span></div>
      </div>
      <div class="ed-plate-item">
        <div class="ed-plate-shot">
          <img src="/assets/images/wp-archive/2016/screenshot-from-2016-01-08-221240-08f4dd8b.png" width="1200" height="686" class="ed-throwback" loading="lazy" alt="Original January 2016 Ubuntu desktop screenshot of GitHub pull request thread on fossasia/gci15.fossasia.org #340 showing mentor jig08 merging a Google Code-In student's commit and exchanging thank-you notes" />
        </div>
        <div class="ed-plate-label"><strong>Jan 2016 · GCI Mentor Review</strong> <span>Legible beginner effort on <code>gci15.fossasia.org#340</code>.</span></div>
      </div>
    </div>
  </div>
  <figcaption class="ed-caption">Three artifacts from 2015–2016 on Ubuntu Unity: tedious setup, slow CI queues, and legible human learning that made mentoring energizing rather than forensic.</figcaption>
</figure>

Once that proof-of-work flywheel started spinning, a public commit trail traveled remarkably far without a single warm introduction. Authoring [Learn Smalltalk in Y Minutes](https://learnxinyminutes.com/smalltalk/) and shipping 86 PRs and issues on [`loklak/loklak_server`](https://github.com/loklak/loklak_server) during GSoC 2016 opened two international research internships directly from GitHub history: modeling social-network dynamics on [`hashkat/hashkat`](https://github.com/hashkat/hashkat) at Canada's **National Research Council (NRC)** via Mitacs Globalink, then designing a spatial simulation UI for [`cormas/cormas`](https://github.com/cormas/cormas) at **IRD Paris** and publishing [our spatial-grid paper at ACM IWST](https://dl.acm.org/doi/10.1145/3139903.3139915) ([full Paris-to-Slovenia chronicle](/paris-france-to-maribor-slovenia-and-beyond-chronicles-of-cormas-pharo/)).

Within four years, that same trail carried me from student contributor to meeting **Linus Torvalds** at Linux's 25th anniversary in Toronto (a quarter-century after his August 25, 1991 Usenet post), receiving the [Red Hat Women in Open Source Academic Award](/winning-red-hat-women-in-open-source-academic-award-2017-the-summit-a-week-in-boston-and-more/), administering Pharo's GSoC cohort, and co-chairing PyCon US Financial Aid.

<figure class="ed-figure">
  <div class="ed-card">
    <div class="ed-header">
      <div class="ed-plate-meta">
        <div class="ed-eyebrow">From the Archives · 2016–2019</div>
        <span class="ed-plate-zoom">Click any frame to zoom</span>
      </div>
      <div class="ed-title">How Legible Commits Compounded Into Research &amp; Stewardship</div>
    </div>
    <div class="ed-contact-stack">
      <div class="ed-contact-row ed-contact-row--3">
        <div class="ed-contact-tile">
          <div class="ed-tile-media">
            <img src="/assets/images/wp-archive/2016/25722178140_9c863ff564_o-6f9d0399.jpg" width="1200" height="800" class="ed-throwback" loading="lazy" alt="Jigyasa Grover wearing a FOSSASIA Speaker badge leading a hands-on TechKids workshop in front of a whiteboard and lab laptops at FOSSASIA OpenTech Summit 2016 in Singapore" />
          </div>
          <div class="ed-tile-cap"><strong>Mar 2016 · Singapore</strong> FOSSASIA TechKids workshop</div>
        </div>
        <div class="ed-contact-tile">
          <div class="ed-tile-media">
            <img src="/assets/images/wp-archive/2016/12512418_812798195491360_8658665743264942446_n-33e93de8.jpg" width="960" height="640" class="ed-throwback" loading="lazy" alt="Jigyasa Grover wearing a red FOSSASIA t-shirt addressing a packed room in front of a Google Summer of Code 2016 slide at Women Techmakers Delhi Open Source and Women in April 2016" />
          </div>
          <div class="ed-tile-cap"><strong>Apr 2016 · New Delhi</strong> WTM Delhi GSoC session</div>
        </div>
        <div class="ed-contact-tile">
          <div class="ed-tile-media">
            <img src="/assets/images/wp-archive/2017/photogrid_1486052550585-0e97d0b5.jpg" width="1280" height="719" class="ed-throwback" style="object-position: 54% 48%" loading="lazy" alt="Jigyasa Grover sitting outdoors on a sunny winter lunch break at the Institut de Recherche pour le Développement (IRD) campus in Paris with the frozen pond behind her during her 2017 CORMAS Pharo research internship" />
          </div>
          <div class="ed-tile-cap"><strong>Early 2017 · Paris</strong> IRD CORMAS Pharo research</div>
        </div>
      </div>
      <div class="ed-contact-row ed-contact-row--4">
        <div class="ed-contact-tile">
          <div class="ed-tile-media">
            <img src="/assets/images/opt/oss-ai-linus-torvalds-linuxcon-2016.png" width="400" height="300" class="ed-throwback" style="object-position: center 20%" loading="lazy" alt="Jigyasa Grover with Linus Torvalds, creator of Linux and Git, at LinuxCon North America in Toronto celebrating the 25th anniversary of Linux in August 2016" />
          </div>
          <div class="ed-tile-cap"><strong>Aug 2016 · Toronto</strong> With Linus Torvalds</div>
        </div>
        <div class="ed-contact-tile">
          <div class="ed-tile-media">
            <img src="/assets/images/wp-archive/2017/18341720_1338373192975886_9037540316727938953_n-cae680e6.jpg" width="530" height="663" class="ed-throwback" style="object-position: center 22%" loading="lazy" alt="Jigyasa Grover on stage at Red Hat Summit 2017 in Boston receiving the Red Hat Women in Open Source Academic Award" />
          </div>
          <div class="ed-tile-cap"><strong>May 2017 · Boston</strong> Red Hat OSS Award</div>
        </div>
        <div class="ed-contact-tile">
          <div class="ed-tile-media">
            <img src="/assets/images/opt/oss-ai-gsoc-mentor-summit-2017.jpg" width="896" height="897" class="ed-throwback" style="object-position: center 24%" loading="lazy" alt="October 2017 Google Summer of Code Mentor Summit Pharo Consortium badge stacked with Former Student, GCI Mentor, Org Admin, and Tabs ribbons alongside gSoc(ks)" />
          </div>
          <div class="ed-tile-cap"><strong>Oct 2017 · Mountain View</strong> Pharo Org Admin</div>
        </div>
        <div class="ed-contact-tile">
          <div class="ed-tile-media">
            <img src="/assets/images/opt/oss-ai-pycon-2019-finaid-badge.jpg" width="560" height="619" class="ed-throwback" style="object-position: center 28%" loading="lazy" alt="May 2019 PyCon Cleveland badge reading Jigyasa Grover, PyCon Financial Co-Chair, ML Engineer at Twitter, Inc. with a Program Committee ribbon" />
          </div>
          <div class="ed-tile-cap"><strong>May 2019 · Cleveland</strong> PyCon US Co-Chair</div>
        </div>
      </div>
    </div>
  </div>
  <figcaption class="ed-caption">From workshops in Singapore and Delhi to IRD Paris, LinuxCon North America, Red Hat Summit, Google Mentor Summit, and PyCon US: the apprenticeship arc made possible when effort produced legible signal.</figcaption>
</figure>

That whole flywheel ran on Linus Torvalds' famous August 2000 Linux kernel mailing-list rule: **"Talk is cheap. Show me the code."** For a quarter-century, that maxim worked because producing working code was *not* cheap: **effort created signal, and signal earned mentorship**. Over the last two years, generative AI snapped that bargain in half.

---

## 2. The 2025–2026 Rupture: Throughput Asymmetry

Now code is cheap. **Throughput Asymmetry** is the structural mismatch created when generating a plausible 300-line pull request takes twenty seconds while human review, invariant checking, and five-year maintenance bandwidth remain fixed. It flips open source's oldest rule on its head: **code is cheap; show me the proof**.

Independent 2026 telemetry confirms the squeeze. [GitHub Octoverse 2026](https://github.blog/news-insights/octoverse/octoverse-commits-pushes-reach-new-highs-in-2026-as-developers-build-with-agents/) logged **34.3 billion commits** and **1.3 billion merged PRs** across public and private repositories in the 12 months ending September 2026. Private enterprise repos drive much of that volume, yet public open-source queues absorbed the spillover directly. In parallel, [Linux Foundation Research (October 2026)](https://www.linuxfoundation.org/research/oss-development-gen-ai-era-2026) documented **19% to 52% development time savings** (up to 52% on code authoring) colliding directly with slower reviews and sparse governance: only **45%** of surveyed projects have a formal AI policy (35% permitting AI under rules, 10% banning it), while 32% have neither a policy nor plans to create one.

<figure class="ed-figure">
  <div class="ed-card">
    <div class="ed-header">
      <div class="ed-eyebrow">Verified 2026 Telemetry</div>
      <div class="ed-title">Open Source Under Throughput Asymmetry</div>
      <p class="ed-sub">Zero-cost authoring supply colliding with fixed human review bandwidth across repositories and security queues.</p>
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
        <div class="ed-kpi-scope">50+ contributor projects; 55% of projects lack a formal AI policy.</div>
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

If this wave of low-context pull requests feels familiar, we survived a smaller dress rehearsal during **Hacktoberfest 2020**, when free t-shirt incentives triggered a global flood of trivial README PRs until DigitalOcean switched from default opt-out to opt-in (`hacktoberfest` topic or `hacktoberfest-accepted` label). Coding agents industrialized that misaligned dynamic 100× year-round, powered by a mix of autonomous bounty hunters, resume-driven PR farming, and well-meaning juniors misled by confident agent output.

Not every project cracks at the same speed. Using Nadia Eghbal's taxonomy from [*Working in Public*](https://stripe.press/book/working-in-public), **Stadiums** (millions of users backed by a tiny core team, such as curl, Hono, and Ghostty) break first, and even lean commercial OSS startups like **tldraw** hit the same triage wall. Corporate **Federations** can fund triage staff and CI automation, and small **Clubs** lean on shared social context, leaving lean-team projects directly in the blast radius.

The deeper toll is cognitive. Reviewing an unverified agent diff from a stranger is far more draining than reviewing a beginner's bug: a beginner's mistake exposes the exact conceptual gap you can teach into, whereas an agent diff hides broken invariants behind fluent prose and tests that sometimes mock away the very edge case they claim to verify.

Sincere newcomers pay the price right alongside maintainers. Put what an honest contributor feels beside what an exhausted reviewer sees in 2026:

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

Across 2026, prominent projects across every layer of the stack retreated from default-open queues. When tldraw closed external PRs, founder Steve Ruiz posed the defining question: *"If writing the code is the easy part, why would I want someone else to write it?"* Others drew a human line instead of shutting the gate altogether. Together, six high-profile moves trace one unmistakable ecosystem shift:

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
        <div>Closed public pull requests to safeguard browser security review capacity ahead of alpha.</div>
      </li>
      <li class="ed-resp-card">
        <div class="ed-resp-head"><strong><a href="https://godotengine.org/article/contribution-policy-2026/">Godot</a></strong><span class="ed-resp-date">Q2 · Jun 2026</span></div>
        <div>Banned vibe coding, large AI diffs, and AI-written PR/issue prose (Jun 30) while permitting disclosed minor uses (autocomplete, regex, human-source translation).</div>
      </li>
      <li class="ed-resp-card">
        <div class="ed-resp-head"><strong><a href="https://github.com/honojs/hono">Hono</a></strong><span class="ed-resp-date">Q4 · Oct 2026</span></div>
        <div>Restricted PR creation to project collaborators after exploding PR volume swamped maintainer triage.</div>
      </li>
    </ul>
    <div class="ed-resp-banner">
      <blockquote>“This is not an anti-AI stance. This is an anti-idiot stance.”</blockquote>
      <div class="ed-resp-cite"><strong>Mitchell Hashimoto</strong>, creator of Ghostty and <a href="https://github.com/mitchellh/vouch"><code>mitchellh/vouch</code></a>. Ghostty's maintainers use AI daily; what broke was drive-by diffs shipped with zero human accountability.</div>
    </div>
  </div>
  <figcaption class="ed-caption">From curl and tldraw in Q1 through Ghostty's shift from prose policy to Vouch code, maintainers converged on explicit trust gates.</figcaption>
</figure>

Maintainers reached for blunt language out of genuine exhaustion after thousands of unvetted submissions, creating a noticeable divide where seasoned technical leads recognize that well-steered AI code already matches human quality even as broader community sentiment turns reflexively anti-AI. At the October 2026 Linux Kernel Maintainer Summit, kernel leadership [dropped mandatory `Assisted-by:` AI disclosure tags](https://docs.kernel.org/process/submitting-patches.html) after voluntary compliance hovered near 10%, with Linus Torvalds comparing coding assistants to compilers: policing the tool is pointless because **only a human can legally certify `Signed-off-by:` under the Developer Certificate of Origin and own 100% of every regression**. Permanent cynicism toward strangers burns the exact apprenticeship ladder that built our own careers.

### The Positive Ledger (and Why “Synthetic Ping-Pong” Fails)

Focusing only on defense misses half the story. Used deliberately, models are already lifting weight off maintainers when pointed at deterministic verification rather than prose theater:

- **Earlier bug catches vs. silent API churn:** Veteran PR-review teams across international computer-vision and scientific-computing stacks report a real upside after a year of agent-assisted queues: **bugs and security flaws are caught and fixed earlier, fewer trivial vulnerabilities slip in, and average baseline code quality is higher**. Their sharpest new review hazard is discipline around **API and backwards-compatibility churn**, where agents make internals faster or cleaner in ways that silently break public contracts and must be rejected or held for major version bumps.
- **Targeted triage appetite vs. burnout reality:** In the [October 2026 Linux Foundation survey](https://www.linuxfoundation.org/research/oss-development-gen-ai-era-2026), alongside the authoring speedups above, respondents reported **78% openness** to using GenAI for project management workflows such as code-review assistance and issue tagging, even as maintainer burnout overtook code quality as the #1 worry on large repositories.
- **Autonomous defense finding zero-days:** Against curl's wave of fake vulnerability reports sits genuine AI security defense. Google Project Zero and DeepMind's [Big Sleep](https://projectzero.google/2024/10/from-naptime-to-big-sleep.html) agent demonstrated this in late 2024, finding an exploitable stack buffer underflow in an unreleased SQLite branch that continuous fuzzing via [OSS-Fuzz](https://github.com/google/oss-fuzz) missed, letting maintainers patch it the same day.
- **Why “Synthetic Ping-Pong” wastes everyone's time:** Synthetic Ping-Pong is symmetric prose combat between opposing bots: a contributor's agent opens a 400-line diff, a repository's review bot posts 12 surface nitpicks, and the contributor's agent auto-patches them in ten seconds, burning compute while transferring zero human mental model. AI pays off upstream only when anchored to deterministic truth: regression bisection, CVE backport verification, and fuzz-harness synthesis.

### The GSoC Mirror: 2015–2026

Automated verifiers cannot solve open source's hardest long-term challenge: cultivating the next generation of human contributors who know how to maintain complex systems. Nowhere is that stake more personal to me than in **Google Summer of Code**, a program that turned my first summer in Delhi into international research internships, mentorship, and a decade of community stewardship.

<figure class="ed-figure">
  <div class="ed-photo-frame ed-photo-frame--portrait">
    <img src="/assets/images/opt/oss-ai-ato-20-years-gsoc-2024.jpg" width="540" height="717" loading="lazy" alt="November 2024 All Things Open main-stage photo from Google Open Source's 20 Years of GSoC keynote spotlighting Jigyasa Grover discovering Pharo and her NRC Canada and IRD France internships" />
  </div>
  <figcaption class="ed-caption">Nov 2024 on the All Things Open main stage during Google Open Source's 20 Years of GSoC keynote: the decade-long apprenticeship arc now strained by AI-generated proposal floods.</figcaption>
</figure>

Comparing only 2015 to 2026 leaves an obvious objection: in **2022**, Google expanded GSoC beyond university students to **all open-source newcomers aged 18+**. Did eligibility growth cause the flood?

Official [Google Open Source Blog](https://opensource.googleblog.com/) statistics settle the question. Proposals actually *fell* in 2022 after eligibility opened up, climbed modestly through 2024, and then hit a **2.59× vertical cliff in a single year** in 2025 right as volunteer mentor floors contracted by nearly a third:

<figure class="ed-figure">
  <div class="ed-card">
    <div class="ed-header">
      <div class="ed-eyebrow">Official Google Open Source Blog Data (2015–2026)</div>
      <div class="ed-title">GSoC Proposals Hit a 2.6× Cliff While Mentor Floors Fell ~29%</div>
      <p class="ed-sub">Expanding eligibility to 18+ non-students in 2022 did not trigger the surge; agentic drafting in 2025–2026 drove proposals to ~11.7 per mentor.</p>
    </div>
    <div class="ed-gsoc-legend">
      <div class="ed-gsoc-keys">
        <span class="ed-tl-key ed-tl-key--build">Proposals submitted (top bar)</span>
        <span class="ed-tl-key ed-tl-key--steward">Volunteer mentors &amp; admins (lower bar vs. 2024 peak)</span>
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
          <div class="ed-gsoc-mtrack" aria-hidden="true"><div class="ed-gsoc-mbar ed-gsoc-mbar--2015"></div></div>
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
          <div class="ed-gsoc-mtrack" aria-hidden="true"><div class="ed-gsoc-mbar ed-gsoc-mbar--2016"></div></div>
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
          <div class="ed-gsoc-mtrack" aria-hidden="true"><div class="ed-gsoc-mbar ed-gsoc-mbar--2022"></div></div>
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
          <div class="ed-gsoc-mtrack" aria-hidden="true"><div class="ed-gsoc-mbar ed-gsoc-mbar--2023"></div></div>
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
          <div class="ed-gsoc-mtrack" aria-hidden="true"><div class="ed-gsoc-mbar ed-gsoc-mbar--2024"></div></div>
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
          <div class="ed-gsoc-mtrack" aria-hidden="true"><div class="ed-gsoc-mbar ed-gsoc-mbar--2025"></div></div>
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
        <div class="ed-gsoc-tag ed-gsoc-tag--accent">Floors −29%</div>
        <div class="ed-gsoc-foot">
          <div class="ed-gsoc-mtrack" aria-hidden="true"><div class="ed-gsoc-mbar ed-gsoc-mbar--2026"></div></div>
          <span class="ed-gsoc-mentors">2,000+ mentors</span>
          <span class="ed-gsoc-accepted">1,141 accepted</span>
          <span class="ed-gsoc-ratio">~11.7 / mentor</span>
        </div>
      </div>
    </div>
  </div>
  <figcaption class="ed-caption">Source: <a href="https://opensource.googleblog.com/">Google Open Source Blog</a> GSoC annual statistics (2015–2026). Note 2017–2021 omitted; 2023–2026 mentor counts are published lower-bound floor estimates.</figcaption>
</figure>

In October 2026, researchers from Oregon State University, VCU, and Google published [*"Mentorship, Interrupted"*](https://arxiv.org/abs/2610.38167) (arXiv:2610.38167), analyzing every GSoC mentor mailing-list thread from November 2022 through March 2026 alongside 15 mentor interviews. Glossy proposals stopped proving readiness, and even disclosed GenAI patches triggered extra verification (one interviewed mentor estimated **20% to 30% extra review time**).

That verification fatigue is reshaping onboarding altogether. In October 2026, Wagtail announced it will [hold Wagtail core out of its 2027 summer mentorship intake](https://github.com/wagtail/wagtail/issues/14705) to protect core review capacity. Meanwhile, coding agents emptied out the **`good first issue`** label, clearing 15-line starter bugs in twenty seconds and burning the stepping stone meant for genuine learners.

As 2027 open-source mentorship seasons and January–February organization application windows begin kicking off (with acute demand in **security and AI/ML** ecosystems), program playbooks and veteran mentoring organizations are redesigning apprenticeship around six structural shifts:

1. **Mandatory AI policies as an organizational forcing function:** Linking a clear repository AI policy is shifting from optional hygiene to an entry requirement for mentoring organizations, pushing the 55% of projects without guardrails to define what they accept.
2. **Brief 2–3 sentence project prompts and tighter application caps:** Detailed multi-paragraph idea specs let LLMs generate convincing proposals on autopilot, so organizations are moving to concise 2–3 sentence problem statements alongside cutting applicant limits from **three proposals to two**.
3. **Contact-before-PR and concurrency limits:** Welcome docs increasingly require newcomers to engage with maintainers before opening pull requests, paired with repository caps on simultaneous open PRs to curb unsolicited drive-by diffs.
4. **Prerequisites plus live comprehension checks:** Setting **3–4 concrete prerequisites** and running short live interviews with top applicants verifies that candidates genuinely understand the architecture behind their own proposals.
5. **Community engagement weighted equally with code:** Delivering working code while skipping community discussion is now explicit grounds to **fail an evaluation**, reinforcing that mentorship exists to grow future maintainers rather than outsource tickets.
6. **Raising the ambition ceiling on projects:** Rather than fighting coding agents over pre-AI starter tasks, veteran technical leads are making 2027 contributor projects **dramatically more ambitious in scope** while enforcing strict public API stability.

Mature scientific ecosystems are converging on the exact same balance independently. On December 21, 2026, NumFOCUS project [**MDAnalysis** published AI Policy 2.0](https://www.mdanalysis.org/2026/12/21/new-AI-policy/), moving from a near-total ban to *allowing* AI-generated code and documentation because capable developers use models to catch bugs faster and cut drudge work, while refusing to spend volunteer evenings reviewing someone acting merely as *"a clipboard between the LLM and the human developers."* MDAnalysis told newcomers they will no longer be judged primarily by code contributed, capped untrusted contributors at **one open pull request at a time** (until two PRs merge), and anchored evaluation on domain judgment and community interaction, echoing IPython and Project Jupyter creator **Fernando Pérez**'s reminder that open source is fundamentally about communities rather than code alone.

---

## 3. High-Signal Open Source in Practice: Profiling PyTorch on Cloud TPUs

If raw diffs and starter bugs no longer carry signal, what does a high-signal open-source contribution actually look like in 2026? I ran into the answer firsthand after native PyTorch TPU support ([`torch_tpu`](https://github.com/google-pytorch/torch_tpu)) was open-sourced at PyTorch Conference 2026, when I ported a standard Hugging Face `transformers` + `peft` LoRA fine-tuning loop ([`Qwen/Qwen2.5-0.5B-Instruct`](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct)) onto a Cloud TPU `v6e-1` VM.

Ask most coding agents for a PyTorch TPU script today and training-cutoff drift shows up immediately: they emit legacy `torch_xla` boilerplate or internal `PrivateUse1` hooks like `torch.tpu.is_available()`.

Even after fixing imports, wrapping my baseline loop in `torch.compile(backend="tpu", dynamic=False)` ran without throwing a single exception while losing **2,537× against steady state** (47,318.7 ms/step mean across six steps versus 18.6 ms/step). Two silent culprits drove almost all of that gap: ragged sequence padding (alongside a per-step `loss.item()` host readback) triggering five consecutive 44 to 77 second cold XLA recompiles, and **12 hidden device-to-host syncs inside `transformers`** that dragged down eager execution even after I bucketed tensor shapes and disabled compilation to inspect the loop.

Peeling those bottlenecks back layer by layer produced the latency waterfall below:

<figure class="ed-figure">
  <div class="ed-card">
    <div class="ed-header">
      <div class="ed-eyebrow">Cloud TPU v6e-1 · Qwen2.5-0.5B LoRA</div>
      <div class="ed-title">Where the 47.3 Seconds Actually Went (Log₁₀-Scaled Waterfall)</div>
      <p class="ed-sub">Diagnostic latency drop from naive compiled recompile thrash through uncompiled eager sync isolation to static-shape compiled steady state on <code>torch_tpu 0.2.0</code>.</p>
    </div>
    <div class="ed-wf-list">
      <div class="ed-wf-stage">
        <div class="ed-wf-label"><strong>1. Ragged XLA compile thrash</strong> <span>Naive <code>torch.compile</code> · <code>padding=True</code> · 5 cold compiles</span></div>
        <div class="ed-wf-bar-wrap">
          <div class="ed-wf-bar-head"><span>6-step mean with recompiles</span> <span>47,318.7&nbsp;ms/step</span></div>
          <div class="ed-wf-track"><div class="ed-wf-fill ed-wf-fill--s1"></div></div>
        </div>
      </div>
      <div class="ed-wf-delta">↓ −99.0% (103.7×) · Drop to bucketed 128-tile eager + remove loop <code>loss.item()</code></div>
      <div class="ed-wf-stage">
        <div class="ed-wf-label"><strong>2. Bucketed eager</strong> <span>128-tile shapes · 12 hidden HF syncs remain</span></div>
        <div class="ed-wf-bar-wrap">
          <div class="ed-wf-bar-head"><span>Eager baseline</span> <span>456.5&nbsp;ms/step</span></div>
          <div class="ed-wf-track"><div class="ed-wf-fill ed-wf-fill--s2"></div></div>
        </div>
      </div>
      <div class="ed-wf-delta">↓ 2.06× faster · Short-circuit 12 <code>transformers</code> SDPA host syncs</div>
      <div class="ed-wf-stage">
        <div class="ed-wf-label"><strong>3. Eager, zero host syncs</strong> <span><code>transformers#50267</code> / TorchTPU Doctor patch</span></div>
        <div class="ed-wf-bar-wrap">
          <div class="ed-wf-bar-head"><span>Clean eager debugging</span> <span>221.5&nbsp;ms/step</span></div>
          <div class="ed-wf-track"><div class="ed-wf-fill ed-wf-fill--s3"></div></div>
        </div>
      </div>
      <div class="ed-wf-delta">↓ 11.9× faster · Cached <code>torch.compile(backend="tpu")</code></div>
      <div class="ed-wf-stage ed-wf-stage--best">
        <div class="ed-wf-label"><strong>4. Compiled steady state</strong> <span>Amortized post-warmup · 2,537× vs. stage 1</span></div>
        <div class="ed-wf-bar-wrap">
          <div class="ed-wf-bar-head"><span>Production steady state</span> <span>18.6&nbsp;ms/step</span></div>
          <div class="ed-wf-track"><div class="ed-wf-fill ed-wf-fill--s4"></div></div>
        </div>
      </div>
      <div class="ed-wf-axis" aria-hidden="true">
        <span class="ed-wf-axis-label">Log₁₀ scale (5 ms base)</span>
        <div class="ed-wf-ticks">
          <span class="t-10ms">10 ms</span>
          <span class="t-100ms">100 ms</span>
          <span class="t-1s">1 s</span>
          <span class="t-10s">10 s</span>
          <span class="t-max">47.3 s</span>
        </div>
      </div>
    </div>
  </div>
  <figcaption class="ed-caption">Measured on Cloud TPU <code>v6e-1</code> (<code>torch_tpu 0.2.0</code>; 2,537× computed from unrounded <code>18.65 ms/step</code> steady state). Full notebook and AST scanner in <a href="/TorchTPUDoctor/">TorchTPU Doctor</a>.</figcaption>
</figure>

A decade on from configuring Jenkins inside Ubuntu Unity on a college laptop, the environment looks unrecognizable: remote Cloud TPU VMs, automated CI runners, and AI-gated GitHub templates. Untangling that waterfall produced three distinct upstream outcomes that show what earns trust today:

### Patching a Verified Bug (`huggingface/peft#4099`)

Tracing execution showed `peft.utils.other.infer_device()` walked a hardcoded vendor allowlist (`cuda`, `mps`, `mlu`, `xpu`, `npu`) and fell back to `'cpu'` on TPU VMs. I opened [`huggingface/peft#4099`](https://github.com/huggingface/peft/pull/4099) (linked to tracking issue [`#4101`](https://github.com/huggingface/peft/issues/4101)) adding `torch.accelerator` routing and unit tests. Narrow (+33 lines, 2 files), hardware-verified, and backed by 10 passing checks, it merged directly into `main`.

<figure class="ed-figure">
  <div class="ed-shot-frame">
    <img src="/assets/images/opt/oss-ai-hf-peft-4099.png" width="1600" height="1002" loading="lazy" alt="Live GitHub screenshot of merged pull request huggingface/peft #4099 adding torch.accelerator TPU backend support to infer_device with 10 passing checks" />
  </div>
  <figcaption class="ed-caption">November 2026 (<a href="https://github.com/huggingface/peft/pull/4099"><code>huggingface/peft#4099</code></a>): narrow, hardware-verified upstream bug fix (+33 lines, 2 files, 10 checks passing) merged into <code>huggingface:main</code>.</figcaption>
</figure>

### Filing Reproducible Traces Even When Closed (`google-pytorch/torch_tpu#6127`)

Instrumenting PyTorch's dispatcher with `TorchDispatchMode` caught two TPU-to-CPU boolean syncs (`aten::_local_scalar_dense`) per eager forward pass inside `transformers.masking_utils._ignore_causal_mask_sdpa`, documented with full stack traces in [`google-pytorch/torch_tpu#6127`](https://github.com/google-pytorch/torch_tpu/issues/6127) (the runnable `TorchDispatchMode` profiler snippet and AST scanner live in [TorchTPU Doctor](/TorchTPUDoctor/)).

The issue resolved as **Closed as not planned**: in the thread discussion, maintainer `yilingyuan` confirmed eager Python control-flow syncs are documented expected behavior (`torch.compile` is the intended zero-sync path) and `peft.infer_device()` belonged on Hugging Face's side. Concrete hardware traces gave both teams a definitive boundary call in minutes.

<figure class="ed-figure">
  <div class="ed-shot-frame">
    <img src="/assets/images/opt/oss-ai-torch-tpu-6127.png" width="1600" height="944" loading="lazy" alt="Live GitHub screenshot of google-pytorch/torch_tpu issue #6127 showing the Closed as not planned status, maintainer assignment, and TorchDispatchMode stack traces" />
  </div>
  <figcaption class="ed-caption">November 2026 (<a href="https://github.com/google-pytorch/torch_tpu/issues/6127"><code>google-pytorch/torch_tpu#6127</code></a>): reproducible hardware traces leading to a definitive Closed as not planned boundary confirmation.</figcaption>
</figure>

### Knowing When Not to Merge (`huggingface/transformers#50267`)

I also opened [`huggingface/transformers#50267`](https://github.com/huggingface/transformers/pull/50267) showing the 2.06× eager speedup (456.5 ms → 221.5 ms/step, dropping the 12 `transformers` syncs across 6 bucketed steps to 0). Highlighted in carmine below is Hugging Face's **Code Agent Policy** from the PR template.

Once maintainers confirmed `torch.compile(backend="tpu")` is the intended zero-sync contract, we closed #50267 without merging. I kept the eager debugging patch inside [TorchTPU Doctor](/TorchTPUDoctor/) rather than adding special-case complexity to `transformers` core, and shipped a drop-in `SKILL.md` so coding agents stop emitting stale `torch_xla` idioms.

<figure class="ed-figure">
  <div class="ed-shot-frame">
    <img src="/assets/images/opt/oss-ai-hf-transformers-50267-callout.png" width="1568" height="1052" loading="lazy" alt="Annotated view of closed pull request huggingface/transformers #50267 highlighting Hugging Face Transformers' official Code Agent Policy beneath the benchmark summary" />
  </div>
  <figcaption class="ed-caption">November 2026 (<a href="https://github.com/huggingface/transformers/pull/50267"><code>huggingface/transformers#50267</code></a>): measured +3 / -1 benchmark findings closed once maintainers confirmed the compiler contract, spliced alongside Transformers' official Code Agent Policy.</figcaption>
</figure>

In 2015, success meant stacking merged PRs. In 2026, **a thoughtfully closed PR backed by profiler traces is just as healthy as a merged one**, because it clarifies library boundaries without inflating maintenance debt.

<figure class="ed-figure">
  <div class="ed-card">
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

The same provenance gap straining GitHub pull requests now runs straight through AI model releases. Just as a plausible diff without a reproduction trace hides broken invariants, a downloadable checkpoint without training code, data provenance, or evals hides what the system actually guarantees. Hugging Face crossed [3 million public models](https://huggingface.co/models) in August 2026, and enterprise teams routinely self-host non-OSI open-weight models for privacy, latency, and fine-tuning economics, yet calling every downloadable checkpoint "open source" blurs three distinct legal tiers:

<figure class="ed-figure">
  <div class="ed-card">
    <div class="ed-header">
      <div class="ed-eyebrow">What “Open” Actually Covers</div>
      <div class="ed-title">Three Legal Tiers Behind “Open AI”</div>
      <p class="ed-sub">Calling every downloadable checkpoint “open source” blurs licensing restrictions, training-corpus transparency, and real reproducibility.</p>
    </div>
    <ol class="ed-tier-grid">
      <li class="ed-tier-card">
        <span class="ed-tier-num">Tier 1 · Restricted</span>
        <div class="ed-tier-title">Custom-Licensed Weights</div>
        <div class="ed-tier-ex"><strong>Llama</strong> (700M MAU cap) &amp; <strong>Gemma</strong> (custom Terms of Use). Powerful artifacts sitting outside OSI approval.</div>
        <div class="ed-tier-chips">
          <span class="ed-chip ed-chip--open">✓ Weights</span>
          <span class="ed-chip ed-chip--closed">✕ OSI License</span>
          <span class="ed-chip ed-chip--closed">✕ Training Data</span>
        </div>
      </li>
      <li class="ed-tier-card ed-tier-card--mid">
        <span class="ed-tier-num">Tier 2 · Permissive</span>
        <div class="ed-tier-title">OSI-Licensed Weights</div>
        <div class="ed-tier-ex"><strong>DeepSeek</strong> (MIT) &amp; most <strong>Qwen 2.5/3</strong> checkpoints (Apache 2.0). Permissive weights without full raw corpora.</div>
        <div class="ed-tier-chips">
          <span class="ed-chip ed-chip--open">✓ Weights</span>
          <span class="ed-chip ed-chip--open">✓ OSI License</span>
          <span class="ed-chip ed-chip--closed">✕ Training Data</span>
        </div>
      </li>
      <li class="ed-tier-card ed-tier-card--full">
        <span class="ed-tier-num">Tier 3 · End-to-End</span>
        <div class="ed-tier-title">Full Open Source AI</div>
        <div class="ed-tier-ex"><a href="https://github.com/allenai/OLMo"><strong>AllenAI OLMo</strong></a>, <a href="https://www.llm360.ai/"><strong>LLM360</strong></a> &amp; Switzerland’s <a href="https://huggingface.co/swiss-ai"><strong>Apertus</strong></a> ship code, weights, and open data curation pipelines together.</div>
        <div class="ed-tier-chips">
          <span class="ed-chip ed-chip--open">✓ Weights</span>
          <span class="ed-chip ed-chip--open">✓ OSI License</span>
          <span class="ed-chip ed-chip--open">✓ Open Data Pipelines</span>
        </div>
      </li>
    </ol>
  </div>
  <figcaption class="ed-caption">Distinguishing downloadable weights from full open-source AI across licensing and training-data provenance.</figcaption>
</figure>

Even the Open Source Initiative's [OSAID 1.0](https://opensource.org/ai/) drew sharp debate. Because OSAID requires *"Data Information"* rather than downloadable raw training corpora, voices across the Free Software Foundation and Debian communities pushed back against relaxing source-level openness, echoing broader warnings from Signal president Meredith Whittaker and AI Now researchers that loose open-AI labels risk legitimizing corporate "openwashing."

### Slopsquatting and Agentic Supply Chains

Coding agents have also opened a new package-layer attack surface underneath repositories. Python Software Foundation developer-in-residence [Seth Larson](https://sethmlarson.dev/) coined [**slopsquatting**](https://socket.dev/blog/slopsquatting-how-ai-hallucinations-are-fueling-a-new-class-of-supply-chain-attacks): a supply-chain attack where adversaries preemptively register package names that LLMs repeatedly hallucinate on PyPI or npm ([documented across nearly 20% of generated package references in USENIX Security 2025 benchmarks](https://arxiv.org/abs/2406.10279)), waiting for automated installs to execute malware. Countering it requires pinning hashed lockfiles (`uv.lock`, `package-lock.json`), enabling OpenSSF malicious-package advisory feeds on GitHub, and blocking unreviewed agent `pip install` or `npm install` commands in CI.

### Clean-Room Rewrites, Copyright Uncertainty, and EU CRA

Traditional software licenses are cracking right alongside model definitions. In 2016, I hand-typed an LGPL 2.1 header above my loklak harvester like signing a shared ledger, and in 2020 GitHub froze my early human-authored repositories inside the Svalbard Arctic Code Vault.

<figure class="ed-figure">
  <div class="ed-shot-frame ed-shot-frame--compact">
    <img src="/assets/images/opt/oss-ai-github-arctic-vault-2020.png" width="962" height="604" loading="lazy" alt="July 2020 GitHub profile screenshot showing Jigyasa Grover's Arctic Code Vault Contributor badge listing adambard/learnxinyminutes-docs, vicky002/AlgoWiki, and fossasia/open-event-server alongside her avatar with Linus Torvalds" />
  </div>
  <figcaption class="ed-caption">July 2020 on GitHub: Arctic Code Vault Contributor badge preserving pre-LLM human commits years before AI rewrites blurred software provenance.</figcaption>
</figure>

Ten years later, in March 2026, decade-long [`chardet`](https://github.com/chardet/chardet/releases/tag/7.0.0) maintainer **Dan Blanchard** rewrote the LGPL Python library in five days using Claude Code to clear CPython standard-library inclusion hurdles, cited a JPlag 1.3% maximum similarity (0.04% average), and relicensed `chardet` 7.0.0 under MIT (and 7.3.0 under 0BSD). Original author **Mark Pilgrim**, absent from the internet since 2011, broke fifteen years of silence to file [Issue #327](https://github.com/chardet/chardet/issues/327) (*"No right to relicense this project"*).

A traditional legal clean room isolates people who read the original code from people who write the replacement. As Pilgrim's objection underscored, AI breaks that firewall twice: the maintainer directing the rewrite already knows the LGPL codebase, and an LLM pretrained on public GitHub already encodes the LGPL corpus in its weights *even if you never paste a single line of original source into the prompt*.

Behind `chardet` sits an unresolved liability squeeze. Under current [U.S. Copyright Office guidance](https://www.copyright.gov/ai/), purely AI-generated code lacks human copyrightability, clouding what a Developer Certificate of Origin (`Signed-off-by`) or Apache CLA actually warrants when 80% of a PR came from a frontier model.

At the same time, Europe's [**Cyber Resilience Act (Regulation (EU) 2024/2847)**](https://eur-lex.europa.eu/eli/reg/2024/2847/oj) tightens downstream SBOM and security accountability: Article 14 mandatory vulnerability-reporting rules for commercial manufacturers took effect on September 11, 2026, ahead of full enforcement and Article 24(3) open-source steward obligations on December 11, 2027. Purely non-commercial maintainers sit outside manufacturer scope and open-source stewards are exempt from administrative fines (Article 64(10)), yet commercial adopters push SBOM, patch-SLA, and provenance demands straight upstream just as authorship grows harder to warrant.

### The Pretraining Ouroboros

Notice how Section 3 and Section 4 collide. Why did frontier coding agents hallucinate stale `torch_xla` idioms when writing native `torch_tpu` scripts? Because models only generalize across APIs backed by abundant public human debugging traces, issues, and idiomatic PRs.

<figure class="ed-figure">
  <div class="ed-art-frame">
    <img src="/assets/images/opt/oss-ai-pretraining-ouroboros.jpg" width="1376" height="768" loading="lazy" alt="Hand-drawn editorial illustration of a clockwork ouroboros consuming human blueprints and exhaling fainter duplicate pages along a closing git-branch loop" />
  </div>
  <figcaption class="ed-caption">The Pretraining Ouroboros: when synthetic diffs outrun human debugging traces and maintainers close their gates, future models end up training on progressively fainter copies of their own output.</figcaption>
</figure>

The **Pretraining Ouroboros** is an ecosystem-scale [data cascade](/Data-Cascades/): when high-craft Stadium maintainers lock external contributions while >40% of remaining public diffs turn synthetic, **future pretraining corpora are starved and poisoned of novel human systems engineering**. For frontier AI labs, funding upstream verification is simple self-preservation against model collapse.

---

## 5. Architecture for the Verification Era

Diagnosis only gets us halfway. If default-open queues are gone and friction no longer filters intent, open source needs concrete architecture across five layers: where durable value sits, how contributors prove depth, how maintainers gate queues without locking out newcomers, how commercial OSS stays solvent, and what enterprises owe upstream.

### The Barbell Bifurcation and the Private-Fork Threat

Beyond PR spam lies a deeper demand shift: once an agent can generate a tailored 200-line helper in thirty seconds, open source splits into a **barbell**:

- **Commodity wrappers shrink:** Thin glue libraries and micro-packages are increasingly inlined rather than installed via `pip` or `npm`.
- **Hard-to-verify infrastructure becomes 10× more vital:** Compilers, cryptographic engines, browsers, databases, accelerator backends like `torch_tpu`, and public eval suites cannot be casually vibe-coded. Their moat is years of edge-case testing, hardware certification, and formal invariants.

<figure class="ed-figure">
  <div class="ed-art-frame">
    <img src="/assets/images/opt/oss-ai-barbell-bifurcation.jpg" width="1376" height="768" loading="lazy" alt="Hand-drawn editorial illustration showing fragile pip and npm wrapper boxes dissolving on the left while a git girder tilts toward silicon, crypto, and compiler bedrock on the right" />
  </div>
  <figcaption class="ed-caption">Open source's value barbell: inline agent synthesis hollows out micro-utilities while compounding reliance on invariant-heavy systems infrastructure.</figcaption>
</figure>

There is a sharper counter-thesis hiding inside Steve Ruiz's question (*"If writing code is easy, why take outside PRs?"*). Because coding agents also make it trivial for companies to maintain **private AI-rebased forks** instead of waiting weeks for upstream review, AI threatens the *incentive to upstream fixes at all*. Unless upstream review stays fast and predictable, shared patches dry up and ecosystems fracture into private copies.

### Proof of Verification Replaces Diff Volume

Keeping upstream review fast requires replacing broken proxies for contributor trust. Green contribution graphs and raw PR counts are finished as measures of depth; building [Proof of Work](/ProofOfWork/) to grade coding practicums from debugging process confirmed that shipping working code has never been easier and never meant less: two submissions can both pass 10/10 unit tests and hit the same validation score while one traces invariants methodically and the other rides blind prompt loops until a lucky run turns green.

Trust now follows **verification artifacts**: minimal reproductions, hardware traces, differential tests, and [**Pass<sup>k</sup>**](/TechnicalAdvisoryBoardsDevToolsGTM/) reliability checks (the probability all *k* consecutive runs succeed — for example, requiring a bug-repro test to fail 5/5 times pre-patch and pass 5/5 times post-patch so flaky agent fixes cannot sneak past CI) written *before* opening a PR.

The bright side is huge. Throughput asymmetry only bites when a *human* is the verifier. Wherever a machine checks the work (strict types, fuzzers, differential tests, proof assistants like [Lean](https://lean-lang.org/)), generating ten patches is cheap and rejecting nine is cheaper still.

### Explicit Trust, the Global English Paradox, and the 2030 Maintainer Cliff

Default-open pull request queues are not returning. Yet representation in open source was already fragile long before AI contribution rules existed: across years of helping grow **Women Who Code** chapters in India, organizing with global communities like **FOSSASIA**, and keynoting [Open Source 101](/keynotin-at-open-source-101/) in 2018, highlighting [GitHub's 2017 Open Source Survey](https://opensourcesurvey.org/2017/) showing just 3% women and 1% non-binary contributors stunned the room.

<figure class="ed-figure">
  <div class="ed-card">
    <div class="ed-header">
      <div class="ed-plate-meta">
        <div class="ed-eyebrow">Community Context · Representation Before AI Gates</div>
        <span class="ed-plate-zoom">Click either frame to zoom</span>
      </div>
      <div class="ed-title">Why Contribution Gates Must Filter Bots, Not Newcomers</div>
    </div>
    <div class="ed-plate-asym">
      <div class="ed-plate-item">
        <div class="ed-tile-media ed-tile-media--tweet">
          <img src="/assets/images/wp-archive/2018/screen-shot-2018-02-27-at-12-17-18-pm-743f8b25.png" width="1199" height="662" loading="lazy" alt="Original February 17, 2018 live tweet from Chris Lorch at Open Source 101 reacting to Jigyasa Grover highlighting GitHub's 2017 survey showing 3 percent women and 1 percent non-binary open-source contributors" />
        </div>
        <div class="ed-plate-label"><strong>Feb 2018 · Open Source 101</strong> <span>Live reaction to GitHub's 2017 representation stats.</span></div>
      </div>
      <div class="ed-plate-item">
        <div class="ed-tile-media ed-tile-media--photo">
          <img src="/assets/images/opt/oss-ai-wwc-bengaluru-launch.jpg" width="476" height="300" loading="lazy" alt="Jigyasa Grover at the Women Who Code Bengaluru chapter inaugural event alongside Women Who Code leadership and community builders" />
        </div>
        <div class="ed-plate-label"><strong>Women Who Code · Bengaluru</strong> <span>Inaugural chapter launch with local leaders.</span></div>
      </div>
    </div>
  </div>
  <figcaption class="ed-caption">Representation was already razor-thin before AI policies existed; careless prose bans risk locking out the exact global contributors growing open source next.</figcaption>
</figure>

Tightening gates carelessly exposes three structural blind spots that most policy essays miss:

<figure class="ed-figure">
  <div class="ed-card">
    <div class="ed-header">
      <div class="ed-eyebrow">Three Blind Spots</div>
      <div class="ed-title">Where Naive AI Bans Backfire</div>
    </div>
    <ul class="ed-trio-grid">
      <li class="ed-trio-card">
        <span class="ed-trio-num">01 · Inclusion Filter</span>
        <div class="ed-trio-title">The Global English Paradox</div>
        <div>Even across broader ecosystem roles beyond code commits, representation skewed heavily male (14% women, 4% non-binary in the <a href="https://www.linuxfoundation.org/research/the-2021-linux-foundation-report-on-diversity-equity-and-inclusion-in-open-source">2021 LF DEI survey</a>) while India, Brazil, and Nigeria drive massive growth. Banning “AI-polished prose” flags non-native engineers editing grammar. <strong>Gate on reproducible evidence, not prose policing.</strong></div>
      </li>
      <li class="ed-trio-card">
        <span class="ed-trio-num">02 · Security Illusion</span>
        <div class="ed-trio-title">Vouch’s XZ-Scale Persona Gap</div>
        <div>Explicit vouching (<a href="https://github.com/mitchellh/vouch"><code>mitchellh/vouch</code></a>) stops drive-by slop cold, yet cannot block autonomous personas landing months of helpful test PRs across 50 repos before slipping in a backdoor. <strong>Pair social trust with deterministic supply-chain checks.</strong></div>
      </li>
      <li class="ed-trio-card">
        <span class="ed-trio-num">03 · Pipeline Collapse</span>
        <div class="ed-trio-title">The 2030 Senior Maintainer Cliff</div>
        <div>AI is depleting <code>good first issue</code> tickets and junior engineering work simultaneously, threatening bridges like GSoC and <a href="https://www.outreachy.org/">Outreachy</a>. <strong>Swap trivial coding ramps for verification-first onboarding.</strong></div>
      </li>
    </ul>
  </div>
  <figcaption class="ed-caption">Why effective open-source governance pairs inclusive technical evidence with hardened supply chains and deliberate mentorship ramps.</figcaption>
</figure>

To address all three without burning out core maintainers, projects need a concrete **3-Tier Repro-First Contribution Funnel** that replaces `good first issue` trivia with verification-first starter labels (`needs-repro`, `needs-trace`, `needs-bisect`, `needs-doc-test` — building on [contributing beyond raw code](/dive-into-open-source-go-beyond-coding/)):

<figure class="ed-figure">
  <div class="ed-card">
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
        <div class="ed-funnel-body">Newcomers earn trust through <code>needs-repro</code>, <code>needs-trace</code>, <code>needs-bisect</code>, and adversarial reviews of agent diffs.</div>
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
  <figcaption class="ed-caption">Keep the entry ramp wide open on verification while protecting core architectural review time.</figcaption>
</figure>

**Closing the Tier 0 CI Loophole:** Experienced maintainers will rightly spot two hazards inside Tier 0. Running untrusted external code in repository CI opens `pull_request_target` remote-code-execution and crypto-mining risks (*"pwn requests"*), which is why GitHub holds first-time fork workflows for manual approval. And executing heavy benchmarks or fuzzers on 10,000 free agent PRs simply trades *maintainer burnout* for *CI minute and GPU bankruptcy*.

Tier 0 only scales when gated by **hermetic zero-secret sandboxes**, **reproducible local attestation logs** (so the contributor's machine bears the compute cost before maintainer-approved CI runs), or **foundation- and lab-sponsored runner pools**. Set repository fork policy to require manual approval only for accounts new to GitHub so this zero-secret structural pre-gate runs automatically (including on PR description edits via `edited`), while keeping paid GPU/TPU test suites behind a maintainer label or protected GitHub Environment:

<figure class="ed-figure">
  <div class="ed-code-card">
    <div class="ed-code-card__bar">
      <span>.github/workflows/tier0-repro-gate.yml</span>
      <span>Read-Only Hermetic Pre-Gate</span>
    </div>
    <pre><code class="language-yaml">{% raw %}on:
  pull_request: # NEVER pull_request_target on untrusted fork code
    types: [opened, synchronize, reopened, edited] # Re-evaluate when PR body is edited
permissions:
  contents: read # Read-only checkout; zero write scopes or repo secrets
jobs:
  verify-repro-contract:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@v4
        with:
          fetch-depth: 0 # On huge monorepos, query the PR Files API instead
      - name: Require linked issue &amp; repro/test diff
        env:
          PR_BODY: ${{ github.event.pull_request.body }}
        run: |
          KW='(fix(es|ed)?|clos(e|es|ed)|resolv(e|es|ed)|refs?)'
          REF='([^[:space:]]*#[0-9]+|https://github\.com/[^[:space:]]+/issues/[0-9]+)'
          printf '%s\n' "$PR_BODY" | grep -Eiq "${KW}[[:space:]]+${REF}" \
            || { echo "Link an issue (e.g., Fixes #123 or Resolves #123)"; exit 1; }
          git diff --name-only "origin/${GITHUB_BASE_REF}...HEAD" \
            | grep -Eq '^(tests/|repro/|benchmarks/)' \
            || { echo "Missing repro or benchmark artifact"; exit 1; }{% endraw %}</code></pre>
  </div>
  <figcaption class="ed-caption">Minimal safe Tier 0 pre-gate: read-only checkout, zero write scopes or repo secrets, automatic re-runs on PR body edits, and a 5-minute structural diff check before maintainer review or paid GPU/TPU CI runs.</figcaption>
</figure>

### `AGENTS.md` Is `robots.txt`, Not a Firewall

Alongside automated CI gates, ignoring coding agents inside the repository itself leaves well-intentioned tools guessing from outdated training weights. The Processing Foundation's mentor-first `AGENTS.md` approach ([`processing/processing4#1453`](https://github.com/processing/processing4/pull/1453) and [`p5.js`'s `AGENTS.md`](https://github.com/processing/p5.js/blob/main/AGENTS.md)) models a smarter path: instructing interactive coding assistants not to analyze the codebase or edit files until they have spoken with the contributor, pointed them to `CONTRIBUTING.md`, `AI_USAGE_POLICY.md`, and community channels, and confirmed they actually understand the issue.

Be clear-eyed about enforcement, though: **`AGENTS.md` is `robots.txt` for cooperative builders, not a security firewall** against autonomous "OpenClaw"-like bounty bots. Cooperative assistants obey repository contracts; bad actors ignore them. Pair the 8-rule contributor contract below with hard CI and vouch checks underneath:

<figure class="ed-figure">
  <div class="ed-code-card ed-code-card--wrap">
    <div class="ed-code-card__bar">
      <span>AGENTS.md · Cooperative Repository Contract</span>
      <span>8 Rules · Drop-In Template</span>
    </div>
    <pre><code class="language-markdown"># AGENTS.md — Repository Contract for Coding Agents
1. STOP before editing code: summarize CONTRIBUTING.md and ask which open issue the human reproduced locally.
2. NEVER open a PR or issue comment autonomously without explicit human review of every line.
3. Require a minimal failing test or hardware/profiler trace before proposing any bug or performance fix.
4. Preserve public APIs and runtime contracts; do not add workarounds without maintainer sign-off.
5. Do not loosen assertions or mock away invariants to make CI pass.
6. Run the local test, lint, and typecheck suite and paste exact output.
7. Disclose substantive AI assistance honestly; the human author owns every line and all follow-up review.
8. If the contributor is new, guide them through reproducing the issue rather than writing the final patch for them.</code></pre>
  </div>
  <figcaption class="ed-caption">Cooperative agent contract for volunteer and foundation repos; pair with automated CI gates to catch non-compliant bots.</figcaption>
</figure>

Put team capacity, threat model, and onboarding goals together, and no single AI contribution policy fits every repository. Match the gate directly to your project's structure:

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
          <div class="ed-matrix-ex">curl, Hono, Ghostty</div>
          <div class="ed-matrix-body">
            <p class="ed-matrix-row"><strong>Risk:</strong> Burnout from drive-by diffs.</p>
            <p class="ed-matrix-row"><strong>Playbook:</strong> Require approved issue before PRs; adopt <code>VOUCHED.td</code>; auto-close unlinked diffs.</p>
          </div>
        </div>
        <div class="ed-matrix-cell">
          <div class="ed-matrix-axis-mobile">Funded Org · High Defense</div>
          <div class="ed-matrix-top"><strong>Security-Critical &amp; Commercial OSS</strong><span class="ed-matrix-pill">Maintainer-Only + Fuzz</span></div>
          <div class="ed-matrix-ex">Ladybird, tldraw, crypto, kernels</div>
          <div class="ed-matrix-body">
            <p class="ed-matrix-row"><strong>Risk:</strong> Subtle backdoors, XZ-scale personas, or roadmap drag.</p>
            <p class="ed-matrix-row"><strong>Playbook:</strong> Restrict external PRs; pair human review with OSS-Fuzz/Big Sleep &amp; signed provenance.</p>
          </div>
        </div>
      </div>
      <div class="ed-matrix-rowwrap">
        <div class="ed-matrix-ylabel ed-matrix-ylabel--teal">Scale &amp; Onboarding</div>
        <div class="ed-matrix-cell">
          <div class="ed-matrix-axis-mobile">Lean Team · Onboarding Focus</div>
          <div class="ed-matrix-top"><strong>Learning Communities</strong><span class="ed-matrix-pill ed-matrix-pill--teal">Review-as-Onboarding</span></div>
          <div class="ed-matrix-ex">Mentorship orgs, MDAnalysis, Processing, Outreachy</div>
          <div class="ed-matrix-body">
            <p class="ed-matrix-row"><strong>Risk:</strong> Agents burning <code>good first issue</code> ramps &amp; one-shotting detailed project specs.</p>
            <p class="ed-matrix-row"><strong>Playbook:</strong> Turn <code>AGENTS.md</code> into a mentor; use 2–3 sentence prompts with higher project ambition; cap newcomers at 1 open PR; grade live comprehension &amp; community engagement.</p>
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

### The Tailwind Paradox and Maintainer-First Economics

Even well-designed contribution gates cannot keep a project alive if AI breaks its economic engine. In January 2026, Adam Wathan disclosed in [`tailwindlabs/tailwindcss.com#2388`](https://github.com/tailwindlabs/tailwindcss.com/pull/2388) that Tailwind Labs had laid off **75% of its engineering team (three of its four engineers)**: despite record npm downloads, documentation traffic had fallen ~40% from early 2023 levels and commercial revenue nearly 80% as developers queried LLMs instead of visiting Tailwind's site.

The irony sits in the PR itself: #2388 asked Tailwind to add **`/llms.txt`**, and Wathan **rejected** it because making docs easier for LLMs to scrape accelerates the exact funnel collapse threatening the company.

That defines the **Tailwind Paradox**: making documentation machine-readable reduces hallucinated APIs for volunteer projects, yet severs the customer-acquisition funnel for commercial open-source companies funded through documentation traffic. For **volunteer and foundation projects**, publishing `AGENTS.md`, `SKILL.md`, and `llms.txt` is pure upside. For **commercial OSS companies**, sustainability has to move into paid MCP servers, enterprise governance, hosted tiers, or usage-linked licensing.

### What Enterprise AI Leaders and Frontier Labs Owe Upstream

Most of this conversation lectures individual developers and volunteer maintainers while letting the largest beneficiaries off the hook: **enterprises and frontier AI labs**.

Working inside large-scale production ML organizations and sharing frontier AI workflows on stages like **Google I/O**, you see the downstream reality firsthand: internal AI coding tools accelerate velocity against open-source dependencies and internal forks every hour of the day. Deploying coding agents that bypass upstream docs while expecting volunteer maintainers to shoulder unpaid security triage and downstream EU CRA compliance demands leaves your own supply chain exposed.

<figure class="ed-figure">
  <div class="ed-photo-frame">
    <img src="/assets/images/opt/google_io_feature.jpg" width="1280" height="718" loading="lazy" alt="Jigyasa Grover featured on the Google I/O main keynote screen at Shoreline Amphitheatre alongside Sundar Pichai as AI Engineering & Research Lead" />
  </div>
  <figcaption class="ed-caption">On the Google I/O main keynote screen as AI Engineering &amp; Research Lead: seeing both sides from frontier AI product stages to volunteer GitHub queues makes clear why enterprises and labs cannot treat upstream maintenance as someone else's problem.</figcaption>
</figure>

Four concrete moves separate responsible AI leaders from extractive ones:

1. **Audit internal performance incentives and ban raw external PRs:** Strip raw external PR or commit counts out of engineering performance packets so junior hires never feel pressured to spam public repos for "OSS impact," and make submitting unverified agent diffs upstream an internal engineering violation.
2. **Upstream clean fixes from internal AI-rebased forks:** When internal agents fix a bug or hardware regression in a forked dependency, allocate explicit sprint hours to turn that patch into a minimal upstream reproduction rather than letting private forks drift permanently.
3. **Tie AI budgets directly to maintenance funding:** Join the [Open Source Pledge](https://opensourcepledge.com/) (USD 2,000+ per developer per year paid transparently to maintainers) or co-fund public-good infrastructure modeled on Germany's [Sovereign Tech Agency](https://www.sovereign.tech/) (€60M+ invested across foundational open infrastructure).
4. **Fund upstream verification compute and open evals:** Frontier labs whose models train on public code should contribute shared open evaluation suites, continuous fuzzing compute, and GPU/TPU CI runner grants directly to volunteer ecosystems.

### Resolving the Merge Conflict: A Three-Branch Playbook

Put contributors, maintainers, and upstream sponsors together, and resolving the merge conflict becomes daily engineering discipline:

<figure class="ed-figure">
  <div class="ed-card">
    <div class="ed-header">
      <div class="ed-eyebrow">Both Branches, Merged</div>
      <div class="ed-title">How to Resolve the Conflict Today</div>
    </div>
    <div class="ed-playbook-grid">
      <div class="ed-play-col">
        <h4>branch: contributor (if you open PRs)</h4>
        <ul>
          <li><strong>Reproduce first:</strong> bring failing tests, hardware traces, or profiler numbers before proposing a diff.</li>
          <li><strong>Respect the house rules:</strong> read <code>CONTRIBUTING.md</code> and <code>AGENTS.md</code>; accept principled closures gracefully.</li>
          <li><strong>Own every line:</strong> use any AI tool you like, but understand the invariant and answer review questions yourself.</li>
        </ul>
      </div>
      <div class="ed-play-col ed-play-col--maint">
        <h4>branch: maintainer (if you review PRs)</h4>
        <ul>
          <li><strong>Gate on evidence, not prose:</strong> verify reproductions and tests instead of policing non-native English grammar.</li>
          <li><strong>Keep an entry ramp open:</strong> swap <code>good first issue</code> trivia for <code>needs-repro</code> onboarding and clear agent contracts.</li>
          <li><strong>Automate mechanical triage:</strong> deploy strict typechecks, fuzzers, and zero-secret CI verifiers so humans review architecture.</li>
        </ul>
      </div>
    </div>
    <div class="ed-merge-stem" aria-hidden="true"></div>
    <div class="ed-merge-commit">
      <span class="ed-merge-pill">git merge --no-ff</span>
      <span><strong>Resolved on main:</strong> Zero-cost syntax checked by deterministic machines, guided by human stewardship, backed by enterprise funding (Open Source Pledge, upstreamed fork fixes, and shared CI compute) so the door stays open for the next newcomer.</span>
    </div>
  </div>
  <figcaption class="ed-caption">Practical discipline uniting contributors, maintainers, and the enterprises that depend on both.</figcaption>
</figure>

---

## Closing Thought

Every so often, I still look back at those 2015 Ubuntu screenshots and remember how small my room in Delhi felt at 1:00 AM, and how impossibly large the world felt on the other side of that glowing laptop screen.

My mentors across those early communities did not give up their evenings to answer clumsy questions, review rough patches, or help untangle broken builds because they were short on keystrokes. Any one of them could have written my entire summer project faster on a quiet weekend.

What they really gave a college student halfway across the world is something no benchmark measures: **permission to belong to the craft**. The quiet certainty that if you read the docs, broke the build, fixed your own mistakes, and showed up honestly, someone across an ocean would take your mind seriously.

We talk about this AI rupture in telemetry: pull-request curves, review latency, maintainer hours, funding cliffs. Those numbers are real, and we have to engineer around them. Yet the deepest loss will never show up on an Octoverse chart: a generation growing up where every stranger looks indistinguishable from a bot, and **suspicion replaces generosity as the default posture of the internet**.

Code will keep getting cheaper. Agents will write cleaner loops and catch shallower bugs than any of us ever could. Far from making open source obsolete, cheap code strips away the illusion that typing was ever the point. What stays precious is what machines cannot manufacture: taste, care for the maintainer five years from now, and the grace to leave the ladder down behind you.

Somewhere tonight, in a room in Delhi or Lagos or São Paulo, a curious newcomer just pushed back on their coding agent's shortcut, ran the failing test themselves until the bug finally clicked, trimmed the diff down to the lines they can honestly defend, and paused over *Create pull request*, wondering whether a weary maintainer will mistake them for another bot.

We have to build stronger walls against the flood. Every maintainer knows that. Just make sure we still leave a door where a human can knock, show their real work, and hear someone on the other side say: *I see what you understood here. Let's make it better together.*

---

*Whether you maintain an open-source project, are drafting an AI policy and project briefs ahead of 2027 mentorship intakes, or lead enterprise AI engineering, I would love to compare notes on what works in your repositories. Reach out on [LinkedIn](https://www.linkedin.com/in/jigyasa-grover/), [X](https://x.com/jigyasa_grover), or [GitHub](https://github.com/jigyasa-grover).*
