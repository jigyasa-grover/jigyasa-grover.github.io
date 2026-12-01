{% raw %}
> **In 2015, the friction of reading source code, mailing lists, and CI logs was open source's built-in proof-of-work filter. In 2026, AI drove code generation toward zero cost, shifting open source's scarcest currency from writing code to reproducible diagnosis, restraint, and respecting maintainer review bandwidth.**

On May 2, 2015, at one o'clock in the morning in New Delhi, I refreshed a Google Melange page, saw my name beside my **Google Summer of Code** proposal for **FOSSASIA**, and immediately woke up my parents and sister with a phone call. In my [blog post that night](https://jigyasa-grover.github.io/google-summer-of-code-2015-dreams-do-come-true/), I wrote that I had never felt so accomplished in my 19 years.

Eleven years later, in November 2026, I opened an upstream pull request to **[`huggingface/peft`](https://github.com/huggingface/peft/pull/4099)** so LoRA adapters would stop silently falling back to CPU on Cloud TPUs, filed hardware dispatcher traces with **[`google-pytorch/torch_tpu`](https://github.com/google-pytorch/torch_tpu/issues/6127)**, and closed a companion pull request on **[`huggingface/transformers`](https://github.com/huggingface/transformers/pull/50267)** without merging after a crisp, collegial exchange with the runtime maintainers.

On paper, both moments belong under the same label: "open-source contributions." In reality, the software world separating those two commits feels almost unrecognizable.

![Side-by-side real receipts from May 2015 Google Summer of Code Melange acceptance under FOSSASIA to November 2026 merged pull request huggingface/peft #4099](https://jigyasa-grover.github.io/assets/images/opt/open-source-ai-era-cover.jpg)

*Eleven years apart, zero synthetic filler: May 2015 Google Melange acceptance for FOSSASIA's `sQuick` on the left, and November 2026 merged upstream pull request `huggingface/peft#4099` on the right.*

Most commentary about AI and open source today snaps to one of two unhelpful extremes: nostalgic lamentation (*"AI ruined open source"*) or breathless hype (*"AI turns everyone into a 10x contributor"*). Having lived on both sides of the merge button for over a decade (two-time GSoC student, Google Code-In mentor, Pharo Consortium GSoC Organization Administrator, Red Hat Women in Open Source Award recipient, PyCon US Financial Aid Co-Chair, Linux Foundation program committee member, and now an active 2026 contributor across Hugging Face and PyTorch), I see something more structural happening underneath the noise.

What we are living through is a **Throughput Asymmetry**: code authoring got dramatically cheaper while human review, architectural judgment, and long-term maintenance stayed expensive. Everything currently breaking in open source, and everything exciting about where it goes next, traces back to that single imbalance.

![Eleven Years Across Both Sides of the Merge Button: Jigyasa Grover's cross-ecosystem open-source timeline from 2014 to 2026](https://jigyasa-grover.github.io/assets/images/opt/oss-ai-timeline-2014-2026.svg)

*Eleven years across both sides of the merge button: 76+ public repositories and 245+ upstream pull requests and issues across 32 external repositories, from Pharo Smalltalk and FOSSASIA to Linux Foundation, Python Software Foundation, Hugging Face, and PyTorch.*

---

## 1. How Much Effort It Used to Take (and What That Friction Quietly Did)

If your first programming experience included an AI assistant that can summarize a 200-file codebase in four seconds, it is easy to forget just how much sheer physical and cognitive grit entering open source used to require.

My own on-ramp began in late 2014 during my undergraduate years at Delhi Technological University. I created `@jigyasa-grover` on GitHub, self-taught Git from *Pro Git* and Roger Dudler's guide, and published one of my earliest posts, [*Getting started with Git!*](https://jigyasa-grover.github.io/getting-started-with-git/), largely to lock down concepts I had only just grasped.

From there, I wandered into **Pharo** (a live, reflective open-source descendant of Smalltalk) and **FOSSASIA**. As I later joked in a [September 2018 origin thread on X](https://x.com/jigyasa_grover/status/1042525278793289728), back then `'Pharo'` sounded like *"something I'd rather associate with Egyptian Mummies than anything tech."* There was no agent to explain an unfamiliar image-based VM or generate boilerplate UI layouts. Learning meant idling in `#pharo` IRC channels across time zones, reading the *Smalltalk-80 Blue Book* and *Pharo by Example*, and hand-building small desktop apps (a Tic-Tac-Toe game, a Rolling Dice app, a Lights Out puzzle, a Contact Manager, a SiteMap Generator) just to demonstrate that I understood how live objects and the Spec UI framework worked.

One note from my early mentor **Sean P. DeNigris** (a Smalltalk developer and firefighter in the United States) still sits in my [March 2015 archive](https://jigyasa-grover.github.io/starting-with-smalltalk-pharo-spec/):

> *"You have in your hands, not a programming language, but a live, dynamic, turtles-all-the-way-down environment... if you put in enough time and effort to actually think in it, it will help you program better in any language you use."*

![Original May 2015 Google Summer of Code Melange acceptance listing for sQuick under FOSSASIA with mentors Sean DeNigris and eMBee](https://jigyasa-grover.github.io/assets/images/wp-archive/2015/acc-b7b6573c.png)

*The May 2015 Google Melange screenshot that triggered a 1:00 AM phone call to my family: `sQuick - Offline Text Search Tool` under FOSSASIA with mentors Sean DeNigris and Martin Bähr (`eMBee`).*

Getting selected felt big enough on campus that our college newspaper, *DTU Times*, ran a printed clipping celebrating the undergraduates accepted into GSoC that summer. Looking at a physical newspaper cutout in 2026 feels like uncovering a fossil from another internet altogether.

![Original August 2015 printed DTU Times campus newspaper clipping listing Jigyasa Grover among Delhi Technological University students selected for Google Summer of Code](https://jigyasa-grover.github.io/assets/images/opt/oss-ai-dtu-times-2015.jpg)

*August 2015 ([shared on X](https://x.com/jigyasa_grover/status/631741254179553280)): a printed DTU Times campus newspaper clipping listing our university's Google Summer of Code cohort, a small reminder of how much weight a single summer slot carried.*

Looking back through my 2015 and 2016 archive, the mechanical ceremony behind every milestone is striking:

- **Building from bare metal docs (`GSoC 2015`):** Under **FOSSASIA** admins Mario Behling and Hong Phuc Dang, and mentors Martin Bähr and Sean DeNigris, I built [`searchQuick` (`sQuick`)](https://jigyasa-grover.github.io/squick-apprise-one-googlesummerofcode-fossasia/), an offline text search utility in Pharo 4.0. I wrote a [16-step guide](https://jigyasa-grover.github.io/ci-automated-build-for-your-pharo-application/) just on registering for **CI Inria**, waiting two days for email approval to join `pharo-contribution`, copying a Jenkins `JobTemplate`, and hand-editing `Execute Shell` scripts to automate nightly builds.
- **Documenting what was missing:** Because beginner documentation was sparse, writing down what I learned was itself a durable contribution. I authored chapters for *Fun with Pharo* and *Pharo in Progress*, and wrote the official **[Learn Smalltalk in Y Minutes](https://learnxinyminutes.com/smalltalk/)** guide (`adambard/learnxinyminutes-docs`, 12.4K+ GitHub stars).

![Original August 2015 Jenkins Execute Shell build configuration on ci.inria.fr for Pharo continuous integration](https://jigyasa-grover.github.io/assets/images/wp-archive/2015/screenshot-from-2015-08-08-163906-13196ca9.png)

*August 2015: hand-crafting Jenkins `Execute shell` commands on `ci.inria.fr` after waiting for email approval just to get automated Pharo builds running.*

- **Scaling across repositories (`GSoC 2016`):** Returning for a second summer with FOSSASIA on **[`loklak/loklak_server`](https://github.com/loklak/loklak_server)** alongside **Michael Peter Christen**, I authored **86 pull requests and issues** building Java search harvesters (Weibo, Hacker News, Meetup, WordPress, MediaWiki GeoData, and LocationWiseTime), alongside **55+ pull requests and issues across 14 FOSSASIA repositories** (including Open Event Server, SUSI AI Server, and Yaydoc). Before shipping my main harvesters, I deployed five test servers on Heroku plus instances on Cloud9 and Digital Ocean, and added one-click deploy buttons so the next contributor wouldn't lose a week to environment setup.

![Original May 2016 Loklak GitHub README showing build passing badge, Gitter chat, and one-click deploy buttons for Heroku, Scalingo, Bluemix, and Docker Cloud](https://jigyasa-grover.github.io/assets/images/wp-archive/2016/screenshot-from-2016-05-27-014926-f27762e7.png)

*May 2016: the `loklak` GitHub README with one-click deploy buttons added during Community Bonding so new contributors could spin up test instances without fighting local setup for days.*

None of that ceremony was romantic in the moment. Yet looking back with eleven years of hindsight, **that friction quietly performed two essential functions.**

First, it was a real apprenticeship. Debugging Jenkins console output, reading unfamiliar Java scrapers line by line, and publishing twenty-plus weekly progress dispatches forced genuine mental models. Second, it acted as an **implicit spam filter**. Nobody spent three weeks reading mailing lists, configuring Smalltalk images, and verifying local builds unless they had real intent.

Because maintainers could trust that intent, they invested back with extraordinary generosity. Open source became a literal passport:

![Jigyasa Grover at FOSSASIA OpenTech Summit 2016 in Singapore alongside FOSSASIA founders Mario Behling and Hong Phuc Dang](https://jigyasa-grover.github.io/assets/images/wp-archive/2016/25722794870_a1e645584d_o-7058d5e0.jpg)

*Meeting my online mentors and community in person at [FOSSASIA OpenTech Summit 2016](https://jigyasa-grover.github.io/event-apprise-fossasia-opentech-summit-2016/) in Singapore alongside founders Mario Behling and Hong Phuc Dang.*

**Mentee to mentor within months:** Right after GSoC 2015, FOSSASIA invited me to mentor 13-to-17-year-old students in **[Google Code-In 2015](https://jigyasa-grover.github.io/mentoring-google-code-in-2015-providing-support-guidance/)** and **Learn IT, Girl!**. One student from across a tense geopolitical border submitted a task titled *"Peace Pledge: No! To war and distrust."* That single review thread taught me more about why open source endures than any license text ever could.

![Original January 2016 GitHub pull request thread on fossasia/gci15.fossasia.org #340 showing mentor jig08 merging a Google Code-In student's commit and exchanging thank-you notes](https://jigyasa-grover.github.io/assets/images/wp-archive/2016/screenshot-from-2016-01-08-221240-08f4dd8b.png)

*January 2016 (`fossasia/gci15.fossasia.org#340`): what a first-time contributor pull request thread looked like before automated PR spam, a teenager excited to land their commit and a mentor glad to welcome them in.*

**Research labs and global stages:** Open-source commits opened doors to Ottawa as a Mitacs Globalink Research Scholar at the National Research Council of Canada (53 PRs and issues in C++, Python, and WebGL on **[`hashkat/hashkat`](https://github.com/hashkat/hashkat)**), to IRD in Paris building spatial multi-agent interfaces in Pharo for **[`cormas/cormas`](https://github.com/cormas/cormas)** (25+ PRs and an ACM IWST publication presented in Maribor, Slovenia), to the San Diego Supercomputer Center during my master's at UC San Diego (`loris-imageserver/loris` and `kashifrazzaqui/json-streamer`), and to Boston for the **[2017 Red Hat Women in Open Source Academic Award](https://jigyasa-grover.github.io/winning-red-hat-women-in-open-source-academic-award-2017-the-summit-a-week-in-boston-and-more/)**.

![Jigyasa Grover on stage at Red Hat Summit 2017 in Boston receiving the Red Hat Women in Open Source Academic Award](https://jigyasa-grover.github.io/assets/images/wp-archive/2017/18341720_1338373192975886_9037540316727938953_n-cae680e6.jpg)

*On the main stage at Red Hat Summit 2017 in Boston receiving the Women in Open Source Academic Award, a direct result of mentors who trusted a newcomer's early commits.*

That same autumn, I switched seats entirely, walking into Sunnyvale for the **[Google Mentor Summit 2017](https://jigyasa-grover.github.io/weekend-trippin-google-mentor-summit-2017/)** representing **Pharo Consortium** as an Organization Administrator. My conference badge ribbon stack still tells the whole progression better than a resume bullet ever could: `Former Student`, `GCI Mentor`, `First Time Mentor`, `Org Admin`, `I Brought Chocolate!`, and (naturally) `Tabs!`.

![October 2017 tweet showing Jigyasa Grover's Google Summer of Code Mentor Summit Pharo Consortium badge stacked with Former Student, GCI Mentor, Org Admin, and Tabs ribbons alongside gSoc(ks)](https://jigyasa-grover.github.io/assets/images/opt/gsoc-2017-mentor-summit-ribbons.jpg)

*October 2017 ([archived from X](https://x.com/jigyasa_grover/status/919594755087929344)): switching seats from two-time GSoC student to Pharo Consortium Organization Administrator, captured in a literal stack of Mentor Summit ribbons and `gSoc(ks)`.*

**From student contributor to ecosystem steward:** Open source also shaped my industry career in ways I never could have scripted. Reflecting on [ten years on Twitter/X in April 2025](https://x.com/jigyasa_grover/status/1917613977003253843), I realized the journey had come completely full circle: *"from a naive student creating a Twitter account to see the world out there and connect with my global open source buddies, to working on this very app's algorithms, and riding all its ups & downs!"* Along the way, that same community stewardship led to keynoting **Open Source 101** in 2018 and serving three years on the Python Software Foundation team as **PyCon US Financial Aid Co-Chair**, handing scholarship checks to first-time attendees who reminded me of my 2015 self.

![May 2019 PyCon Cleveland badge reading Jigyasa Grover, PyCon Financial Co-Chair, ML Engineer at Twitter, Inc. with a Program Committee ribbon](https://jigyasa-grover.github.io/assets/images/opt/oss-ai-pycon-2019-finaid-badge.jpg)

*May 2019 ([PyCon Cleveland on X](https://x.com/jigyasa_grover/status/1124044623083601926)): checking in as PyCon US Financial Aid Co-Chair and Program Committee member while working as an ML Engineer at Twitter.*

In July 2020, just before generative coding assistants went mainstream, GitHub preserved a snapshot of public repositories on film in Svalbard and added the **Arctic Code Vault Contributor** badge to my profile, listing `adambard/learnxinyminutes-docs`, `vicky002/AlgoWiki`, and `fossasia/open-event-server`. Today that badge reads like a literal pre-LLM time capsule from the final season when nearly every commit on GitHub was still typed by human hands.

![July 2020 GitHub profile screenshot showing Jigyasa Grover's Arctic Code Vault Contributor badge listing adambard/learnxinyminutes-docs, vicky002/AlgoWiki, and fossasia/open-event-server](https://jigyasa-grover.github.io/assets/images/opt/oss-ai-github-arctic-vault-2020.png)

*July 2020 ([archived from X](https://x.com/jigyasa_grover/status/1284616371716808704)): a pre-LLM time capsule, early hand-written open-source commits archived on film in the Arctic Circle.*

The thread continued through writing on safe open-source adoption for **[LeadDev](https://leaddev.com/software-quality/using-open-source-safely-and-effectively)**, curating AI and open-source tracks on **Linux Foundation** program committees (OSS North America, OSS Europe, OSS India, OSS Korea, and `AI_dev`), and seeing my Pharo and GSoC journey projected onto the main stage in Google Open Source's **All Things Open 2024 "20 Years of GSoC"** keynote.

![November 2024 All Things Open main-stage photo from Google Open Source's 20 Years of GSoC keynote spotlighting Jigyasa Grover discovering Pharo and her NRC Canada and IRD France internships](https://jigyasa-grover.github.io/assets/images/opt/oss-ai-ato-20-years-gsoc-2024.jpg)

*November 2024 ([spotlighted by `@GoogleOSS`](https://x.com/GoogleOSS/status/1854985596478906538) and [reflected on here](https://x.com/jigyasa_grover/status/1855688504057241786)): a full-circle moment on the All Things Open stage during Google's "20 Years of GSoC" keynote, nearly a decade after discovering Pharo.*

That entire flywheel ran on a delicate balance: **effort created signal, and signal earned mentorship.** Over the last two years, generative AI broke that balance in half.

---

## 2. The Throughput Asymmetry: What Actually Broke in 2025–2026

Generative AI did not break open source because AI writes bad syntax. In fact, modern coding agents often write *cleaner* syntax than an exhausted human at midnight. AI broke open source because it shattered the **symmetry between producing a contribution and verifying it.**

Look at the verified 2026 ecosystem telemetry side by side:

![The Throughput Asymmetry infographic comparing GSoC 2015-2026 proposal surges against flat mentor pools alongside GitHub Octoverse 2026, Linux Foundation Research, and curl metrics](https://jigyasa-grover.github.io/assets/images/opt/oss-ai-throughput-asymmetry.svg)

*Left: Official Google Open Source Blog GSoC metrics show a 3.6x surge in proposals against a flat pool of ~2,000 mentors. Right: 2026 ecosystem benchmarks from GitHub Octoverse, Linux Foundation Research, and curl quantify the exact review bottleneck.*

The numbers tell a remarkably consistent story across completely independent institutions:

- **Exploding machine-drafted supply:** According to **[GitHub Octoverse 2026](https://github.blog/news-insights/octoverse/octoverse-2026-commits-pushes-reach-new-highs-in-2026-as-developers-build-with-agents/)**, developers pushed 34.3 billion commits and merged 1.3 billion pull requests globally. By September 2026, **AI agents initiated over 40% of all pull requests** on GitHub (roughly 110 million in that single month), leaping from 17% just six months earlier in March 2026.
- **Faster writing, slower reviewing:** In its October 2026 study, [***Navigating Open Source Software Development in the Generative AI Era***](https://www.linuxfoundation.org/research/oss-development-gen-ai-era-2026), **Linux Foundation Research** documented the paradox directly. While generative AI cut code-authoring time by an estimated **52%**, maintainers estimated that **25%** of all incoming pull requests (and **31%** on large projects with 50+ contributors) were low-quality "AI slop." Among large projects, **64% of maintainers reported that code reviews now take significantly longer**, yet only **35%** of projects had formal policies governing AI usage.

Even before coding agents arrived, as I noted in an [October 2026 review thread on X](https://x.com/jigyasa_grover/status/2105710278822552037), contributors rarely open pull requests in the "right" order, so reconstructing what a change actually touches across forks and modules is already half the review work before you even read the code. When producing a plausible-looking 300-line diff takes twenty seconds, **reviewing code from a stranger becomes harder, not easier.** A beginner's hand-written bug is transparent; you can spot the exact mental gap and teach into it. An unverified agent diff hides subtle architectural mistakes behind fluent prose, confident PR descriptions, and tests that sometimes mock away the very invariant they claim to check.

Across 2026, prominent maintainers across every layer of the stack responded by changing the rules of engagement:

- **`curl` ended its bug bounty (January 2026):** Daniel Stenberg published [*"The end of the curl bug-bounty"*](https://daniel.haxx.se/blog/2026/01/26/the-end-of-the-curl-bug-bounty/), permanently closing a seven-year HackerOne program that had paid over $100,000 across real vulnerabilities. AI-generated vulnerability reports pushed valid submission rates from roughly 15% down to **below 5%**, burning core maintainer hours debunking hallucinated security claims.
- **`tldraw` auto-closed external PRs (January 2026):** In [*"Stay away from my trash!"*](https://tldraw.dev/blog/stay-away-from-my-trash), Steve Ruiz described closing external pull requests after contributors began feeding even rough internal issue notes into coding agents, creating automated loops of low-context issues colliding with low-context diffs. His question crystallized the debate: *"If writing the code is the easy part, why would I want someone else to write it?"*
- **`Ghostty` built explicit trust (`Vouch`, early 2026):** Mitchell Hashimoto drew a sharp line that deserves to be framed above every repository's `CONTRIBUTING.md`: ***"This is not an anti-AI stance. This is an anti-idiot stance."*** Ghostty's own maintainers use AI tools every day; what broke was unvetted drive-by PRs with zero human ownership. Hashimoto built **[`mitchellh/vouch`](https://github.com/mitchellh/vouch)** (`VOUCHED.td`), replacing implicit "trust and verify" with an explicit web-of-trust file where contributors must be vouched for before opening pull requests.
- **`Ladybird` (June 2026) and `Hono` (October 2026) restricted external PRs:** Andreas Kling [closed public pull requests on the Ladybird browser](https://ladybird.org/posts/changing-how-we-develop-ladybird/) because a security-critical engine parsing untrusted internet input can no longer treat a large patch as proof of human effort and good-faith intent. Four months later, Yusuke Wada turned off external pull requests on **Hono**, a web framework with tens of millions of weekly downloads, asking the community for sharp, well-defined bug reports instead of unreviewed agent diffs.
- **`Godot` required human authorship and human communication (June 2026):** After lead maintainer Rémi Verschelde described triaging AI slop pull requests as *"draining and demoralizing,"* the Godot Foundation [updated its contribution policies](https://godotengine.org/article/changes-to-our-contribution-policies/) to mandate human-authored code and human-written issue and PR discussions. Volunteer maintainers donate their evenings to collaborate with people, not to act as unpaid QA for stateless prompts.

### The GSoC Mirror: 2015–2016 vs. 2025–2026

Nowhere do I feel this shift more personally than in **Google Summer of Code**. Official statistics published on the **Google Open Source Blog** over the past decade expose the exact math squeezing volunteer mentors:

| GSoC Edition | Unique Applicants | Proposals Submitted | Accepted Contributors | Volunteer Mentors | Approx. Proposals per Mentor | Proposals per Accepted Slot |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **2015** *(my first GSoC)* | 4,425 | **6,409** | 1,051 | 1,903 | **~3.4** | **6.1** |
| **2016** *(my second GSoC)* | 5,107 | **7,543** | 1,206 | 2,524 | **~3.0** | **6.3** |
| **2025** | 15,240 | **23,559** | 1,280 | ~2,100+ | **~11.2** | **18.4** |
| **2026** | 15,245 | **23,371** | 1,141 | ~2,000+ | **~11.7** | **20.5** |

Proposal volume jumped **3.6x** between my first summer and 2026, while both accepted slots and volunteer mentors stayed nearly flat. Roughly the same 2,000 volunteers are now sorting through nearly four times as many proposals.

In October 2026, researchers from Oregon State University, Virginia Commonwealth University, and Google (including Stephanie Taylor, whom I first met in person at FOSSASIA Summit in Singapore back in 2016) published **[*"Mentorship, Interrupted: How GenAI Disrupts the GSoC Pipeline and Why Mentors Matter More"*](https://arxiv.org/abs/2610.38167)** (`arXiv:2610.38167`). Studying multi-year program discussions alongside interviews with mentors and organization administrators, their core finding mirrors what maintainers everywhere are experiencing:

1. **Polished artifacts stopped proving readiness.** Proposals, introductory essays, and tiny starter patches became *"weaker evidence of what newcomers could do."*
2. **Mentors got pushed into forensic auditing.** Spending 20% to 30% more time verifying whether an applicant actually ran the code or copy-pasted review feedback into a chatbot drains the joy out of teaching.
3. **The renewal loop is fragile.** Open source renews itself because today's mentees become tomorrow's mentors (exactly how I went from GSoC 2015 student to Google Code-In mentor to Pharo Org Admin). When organizations sit out cycles or step back from core repositories (for example, [Wagtail paused GSoC proposals on Wagtail core for 2027](https://wagtail.org/gsoc-apply) to curb spam incentives and guide newcomers toward approachable ecosystem projects), the apprenticeship pipeline narrows for everyone.

There is also a quieter casualty: the **`good first issue`** label. Ten years ago, a 15-line starter bug gave a nervous student a safe excuse to clone a repository, survive local setup, and talk to a real maintainer. Today, an automated prompt can clear that ticket in twenty seconds without teaching the submitter anything about the codebase, consuming the stepping stone meant for the next genuine learner.

![Original January 2017 GitHub screenshot of fossasia/gci16.fossasia.org showing 1,001 commits and 133 contributors from a single Google Code-In season](https://jigyasa-grover.github.io/assets/images/opt/oss-ai-fossasia-gci16-1001-commits.jpg)

*January 2017 ([archived from X](https://x.com/jigyasa_grover/status/816696274657439745)): `fossasia/gci16.fossasia.org` crossing 1,001 commits across 133 teenage first-time contributors, from an era when small starter pull requests still doubled as real human apprenticeships.*

---

## 3. Now: What High-Signal Open Source Looks Like Across Hugging Face and PyTorch

If typing boilerplate is no longer the valuable part of contributing to open source, what *does* high-signal contribution look like in 2026?

My own upstream work across **Hugging Face** and **PyTorch** in November 2026 turned out to be the clearest case study I could ask for.

When native PyTorch support for Google Cloud TPUs (`torch_tpu`) was open-sourced at PyTorch Conference 2026, I wanted to port a standard Hugging Face `transformers` + `peft` LoRA fine-tuning loop (`Qwen/Qwen2.5-0.5B-Instruct`) onto a Cloud TPU `v6e-1` VM. Ask almost any coding agent to write a PyTorch TPU LoRA script today and it will happily emit syntactically crisp code in three seconds, while quietly hallucinating legacy `torch_xla` calls or internal `torch.tpu.is_available()` hooks.

Even after cleaning up the imports, my baseline script ran without throwing a single exception while silently losing **2,537x in step throughput** (`47.3 seconds/step` instead of `18.6 ms/step`). Untangling why had zero to do with typing fast and everything to do with empirical systems diagnosis, restraint, and respecting upstream architecture:

### 1. Patching a Verified Upstream Bug (`huggingface/peft#4099`, Merged)

Tracing execution showed that `peft.utils.other.infer_device()` walked a hardcoded vendor allowlist (`cuda`, `mps`, `mlu`, `xpu`, `npu`) and silently fell back to `'cpu'` on TPU VMs. I filed [`huggingface/peft#4101`](https://github.com/huggingface/peft/issues/4101) and opened **[`huggingface/peft#4099`](https://github.com/huggingface/peft/pull/4099)** adding device-agnostic `torch.accelerator` (`PrivateUse1`) routing plus CI unit tests. Because the root cause was minimal (`+33` lines across 2 files), hardware-verified, and backed by 10 green checks, it merged cleanly.

![Live GitHub screenshot of merged pull request huggingface/peft #4099 adding torch.accelerator TPU backend support to infer_device with 10 passing checks](https://jigyasa-grover.github.io/assets/images/opt/oss-ai-hf-peft-4099.png)

*November 2026 (`huggingface/peft#4099`): a narrow, hardware-verified upstream bug fix (`+33` lines, 2 files, 10 checks passing) merged cleanly into `huggingface:main`.*

### 2. Sharing Reproducible Evidence Before Proposing Changes (`google-pytorch/torch_tpu#6127`)

Instrumenting PyTorch's dispatcher with `TorchDispatchMode` caught two hidden TPU-to-CPU boolean syncs (`aten::_local_scalar_dense`) on every eager forward pass inside `transformers.masking_utils._ignore_causal_mask_sdpa`. I published exact `v6e-1` timings and stack traces in **[`google-pytorch/torch_tpu#6127`](https://github.com/google-pytorch/torch_tpu/issues/6127)** so maintainers on both sides could inspect the exact bottleneck without guesswork.

![Live GitHub screenshot of google-pytorch/torch_tpu issue #6127 documenting TorchDispatchMode stack traces and silent host syncs on Cloud TPU v6e-1](https://jigyasa-grover.github.io/assets/images/opt/oss-ai-torch-tpu-6127.png)

*November 2026 (`google-pytorch/torch_tpu#6127`): leading with exact versions, hardware specs, and `TorchDispatchMode` stack traces rather than hand-waving.*

### 3. Knowing When NOT to Push a Merge (`huggingface/transformers#50267`, Closed Cleanly)

I opened **[`huggingface/transformers#50267`](https://github.com/huggingface/transformers/pull/50267)** demonstrating a 2.06x eager debugging speedup (`456.5 ms/step` down to `221.5 ms/step`, dropping host syncs from 12 to 0) by short-circuiting those boolean syncs on TPU. Look closely at the bottom of the screenshot below: even `huggingface/transformers`'s own pull request template now opens with a **`Code Agent Policy`** warning that the repository is overwhelmed by low-quality agent-generated PRs and asking first-time contributors and autonomous agents not to submit them. After runtime maintainers confirmed that eager Python control-flow syncs are expected behavior and `torch.compile(backend="tpu")` is the intended zero-sync production path, we closed `#50267` cleanly. I kept the eager debugging patch inside my standalone **[TorchTPU Doctor](https://jigyasa-grover.github.io/TorchTPUDoctor/)** toolkit (documented in my [November 2026 walkthrough thread on X](https://x.com/jigyasa_grover/status/2117381709805322730)) rather than lobbying to add special-case complexity to `transformers` core, and packaged the lessons into a drop-in **`SKILL.md`** so future coding agents stop repeating stale `torch_xla` idioms.

![Live GitHub screenshot of closed pull request huggingface/transformers #50267 showing benchmark numbers and Hugging Face Transformers' official Code Agent Policy](https://jigyasa-grover.github.io/assets/images/opt/oss-ai-hf-transformers-50267.png)

*November 2026 (`huggingface/transformers#50267`): notice the official `Code Agent Policy` embedded directly in the `transformers` PR template, alongside a measured `+3 -1` PR closed cleanly once maintainers confirmed the intended compiler contract.*

In 2015, success meant getting as many PRs merged as possible. In 2026, **a cleanly closed PR backed by real profiler traces can be just as healthy an open-source outcome as a merged one**, because it clarifies the boundary between a library bug and a runtime contract without inflating long-term maintenance debt.

![The New Currency of Open Source: comparing 2015 friction-filtered norms against 2026+ verification-first norms alongside the Hugging Face peft, torch_tpu, and transformers case study](https://jigyasa-grover.github.io/assets/images/opt/oss-ai-new-currency.svg)

*The structural shift across five dimensions of open source, grounded in November 2026 upstream practice across `huggingface/peft`, `google-pytorch/torch_tpu`, and `huggingface/transformers`.*

At the same time, **Hugging Face** highlights a second transformation that goes far beyond pull requests: **the definition of "open source" itself has expanded.** With more than **3 million public models** hosted on the Hub, modern open infrastructure is no longer just `.py` or `.c` files; it spans weights, datasets, adapters, evaluation harnesses, and inference kernels.

That expansion makes the **Open Source Initiative's [Open Source AI Definition (OSAID 1.0)](https://opensource.org/ai/)** essential reading. **Open weights** (downloadable parameters like Llama, Gemma, Qwen, or DeepSeek, often shipped under custom community licenses or without full corpus disclosures) are extraordinarily useful engineering artifacts, yet they are distinct from full **Open Source AI**, which requires training and inference code, weights, OSI-approved licensing without field-of-use caps, and sufficiently detailed training data provenance to recreate an equivalent system. Having co-authored [*Sculpting Data for ML*](https://jigyasa-grover.github.io/BOOK-LAUNCH-Sculpting-Data-for-ML/), this evolution feels completely natural: once data and weights *are* the program, openness cannot stop at source code.

---

## 4. How I See the Future of Open Source

Strip away the panic on one side and the boosterism on the other, and five durable shifts are already taking shape.

### 1. Proof of Verification Replaces Diff Volume
Green GitHub contribution graphs and raw PR counts are finished as proxies for engineering depth. Earlier this year, when I built **[Proof of Work](https://jigyasa-grover.github.io/ProofOfWork/)** to evaluate coding practicums from process rather than static output, I noted that shipping working code has never been easier and never meant less.

In open source, the contributors who earn trust over the next five years will lead with **verification artifacts**: minimal reproductions, profiler traces, deterministic test harnesses, `Pass^k` reliability suites, and crisp architectural trade-off notes written *before* opening a pull request. Back in 2018, when I keynoted Open Source 101 and published [*Dive into Open Source – Go Beyond Coding*](https://jigyasa-grover.github.io/dive-into-open-source-go-beyond-coding/), I argued that bug reproduction, testing, documentation, and community triage were first-class contributions rather than side quests. AI just turned that advice into the core craft of open source.

### 2. Explicit Trust Without Pulling Up the Ladder
Projects will not return to unguarded, default-open pull request queues. Explicit vouching systems like `Vouch`, issue-first workflows, cooldown windows, and strict CI gates that auto-close non-compliant diffs are here to stay.

Our collective responsibility is making sure explicit trust does not harden into an insider-only guild that locks out the next 19-year-old undergrad in Delhi, Lagos, São Paulo, or Hanoi who doesn't yet know a maintainer personally. Open source already struggled with representation long before AI arrived, a point that stopped the room when I cited GitHub's contributor demographics during my 2018 Open Source 101 keynote.

![Original February 17, 2018 live tweet from Chris Lorch at Open Source 101 reacting to Jigyasa Grover highlighting GitHub's 2017 survey showing 3 percent women and 1 percent non-binary open-source contributors](https://jigyasa-grover.github.io/assets/images/wp-archive/2018/screen-shot-2018-02-27-at-12-17-18-pm-743f8b25.png)

*February 2018 (live audience reaction from `#OpenSource101` in my [Keynotin' at Open Source 101](https://jigyasa-grover.github.io/keynotin-at-open-source-101/) archive): representation in open source was already fragile long before AI slop arrived, which is exactly why explicit-trust gates must stay paired with inclusive mentorship bridges.*

Structured mentorship programs like GSoC and Outreachy matter *more* in an explicit-trust world, not less, precisely because they offer transparent, inclusive bridges into vetted communities. They simply have to evolve away from grading glossy written proposals toward evaluating **real-time reasoning, code review judgment, and iterative debugging** (aligning with the AIM framework introduced in `arXiv:2610.38167`).

### 3. Maintainer-First Economics and Code Review as Onboarding
For twenty years, open-source programs optimized for *recruiting more submitters* while treating volunteer maintainers as an infinite public utility. Throughput asymmetry makes that model unsustainable.

Healthy ecosystems will shift incentives directly toward **maintainers and reviewers**: funding stewardship rather than bounty-driven patch floods, investing in deterministic static analysis and strong typing so machines filter mechanical noise first, and redesigning onboarding around **reviewing code**. Asking a newcomer to audit an AI-generated patch, reproduce its edge cases locally, and defend a merge-or-reject recommendation in their own words is remarkably hard to fake, and it builds the exact architectural taste modern software engineering demands.

### 4. Repositories Authored for Both Humans and Coding Agents
Every public repository now has two audiences: human developers and coding agents. Pretending agents are not cloning your repo does not keep them away; it just leaves them guessing from stale training weights.

Constructive patterns like the **Processing Foundation's `AGENTS.md` rewrite** (`processing/processing4#1453`), which instructs coding agents reading the repo to act as onboarding guides pointing contributors toward contribution guidelines and human discussion before writing code, show a smarter path. Pairing clear human documentation with concise `AGENTS.md`, `SKILL.md`, and `llms.txt` contracts turns agents from noisy spam multipliers into respectful guides for repository norms.

### 5. Open Source Moves Up the Stack Into Public-Good AI Infrastructure
Writing another commodity utility wrapper matters far less when any developer can generate one in minutes. What matters *more* than ever is shared, inspectable infrastructure where no single vendor should hold a monopoly: **open evaluation suites, transparent and culturally grounded datasets, interoperable accelerator backends across PyTorch and Hugging Face, supply-chain provenance standards, and reproducible scientific tooling.**

---

## Closing Thought

Every so often I still think back to that 1:00 AM phone call in May 2015, and to the maintainers in Beijing, New York, Berlin, Singapore, and Paris who spent their unpaid evenings reviewing clumsy Smalltalk and Java pull requests from a college student they had never met.

Martin, Sean, and Michael did not review my commits because they were short on keystrokes. Every single one of them could have written my entire summer project faster by themselves. They reviewed my code because **open source was never just a factory for free syntax.** It was a commons built on curiosity, mutual trust, and growing the next generation of builders.

AI has stripped away the illusion that typing code was ever the scarce part. Now we have to protect what always mattered on purpose: **understanding the system, verifying claims on real hardware, showing restraint when a patch does not belong upstream, and respecting the humans who carry the maintenance pager.**

If we upgrade our trust models and our verification discipline without losing that human core, open source in the era of AI will not fade out. It will mature into its most consequential decade yet.

---

*Whether you maintain an open-source project, mentor GSoC cohorts, or ship upstream AI tooling, I would love to compare notes on what is actually working in your repositories. Reach out on [LinkedIn](https://www.linkedin.com/in/jigyasa-grover/), [X](https://x.com/jigyasa_grover), or [GitHub](https://github.com/jigyasa-grover).*
{% endraw %}
