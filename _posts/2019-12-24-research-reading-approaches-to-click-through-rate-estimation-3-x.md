---
layout: post
type: blog
title: "Research Reading: Approaches to click-through rate estimation (3/x) 🤓"
date: "2019-12-24T12:13:35+00:00"
last_modified_at: 2026-12-24
description: "Previously I shared two research readings ( Part 1 and Part 2 ) for CTR estimation and keeping up with the spirit of this series, I am sharing an…"
original_url: "https://jigyasagrover.wordpress.com/2019/12/24/research-reading-approaches-to-click-through-rate-estimation-3-x-%f0%9f%a4%93/"
og_image: "/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-26-26-pm-c1bc640f.png"
redirect_from:
  - /ctr-estimation-alibaba-dien/
archival: false
---

<p>Following <a href="/research-reading-approaches-to-click-through-rate-estimation-1-x/">Part 1 (Microsoft Bing's GBDT + DNN ensembles)</a> and <a href="/research-reading-approaches-to-click-through-rate-estimation-2-x/">Part 2 (Yahoo! Research's Deeply Supervised Semantic Model)</a>, this third installment breaks down <a href="https://www.aaai.org/ojs/index.php/AAAI/article/view/4545">Deep Interest Evolution Network for Click-Through Rate Prediction (DIEN)</a> by <em>Alibaba Group</em> (AAAI 2019).</p>

<blockquote class="ed-lead-thesis"><p>Alibaba's Deep Interest Evolution Network (DIEN) upgrades static behavior-attention rankers like DIN with two sequential layers: a GRU Interest Extractor supervised at every step by next-click auxiliary loss (<code>L_aux</code>), and a target-ad Attentional Update Gate GRU (<code>AUGRU</code>) that tracks evolving intent while suppressing unrelated drift, lifting Taobao online CTR by +20.7% and eCPM by +17.1%.</p></blockquote>

<aside class="ed-revisit"><p><em>Seven years on (December 2026):</em> Treating raw clicks as noisy clues to an evolving user intent, and gating that sequence against the candidate ad, still anchors production ads and feed ranking. What changed is the sequence engine underneath: recurrent GRU and AUGRU cells have largely given way to two-stage long-sequence retrieval and Transformer target-attention stacks (like SIM, TWIN, and generative rankers such as HSTU) that attend across thousands of past interactions inside strict serving budgets.</p></aside>

{% include figure-svg.html file="ctr-alibaba-dien.svg" title="Alibaba DIEN: Interest Extractor (GRU) + AUGRU Evolution & Lift" alt="Alibaba Deep Interest Evolution Network (DIEN, AAAI 2019) architecture flowing from chronological user behavior embeddings through a GRU Interest Extractor with auxiliary next-click loss and a target-ad AUGRU Interest Evolving layer to final MLP CTR prediction, paired with offline AUC and Taobao online A/B test gains." caption="Architecture and empirical results of Alibaba's Deep Interest Evolution Network (Zhou et al., AAAI 2019). Combining step-wise auxiliary supervision (L_aux) with target-aware AUGRU gating lifts Amazon Electronics AUC to 0.7792, Alibaba industrial AUC to 0.6541, and live Taobao display-ad CTR by +20.7% (+17.1% eCPM, -3.0% PPC) over the base embedding+MLP model." %}

<h2>From DIN to DIEN: Why Static Behavior Attention Is Not Enough</h2>
<p>In display advertising and recommendation feeds, users rarely type an explicit search query. Ranking models must infer latent intent from historical click logs. Alibaba's earlier <strong>Deep Interest Network (DIN, KDD 2018)</strong> improved on flat pooling by applying target-ad attention over historical clicks so items related to the candidate ad received higher weight.</p>
<p>However, DIN still has two structural blind spots: it treats raw clicked items directly as interest representations (ignoring the latent intent behind each click), and it ignores chronological ordering, missing how user interests drift and evolve over time (for example, progressing from browsing running shoes to marathon gear while simultaneously browsing unrelated household goods).</p>

