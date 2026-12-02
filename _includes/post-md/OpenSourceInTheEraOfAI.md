{% raw %}
![Merge Conflict: Open Source in the Era of AI, hand-drawn wax crayon and colored-pencil editorial caricature of Jigyasa Grover with her teal latte cup surrounded by sketched carmine and teal git branches, fluttering pull-request pages, and paper airplanes](https://jigyasa-grover.github.io/assets/images/opt/open-source-ai-era-cover.jpg)

> In 2015, the friction of reading source code, mailing lists, and CI logs served as open source's built-in proof-of-work filter. In 2026, generative AI drove code production toward zero cost while human review stayed scarce, turning diagnosis, verification, and restraint into open source's real currency.

Last November, I clicked *Create pull request* on [`huggingface/transformers`](https://github.com/huggingface/transformers/pull/50267) to submit a three-line Cloud TPU speedup. Before the form asked what my patch fixed, a bold **Code Agent Policy** filled the editor: the repository was flooded with low-quality agent pull requests, and first-time contributors using coding agents would be closed without review.

Eleven years earlier, at 1:00 AM on May 2, 2015 in India, I had refreshed Google Melange, seen my name next to a **Google Summer of Code** project for **FOSSASIA**, and woken up my family to celebrate. Back then, maintainers hunted for newcomers willing to wrestle with a broken build. Today, maintainers erect barricades just to find the humans inside their queues.

![Before-and-after real receipts from May 2015 Google Summer of Code Melange acceptance under FOSSASIA to November 2026 merged pull request huggingface/peft #4099](https://jigyasa-grover.github.io/assets/images/opt/oss-ai-2015-to-2026-receipts.jpg)

*Eleven years apart, zero synthetic filler: May 2015 Google Melange acceptance for FOSSASIA's sQuick above, and November 2026 merged upstream pull request `huggingface/peft#4099` below.*

I have spent eleven years on both sides of the merge button, from GSoC student and Pharo Consortium org admin to PyCon US Financial Aid Co-Chair, Linux Foundation program committee member, and upstream Hugging Face and PyTorch contributor. What is straining open source is not bad AI syntax; coding agents often emit cleaner boilerplate than a tired human at midnight.

The structural fault line is a **Throughput Asymmetry**: writing a plausible diff now costs pennies, while reviewing, testing, and maintaining it for five years still demands scarce human judgment. Opening a PR and reviewing one have always pulled in opposite directions. AI turned that quiet tension into an open merge conflict.

Eleven Years Across Both Sides

Building Code vs. Stewarding Communities (2015–2026)

      Opening PRs & Shipping Code
      Mentoring, Reviewing & Stewardship

-

2015–16

**2× GSoC (FOSSASIA)**sQuick in Pharo, `loklak_server` (86 PRs/issues), Learn Smalltalk in Y Minutes.

**GCI Mentor**Reviewed teenage first-timers in FOSSASIA & Learn IT, Girl!

-

2017–18

**Research Porting**Ported `cormas/cormas` (IRD Paris) & `hashkat/hashkat` (NRC Canada).

**Pharo Org Admin**Ran Pharo GSoC cohort; Red Hat OSS Award; OS101 keynote.

-

2019–21

**Arctic Code Vault**2020 GitHub pre-LLM archive across FOSSASIA & Learn X in Y Minutes.

**PyCon US Co-Chair**3 yrs Financial Aid Co-Chair; co-authored *Sculpting Data for ML*.

-

2024–26

**HF & PyTorch**Merged `peft#4099`, profiled `torch_tpu#6127` & `transformers#50267`.

**Ecosystem Governance**Linux Foundation PCs, Google gDAB, LeadDev OSS safety writing.

*Eleven years on both sides of the merge button: 245+ upstream PRs and issues alongside a decade of mentoring and stewardship.*

---

## 1. What Friction Quietly Protected

If your first programming experience included an agent that maps a 200-file repo in four seconds, it is easy to forget how much raw friction entering open source once demanded.

In late 2014, as an undergrad at Delhi Technological University, I self-taught Git from [*Pro Git*](https://git-scm.com/book/en/v2) and wandered into **[Pharo](https://pharo.org/)** and **[FOSSASIA](https://fossasia.org/)**. Learning a live Smalltalk VM meant idling in `#pharo` IRC across time zones, reading [*Pharo by Example*](https://books.pharo.org/pharo-by-example/), and learning from mentors **Sean P. DeNigris** and **Martin Bähr (`eMBee`)**. Sean's note from [March 2015](https://jigyasa-grover.github.io/starting-with-smalltalk-pharo-spec/) stuck with me:

> "You have in your hands, not a programming language, but a live, dynamic, turtles-all-the-way-down environment... if you put in enough time and effort to actually think in it, it will help you program better in any language you use."

Every step required mechanical grit. Building sQuick in GSoC 2015 meant waiting two days for email approval on **CI Inria** just to hand-edit Jenkins shell scripts, alongside authoring **[Learn Smalltalk in Y Minutes](https://learnxinyminutes.com/smalltalk/)**. Returning in 2016 with **Michael Peter Christen** on [`loklak/loklak_server`](https://github.com/loklak/loklak_server) (86 PRs and issues), I spent Community Bonding patching onboarding docs so the next student wouldn't lose a week to local setup.

![Original August 2015 Jenkins Execute Shell build configuration on ci.inria.fr for Pharo continuous integration](https://jigyasa-grover.github.io/assets/images/wp-archive/2015/screenshot-from-2015-08-08-163906-13196ca9.png)

*August 2015: hand-editing Jenkins shell scripts on `ci.inria.fr` after waiting two days for email approval. Tedious, and almost impossible to spam.*

That friction quietly did two essential jobs. First, wrestling with CI logs and live object images forced real apprenticeship. Second, it acted as an **implicit spam filter**: nobody survived three weeks of mailing lists and broken builds without genuine intent.

Because maintainers could trust that intent, they invested back generously. Months after GSoC 2015, FOSSASIA invited me to mentor teenagers in **Google Code-In**. Reviewing a student's hand-written patch on `fossasia/gci15.fossasia.org`, I could see exactly where their mental model slipped. Their effort was legible, turning review time into an investment in a person rather than a tax on my evening.

![Original January 2016 GitHub pull request thread on fossasia/gci15.fossasia.org #340 showing mentor jig08 merging a Google Code-In student's commit and exchanging thank-you notes](https://jigyasa-grover.github.io/assets/images/wp-archive/2016/screenshot-from-2016-01-08-221240-08f4dd8b.png)

*January 2016 (`fossasia/gci15.fossasia.org#340`): legible human effort made mentoring energizing rather than forensic.*

Those commits carried me to porting [`cormas/cormas`](https://github.com/cormas/cormas) in Paris, modeling social networks on [`hashkat/hashkat`](https://github.com/hashkat/hashkat) in Ottawa, winning the **2017 Red Hat Women in Open Source Academic Award**, and administering the **Pharo Consortium's** GSoC cohort, followed later by three years as **PyCon US Financial Aid Co-Chair**, GitHub's **[Arctic Code Vault](https://archiveprogram.github.com/arctic-vault/)**, writing on OSS safety for **[LeadDev](https://leaddev.com/software-quality/using-open-source-safely-and-effectively)**, and Linux Foundation committees.

![Jigyasa Grover on stage at Red Hat Summit 2017 in Boston receiving the Red Hat Women in Open Source Academic Award](https://jigyasa-grover.github.io/assets/images/wp-archive/2017/18341720_1338373192975886_9037540316727938953_n-cae680e6.jpg) ![October 2017 tweet showing Jigyasa Grover's Google Summer of Code Mentor Summit Pharo Consortium badge stacked with Former Student, GCI Mentor, Org Admin, and Tabs ribbons alongside gSoc(ks)](https://jigyasa-grover.github.io/assets/images/wp-archive/2017/screen-shot-2017-11-06-at-4-49-33-pm-29d82974.png)

*Left (May 2017): Red Hat Women in Open Source Academic Award in Boston. Right (Oct 2017): Pharo Org Admin badge at the Google Mentor Summit, when a thoughtful written proposal still served as solid proof of readiness.*

That whole flywheel rested on one unspoken bargain: **effort created signal, and signal earned mentorship.** Over the last two years, generative AI snapped that bargain in half.

---

## 2. The 2025–2026 Rupture

When generating a plausible 300-line pull request takes twenty seconds, the balance between authoring code and verifying it collapses.

Structural Imbalance

Throughput Asymmetry: Why Review Queues Broke

Illustrative comparison of authoring cost against fixed human review bandwidth and rising verification debt.

*Illustrative model (not to scale): zero-cost machine supply collides with fixed volunteer hours and forensic verification debt.*

Independent 2026 telemetry confirms the squeeze. **[GitHub Octoverse 2026](https://github.blog/news-insights/octoverse/octoverse-commits-pushes-reach-new-highs-in-2026-as-developers-build-with-agents/)** recorded 34.3 billion commits and 1.3 billion merged PRs **across public and private repositories** in the 12 months ending September 2026, with agents initiating over 40% of pull requests by September (up from 17% in March). Private enterprise repos drive much of that volume, yet public open-source queues absorbed the spillover directly.

In parallel, **[Linux Foundation Research (October 2026)](https://www.linuxfoundation.org/research/oss-development-gen-ai-era-2026)** documented **19% to 52% time savings** across development tasks (up to 52% on code authoring), colliding with slower review times and a surge in estimated "AI slop." Only **45%** of surveyed projects had a formal AI policy (35% permitting AI-assisted contributions with rules, 10% banning them), leaving **55%** without one.

Verified 2026 Telemetry

Open Source Under Throughput Asymmetry

-

>40%

GitHub PRs initiated by agents

Sept 2026, public + private repos (17% in Mar)

-

25–31%

Incoming OSS PRs estimated as slop

LF Research: 25% all repos, 31% large (50+ devs)

-

64%

Large-project maintainers report longer reviews

50+ contributor projects (55% lack formal AI policy)

-

<5%

curl security bug-bounty reports valid

Down from ~15% before ending 7-yr HackerOne bounty

*Sources: [GitHub Octoverse 2026](https://github.blog/news-insights/octoverse/octoverse-commits-pushes-reach-new-highs-in-2026-as-developers-build-with-agents/), [Linux Foundation Research](https://www.linuxfoundation.org/research/oss-development-gen-ai-era-2026) (Oct 2026), and [Daniel Stenberg on curl](https://daniel.haxx.se/blog/2026/01/26/the-end-of-the-curl-bug-bounty/) (Jan 2026).*

We survived a dress rehearsal six years ago. During **Hacktoberfest 2020**, free t-shirt incentives triggered a global flood of trivial README PRs until DigitalOcean switched from default opt-out to opt-in (`hacktoberfest` topic or `hacktoberfest-accepted` label). Coding agents did not invent misaligned incentives; they industrialized Hacktoberfest 100× year-round.

Not every project breaks at the same speed. Using **Nadia Eghbal's** taxonomy from [***Working in Public***](https://stripe.press/book/working-in-public), **Stadiums** (millions of users backed by one to three core maintainers, such as `curl`, `tldraw`, `Hono`, and `Ghostty`) crack first. Corporate **Federations** can fund triage staff and CI automation; small **Clubs** rely on shared social context. Solo-maintained Stadiums sit directly in the blast radius.

Reviewing an unverified agent diff from a stranger is harder than reviewing a beginner's bug. A beginner's mistake exposes the exact conceptual gap you can teach into. An agent diff hides broken invariants behind fluent prose and tests that sometimes mock away the very edge case they claim to verify.

Sincere newcomers pay the price too. Put what an honest contributor feels beside what an exhausted reviewer sees in 2026:

<<<<<<< contributor

I read the codebase for two weeks, reproduced the bug on real hardware, and wrote this patch myself. Could you take a look?

=======

I have more open PRs than weekend hours, and this diff reads identically to twenty generated ones I closed last month.

>>>>>>> maintainer

*An illustrative composite of the two voices heard across open source in 2026, not a quote from a single thread.*

Neither side is wrong. AI did not make contributing cheaper for honest newcomers; it made **being believed** more expensive. A thoughtful first patch from a 19-year-old in India now looks, on the surface, identical to a nine-second prompt output.

Across 2026, prominent maintainers across every layer of the stack moved away from default-open queues. When `tldraw` closed external PRs, Steve Ruiz asked the defining question: *"If writing the code is the easy part, why would I want someone else to write it?"*

When the Godot Foundation updated its policy on June 30, it drew a nuanced human line: banning vibe coding, large AI diffs, and AI-written issue prose while still permitting disclosed minor assistance like autocomplete or regex. Volunteer maintainers donate their evenings to collaborate with people, not to act as unpaid QA for stateless prompts.

2026 Rule Changes

Six Projects, One Direction: From Default-Open to Explicit Trust

- Jan 2026**[curl](https://daniel.haxx.se/blog/2026/01/26/the-end-of-the-curl-bug-bounty/)** retired its 7-yr HackerOne bounty (>$100K paid, 87 real flaws) after valid security reports fell under 5%.

- Jan 2026**[tldraw](https://tldraw.dev/blog/stay-away-from-my-trash)** auto-closed external PRs to halt low-context agent loops.

- Feb 2026**[Ghostty](https://github.com/mitchellh/vouch)** launched `VOUCHED.td` alongside [`AI_POLICY.md`](https://github.com/ghostty-org/ghostty/blob/main/AI_POLICY.md): contributors must be vouched for before opening PRs.

- Jun 2026**[Ladybird](https://ladybird.org/posts/changing-how-we-develop-ladybird/)** closed public PRs to safeguard browser security review bandwidth.

- Jun 2026**[Godot](https://godotengine.org/article/contribution-policy-2026/)** banned vibe coding & AI prose; disclosed minor uses (autocomplete, regex) permitted.

- Oct 2026**[Hono](https://github.com/honojs/hono)** disabled external PRs in favor of reproducible bug reports.

> "This is not an anti-AI stance. This is an anti-idiot stance."

**Mitchell Hashimoto**, creator of Ghostty & `mitchellh/vouch`. Ghostty's own maintainers use AI daily; what broke was drive-by diffs with zero human accountability.

*From curl and tldraw in Q1 through Ladybird and Godot in Q2 to Hono in Q4, maintainers converged on explicit trust gates.*

### The Positive Ledger: Where AI Actually Helps Maintainers

Focusing only on defense misses half the story. Used deliberately, models are already lifting real weight off maintainers:

- **Half of maintainers use AI for triage:** The [October 2026 Linux Foundation report](https://www.linuxfoundation.org/research/oss-development-gen-ai-era-2026) found **50% of maintainers** already use generative AI for issue deduplication, reproduction checks, and initial review triage.
- **Autonomous defense finding real zero-days:** Against curl's wave of fake vulnerability reports sits genuine AI security defense. Google Project Zero and DeepMind's **[Big Sleep](https://projectzero.google/2024/10/from-naptime-to-big-sleep.html)** agent found an exploitable stack buffer underflow in an unreleased SQLite branch that even continuous fuzzing via **[OSS-Fuzz](https://github.com/google/oss-fuzz)** missed, letting maintainers patch it the same day.
- **Drudgery automation:** CVE backports across release branches, cross-architecture CI triage, dependency migrations, and localized docs are steadily becoming agent-assisted when guarded by deterministic tests.

### The GSoC Mirror: 2015–2026

Nowhere is the human squeeze clearer than in **Google Summer of Code**. Comparing only 2015 to 2026 leaves an obvious objection: in **2022**, Google expanded GSoC beyond university students to **all open-source newcomers aged 18+**. Did eligibility growth cause the flood?

Official **[Google Open Source Blog](https://opensource.googleblog.com/)** statistics settle the question. Proposals *fell* in 2022 after eligibility expanded, grew modestly in 2023–2024, and then hit a **2.59× vertical cliff in a single year** in 2025. Worse, mentors did not stay flat: volunteer capacity peaked at **2,800+ in 2024** and **dropped roughly 29% (~800 volunteers lost)** over the next two cycles right as the proposal wave hit.

| Year | Proposals | Accepted | Mentors &amp; Admins | Proposals / Mentor |
| :--- | ---: | ---: | ---: | ---: |
| **2015** | 6,409 | 1,051 | 1,903 | ~3.4 |
| **2016** | 7,543 | 1,206 | 2,524 | ~3.0 |
| **2022** | 5,155 | 1,209 | 1,882 | ~2.7 |
| **2023** | 7,723 | 967 | 2,400+ | ~3.2 |
| **2024** | 9,107 | 1,220 | **2,800+** | ~3.3 |
| **2025** | **23,559** | 1,280 | 2,100+ | **~11.2** |
| **2026** | **23,371** | 1,141 | 2,000+ | **~11.7** |

Official Google Open Source Blog Data

GSoC Proposals Hit a 2.6× Cliff While Mentors Fell 29%

Expanding eligibility to 18+ non-students in 2022 did not trigger the surge. Agentic drafting in 2025–2026 did, coinciding with active mentor attrition.

*Source: [Google Open Source Blog](https://opensource.googleblog.com/) GSoC statistics (2015–2026). Note axis break between 2016 and 2022.*

In October 2026, researchers from Oregon State University, VCU, and Google published **[*"Mentorship, Interrupted"*](https://arxiv.org/abs/2610.38167)** (`arXiv:2610.38167`), confirming three fractures: glossy proposals stopped proving readiness; mentors spent 20% to 30% more time doing forensic verification; and organizations started pulling core repos out of spam-prone tracks (as [Wagtail paused GSoC proposals on Wagtail core](https://wagtail.org/gsoc-apply)). Meanwhile, coding agents quietly hollowed out the **`good first issue`** label, clearing 15-line starter bugs in twenty seconds and burning the stepping stone meant for genuine learners.

---

## 3. High-Signal Open Source in Practice: Hugging Face & PyTorch

When native PyTorch TPU support ([`torch_tpu`](https://github.com/google-pytorch/torch_tpu)) was open-sourced at PyTorch Conference 2026, I ported a standard Hugging Face `transformers` + `peft` LoRA fine-tuning loop (`Qwen/Qwen2.5-0.5B-Instruct`) onto a Cloud TPU `v6e-1` VM. Ask most coding agents for a PyTorch TPU script today and training-cutoff drift shows up immediately: they emit legacy `torch_xla` boilerplate or internal `PrivateUse1` hooks like `torch.tpu.is_available()`. In Python, a related failure mode, where models hallucinate *non-existent* package names that attackers preemptively register on PyPI, even spawned a new supply-chain attack the PSF's [Seth Larson](https://sethmlarson.dev/) named **[slopsquatting](https://socket.dev/blog/slopsquatting-how-ai-hallucinations-are-fueling-a-new-class-of-supply-chain-attacks)**.

Even after cleaning up imports, my baseline script ran with zero errors while losing **2,537× in step throughput** (`47.3 s/step` instead of `18.6 ms/step`). Ragged batch lengths under `padding=True` triggered 44 to 77 second StableHLO XLA recompilations on every step under `torch.compile(backend="tpu", dynamic=False)`. Bucketing sequences to 128-multiples dropped eager execution to `456.5 ms/step`; eliminating all 18 host syncs across 6 bucketed steps (6 from `loss.item()` plus 12 inside `transformers`, two per forward pass) cut eager latency 2.06× to `221.5 ms/step`; and compiling that static-shape graph reached **`18.6 ms/step`**.

Cloud TPU v6e-1 · Qwen2.5-0.5B LoRA

Where the 47.3 Seconds Actually Went (Log Scale)

*Measured on Cloud TPU `v6e-1` (`torch_tpu 0.2.0`). Full notebook and AST scanner in [TorchTPU Doctor](https://jigyasa-grover.github.io/TorchTPUDoctor/).*

Untangling that waterfall produced three distinct upstream outcomes that illustrate what earns trust today:

### Patching a Verified Bug (`huggingface/peft#4099`)

Tracing execution showed `peft.utils.other.infer_device()` walked a hardcoded vendor allowlist (`cuda`, `mps`, `mlu`, `xpu`, `npu`) and fell back to `'cpu'` on TPU VMs. I opened **[`huggingface/peft#4099`](https://github.com/huggingface/peft/pull/4099)** (linked to tracking issue [`#4101`](https://github.com/huggingface/peft/issues/4101)) adding `torch.accelerator` routing and unit tests. Narrow (+33 lines, 2 files), hardware-verified, and backed by 10 passing checks, it merged cleanly.

![Live GitHub screenshot of merged pull request huggingface/peft #4099 adding torch.accelerator TPU backend support to infer_device with 10 passing checks](https://jigyasa-grover.github.io/assets/images/opt/oss-ai-hf-peft-4099.png)

*November 2026 (`huggingface/peft#4099`): narrow, hardware-verified upstream bug fix (+33 lines, 2 files, 10 checks passing) merged into `huggingface:main`.*

### Filing Reproducible Traces Even When Closed (`google-pytorch/torch_tpu#6127`)

Instrumenting PyTorch's dispatcher with `TorchDispatchMode` caught two TPU-to-CPU boolean syncs (`aten::_local_scalar_dense`) per eager forward pass inside `transformers.masking_utils._ignore_causal_mask_sdpa`, which I documented in **[`google-pytorch/torch_tpu#6127`](https://github.com/google-pytorch/torch_tpu/issues/6127)**.

Notice the grey **`Closed as not planned`** badge below. That was the exact right call: maintainer `yilingyuan` confirmed eager Python control-flow syncs are documented expected behavior (`torch.compile` is the intended zero-sync path) and `peft.infer_device()` lived on Hugging Face's side. Clean hardware traces gave both teams a definitive answer in minutes.

![Live GitHub screenshot of google-pytorch/torch_tpu issue #6127 documenting TorchDispatchMode stack traces and silent host syncs on Cloud TPU v6e-1](https://jigyasa-grover.github.io/assets/images/opt/oss-ai-torch-tpu-6127.png)

*November 2026 (`google-pytorch/torch_tpu#6127`): exact hardware traces followed by a clean `Closed as not planned` once runtime scope was confirmed.*

### Knowing When Not to Merge (`huggingface/transformers#50267`)

I also opened **[`huggingface/transformers#50267`](https://github.com/huggingface/transformers/pull/50267)** showing the 2.06× eager speedup (`456.5 ms` → `221.5 ms/step`, dropping the 12 `transformers` syncs across 6 bucketed steps to 0). Look at the **Code Agent Policy** embedded directly in the PR body below.

Once maintainers confirmed `torch.compile(backend="tpu")` is the intended zero-sync contract, we closed `#50267` without merging. I kept the eager debugging patch inside **[TorchTPU Doctor](https://jigyasa-grover.github.io/TorchTPUDoctor/)** rather than adding special-case complexity to `transformers` core, and shipped a drop-in **`SKILL.md`** so coding agents stop emitting stale `torch_xla` idioms.

![Live GitHub screenshot of closed pull request huggingface/transformers #50267 showing benchmark numbers and Hugging Face Transformers' official Code Agent Policy](https://jigyasa-grover.github.io/assets/images/opt/oss-ai-hf-transformers-50267.png)

*November 2026 (`huggingface/transformers#50267`): the official Code Agent Policy right beside a measured +3 / -1 diff closed cleanly once maintainers confirmed the compiler contract.*

In 2015, success meant stacking merged PRs. In 2026, **a cleanly closed PR backed by real profiler traces is just as healthy as a merged one**, because it clarifies library boundaries without inflating maintenance debt.

What Earns Trust

The New Currency of Open Source

| Dimension | 2015 · Friction-Gated | 2026 · Verification-Gated |
| --- | --- | --- |
| Proof of work | Diff volume & green CI checks | Reproducible traces, benchmarks & restraint |
| Bottleneck | Writing syntax & local setup | Review bandwidth & invariant verification |
| Trust model | Implicit ("trust and verify") | Explicit (vouching, issue-first, CI gates) |
| Repo audience | Human contributors | Humans & coding agents |
| Scope of "open" | Source code & OSI licenses | Code, weights, datasets, evals & provenance |

*How trust signals, bottlenecks, and openness itself evolved between 2015 and 2026.*

### Open Weights, OSAID 1.0, and the Licensing Crack

Hugging Face now hosts over **[3 million public models](https://huggingface.co/models)**, proving open infrastructure spans weights, datasets, adapters, and evals. Calling every downloadable checkpoint "open source" blurs three distinct legal tiers:

1. **Custom-licensed open weights:** Meta's Llama (700M MAU cap) and Google's Gemma (custom Terms of Use) are powerful engineering artifacts, but sit outside OSI approval.
2. **OSI-licensed open weights:** DeepSeek (MIT) and most Qwen 2.5/3 checkpoints (Apache 2.0) ship under permissive licenses while withholding full training corpora.
3. **Full Open Source AI:** Projects like **[AllenAI OLMo](https://github.com/allenai/OLMo)**, **[LLM360](https://www.llm360.ai/)**, and Switzerland's **[Apertus](https://huggingface.co/swiss-ai)** publish code, weights, and open data curation pipelines together.

Even the Open Source Initiative's **[OSAID 1.0](https://opensource.org/ai/)** drew sharp pushback. Because OSAID requires *"Data Information"* rather than downloadable raw training corpora, voices across the Free Software Foundation, Debian circles, and Signal president Meredith Whittaker warned it risks legitimizing corporate "openwashing." Supply-chain security moved to the model layer too: replacing arbitrary-code `pickle` checkpoints with **[`safetensors`](https://github.com/safetensors/safetensors)** and auditing poisoned LoRA adapters are now baseline hygiene.

Traditional software licenses are cracking simultaneously. In 2016, I hand-typed an LGPL 2.1 header above my `loklak` harvester like signing a shared ledger. In March 2026, decade-long **[`chardet`](https://github.com/chardet/chardet/releases/tag/7.0.0)** maintainer **Dan Blanchard** rewrote the LGPL Python library in five days using Claude Code, cited `<1.3%` structural similarity, and relicensed `chardet 7.0.0` under MIT/0BSD. Original author **Mark Pilgrim**, absent from the internet since 2011, broke fifteen years of silence to file **[Issue #327](https://github.com/chardet/chardet/issues/327)** (*"No right to relicense this project"*).

A traditional legal clean room isolates people who read the original code from people who write the replacement. As Pilgrim's objection underscored, AI breaks that firewall twice: the maintainer directing the rewrite already knows the LGPL codebase, and an LLM pretrained on public GitHub already encodes the LGPL corpus in its weights *even if you never paste a single line of original source into the prompt*.

Behind `chardet` sits an even bigger legal time bomb: under current [U.S. Copyright Office guidance](https://www.copyright.gov/ai/), purely AI-generated code lacks human copyrightability. What does a Developer Certificate of Origin (`Signed-off-by`) or Apache CLA warrant when 80% of a PR came from a frontier model?

---

## 4. The New Architecture of Open Source

### The Barbell Bifurcation and the Private-Fork Threat

The deepest structural shift of 2026 is not PR spam; it is what happens to open-source demand when an agent generates a tailored 400-line helper in thirty seconds. Open source is splitting into a **barbell**:

- **Commodity wrappers shrink:** Thin glue libraries and micro-packages are increasingly inlined rather than installed via `pip` or `npm`.
- **Hard-to-verify infrastructure becomes 10× more vital:** Compilers, cryptographic engines, browsers, databases, accelerator backends like `torch_tpu`, and public eval suites cannot be casually vibe-coded. Their moat is years of edge-case testing, hardware certification, and formal invariants.

There is a sharper counter-thesis hiding inside Steve Ruiz's question (*"If writing code is easy, why take outside PRs?"*). If coding agents also make it trivial for companies to maintain **private AI-rebased forks** instead of waiting weeks for upstream review, AI threatens not just PR quality, but the *incentive to upstream fixes at all*. Shared patches dry up and ecosystems fracture into private copies unless upstream review stays fast and predictable.

### Proof of Verification Replaces Diff Volume

Green contribution graphs and raw PR counts are finished as proxies for depth. Building **[Proof of Work](https://jigyasa-grover.github.io/ProofOfWork/)** to grade coding practicums from debugging process confirmed it: shipping working code has never been easier and never meant less. Trust now follows **verification artifacts**: minimal reproductions, hardware traces, differential tests, and **Pass^k** reliability suites (the probability all *k* consecutive runs succeed) written *before* opening a PR.

The bright side is huge. Throughput asymmetry only bites when a *human* is the verifier. Wherever a machine checks the work (strict types, fuzzers, differential tests, proof assistants like **[Lean](https://lean-lang.org/)**), generating ten patches is cheap and rejecting nine is cheaper still.

### Explicit Trust, the Non-Native English Paradox, and the 2030 Maintainer Cliff

Default-open pull request queues are not returning. Yet tightening gates exposes three structural blind spots most policy posts miss.

First is the **Non-Native English Speaker Paradox**. Representation was already fragile before AI: [GitHub's 2017 Open Source Survey](https://opensourcesurvey.org/2017/) counted 3% women and 1% non-binary survey respondents, and the [Linux Foundation DEI report](https://www.linuxfoundation.org/research/the-2021-linux-foundation-report-on-diversity-equity-and-inclusion-in-open-source) still found 82% men, 14% women, and 4% non-binary contributors, with only 74% of women and 62% of non-binary developers feeling welcome (versus 85% of men).

LLMs lowered the English-fluency barrier for brilliant engineers across India, Nigeria, Brazil, and Vietnam. Blanket rules banning "AI-assisted PR descriptions and issue prose" risk disproportionately flagging non-native speakers who simply polish grammar with an LLM. **Gate on reproducible technical evidence, not prose policing.**

Second is **Vouch's security blind spot**. Explicit vouching (`mitchellh/vouch`) stops drive-by slop cold, but it does not stop an adversary running autonomous personas that land months of helpful test PRs across 50 repos to earn vouch tokens before slipping in a backdoor, automating **XZ Utils** at agent scale. Social trust still needs deterministic supply-chain checks underneath.

Third is the **2030 Senior Maintainer Cliff**. AI is hollowing out `good first issue` tickets in open source *and* junior tasks inside tech companies at the same time. Structured bridges like GSoC and **[Outreachy](https://www.outreachy.org/)** matter more than ever, provided projects replace default-open queues with a concrete **3-Tier Repro-First Contribution Funnel**:

Stealable Maintainer Operating Model

The 3-Tier Repro-First Contribution Funnel

1.

Tier 0 · Machine Gate

Automated Repro & Eval CI

Every submission must run a containerized failing test, benchmark, or schema check before touching a human inbox.

2.

Tier 1 · Open Entry Ramp

Verification-Only Contributions

Newcomers earn trust through bug reproductions, hardware traces, test cases, and adversarial reviews of agent diffs.

3.

Tier 2 · Vouched Lane

Core & Architectural PRs

Contributors with proven Tier 1 verification records unlock core feature PRs, vouch tokens, and maintainer mentorship.

*Keep the entry ramp wide open on verification while protecting core architectural review bandwidth.*

### The Tailwind Paradox and Maintainer-First Economics

In January 2026, Adam Wathan disclosed in **[`tailwindlabs/tailwindcss.com#2388`](https://github.com/tailwindlabs/tailwindcss.com/pull/2388)** that Tailwind Labs had laid off **75% of its engineering team**. Despite record npm downloads, docs traffic fell ~40% and revenue ~80% as developers asked LLMs instead of visiting Tailwind's site.

Crucially, PR `#2388` *was* a request asking Tailwind to add **`/llms.txt`**, which Wathan **rejected** because making docs easier for LLMs to scrape accelerates the exact funnel collapse threatening the company.

That defines the **Tailwind Paradox**. For **volunteer and foundation projects** without a doc-ad funnel, publishing `AGENTS.md`, `SKILL.md`, and `llms.txt` is pure upside because it stops agents from hallucinating stale APIs. For **commercial OSS companies** funded through documentation traffic, unmonetized `llms.txt` severs customer acquisition; sustainability has to move into paid MCP servers, enterprise governance, hosted tiers, or usage-linked licensing.

Practitioner Framework

2×2 Maintainer Governance Matrix for the AI Era

-

**Stadiums (1–3 Maintainers)**Vouch / Issue-First

curl, tldraw, Hono, Ghostty

**Risk:** Burnout from drive-by diffs.
**Playbook:** Require approved issue before PRs; adopt `VOUCHED.td`; auto-close unlinked diffs.

-

**Security-Critical Infra**Maintainer-Only + Fuzz

Ladybird, crypto, parsers, kernels

**Risk:** Subtle backdoors or XZ-scale personas.
**Playbook:** Restrict external PRs; pair human review with OSS-Fuzz/Big Sleep & signed provenance.

-

**Corporate Federations**Machine-Verifier CI

PyTorch, Hugging Face, Kubernetes

**Risk:** Plausible diffs hiding perf/HW cliffs.
**Playbook:** Enforce benchmark CI, agent-policy PR templates, and `SKILL.md` contracts.

-

**Learning Communities**Review-as-Onboarding

GSoC orgs, Processing, Outreachy

**Risk:** Agents burning `good first issue` ramps.
**Playbook:** Turn `AGENTS.md` into a mentor; grade newcomers on live bug triage & PR reviews.

*Match contribution gates to review bandwidth and threat model rather than copying another repo's policy wholesale.*

### Repositories Authored for Humans and Agents

Ignoring coding agents leaves them guessing from outdated training weights. The **Processing Foundation's `AGENTS.md` rewrite** ([`processing/processing4#1453`](https://github.com/processing/processing4/pull/1453)) models a smarter path: instructing agents reading the repo to pause, point contributors to `CONTRIBUTING.md`, and guide them through understanding the issue before touching code.

Here is an 8-rule template volunteer and foundation repos can drop into `AGENTS.md` today:

```markdown
# AGENTS.md — Repository Contract for Coding Agents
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
   rather than writing the final patch for them.
```

### What Enterprises and AI Labs Owe Upstream

Most of this conversation addresses individuals and maintainers while letting the largest beneficiaries off the hook: **enterprises and frontier AI labs**. If your engineering org deploys AI assistants that bypass open-source docs while depending on volunteers for security fixes, free-riding is direct supply-chain risk. Three moves separate responsible leaders from extractive ones:

1. **Tie AI budgets to upstream funding:** Join the **[Open Source Pledge](https://opensourcepledge.com/)** ($2,000+/dev/year transparently paid to maintainers) or back public-good maintenance modeled on Germany's **[Sovereign Tech Agency](https://www.sovereign.tech/)** (€60M+ invested across foundational open infrastructure).
2. **Ban unreviewed external agent PRs internally:** Make submitting raw, unverified agent diffs to public open-source repos a corporate engineering violation.
3. **Fund verification infrastructure upstream:** Contribute shared open evaluation suites, continuous fuzzing compute, and hardware CI runners to volunteer ecosystems.

---

## Closing Thought

Every so often I still think back to that 1:00 AM phone call in May 2015, and to the mentors who gave up their unpaid evenings to review clumsy Smalltalk and Java patches from a college student they had never met.

None of them reviewed my commits because they were short on keystrokes; any one of them could have written my entire summer project faster alone. They showed up because **open source was never just a factory for free syntax.** It was a commons built on curiosity, mutual trust, and growing the next generation of builders.

Both Branches, Merged

How to Resolve the Conflict Today

#### If you open PRs

- **Reproduce first:** bring failing tests, hardware traces, or profiler numbers before proposing a diff.

- **Respect the house rules:** read `CONTRIBUTING.md` and `AGENTS.md`; accept clean closures gracefully.

- **Own every line:** use any AI tool you like, but understand the invariant and answer review questions yourself.

#### If you maintain repos

- **Gate on evidence, not prose:** verify reproductions and tests instead of policing non-native English grammar.

- **Keep an entry ramp open:** swap `good first issue` trivia for code-review onboarding and clear agent contracts.

- **Automate mechanical triage:** deploy strict typechecks, fuzzers, and CI verifiers so humans review architecture.

*Practical discipline for both sides of the merge button.*

Somewhere in a GitHub queue tonight, a nervous 19-year-old has re-read their diff three times, verified every test locally, and is hovering over *Create pull request*. Whether open source still works a decade from now comes down to one concrete test: can we build verification gates strong enough to stop the flood without closing the door on them?

---

*Whether you maintain an open-source project, mentor GSoC cohorts, or lead enterprise AI engineering, I would love to compare notes on what works in your repositories. Reach out on [LinkedIn](https://www.linkedin.com/in/jigyasa-grover/), [X](https://x.com/jigyasa_grover), or [GitHub](https://github.com/jigyasa-grover).*
{% endraw %}
