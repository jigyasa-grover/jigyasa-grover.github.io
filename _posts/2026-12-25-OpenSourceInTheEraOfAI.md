---
layout: post
type: blog
title: "Merge Conflict: Open Source in the Era of AI 🔀"
date: 2026-12-25 08:00:00 +0000
last_modified_at: 2026-12-26
prose_read_mins: 22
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

In early November 2026, I clicked *Create pull request* on [`huggingface/transformers`](https://github.com/huggingface/transformers/pull/50267) to submit a three-line Cloud TPU speedup. Inside the pull-request template sat a blunt **Code Agent Policy**: the repository was overwhelmed by agent-written PRs and issue comments, first-time contributors were barred from submitting code-agent PRs, and autonomous "OpenClaw"-like agents were asked not to open PRs or issues at all.

Eleven years earlier, at 1:00 AM in late April 2015, I had refreshed [Google Melange](https://www.google-melange.com/archive/gsoc/2015) (Google's retired open-source web portal that ran student mentorship programs from 2009 to 2015), seen my name accepted into [**Google Summer of Code (GSoC)**](https://summerofcode.withgoogle.com/) (Google's global stipend-backed program pairing newcomers with open-source organizations, in my case **FOSSASIA**; [my 2015 acceptance night](/google-summer-of-code-2015-dreams-do-come-true/)), and called my family to celebrate. Back then, maintainers *hunted* for newcomers willing to wrestle with a broken build. Today, maintainers erect barricades just to find the *humans* inside their queues.

I have spent more than a decade since on both sides of the merge button, shipping upstream code, hardware traces, and billion-scale production ML systems while mentoring newcomers, chairing global programs, and stewarding open-source communities. Frontier coding agents already emit cleaner boilerplate than a tired engineer at midnight. What is straining open source is **throughput asymmetry**: generating a plausible diff now costs pennies, while reviewing, testing, and maintaining it for *five years* still demands scarce human judgment. Opening a PR and reviewing one have always pulled in opposite directions. AI turned that quiet tension into an open merge conflict.

<figure class="ed-figure">
  <div class="ed-card">
    <div class="ed-header">
      <div class="ed-eyebrow">2015 to 2026+ · More Than a Decade Across Both Sides</div>
      <div class="ed-title">Building Code vs. Stewarding Communities</div>
    </div>
    <div class="ed-tl-sheet">
      <div class="ed-tl-cols"><span class="ed-tl-colhead-era">Era</span> <span class="ed-tl-key ed-tl-key--build">Shipping Code, Research &amp; Production ML</span> <span class="ed-tl-key ed-tl-key--steward">Mentoring, Governance &amp; Global Impact</span></div>
      <ul class="ed-tl-ledger">
        <li class="ed-tl-row">
          <div class="ed-tl-era">2015–16</div>
          <div class="ed-tl-track ed-tl-track--build"><strong>2× GSoC (FOSSASIA) &amp; Open Docs</strong> Built sQuick in Pharo, shipped 86 PRs/issues on <a href="https://github.com/loklak/loklak_server"><code>loklak_server</code></a>, and authored <a href="https://learnxinyminutes.com/smalltalk/">Learn Smalltalk in Y Minutes</a> (12.4K+ ★ repo).</div>
          <div class="ed-tl-track ed-tl-track--steward"><strong>GCI Mentor &amp; Community Builder</strong> Mentored teenage first-timers across <a href="/mentoring-google-code-in-2015-providing-support-guidance/">FOSSASIA</a> and <a href="/being-a-mentor-googlecodein-learnitgirl/">Learn IT, Girl!</a>; led workshops from Delhi to Singapore.</div>
        </li>
        <li class="ed-tl-row">
          <div class="ed-tl-era">2017–19</div>
          <div class="ed-tl-track ed-tl-track--build"><strong>International Research &amp; Twitter ML</strong> 53 PRs/issues on <a href="https://github.com/hashkat/hashkat"><code>hashkat</code></a> (NRC Canada), spatial multi-agent UI on <a href="https://github.com/cormas/cormas"><code>cormas</code></a> (<a href="/paris-france-to-maribor-slovenia-and-beyond-chronicles-of-cormas-pharo/">IRD Paris, ACM IWST</a>), and ML engineering at Twitter/X.</div>
          <div class="ed-tl-track ed-tl-track--steward"><strong>Red Hat Award, Pharo Admin &amp; PyCon</strong> Won the <a href="/winning-red-hat-women-in-open-source-academic-award-2017-the-summit-a-week-in-boston-and-more/">Red Hat Women in Open Source Award</a>; ran <a href="/weekend-trippin-google-mentor-summit-2017/">Pharo's GSoC cohort</a>; keynoted <a href="/keynotin-at-open-source-101/">Open Source 101</a>; co-chaired PyCon US Financial Aid (3 yrs).</div>
        </li>
        <li class="ed-tl-row">
          <div class="ed-tl-era">2020–23</div>
          <div class="ed-tl-track ed-tl-track--build"><strong>Arctic Code Vault &amp; Billion-Scale ML</strong> Preserved in GitHub's 2020 Svalbard Vault; architected large-scale ML ranking and personalization across Meta and Faire.</div>
          <div class="ed-tl-track ed-tl-track--steward"><strong>Author &amp; Policy-Cited Research</strong> Co-authored <a href="/BOOK-LAUNCH-Sculpting-Data-for-ML/"><em>Sculpting Data for ML</em></a> (assigned at Cornell Tech, 100+ citations) and <a href="/PrivacyPreservingML1/">Springer privacy-ML chapters</a> cited by Stanford's Cyber Policy Center.</div>
        </li>
        <li class="ed-tl-row">
          <div class="ed-tl-era">2024–26</div>
          <div class="ed-tl-track ed-tl-track--build"><strong>Production ML, HF &amp; Cloud TPUs</strong> Machine Learning Engineer at Uber in San Francisco; merged <a href="https://github.com/huggingface/peft/pull/4099"><code>peft#4099</code></a>; profiled <a href="https://github.com/google-pytorch/torch_tpu/issues/6127"><code>torch_tpu#6127</code></a> &amp; <a href="https://github.com/huggingface/transformers/pull/50267"><code>transformers#50267</code></a>.</div>
          <div class="ed-tl-track ed-tl-track--steward"><strong>14× Awards, Google I/O &amp; 50K+ Trained</strong> Featured on the Google I/O main keynote; Google Developer Advisory Board &amp; Google.org AI for Science mentor; 200+ talks across 21 countries; 50K+ engineers trained (<a href="/teaching/">LinkedIn Learning</a> &amp; enterprise bootcamps).</div>
        </li>
      </ul>
    </div>
    <div class="ed-roadmap ed-roadmap--inset" role="region" aria-label="Key takeaways by audience">
      <div class="ed-roadmap__head"><span>Reader Guide</span><span class="ed-roadmap__sub">Jump by Role · 22 min prose + playbooks</span></div>
      <ul class="ed-roadmap__grid">
        <li class="ed-roadmap__item"><span class="ed-roadmap__role">01 · Contributors</span> <strong>Opening pull requests</strong> <span class="ed-roadmap__desc">Why traces, benchmarks, and knowing when <em>not</em> to merge outweigh diff volume.</span> <a href="#3-high-signal-open-source-in-practice-profiling-pytorch-on-cloud-tpus">Cloud TPU case study&nbsp;↓</a></li>
        <li class="ed-roadmap__item"><span class="ed-roadmap__role">02 · Maintainers &amp; Mentors</span> <strong>Stewarding repos</strong> <span class="ed-roadmap__desc">2027 mentorship readiness, 3-tier repro funnel, hermetic CI YAML, <code>AGENTS.md</code>, and 2×2 matrix.</span> <a href="#5-architecture-for-the-verification-era">Governance playbooks&nbsp;↓</a></li>
        <li class="ed-roadmap__item"><span class="ed-roadmap__role">03 · AI Leaders &amp; Labs</span> <strong>Leading AI teams</strong> <span class="ed-roadmap__desc">Private forks, Tailwind's docs squeeze, and funding upstream verification.</span> <a href="#what-enterprise-ai-leaders-and-frontier-labs-owe-upstream">Enterprise playbook&nbsp;↓</a></li>
      </ul>
    </div>
  </div>
  <figcaption class="ed-caption">More than a decade on both sides of the merge button: 245+ upstream PRs and issues across 32 repositories alongside billion-scale production ML, 14× industry awards, 200+ stages across 21 countries, and 50,000+ engineers trained.</figcaption>
</figure>

---

## 1. What Friction Quietly Protected

If your first programming experience included an agent that maps a 200-file repo in four seconds, it is easy to forget how much raw friction entering open source once demanded.

In late 2014, as an undergrad at Delhi Technological University, I [self-taught Git](/getting-started-with-git/) from [*Pro Git*](https://git-scm.com/book/en/v2) and wandered into [Pharo](https://pharo.org/) and [FOSSASIA](https://fossasia.org/). Learning a live Smalltalk VM meant idling across time zones in `#pharo` on [IRC](https://en.wikipedia.org/wiki/Internet_Relay_Chat) (*Internet Relay Chat*, the bare-bones 1988 terminal chatrooms where open source lived long before Slack workspaces or Discord servers existed), reading [*Pharo by Example*](https://books.pharo.org/pharo-by-example/), and learning from mentors **Sean P. DeNigris** and **Martin Bähr** (eMBee). Sean's note from [March 2015](/starting-with-smalltalk-pharo-spec/) stuck with me:

> "You have in your hands, not a programming language, but a live, dynamic, turtles-all-the-way-down environment... if you put in enough time and effort to actually think in it, it will help you program better in any language you use."
>
> — Sean P. DeNigris, [March 2015](/starting-with-smalltalk-pharo-spec/)

Every step required *mechanical grit*. Getting started practically began with dual-booting Ubuntu on a student laptop; even the dark Unity Chrome titlebar and orange back arrow in my archived screenshots give away the era. Building sQuick during [my first Google Summer of Code in 2015](/adios-google-summer-of-code-2015-wrap-up-fossasia/) meant waiting a day or two for email approval on CI Inria just to [hand-edit Jenkins shell scripts](/ci-automated-build-for-your-pharo-application/) and watch console logs crawl line by line.

That friction did two jobs at once. Wrestling with Linux dual-boots, CI logs, and live object images forced real apprenticeship while acting as an implicit spam filter: nobody survived three weeks of mailing lists and broken builds without *genuine intent*. Because maintainers could trust that intent, they invested back generously, and newcomers paid it forward. Months after that summer, [mentoring teenage newcomers for Google Code-In](/mentoring-google-code-in-2015-providing-support-guidance/) and reviewing a student's hand-written patch on [`fossasia/gci15.fossasia.org#340`](https://github.com/fossasia/gci15.fossasia.org/pull/340), I could see *exactly* where their mental model slipped. Their effort was legible, turning review time into an investment in a person rather than a tax on my evening.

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

Once you built a public track record of real commits, your GitHub profile spoke for you anywhere in the world, *even if you knew nobody in the room*. Authoring [Learn Smalltalk in Y Minutes](https://learnxinyminutes.com/smalltalk/) and shipping 86 PRs and issues on [`loklak/loklak_server`](https://github.com/loklak/loklak_server) during [my second GSoC summer in 2016](/google-summer-of-code-2016-another-season-with-fossasia-yet-again/) opened two international research internships straight from my commit history: [modeling social-network dynamics on `hashkat/hashkat`](/helping-hashkat/) at Canada's **National Research Council (NRC)** via Mitacs Globalink, then designing a spatial simulation UI for [`cormas/cormas`](https://github.com/cormas/cormas) at **IRD Paris** and publishing [our spatial-grid paper at ACM IWST](https://dl.acm.org/doi/10.1145/3139903.3139915) ([full Paris-to-Slovenia chronicle](/paris-france-to-maribor-slovenia-and-beyond-chronicles-of-cormas-pharo/)).

Within four years, that same public trail carried me from student contributor to meeting **Linus Torvalds** at Linux's 25th anniversary in Toronto (a quarter-century after his August 25, 1991 Usenet post), receiving the [Red Hat Women in Open Source Academic Award](/winning-red-hat-women-in-open-source-academic-award-2017-the-summit-a-week-in-boston-and-more/), [administering Pharo's GSoC cohort](/weekend-trippin-google-mentor-summit-2017/), and co-chairing PyCon US Financial Aid.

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
            <img src="/assets/images/wp-archive/2016/12512418_812798195491360_8658665743264942446_n-33e93de8.jpg" width="960" height="640" class="ed-throwback" loading="lazy" alt="Jigyasa Grover wearing a red FOSSASIA t-shirt addressing a packed room in front of a Google Summer of Code 2016 slide at Women Techmakers Delhi Open Source and Women in April 2016" />
          </div>
          <div class="ed-tile-cap"><strong>Apr 2016 · New Delhi</strong> WTM Delhi GSoC session</div>
        </div>
        <div class="ed-contact-tile">
          <div class="ed-tile-media">
            <img src="/assets/images/opt/oss-ai-linus-torvalds-linuxcon-2016.png" width="400" height="300" class="ed-throwback" style="object-position: center 20%" loading="lazy" alt="Jigyasa Grover with Linus Torvalds, creator of Linux and Git, at LinuxCon North America in Toronto celebrating the 25th anniversary of Linux in August 2016" />
          </div>
          <div class="ed-tile-cap"><strong>Aug 2016 · Toronto</strong> With Linus Torvalds</div>
        </div>
        <div class="ed-contact-tile">
          <div class="ed-tile-media">
            <img src="/assets/images/wp-archive/2017/photogrid_1486052550585-0e97d0b5.jpg" width="1280" height="719" class="ed-throwback" style="object-position: 54% 48%" loading="lazy" alt="Jigyasa Grover sitting outdoors on a sunny winter lunch break at the Institut de Recherche pour le Développement (IRD) campus in Paris with the frozen pond behind her during her 2017 CORMAS Pharo research internship" />
          </div>
          <div class="ed-tile-cap"><strong>Early 2017 · Paris</strong> IRD CORMAS Pharo research</div>
        </div>
      </div>
      <div class="ed-contact-row ed-contact-row--3-tall">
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
  <figcaption class="ed-caption">From a GSoC session in New Delhi to LinuxCon North America, IRD Paris, Red Hat Summit, Google Mentor Summit, and PyCon US: the apprenticeship arc made possible when effort produced legible signal.</figcaption>
</figure>

That whole cycle ran on Linus Torvalds' August 25, 2000 Linux kernel mailing-list rule: *"Talk is cheap. Show me the code."* For a full quarter-century, right up until agentic coding went mainstream in 2025, that bargain held because producing working code was *not* cheap: effort created signal, and signal earned mentorship. Once coding agents entered everyday workflows across 2025 and 2026, that bargain broke.

---

## 2. The 2025–2026 Rupture: Throughput Asymmetry

Now code is cheap. Throughput asymmetry is the structural mismatch created when generating a plausible 300-line pull request takes twenty seconds while human review, invariant checking, and five-year maintenance bandwidth remain fixed. It flips open source's oldest rule on its head: **code is cheap; show me the proof**.

2026 telemetry shows how differently coding agents land across workflows. [GitHub Octoverse 2026](https://github.blog/news-insights/octoverse/octoverse-commits-pushes-reach-new-highs-in-2026-as-developers-build-with-agents/) logged 34.3 billion commits and 1.3 billion merged PRs across public and private repositories in the 12 months ending September 2026, with over 40% of pull requests starting as an agent draft (up from 17% in March) and 90% of agent-assisted PRs merging within two weeks versus ~86% for PRs without detected agent involvement. My reading of why overall merge rates look healthy while public maintainers feel swamped comes down to repository context: most GitHub PR volume lives inside team repositories where engineers share codebase context and scope tickets tightly, whereas public open-source queues absorb unsolicited diffs from strangers. On that public side, [Linux Foundation Research (October 2026)](https://www.linuxfoundation.org/research/oss-development-gen-ai-era-2026) found 19% to 52% authoring time savings colliding with slower reviews and sparse governance, as only 45% of surveyed projects had a formal AI policy (35% permitting AI under rules, 10% banning it) while 32% had neither a policy nor plans to write one.

<figure class="ed-figure">
  <div class="ed-card">
    <div class="ed-header">
      <div class="ed-eyebrow">Verified 2026 Telemetry</div>
      <div class="ed-title">Open Source Under Throughput Asymmetry</div>
      <p class="ed-sub">Platform-wide agent velocity colliding with review bottlenecks across public repositories and security trackers.</p>
    </div>
    <ul class="ed-kpi-grid">
      <li class="ed-kpi-cell">
        <div class="ed-kpi-val">&gt;40%</div>
        <div class="ed-kpi-label">GitHub PRs started with an agent</div>
        <div class="ed-kpi-scope">Sept 2026 across public + private repos (up from 17% in Mar; 90% vs. ~86% 2-wk merge rate).</div>
      </li>
      <li class="ed-kpi-cell">
        <div class="ed-kpi-val">25–31%</div>
        <div class="ed-kpi-label">Incoming OSS PRs estimated as slop</div>
        <div class="ed-kpi-scope">LF Research: 25% across all OSS repos, 31% on large (50+ dev) repos.</div>
      </li>
      <li class="ed-kpi-cell">
        <div class="ed-kpi-val">64%</div>
        <div class="ed-kpi-label">Large-project maintainers report longer reviews</div>
        <div class="ed-kpi-scope">50+ contributor projects; 55% of projects lack a formal AI policy.</div>
      </li>
      <li class="ed-kpi-cell">
        <div class="ed-kpi-val">&lt;5% → 16%</div>
        <div class="ed-kpi-label">curl valid bug rate after dropping cash bounties</div>
        <div class="ed-kpi-scope">Fell &lt;5% under paid HackerOne spam; returned to 15–16% by Apr 2026 sans cash, before curl paused intake for July rest.</div>
      </li>
    </ul>
  </div>
  <figcaption class="ed-caption">Sources: <a href="https://github.blog/news-insights/octoverse/octoverse-commits-pushes-reach-new-highs-in-2026-as-developers-build-with-agents/">GitHub Octoverse 2026</a>, <a href="https://www.linuxfoundation.org/research/oss-development-gen-ai-era-2026">Linux Foundation Research</a> (Oct 2026), and Daniel Stenberg on curl (<a href="https://daniel.haxx.se/blog/2026/01/26/the-end-of-the-curl-bug-bounty/">Jan 2026</a>, <a href="https://daniel.haxx.se/blog/2026/04/22/high-quality-chaos/">Apr 2026</a>, <a href="https://daniel.haxx.se/blog/2026/06/15/curl-summer-of-bliss/">Jun 2026</a>).</figcaption>
</figure>

If this wave of low-context pull requests feels familiar, we survived a smaller dress rehearsal during **Hacktoberfest 2020**, when free t-shirt incentives triggered a global flood of trivial README PRs until DigitalOcean switched from default opt-out to opt-in (`hacktoberfest` topic or `hacktoberfest-accepted` label). Coding agents industrialized that misaligned dynamic 100× year-round, powered by a mix of autonomous bounty hunters, resume-driven PR farming, and well-meaning juniors misled by confident agent output.

Not every project cracks at the same speed. Mapping repositories onto Nadia Eghbal's user-versus-contributor matrix from [*Working in Public*](https://stripe.press/book/working-in-public), **Stadiums** (*high user reach, tiny maintainer team*, such as `curl`, `Hono`, and `Ghostty`) break first, and lean commercial open-source startups like **tldraw** hit the exact same triage wall. Large **Federations** (*high users, broad contributor bases*, such as Linux or Kubernetes) can distribute review and fund CI automation, while small **Clubs** (*tight-knit user-contributors*) lean on shared social context, leaving lean-team repositories directly in the blast radius.

The deeper toll is cognitive. Reviewing an unverified agent diff from a stranger is *far* more draining than reviewing a beginner's bug: a beginner's mistake exposes the exact conceptual gap you can teach into, whereas an agent diff hides broken invariants behind fluent prose and tests that mock away the very edge case they claim to verify.

Sincere newcomers pay the price right alongside maintainers. Put what an honest contributor experiences beside what an exhausted reviewer faces at the end of a workday:

<figure class="ed-figure">
  <div class="ed-conflict" role="group" aria-label="Illustrative merge conflict between an honest first-time contributor and an overwhelmed volunteer maintainer">
    <div class="ed-conflict__marker ed-conflict__marker--contrib">&lt;&lt;&lt;&lt;&lt;&lt;&lt; first-time-contributor</div>
    <p class="ed-conflict__body ed-conflict__body--contrib">I spent two weekends reading your codebase, reproduced the crash locally, and trimmed this patch down to the 18 lines I can explain by hand. I know I am new here; could someone take a look?</p>
    <div class="ed-conflict__marker ed-conflict__marker--div">=======</div>
    <p class="ed-conflict__body ed-conflict__body--maint">I have 47 unread PR notifications after my day job, CI is red, and your clean diff looks indistinguishable from twenty drive-by agent submissions I closed this week.</p>
    <div class="ed-conflict__marker ed-conflict__marker--maint">&gt;&gt;&gt;&gt;&gt;&gt;&gt; volunteer-maintainer (11:40 PM)</div>
  </div>
  <figcaption class="ed-caption">The human stalemate playing out across issue trackers every night: a newcomer's hard-won weekend patch colliding with a volunteer maintainer's late-night notification queue (a composite of recurring 2026 review threads).</figcaption>
</figure>

Neither side is wrong. AI did not make contributing cheaper for honest newcomers; it made **being believed** more expensive. A thoughtful first patch from an *earnest, self-taught newcomer* now looks, on the surface, identical to a nine-second prompt output.

Across 2026, prominent projects across every layer of the stack retreated from default-open queues. When tldraw closed external PRs, founder Steve Ruiz posed the defining question: *"If writing the code is the easy part, why would I want someone else to write it?"* Others drew a human line instead of shutting the gate altogether. Together, six high-profile moves trace one unmistakable ecosystem shift:

<figure class="ed-figure">
  <div class="ed-card">
    <div class="ed-header">
      <div class="ed-eyebrow">2026 Ecosystem Policy Shift</div>
      <div class="ed-title">Six Projects, One Direction: From Default-Open to Explicit Trust</div>
    </div>
    <ul class="ed-resp-grid">
      <li class="ed-resp-card">
        <div class="ed-resp-head"><strong><a href="https://tldraw.dev/blog/stay-away-from-my-trash">tldraw</a></strong><span class="ed-resp-date">Q1 · Jan 2026</span></div>
        <div>Auto-closed external pull requests to halt low-context agent loops from draining reviewer focus.</div>
      </li>
      <li class="ed-resp-card">
        <div class="ed-resp-head"><strong><a href="https://github.com/mitchellh/vouch">Ghostty</a></strong><span class="ed-resp-date">Q1 · Jan–Feb 2026</span></div>
        <div>Shipped strict <a href="https://github.com/ghostty-org/ghostty/blob/main/AI_POLICY.md"><code>AI_POLICY.md</code></a> in Jan, then launched deterministic <code>VOUCHED.td</code> gating in Feb.</div>
      </li>
      <li class="ed-resp-card">
        <div class="ed-resp-head"><strong><a href="https://github.com/huggingface/transformers/pull/44890">Transformers</a></strong><span class="ed-resp-date">Mar–Nov 2026</span></div>
        <div>Added a <code>Code Agent Policy</code> in Mar (<code>#44890</code>), barred first-time agent PRs in Jul (<a href="https://github.com/huggingface/transformers/pull/45790"><code>#45790</code></a>), then in Nov (<a href="https://github.com/huggingface/transformers/pull/49783"><code>#49783</code></a>) replaced that template section with rules requiring an open-for-contribution issue or standalone evidence (repro or benchmarks).</div>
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
  <figcaption class="ed-caption">From tldraw, Ghostty, and Hugging Face Transformers in Q1 through Ladybird, Godot, and Hono later in 2026, maintainers converged on explicit pull-request gates.</figcaption>
</figure>

Maintainers reached for blunt language out of exhaustion after thousands of unvetted submissions. Seasoned technical leads know well-steered AI code already matches human quality, yet broader community sentiment is hardening into reflexive anti-AI bans. At the October 2026 Linux Kernel Maintainers Summit in Prague, kernel leadership [moved to drop mandatory `Assisted-by:` AI disclosure tags](https://lwn.net/Articles/1099594/) after tracking showed roughly 10% of non-merge changesets carried the tag while unlabelled LLM code kept arriving anyway. Linus Torvalds compared coding assistants to compilers: policing the tool misses the point when only a human can certify [`Signed-off-by:` under the Developer Certificate of Origin](https://docs.kernel.org/process/submitting-patches.html) and answer for every regression.

### Where AI Actually Helps Maintainers

Focusing only on defense misses half the story. Pointed at deterministic verification rather than prose theater, models already lift real weight off maintainers:

- **Earlier bug catches vs. silent API churn:** Veteran review leads across computer-vision and scientific stacks report higher baseline code quality and earlier security catches after a year of agent-assisted queues. Their sharpest new hazard is silent public-API churn: agents optimize internals in ways that subtly break backwards compatibility and must be rejected or held for major releases.
- **Triage appetite vs. burnout reality:** In the [October 2026 Linux Foundation survey](https://www.linuxfoundation.org/research/oss-development-gen-ai-era-2026), 78% of respondents welcomed GenAI for review assistance and issue triage, even as maintainer burnout overtook code quality as the #1 concern on large repositories.
- **Harness-backed vulnerability discovery:** Security tooling shows the gap between ungrounded guesswork and verified fuzzing: in late 2024, Google Project Zero and DeepMind's [Big Sleep](https://projectzero.google/2024/10/from-naptime-to-big-sleep.html) agent uncovered an exploitable stack buffer underflow in an unreleased SQLite branch that continuous [OSS-Fuzz](https://github.com/google/oss-fuzz) runs had missed, letting maintainers patch it before release.
- **Why bot-on-bot review loops fail:** When a contributor's agent opens a 400-line diff, a repository's review bot posts 12 surface nitpicks, and the contributor's agent auto-patches them in ten seconds, compute burns while *zero* human understanding transfers. Upstream AI pays off when anchored to deterministic truth: `git bisect`, CVE backport tests, and fuzz-harness synthesis.

### The GSoC Mirror: 2015–2026

Automated verifiers still cannot solve open source's hardest long-term job: growing the next generation of human maintainers. Nowhere is that stake more personal to me than in Google Summer of Code, a program that has welcomed 21,000+ newcomers across 123+ countries (with 2026 applicants spanning 131 countries) and carried my own work from a student desk in Delhi to research labs in Canada and France, global mentorship, and 200+ technical stages across 21 countries.

<figure class="ed-figure">
  <div class="ed-photo-frame ed-photo-frame--portrait">
    <img src="/assets/images/opt/oss-ai-ato-20-years-gsoc-2024.jpg" width="540" height="717" loading="lazy" alt="November 2024 All Things Open main-stage photo from Google Open Source's 20 Years of GSoC keynote spotlighting Jigyasa Grover discovering Pharo and her NRC Canada and IRD France internships" />
  </div>
  <figcaption class="ed-caption">Nov 2024 on the All Things Open main stage during Google Open Source's 20 Years of GSoC keynote: the decade-long apprenticeship arc now strained by AI-generated proposal floods.</figcaption>
</figure>

Comparing only 2015 to 2026 leaves an obvious question: in 2022, Google expanded GSoC beyond university students to all open-source newcomers aged 18+. Did eligibility growth drive the flood?

Twelve consecutive years of [Google Open Source Blog](https://opensource.googleblog.com/) statistics show why eligibility expansion alone does not explain the jump. Proposals dipped to 5,155 in 2022 right after eligibility widened, stayed near their 2020 remote-work peak (8,902) through 2024 (9,107), and then surged 2.59× in a single year to 23,559 in 2025 as agentic drafting went mainstream, pushing competition from 7.5 to 20.5 proposals per accepted slot by 2026 while published mentor lower bounds shifted from 2,800+ to 2,000+:

{% include figure-svg.html file="oss-gsoc-cliff-2015-2026.svg" title="GSoC proposals jumped 2.59× in 2025–2026 to 20.5 proposals per accepted slot" sub="Across all twelve seasons from 2015 to 2026, proposals stayed between 5,155 and 9,107 through the 2020 remote peak and 2022 18+ expansion before tripling competition in 2025–2026." alt="Two-panel 12-year chart of official Google Summer of Code statistics from 2015 through 2026 with zero omitted years. Left panel plots proposals submitted every season: 6,409 (2015), 7,543 (2016), 7,089 (2017), 7,209 (2018), 7,555 (2019), 8,902 (2020), 6,991 (2021), 5,155 (2022), 7,723 (2023), 9,107 (2024), jumping 2.59x to 23,559 (2025) and 23,371 (2026). Right panel plots exact proposals per accepted contributor slot, holding between 4.3 and 8.0 from 2015 to 2024 before surging to 18.4 in 2025 and 20.5 in 2026 while published mentor lower bounds shifted from 2,800+ in 2024 to 2,000+ in 2026." caption="Source: <a href='https://opensource.googleblog.com/'>Google Open Source Blog</a> annual GSoC statistics across all twelve seasons (2015–2026). Ratios in the right panel divide exact submitted proposals by exact accepted projects; published mentor counts are rounded lower bounds (2,800+ in 2024 vs. 2,000+ in 2026, implying up to ~11.7 proposals per mentor on average in 2026 versus at most ~3.3 in 2024)." %}

In October 2026, researchers from Oregon State University, VCU, and Google published [*"Mentorship, Interrupted"*](https://arxiv.org/abs/2610.38167) (arXiv:2610.38167), analyzing every GSoC mentor mailing-list thread from November 2022 through March 2026 alongside 15 mentor interviews. Glossy proposals stopped proving readiness, and even disclosed GenAI patches triggered extra verification (one interviewed mentor estimated **20% to 30% extra review time**).

That verification tax is forcing a redesign of onboarding. In October 2026, Wagtail decided to [hold Wagtail core out of its 2027 summer mentorship intake](https://github.com/wagtail/wagtail/issues/14705) to protect core review capacity, while coding agents routinely clear 15-line **`good first issue`** starter bugs in seconds. As 2027 mentorship seasons and January–February organization application windows kick off (with especially high demand in **security and AI/ML**), veteran mentoring organizations are converging on six guardrails:

1. **Mandatory repository AI policies:** Linking an explicit AI contribution policy is moving from optional hygiene to an entry requirement for mentoring organizations, nudging the 55% of projects without rules to publish clear boundaries.
2. **2–3 sentence project prompts & two-proposal caps:** Multi-paragraph specs let LLMs draft polished proposals on autopilot, so organizations are shifting to brief 2–3 sentence problem statements and cutting applicant limits from **three proposals to two**.
3. **Contact-before-PR & concurrency caps:** Onboarding guides increasingly require maintainer discussion before opening a PR, paired with hard caps on simultaneous open PRs.
4. **Concrete prerequisites + live comprehension checks:** Requiring **3–4 hands-on prerequisites** and running short live interviews with finalists verifies that applicants actually understand their proposed architecture.
5. **Community engagement weighted equally with code:** Shipping working code while skipping community discussion is now explicit grounds to **fail an evaluation**, keeping mentorship focused on growing future maintainers.
6. **Higher project ambition, strict API stability:** Instead of competing with agents on starter tickets, mentors are scoping **substantially more ambitious 2027 projects** while holding strict lines on public API compatibility.

Scientific ecosystems are landing in the same place independently. On December 21, 2026, NumFOCUS project [**MDAnalysis** shipped AI Policy 2.0](https://www.mdanalysis.org/2026/12/21/new-AI-policy/), moving from a near-total ban to *permitting* AI-assisted code and docs while refusing to review anyone acting merely as *"a clipboard between the LLM and the human developers."* MDAnalysis caps untrusted newcomers at **one open PR at a time** (until two merge) and grades domain judgment and community dialogue, echoing Project Jupyter creator **Fernando Pérez**'s reminder that open source is built on communities, not code alone.

---

## 3. High-Signal Open Source in Practice: Profiling PyTorch on Cloud TPUs

In 2026, a high-signal open-source contribution is defined by reproducible hardware traces, narrow scope, and restraint rather than diff volume. I saw that shift firsthand after native PyTorch TPU support ([`torch_tpu`](https://github.com/google-pytorch/torch_tpu)) was open-sourced at PyTorch Conference 2026, when I ported a standard Hugging Face `transformers` + `peft` LoRA loop ([`Qwen/Qwen2.5-0.5B-Instruct`](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct)) onto a Cloud TPU `v6e-1` VM.

Even with `torch_tpu` documentation pasted into context, coding agents reverted to legacy `torch_xla` habits from pretraining and missed runtime hardware traps that docstrings rarely spell out. Feeding variable-length batches into `torch.compile(backend="tpu", dynamic=False)` threw zero exceptions while triggering XLA recompilation thrashing at `47.3 s/step`; even after static 128-tile shape bucketing (`456.5 ms/step` in eager mode), reaching `18.6 ms/step` compiled (`24.5×` faster than bucketed eager) required isolating hidden host syncs and device-routing bugs with `TorchDispatchMode`. That profiling run produced three upstream threads, only one of which needed to merge:

| Upstream Thread | Verified Signal | Outcome | Lesson for 2026 Open Source |
| :--- | :--- | :--- | :--- |
| [`huggingface/peft#4099`](https://github.com/huggingface/peft/pull/4099) ([`#4101`](https://github.com/huggingface/peft/issues/4101)) | `infer_device()` walked a hardcoded vendor allowlist and fell back to `'cpu'` on TPU VMs (`+33` lines, 2 files, 10 passing checks). | **Merged into `main`** | Narrow, hardware-verified bug fixes with tests still sail through review. |
| [`google-pytorch/torch_tpu#6127`](https://github.com/google-pytorch/torch_tpu/issues/6127) | `TorchDispatchMode` stack traces caught two TPU-to-CPU boolean syncs (`aten::_local_scalar_dense`) per eager forward pass inside `transformers`. | **Closed as not planned** | Reproducible traces gave maintainers a fast boundary call: eager syncs are expected, `torch.compile` is the zero-sync path. |
| [`huggingface/transformers#50267`](https://github.com/huggingface/transformers/pull/50267) | `+3 / -1` eager patch cut uncompiled step latency **2.06×** (`456.5 ms` → `221.5 ms/step`, dropping 12 host syncs to 0). | **Closed by choice** | Kept the eager workaround and drop-in `SKILL.md` outside `transformers` core rather than adding special-case maintenance debt. |

In 2015, success meant stacking merged pull requests. In 2026, a thoughtfully closed PR backed by profiler traces can be just as valuable as a merged one, because it documents runtime boundaries without adding maintenance debt. For the full latency waterfall, `TorchDispatchMode` profiler, AST scanner, and `SKILL.md` agent guide, see [TorchTPU Doctor](/TorchTPUDoctor/) alongside my earlier [Cloud TPU LoRA fine-tuning benchmarks](/KineticFinetuningOnCloudTPU/).

<figure class="ed-figure">
  <div class="ed-card">
    <div class="ed-header">
      <div class="ed-eyebrow">Practitioner Cheat Sheet · 2015 vs. 2026+</div>
      <div class="ed-title">The New Currency of Open Source</div>
      <p class="ed-sub">When syntax generation drops toward zero cost, trust migrates from diff volume to deterministic proof and explicit repository contracts.</p>
    </div>
    <div class="ed-currency-wrap">
      <table class="ed-currency-table">
        <thead>
          <tr>
            <th>Signal / Layer</th>
            <th>2015 · Friction-Gated</th>
            <th>2026+ · Verification-Gated</th>
            <th>What to Ship Now</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td>Contributor signal</td>
            <td data-label="2015 · Friction-Gated">Lines changed, green unit tests &amp; commit streaks</td>
            <td data-label="2026+ · Verification-Gated">Profiler traces, Pass<sup>k</sup> repros &amp; knowing when <em>not</em> to merge</td>
            <td data-label="What to Ship Now">Attach a failing repro (5/5 pre-patch → 5/5 post-patch) + measured latency/memory delta.</td>
          </tr>
          <tr>
            <td>Scarcest resource</td>
            <td data-label="2015 · Friction-Gated">Working syntax &amp; local build setup</td>
            <td data-label="2026+ · Verification-Gated">Reviewer attention, invariant safety &amp; 5-yr API stability</td>
            <td data-label="What to Ship Now">Scope one invariant per PR; reject internal “cleanups” that silently churn public APIs.</td>
          </tr>
          <tr>
            <td>Queue &amp; trust gate</td>
            <td data-label="2015 · Friction-Gated">Default-open PRs (“trust, then review”)</td>
            <td data-label="2026+ · Verification-Gated"><code>VOUCHED.td</code>, human DCO sign-off &amp; 1-PR newcomer caps</td>
            <td data-label="What to Ship Now">Gate untrusted forks behind read-only, zero-secret Tier 0 CI before waking humans or GPUs/TPUs.</td>
          </tr>
          <tr>
            <td>Newcomer ramp</td>
            <td data-label="2015 · Friction-Gated">15-line <code>good first issue</code> starter bugs</td>
            <td data-label="2026+ · Verification-Gated">Verification ramps (<code>needs-repro</code>, <code>needs-bisect</code>, <code>needs-trace</code>)</td>
            <td data-label="What to Ship Now">Swap detailed idea specs for 2–3 sentence prompts + short live comprehension checks.</td>
          </tr>
          <tr>
            <td>Repo interface</td>
            <td data-label="2015 · Friction-Gated"><code>README.md</code> &amp; <code>CONTRIBUTING.md</code> for humans</td>
            <td data-label="2026+ · Verification-Gated">Human docs + <code>AGENTS.md</code>, <code>SKILL.md</code> &amp; <code>/llms.txt</code></td>
            <td data-label="What to Ship Now">Ship agent contracts on volunteer repos; fund commercial OSS via hosted MCP or governance tiers.</td>
          </tr>
          <tr>
            <td>Scope of “open”</td>
            <td data-label="2015 · Friction-Gated">Source code + an OSI-approved license</td>
            <td data-label="2026+ · Verification-Gated">Code, weights, open data pipelines, evals, lockfiles &amp; SBOMs</td>
            <td data-label="What to Ship Now">Pin <code>uv.lock</code> / <code>package-lock.json</code> against slopsquatting and distinguish Tier 1–3 model licenses.</td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
  <figcaption class="ed-caption">The verification-era shift across contributor proof, maintainer triage, onboarding, machine interfaces, and software/model provenance.</figcaption>
</figure>

---

## 4. Open Weights, Supply Chains, and the Pretraining Feedback Loop

The same provenance gap straining GitHub pull requests now runs straight through AI model releases. Just as a plausible diff without a reproduction trace hides broken invariants, a downloadable checkpoint without training code, data provenance, or evals hides what the system actually guarantees. Hugging Face crossed [3 million public models](https://huggingface.co/models) in August 2026, and enterprise teams routinely self-host non-OSI open-weight models for privacy, latency, and fine-tuning economics, yet calling every downloadable checkpoint "open source" blurs three distinct legal tiers:

<figure class="ed-figure">
  <div class="ed-card">
    <div class="ed-header">
      <div class="ed-eyebrow">What “Open” Actually Covers</div>
      <div class="ed-title">Three Legal Tiers Behind “Open AI”</div>
      <p class="ed-sub">Calling every downloadable checkpoint “open source” blurs commercial licensing caps, training-corpus provenance, and scientific reproducibility.</p>
    </div>
    <ol class="ed-tier-grid">
      <li class="ed-tier-card">
        <span class="ed-tier-num">Tier 1 · Restricted</span>
        <div class="ed-tier-title">Custom-Licensed Weights</div>
        <div class="ed-tier-ex"><strong>Llama 3/4</strong> (700M MAU cap) &amp; <strong>Gemma 1–3</strong> (custom Terms of Use). Self-hostable weights sitting outside OSI approval.</div>
        <div class="ed-tier-chips">
          <span class="ed-chip ed-chip--open">✓ Weights</span>
          <span class="ed-chip ed-chip--closed">✕ OSI License</span>
          <span class="ed-chip ed-chip--closed">✕ Data &amp; Recipes</span>
        </div>
      </li>
      <li class="ed-tier-card ed-tier-card--mid">
        <span class="ed-tier-num">Tier 2 · Permissive</span>
        <div class="ed-tier-title">OSI-Licensed Weights</div>
        <div class="ed-tier-ex"><strong>Gemma 4</strong> (Apache 2.0), <strong>DeepSeek-R1 &amp; V3-0324</strong> (MIT; initial V3 used a custom license) &amp; most <strong>Qwen 2.5/3</strong> models (Apache 2.0). Commercial freedom without raw training corpora.</div>
        <div class="ed-tier-chips">
          <span class="ed-chip ed-chip--open">✓ Weights</span>
          <span class="ed-chip ed-chip--open">✓ OSI License</span>
          <span class="ed-chip ed-chip--closed">✕ Data &amp; Recipes</span>
        </div>
      </li>
      <li class="ed-tier-card ed-tier-card--full">
        <span class="ed-tier-num">Tier 3 · End-to-End</span>
        <div class="ed-tier-title">Full Open-Source AI</div>
        <div class="ed-tier-ex"><a href="https://github.com/allenai/OLMo"><strong>AllenAI OLMo 2</strong></a> (Dolma/OLMo-Mix), <a href="https://www.llm360.ai/"><strong>LLM360</strong></a> &amp; Swiss <a href="https://huggingface.co/swiss-ai"><strong>Apertus</strong></a> ship code, weights, and auditable data pipelines together.</div>
        <div class="ed-tier-chips">
          <span class="ed-chip ed-chip--open">✓ Weights</span>
          <span class="ed-chip ed-chip--open">✓ OSI License</span>
          <span class="ed-chip ed-chip--open">✓ Data, Code &amp; Recipes</span>
        </div>
      </li>
    </ol>
  </div>
  <figcaption class="ed-caption">Distinguishing source-available weights (Llama, Gemma 1–3) and permissive weights (Gemma 4's April 2026 move to Apache 2.0, MIT-licensed DeepSeek-R1/V3-0324, Qwen) from end-to-end open-source AI.</figcaption>
</figure>

Weights alone rarely expose a model's real invariants: [data-centric curation](/Data-Centric-ML/), [dataset quality filtering](/Data-Quality/), [human annotation lineage](/HumanDataAnnotators/), and [privacy-preserving training bounds](/DifferentialPrivacy/) all live inside pretraining and post-training recipes that Tier 1 and Tier 2 releases routinely withhold. Even the Open Source Initiative's [OSAID 1.0](https://opensource.org/ai/) sparked debate by requiring *"Data Information"* rather than downloadable raw training data, drawing pushback from Debian and FSF contributors alongside warnings from Signal president Meredith Whittaker that loose labels invite corporate "openwashing."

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

Ten years later, in March 2026, [`chardet`](https://github.com/chardet/chardet/releases/tag/7.0.0) maintainer **Dan Blanchard** rewrote the LGPL Python library in five days with Claude Code to clear CPython inclusion hurdles, cited a 1.3% max JPlag similarity (0.04% average), and relicensed v7.0.0 under MIT (v7.3.0 under 0BSD). Original author **Mark Pilgrim** broke fifteen years of internet silence to file [Issue #327](https://github.com/chardet/chardet/issues/327) (*"No right to relicense this project"*). His objection exposed why AI breaks classical clean-room firewalls *twice*: the maintainer steering the prompts already knows the LGPL source, and a model pretrained on public GitHub already encodes that code in its weights.

That ambiguity lands straight inside a regulatory squeeze. Purely AI-generated code lacks human copyrightability under [U.S. Copyright Office guidance](https://www.copyright.gov/ai/), clouding what a `Signed-off-by` DCO or Apache CLA warrants when a model authored 80% of a PR. Meanwhile, Europe's [**Cyber Resilience Act (EU 2024/2847)**](https://eur-lex.europa.eu/eli/reg/2024/2847/oj) activated Article 14 vulnerability reporting for commercial manufacturers on September 11, 2026, ahead of full enforcement and Article 24(3) steward duties on December 11, 2027. Non-commercial maintainers stay outside manufacturer scope and stewards are fine-exempt (Article 64(10)), yet enterprise adopters push SBOM and provenance demands upstream right as authorship becomes hardest to warrant.

### The Pretraining Feedback Loop

Put [that post-cutoff `torch_tpu` profiling run](#3-high-signal-open-source-in-practice-profiling-pytorch-on-cloud-tpus) beside [2026's closed pull-request queues](#2-the-20252026-rupture-throughput-asymmetry), and a longer-term corpus risk emerges. Every new compiler, kernel, or silicon runtime begins *after* current pretraining cutoffs, where API docs are thin and subtle performance traps live outside reference manuals. Historically, open issue trackers and human-reviewed pull requests (like `peft#4099` and `torch_tpu#6127`) generated the public debugging record that taught *the next wave* of engineers and models how those new stacks actually behave.

<figure class="ed-figure">
  <div class="ed-art-frame">
    <img src="/assets/images/opt/oss-ai-pretraining-ouroboros.jpg" width="1376" height="768" loading="lazy" alt="Hand-drawn editorial illustration of a clockwork ouroboros consuming human blueprints and exhaling fainter duplicate pages along a closing git-branch loop" />
  </div>
  <figcaption class="ed-caption">A pretraining ouroboros: when maintainers close public trackers and unvetted synthetic patches dilute open queues, future training runs lose verified human debugging signal on new systems.</figcaption>
</figure>

When overwhelmed maintainers lock external trackers while unvetted AI submissions dilute the repositories that stay open (already estimated by Linux Foundation respondents at 25% to 31% of incoming OSS pull requests), that feedback loop turns into an ecosystem-scale [data cascade](/Data-Cascades/), starving future training corpora of ground-truth systems debugging right where new hardware and software evolve fastest.

---

## 5. Architecture for the Verification Era

If default-open queues are gone and mechanical friction no longer filters intent, open source needs an operating architecture built on automated verification, explicit trust, and funded maintenance.

### The Barbell Bifurcation and the Private-Fork Threat

Once an agent can synthesize a tailored 200-line helper inside your repository in thirty seconds, software dependencies split into a bimodal barbell: bespoke repo-local helpers surge on the left (cutting transitive `pip`/`npm` and slopsquatting exposure), mid-tier convenience packages and thin SDK wrappers hollow out in the center, and invariant-heavy systems infrastructure (`LLVM`, `XLA`, `torch_tpu`, `SQLite`, `BoringSSL`, `OSS-Fuzz`) compounds in importance on the right.

{% include figure-svg.html file="oss-value-barbell-2026.svg" title="The Open-Source Value Barbell: Inline Synthesis vs. Invariant-Heavy Core" sub="Agents absorb 20–200 line helpers in-repo and hollow out mid-tier wrappers, while compounding reliance on compilers, kernels, crypto, and silicon runtimes." alt="Bimodal diagram and three-column technical ledger of the Open-Source Value Barbell. Comparing the 2015-2023 convenience-package bell curve against the 2026+ AI barbell shows value surging at two extremes: bespoke inline repo synthesis on the left (under 30 seconds, zero external pip/npm or slopsquatting surface) and invariant-heavy core open source on the right (LLVM, XLA, torch_tpu, SQLite, BoringSSL, OSS-Fuzz, and Lean), while mid-tier wrappers and docs-funded packages hollow out in the center." caption="Open source's value barbell: inline agent synthesis eliminates micro-dependency risk on the left and squeezes mid-tier glue in the center, while concentrating ecosystem leverage in hard-to-verify systems infrastructure on the right." %}

There is a quieter threat hiding inside Steve Ruiz's question (*"If writing code is easy, why take outside PRs?"*). Coding agents also make it cheap for enterprises to maintain private AI-rebased forks instead of waiting weeks for upstream review, eroding the *incentive to upstream fixes at all*. Unless upstream verification stays fast and predictable, shared infrastructure fractures into silent private copies.

### Proof of Verification Replaces Diff Volume

Keeping review fast requires retiring green commit grids and raw PR counts as proxies for engineering depth. Building [Proof of Work](/ProofOfWork/) to evaluate coding sessions from debugging process rather than final output showed why: two candidates can pass 10/10 unit tests while one isolates invariants methodically and the other loops blind prompts until CI turns green.

Trust now follows verification artifacts attached *before* review: minimal reproductions, profiler traces, [side-by-side evaluation harnesses](/SmarterThanA5thGrader-LLMComparatorOnGoogleVertexAI/), and [Pass<sup>k</sup>](/TechnicalAdvisoryBoardsDevToolsGTM/) consistency checks (requiring a bug-repro test to fail 5/5 times pre-patch and pass 5/5 times post-patch so flaky fixes cannot slip through). Throughput asymmetry only hurts when a *human* is the verifier; wherever deterministic checks run first (strict types, differential tests, fuzzers, proof assistants like [Lean](https://lean-lang.org/)), generating ten candidate patches is cheap and discarding nine costs pennies.

### Explicit Trust, Non-Native English, and the Junior Pipeline

Default-open pull request queues are not returning, yet representation in open source was already fragile long before AI contribution rules arrived. I felt that gap firsthand across years of helping grow Women Who Code chapters in India and organizing with FOSSASIA; when I shared [GitHub's 2017 Open Source Survey](https://opensourcesurvey.org/2017/) during my 2018 [Open Source 101 keynote](/keynotin-at-open-source-101/), the numbers (just 3% women and 1% non-binary contributors) still stunned the room.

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

Tightening gates carelessly exposes three blind spots:

<figure class="ed-figure">
  <div class="ed-card">
    <div class="ed-header">
      <div class="ed-eyebrow">Three Blind Spots</div>
      <div class="ed-title">Where Naive AI Bans Backfire</div>
    </div>
    <ul class="ed-trio-grid">
      <li class="ed-trio-card">
        <span class="ed-trio-num">01 · Inclusion Filter</span>
        <div class="ed-trio-title">Policing Non-Native English</div>
        <div>Even across broader ecosystem roles beyond code commits, representation skewed heavily male (14% women, 4% non-binary in the <a href="https://www.linuxfoundation.org/research/the-2021-linux-foundation-report-on-diversity-equity-and-inclusion-in-open-source">2021 LF DEI survey</a>) while India, Brazil, and Nigeria drive new contributor growth. Banning “AI-polished prose” flags non-native engineers editing grammar. <strong>Gate on reproducible evidence, not prose style.</strong></div>
      </li>
      <li class="ed-trio-card">
        <span class="ed-trio-num">02 · Security Illusion</span>
        <div class="ed-trio-title">Long-Horizon Sleeper Personas</div>
        <div>Explicit vouching (<a href="https://github.com/mitchellh/vouch"><code>mitchellh/vouch</code></a>) stops drive-by slop, yet cannot block patient XZ-style personas landing months of helpful test PRs across dozens of repos before slipping in a backdoor. <strong>Pair social trust with deterministic supply-chain checks.</strong></div>
      </li>
      <li class="ed-trio-card">
        <span class="ed-trio-num">03 · Pipeline Collapse</span>
        <div class="ed-trio-title">Hollowing Out Junior Onboarding</div>
        <div>AI is depleting <code>good first issue</code> tickets and entry-level tasks simultaneously, straining mentorship bridges like GSoC and <a href="https://www.outreachy.org/">Outreachy</a>. <strong>Swap trivial coding ramps for verification-first onboarding.</strong></div>
      </li>
    </ul>
  </div>
  <figcaption class="ed-caption">Why effective open-source governance pairs inclusive technical evidence with hardened supply chains and deliberate mentorship ramps.</figcaption>
</figure>

To address all three without burning out maintainers, projects can run a three-tier repro-first funnel built around verification starter labels (`needs-repro`, `needs-trace`, `needs-bisect`, `needs-doc-test`, expanding [how newcomers contribute beyond raw code](/dive-into-open-source-go-beyond-coding/)):

<figure class="ed-figure">
  <div class="ed-card">
    <div class="ed-header">
      <div class="ed-eyebrow">Maintainer Operating Model</div>
      <div class="ed-title">The 3-Tier Repro-First Contribution Funnel</div>
    </div>
    <ol class="ed-funnel-grid">
      <li class="ed-funnel-step">
        <div class="ed-funnel-tier">Tier 0 · Machine Gate</div>
        <div class="ed-funnel-title">Automated Repro CI</div>
        <div class="ed-funnel-body">Every code PR attaches a repro test verified to fail on base and pass on HEAD unless a maintainer applies an exemption label.</div>
        <div class="ed-funnel-gate">Gate: Read-only token, zero secrets</div>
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

**Hardening the Tier 0 workflow:** Never execute untrusted fork code under `pull_request_target` (which exposes repository secrets and write tokens to *"pwn requests"*), and never burn paid GPU/TPU runners before triage. On any public repository (including **GitHub Free**), mark `repro-contract` as a **Required Status Check** in Branch Protection or a Repository Ruleset and enable **Require review from Code Owners** with `.github/` owned by maintainers in `CODEOWNERS`. Because `pull_request` executes the workflow file from the PR branch, a fork that rewrites `.github/workflows/tier0-repro-gate.yml` (including deleting the guard below) can still report a green check and reach a reviewer's inbox, but `CODEOWNERS` blocks it from merging without maintainer approval. Assuming an installable Python package (`pyproject.toml`) with a `[test]` extra that includes `pytest`, require a failing-on-base repro test for *every* non-docs code PR unless a maintainer applies `enhancement` or `repro-exempt` (labels external contributors cannot set themselves):

<figure class="ed-figure">
  <div class="ed-code-card">
    <div class="ed-code-card__bar">
      <span>.github/workflows/tier0-repro-gate.yml</span>
      <span>Block-Style YAML · Verified Repro Gate</span>
    </div>
    <pre><code class="language-yaml">{% raw %}name: tier0-repro-gate
on:
  pull_request:
    types: [opened, synchronize, reopened, edited, labeled, unlabeled] # Never pull_request_target
permissions:
  contents: read # Zero write scopes; fork PRs receive no secrets
jobs:
  repro-contract:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    env:
      PR_BODY: ${{ github.event.pull_request.body }}
      PR_LABELS: ${{ join(github.event.pull_request.labels.*.name, ',') }}
    steps:
      - uses: actions/checkout@v4
        with:
          fetch-depth: 0
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - name: Enforce untouched workflows and failing-on-base repro test
        run: |
          BASE="origin/${GITHUB_BASE_REF}"
          if git diff --name-only "$BASE...HEAD" | grep -Eq '^\.github/(workflows|actions)/|^\.github/CODEOWNERS$'; then
            echo "Workflow or CODEOWNERS changes require a separate maintainer PR." >&2
            exit 1
          fi
          if ! git diff --name-only "$BASE...HEAD" | grep -Evq '^(docs/|.*\.md$)'; then
            echo "Docs-only diff; skipping repro check."
            exit 0
          fi
          if printf ',%s,\n' "$PR_LABELS" | grep -Eq ',(enhancement|repro-exempt),'; then
            echo "Maintainer exemption label present; skipping repro check."
            exit 0
          fi
          if ! printf '%s\n' "$PR_BODY" | grep -Eiq '(fix|clos|resolv|ref)[a-z]*[[:space:]]+(#[0-9]+|https://github\.com/.*/issues/[0-9]+)'; then
            echo "Code PRs must reference an open issue (or carry a maintainer exemption label)." >&2
            exit 1
          fi
          TESTS=()
          while IFS= read -r f; do
            [ -n "$f" ] && TESTS+=("$f")
          done < <(git diff --name-only --diff-filter=AMR "$BASE...HEAD" -- 'tests/repro/test_*.py')
          if [ "${#TESTS[@]}" -eq 0 ]; then
            echo "Code PRs must add or update tests/repro/test_*.py." >&2
            exit 1
          fi
          python -m venv /tmp/head-venv
          /tmp/head-venv/bin/pip install -q ".[test]"
          /tmp/head-venv/bin/pytest -q -- "${TESTS[@]}"
          git worktree add --detach /tmp/base-tree "$BASE"
          tar -cf - "${TESTS[@]}" | tar -xf - -C /tmp/base-tree
          python -m venv /tmp/base-venv
          /tmp/base-venv/bin/pip install -q "/tmp/base-tree[test]"
          (
            cd /tmp/base-tree
            /tmp/base-venv/bin/pytest --collect-only -q -- "${TESTS[@]}"
            rc=0
            /tmp/base-venv/bin/pytest -q -- "${TESTS[@]}" || rc=$?
            if [ "$rc" -ne 1 ]; then
              echo "Expected pytest test failure (exit 1) on base; got exit $rc." >&2
              exit 1
            fi
          ){% endraw %}</code></pre>
  </div>
  <figcaption class="ed-caption">Tier 0 gate for an installable Python package with a <code>[test]</code> extra (including <code>pytest</code>), tested end-to-end with <code>pip</code> and <code>pytest</code> under <code>bash -eo pipefail</code>: applies to all non-docs code PRs regardless of PR wording unless a maintainer sets <code>enhancement</code> or <code>repro-exempt</code>, installs each tree's dependencies in its own virtualenv, and requires <code>--collect-only</code> plus <code>pytest</code> exit code <code>1</code> on base. Write repro tests against existing public entrypoints (a lazy import of a brand-new symbol inside a test body also exits <code>1</code>), and remember that <code>pull_request</code> runs fork tests on ephemeral hosted runners (manual approval gates first-time contributors).</figcaption>
</figure>

### `AGENTS.md` Is `robots.txt`, Not a Firewall

The Processing Foundation's mentor-first `AGENTS.md` ([`processing/processing4#1453`](https://github.com/processing/processing4/pull/1453) and [`p5.js`](https://github.com/processing/p5.js/blob/main/AGENTS.md)) instructs coding assistants to pause, walk newcomers through `CONTRIBUTING.md`, and verify local reproduction before editing code. Be clear-eyed about enforcement, though: **`AGENTS.md` is `robots.txt` for cooperative builders, not a security firewall** against autonomous bounty bots. Pair a short repository contract with hard CI and vouch checks underneath:

<figure class="ed-figure">
  <div class="ed-code-card ed-code-card--wrap">
    <div class="ed-code-card__bar">
      <span>AGENTS.md · Cooperative Repository Contract</span>
      <span>5 Rules · Drop-In Template</span>
    </div>
    <pre><code class="language-markdown"># AGENTS.md — Repository Contract for Coding Agents
1. STOP before editing: summarize CONTRIBUTING.md and confirm the human reproduced an open issue locally.
2. NEVER open PRs or issue comments autonomously; a human must review and own every line.
3. Attach a minimal failing test or profiler trace plus exact local test/lint output before proposing fixes.
4. Preserve public APIs and invariants; never weaken assertions or add core workarounds without sign-off.
5. Disclose substantive AI help honestly, and guide first-time contributors to reproduce rather than writing the patch for them.</code></pre>
  </div>
  <figcaption class="ed-caption">Five-rule cooperative agent contract for volunteer and foundation repos; pair with automated CI gates to catch non-compliant bots.</figcaption>
</figure>

For human contributors (and emerging machine-readable policy proposals such as `ai-policy.yml`), publish a short sibling `AI_POLICY.md` at the repository root so expectations are unambiguous before anyone opens a pull request:

<figure class="ed-figure">
  <div class="ed-code-card ed-code-card--wrap">
    <div class="ed-code-card__bar">
      <span>AI_POLICY.md · Human-Readable Contribution Policy</span>
      <span>Drop-In Starter · Repo Root</span>
    </div>
    <pre><code class="language-markdown"># AI Contribution Policy
- **Human accountability:** You must understand, test, and defend every line you submit.
- **No autonomous PRs:** Unsupervised bots opening PRs or issue comments will be closed and blocked.
- **Evidence over prose:** Every code PR needs a failing-on-base repro test or benchmark; non-native English grammar edits are always fine.
- **Open-PR cap:** First-time contributors may keep at most 1 open PR until 2 PRs have merged.
- **Honest disclosure:** Note substantial AI assistance in the PR body and write the problem summary in your own words.</code></pre>
  </div>
  <figcaption class="ed-caption">Drop-in <code>AI_POLICY.md</code> paired with <code>AGENTS.md</code> and Tier 0 CI: welcomes human-owned AI workflows while blocking drive-by slop.</figcaption>
</figure>

Pair repository files with platform-level controls so maintainers do not rely on honor-system markdown alone:

| Control Layer | Mechanism | What It Stops |
| :--- | :--- | :--- |
| **Platform queue guard** | GitHub non-collaborator PR throttling &amp; first-time workflow approval | Burst floods from autonomous bounty scripts and unapproved CI compute burn. |
| **Repository workflow lock** | `CODEOWNERS` on `.github/` + Required Status Checks | Fork PRs silently editing `.github/workflows/` to bypass the Tier 0 repro gate. |
| **Supply-chain defense** | Hashed lockfiles (`uv.lock` / `package-lock.json`) + OpenSSF advisory feeds | Slopsquatting installs and unvetted agent dependency additions. |
| **Social + evidence gate** | `AI_POLICY.md`, `AGENTS.md`, `VOUCHED.td`, and Tier 0 repro CI | Drive-by unverified diffs without penalizing earnest non-native English newcomers. |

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
          <div class="ed-matrix-ex">Ghostty, Hono</div>
          <div class="ed-matrix-body">
            <p class="ed-matrix-row"><strong>Risk:</strong> Burnout from drive-by diffs.</p>
            <p class="ed-matrix-row"><strong>Playbook:</strong> Require approved issue before PRs; adopt <code>VOUCHED.td</code> or collaborator gates; auto-close unlinked diffs.</p>
          </div>
        </div>
        <div class="ed-matrix-cell">
          <div class="ed-matrix-axis-mobile">Funded Org · High Defense</div>
          <div class="ed-matrix-top"><strong>Closed-Queue &amp; Commercial OSS</strong><span class="ed-matrix-pill">Closed Queue + Fuzz</span></div>
          <div class="ed-matrix-ex">SQLite, Ladybird, tldraw</div>
          <div class="ed-matrix-body">
            <p class="ed-matrix-row"><strong>Risk:</strong> Subtle backdoors, sleeper personas, or product-roadmap drag.</p>
            <p class="ed-matrix-row"><strong>Playbook:</strong> Keep source open while restricting external PRs; pair core review with OSS-Fuzz/Big Sleep &amp; signed provenance.</p>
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
          <div class="ed-matrix-top"><strong>Open Federations</strong><span class="ed-matrix-pill ed-matrix-pill--teal">DCO + Verifier CI</span></div>
          <div class="ed-matrix-ex">Linux kernel, PyTorch, Hugging Face, Kubernetes</div>
          <div class="ed-matrix-body">
            <p class="ed-matrix-row"><strong>Risk:</strong> Plausible external patches hiding regressions or hardware cliffs.</p>
            <p class="ed-matrix-row"><strong>Playbook:</strong> Enforce human <code>Signed-off-by:</code> DCO ownership, subsystem review, benchmark CI, and <code>SKILL.md</code> contracts.</p>
          </div>
        </div>
      </div>
    </div>
  </div>
  <figcaption class="ed-caption">Match contribution gates to maintainer bandwidth and primary objective rather than copying another repo's policy wholesale.</figcaption>
</figure>

### Tailwind’s Documentation Squeeze and OSS Economics

Even well-designed contribution gates cannot keep a project solvent if AI breaks its revenue model. In January 2026, Adam Wathan disclosed in [`tailwindlabs/tailwindcss.com#2388`](https://github.com/tailwindlabs/tailwindcss.com/pull/2388) that Tailwind Labs had laid off 75% of its engineering team (three of its four engineers): despite record npm downloads, documentation traffic had fallen ~40% from early 2023 levels and commercial revenue nearly 80% as developers queried LLMs instead of visiting Tailwind's site. The irony sat inside the PR itself: `#2388` asked Tailwind to add `/llms.txt`, and Wathan declined because making docs easier for models to ingest accelerated the exact discovery collapse hurting the business.

Machine-readable documentation cuts hallucinated APIs for volunteer projects, yet severs the customer-acquisition funnel for commercial open-source companies funded through documentation traffic. For volunteer and foundation projects, publishing `AGENTS.md`, `SKILL.md`, and `llms.txt` is pure upside. For commercial OSS teams (especially founders [building lean AI startups on open stacks](/StartupOnAShoestring/)), monetization has to move into hosted MCP endpoints, enterprise governance, cloud control planes, or usage-linked tiers.

### What Enterprise AI Leaders and Frontier Labs Owe Upstream

Most policy debates lecture individual contributors and unpaid maintainers while letting the largest beneficiaries off the hook: enterprises and frontier AI labs.

Leading large-scale production ML teams ([shipping agentic workflows with strict reliability guardrails](/TrustAtTopSpeed/)) and speaking on stages like Google I/O, I see both halves of that equation up close: internal coding agents compound engineering velocity against open-source libraries every hour, while volunteer maintainers absorb the security and provenance load unpaid.

<figure class="ed-figure">
  <div class="ed-photo-frame">
    <img src="/assets/images/opt/google_io_feature.jpg" width="1280" height="718" loading="lazy" alt="Jigyasa Grover featured on the Google I/O main keynote screen at Shoreline Amphitheatre alongside Sundar Pichai as AI Engineering & Research Lead" />
  </div>
  <figcaption class="ed-caption">On the Google I/O main keynote screen as AI Engineering &amp; Research Lead: seeing both sides from frontier AI product stages to volunteer GitHub queues makes clear why enterprises and labs cannot treat upstream maintenance as someone else's problem.</figcaption>
</figure>

Four concrete moves separate responsible AI leaders from extractive ones:

1. **Ban raw external PR quotas:** Remove external commit/PR counts from engineering performance packets and treat unverified upstream agent diffs as an internal engineering violation.
2. **Budget time to upstream fork fixes:** When internal agents patch a forked dependency, allocate sprint hours to turn the fix into a minimal upstream reproduction rather than letting private forks drift.
3. **Tie AI budgets to maintenance funding:** Join the [Open Source Pledge](https://opensourcepledge.com/) (USD 2,000+/dev/year to maintainers) or co-fund public infrastructure like Germany's [Sovereign Tech Agency](https://www.sovereign.tech/) (€60M+ invested).
4. **Sponsor upstream verification compute:** Frontier labs training on public code should contribute shared open evals, continuous fuzzing, and GPU/TPU CI runner pools directly to volunteer ecosystems.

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

We talk about this AI rupture in telemetry: pull-request curves, review latency, maintainer hours, funding cliffs. Those numbers are real, and we have to engineer around them. Yet the deepest loss will never show up on an Octoverse chart: a generation growing up where every stranger looks indistinguishable from a bot, and suspicion replaces generosity as the default posture of the internet.

Code will keep getting cheaper. Agents will write cleaner loops and catch shallower bugs than any of us ever could. Far from making open source obsolete, cheap code strips away the illusion that typing was ever the point. What stays precious is what machines cannot manufacture: taste, care for the maintainer five years from now, and the grace to leave the ladder down behind you.

Somewhere tonight, in a quiet room in Nairobi, Manila, or São Paulo, a curious newcomer just pushed back on their coding agent's shortcut, ran the failing test themselves until the bug finally clicked, trimmed the diff down to the lines they can honestly defend, and paused over *Create pull request*, wondering whether a weary maintainer will mistake them for another bot.

We have to build stronger walls against the flood. Every maintainer knows that. Just make sure we still leave a door where a human can knock, show their real work, and hear someone on the other side say: *I see what you understood here. Let's make it better together.*

---

*Whether you maintain an open-source project, are drafting an AI policy and project briefs ahead of 2027 mentorship intakes, or lead enterprise AI engineering, I would love to compare notes on what works in your repositories. Reach out on [LinkedIn](https://www.linkedin.com/in/jigyasa-grover/), [X](https://x.com/jigyasa_grover), or [GitHub](https://github.com/jigyasa-grover).*