<h2>Module 1: Interest Extractor Layer (GRU + Auxiliary Loss)</h2>
<p>DIEN first sorts a user's historical behaviors chronologically (<code>[e(1), e(2), ..., e(T)]</code>) and feeds them through a Gated Recurrent Unit (GRU) to extract sequential hidden interest states <code>h_t</code>. Left alone, standard CTR negative log-likelihood (<code>L_target</code>) only supervises the final prediction at time <code>T</code>, leaving earlier hidden states weakly supervised.</p>
<p>To force every intermediate state <code>h_t</code> to represent true user interest at step <code>t</code>, DIEN introduces a step-wise <strong>Auxiliary Loss (<code>L_aux</code>)</strong> that treats the user's actual next clicked item <code>e_b[t+1]</code> as a positive example and a randomly sampled non-clicked item from the catalog as a negative example. Training optimizes the joint loss <code>L = L_target + α · L_aux</code>, which stabilizes long-sequence gradients and sharpens embedding quality.</p>

<h2>Module 2: Interest Evolving Layer (Why AUGRU Beats AI-GRU and A-GRU)</h2>
<p>Because users maintain multiple parallel interests, naive recurrent modeling allows unrelated clicks (interest drift) to dilute the state relevant to the candidate ad <code>e_a</code>. DIEN computes target-aware attention weights <code>a_t = exp(h_t W e_a) / Σ exp(h_j W e_a)</code> over extracted interest states and compares three ways to inject attention into a second GRU layer:</p>
<ul>
<li><strong>AI-GRU (Attentional Input):</strong> Scales GRU inputs directly (<code>i'_t = h_t * a_t</code>). Even when <code>a_t</code> approaches zero, an ordinary GRU still updates its hidden state, allowing unrelated drift to perturb evolution.</li>
<li><strong>A-GRU (Attention-Based Update Gate):</strong> Replaces the entire vector update gate <code>u'_t</code> with scalar <code>a_t</code>, suppressing unrelated steps cleanly yet discarding per-dimension gating flexibility.</li>
<li><strong>AUGRU (GRU with Attentional Update Gate, winning design):</strong> Scales the vector update gate element-wise by the attention score (<code>ũ'_t = a_t · u'_t</code>). When a historical click matches the candidate ad, the update gate advances the target-specific interest trajectory; when unrelated, <code>ũ'_t</code> shrinks toward zero and preserves the prior relevant hidden state intact.</li>
</ul>

<h2>Offline Benchmarks &amp; Taobao Live Online A/B Test</h2>
<p>Across both the public Amazon Electronics benchmark and Alibaba's industrial display-advertising dataset, DIEN consistently beat static, feature-crossing, and attention-only baselines:</p>
<ul>
<li><strong>Amazon Electronics (Public AUC):</strong> DIEN reached <strong>0.7792 ± 0.00243</strong>, outperforming Two-layer GRU Attention (0.7605), DIN (0.7603), PNN (0.7543), Wide &amp; Deep (0.7456), and BaseModel (0.7435).</li>
<li><strong>Alibaba Industrial Dataset (AUC):</strong> Adding GRU + AUGRU lifted BaseModel from 0.6350 to 0.6493 (already ahead of DIN's 0.6428), and adding the auxiliary loss <code>L_aux</code> pushed full DIEN to <strong>0.6541</strong>.</li>
<li><strong>Taobao Live Online A/B Test (June 7 to July 12, 2018):</strong> Deployed on main display-ad traffic, DIEN improved <strong>CTR by +20.7%</strong> and <strong>eCPM by +17.1%</strong> while lowering <strong>PPC by -3.0%</strong> over BaseModel (more than doubling DIN's +8.9% CTR and +6.7% eCPM lift).</li>
</ul>

<h2>Original 2019 Reading-Group Slide Deck</h2>
<p>Step through the 31 original slides from my December 2019 reading-group walkthrough of Zhou et al. (AAAI 2019), click any slide to zoom full-screen, or toggle the 16:9 contact sheet:</p>

<div class="ed-deck" data-deck-title="Alibaba Group: Deep Interest Evolution Network (AAAI 2019)">
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-26-26-pm-c1bc640f.png" alt="Slide 1: Deep Interest Evolution Network (DIEN) for CTR Prediction title slide" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-27-06-pm-b8f67f32.png" alt="Slide 2: AAAI 2019 paper citation and abstract for Zhou et al." loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-27-26-pm-a1c9ba59.png" alt="Slide 3: Why capturing latent evolving user interest matters in non-search display ads" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-28-00-pm-de0621ce.png" alt="Slide 4: Recap of Deep Interest Network (DIN) target-item attention" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-28-19-pm-8f895547.png" alt="Slide 5: Two limitations of DIN regarding raw behaviors and dynamic interest drift" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-28-47-pm-2db530b0.png" alt="Slide 6: Transition slide introducing DIEN architecture" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-29-07-pm-b3fee472.png" alt="Slide 7: DIEN two key modules: Interest Extractor Layer and Interest Evolving Layer" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-29-34-pm-7a14b943.jpg" alt="Slide 8: Base model setup transition slide" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-30-39-pm-f2cfd541.png" alt="Slide 9: BaseModel feature representation for user profile, behavior sequence, ad, and context" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-31-08-pm-982a3921.png" alt="Slide 10: BaseModel embedding pooling and MLP architecture" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-31-33-pm-bf8c725e.png" alt="Slide 11: BaseModel negative log-likelihood target loss function" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-31-54-pm-8fd3d574.png" alt="Slide 12: DIEN deep dive transition slide" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-32-19-pm-8244e76c.png" alt="Slide 13: Full DIEN architecture diagram from behavior layer to AUGRU and MLP" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-32-46-pm-21f06496.png" alt="Slide 14: Interest Extractor Layer GRU notation and behavior inputs" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-33-07-pm-c0c1ca14.png" alt="Slide 15: Standard GRU update gate, reset gate, and hidden state equations" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-33-28-pm-1499da39.png" alt="Slide 16: Motivation for step-wise auxiliary loss on intermediate hidden states" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-33-50-pm-a4618b71.png" alt="Slide 17: Positive next-click and negative sampled sequence construction for auxiliary loss" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-34-17-pm-d9321930.png" alt="Slide 18: Mathematical formulation of auxiliary loss L_aux and global loss L" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-34-38-pm-b7b4aa98.png" alt="Slide 19: Passing extracted hidden interest sequence to the Interest Evolving Layer" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-32-19-pm-8244e76c.png" alt="Slide 20: DIEN architecture recap highlighting the Interest Evolving Layer" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-35-26-pm-43219b7d.png" alt="Slide 21: Part two transition slide to Interest Evolving Layer" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-35-47-pm-7cb9a6ce.png" alt="Slide 22: Handling interest drift across diverse user categories" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-36-04-pm-68c6a855.png" alt="Slide 23: Combining GRU sequential learning with target-item local activation" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-36-21-pm-9d1dae7d.png" alt="Slide 24: Target-ad attention score equation a_t over interest sequence" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-36-40-pm-e66f400d.png" alt="Slide 25: Equations comparing AI-GRU, A-GRU, and AUGRU update gating" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-37-09-pm-69683069.png" alt="Slide 26: Experimental evaluation section divider" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-37-30-pm-c2a9cd2b.png" alt="Slide 27: Compared baseline models including BaseModel, Wide and Deep, and PNN" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-37-54-pm-e1577189332110-ab43ec09.png" alt="Slide 28: Offline AUC benchmark tables on public Amazon Electronics and industrial Alibaba datasets" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-38-44-pm-cacde6b6.png" alt="Slide 29: Key offline takeaways comparing Wide and Deep, PNN, DIN, and DIEN" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-39-11-pm-a0d3f710.png" alt="Slide 30: Taobao live online A/B test results showing +20.7% CTR and +17.1% eCPM for DIEN" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-4-59-42-pm-5d5e2c92.png" alt="Slide 31: Closing thank-you slide" loading="lazy" />
</div>

<p>Explore the full three-part CTR estimation series: <a href="/research-reading-approaches-to-click-through-rate-estimation-1-x/">Part 1 (Bing GBDT + DNN)</a>, <a href="/research-reading-approaches-to-click-through-rate-estimation-2-x/">Part 2 (Yahoo! Semantic DSM)</a>, and my newer look at pairing ranking with generative creatives in <a href="/HyperPersonalizedAdsGenAI/">Hyper-Personalized Ads with Generative AI</a>.</p>
