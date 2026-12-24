---
layout: post
type: blog
title: "Research Reading: Approaches to click-through rate estimation (2/x) 🤓"
date: "2019-12-24T11:41:05+00:00"
last_modified_at: 2026-12-24
description: "Continuing part one of this segment, I will share yet another research reading specifically related to click-through rate (CTR) estimation viz. Deeply…"
original_url: "https://jigyasagrover.wordpress.com/2019/12/24/research-reading-approaches-to-click-through-rate-estimation-2-x-%f0%9f%a4%93/"
og_image: "/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-4-50-59-pm-5ff2dd16.png"
redirect_from:
  - /ctr-estimation-yahoo-semantic-dsm/
archival: false
---

<p>Continuing <a href="/research-reading-approaches-to-click-through-rate-estimation-1-x/">Part 1 (Microsoft Bing's GBDT + DNN ensembles)</a>, this second installment examines <a href="https://arxiv.org/pdf/1803.10739.pdf">Deeply Supervised Semantic Model for Click-Through Rate Prediction in Sponsored Search</a> by <em>Yahoo! Research</em> and <em>Temple University</em> (2018).</p>

<blockquote class="ed-lead-thesis"><p>Traditional feature-engineered CTR models break on unseen queries and cold-start ads because ID counts carry no textual semantics. Yahoo! Research's Deeply Supervised Semantic Model (DSM) fixes this with dual bi-LSTM and attention towers jointly trained on cohort-negative matching loss <code>Q(W)</code> and logistic CTR loss <code>P(W)</code>, reaching 0.775 AUC and 0.991 calibration bias across ~1 billion query-ad pairs.</p></blockquote>

<aside class="ed-revisit"><p><em>Looking back from December 2026:</em> Supervising semantic query-ad similarity alongside calibrated click probability, while mining implicit negatives from real shown-but-unclicked cohorts, still saves sponsored search on cold-start tail queries. The main swap since 2018 is the encoder tower itself: word-level bi-LSTMs have largely been replaced by pretrained Transformer and multimodal LLM embeddings distilled into fast dual-tower vector retrieval and cross-encoder rankers.</p></aside>

<p>According to <a href="https://support.google.com/google-ads/answer/2615875?hl=en">Google Ads Help</a>, <em><strong>CTR is a ratio showing how often people who see your ad end up clicking it</strong>. It can be used to gauge how well your keywords and ads are performing.</em></p>

{% include figure-svg.html file="ctr-yahoo-semantic-ads.svg" title="Yahoo! Research DSM: Deeply Supervised Semantic CTR Architecture" alt="Yahoo! Research Deeply Supervised Semantic Model (DSM) dual-tower bi-LSTM and attention architecture with intermediate cohort negative sampling matching loss Q(W) and top-layer logistic CTR loss P(W), achieving 0.775 AUC, 0.991 bias, and 0.742 accuracy." caption="Yahoo! Research's Deeply Supervised Semantic Model (Gligorijevic et al., 2018): dual query and ad bi-LSTM + attention towers receive intermediate semantic supervision via cohort negative sampling Q(W) before final fully connected layers optimize calibrated click probability P(W), outperforming DeepMatch, MatchTensor, VDCNN, and Linear baselines." %}

<h2>Why Feature-Engineered CTR Models Break on Cold-Start Ads</h2>
<p>In sponsored search, query-ad relevance matching and CTR prediction have historically been built as separate pipelines. Classical CTR rankers depend heavily on historical click counts and hand-crafted cross features, which fail to generalize to tail queries or newly launched ads with zero click history. Conversely, standalone semantic matching models capture textual similarity between queries and ad copy, yet output uncalibrated relevance scores rather than calibrated click probabilities needed for expected-revenue bidding.</p>

<h2>DSM Architecture &amp; Dual Loss with Cohort Negative Sampling</h2>
<p>DSM unifies semantic representation learning and calibrated CTR prediction in one end-to-end neural network requiring zero manual feature engineering:</p>
<ul>
<li><strong>Dual-tower text encoders:</strong> Both the search query and candidate ad pass through word embeddings, a linear projection, a bidirectional LSTM (bi-LSTM), and an attention learning block to produce dense semantic vectors <code>h_q</code> and <code>h_a</code>.</li>
<li><strong>Deep intermediate supervision (<code>Q(W)</code>):</strong> Rather than relying solely on gradients flowing down from the final click layer, DSM enforces an intermediate matching loss directly on <code>(h_q, h_a)</code> so semantically matched pairs cluster closely while mismatched pairs stay separated.</li>
<li><strong>Cohort negative sampling:</strong> Random artificial negatives can accidentally pair semantically related queries and ads. Instead, DSM builds natural positive and implicit negative sets directly from impression cohorts served to real users: clicked ads form positives, while displayed-but-unclicked ads plus cross-query unshown pairings inside the cohort supply realistic negatives.</li>
<li><strong>Joint objective (<code>L(W) = P(W) + Q(W)</code>):</strong> Top-level interaction, ReLU, max-pooling, and fully connected layers minimize binary cross-entropy logistic loss <code>P(W)</code> for calibrated click probability prediction alongside the intermediate matching loss <code>Q(W)</code>.</li>
</ul>

<h2>Empirical Results &amp; Normalization Robustness</h2>
<p>Evaluated across roughly 1 billion Yahoo! sponsored search query-ad impressions against four baselines (Linear Model over embeddings, Very Deep CNN / VDCNN, DeepMatch, and MatchTensor), DSM led across every offline ranking and calibration metric:</p>
<ul>
<li><strong>CTR discrimination and calibration:</strong> DSM achieved <strong>0.775 AUC</strong> (vs. 0.755 for DeepMatch, 0.745 for MatchTensor, 0.744 for VDCNN, and 0.711 for Linear Model), <strong>0.742 Accuracy</strong>, and the cleanest calibration <strong>Bias of 0.991</strong> (where 1.000 represents zero over- or under-prediction bias).</li>
<li><strong>Query-to-ad relevance matching:</strong> On ranking metrics (<code>NDCG@K</code> and <code>Precision@K</code>), DSM consistently outperformed BM25, MatchTensor, DeepMatch, VDCNN, and 1,000-tree GBDT baselines across cutoffs.</li>
<li><strong>Loss and layer normalization stability:</strong> Testing four variants (vanilla <code>DSM</code>, loss-normalized <code>DSM_n</code>, batch-normalized <code>DSM_bn</code>, and combined <code>DSM_n,bn</code>) confirmed that the dual-loss lift held reliably across data scales, query frequencies, ad positions, and pretrained vs. task-learned embeddings.</li>
</ul>

<h2>Original 2019 Reading-Group Slide Deck</h2>
<p>Step through the 15 original slides from my December 2019 reading-group walkthrough of Gligorijevic et al. (2018), click any slide to zoom full-screen, or toggle the 16:9 contact sheet:</p>

<div class="ed-deck" data-deck-title="Yahoo! Research: Deeply Supervised Semantic Model (2018)">
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-4-50-59-pm-5ff2dd16.png" alt="Slide 1: Deeply Supervised Semantic Model for CTR Prediction in Sponsored Search title slide" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-4-51-43-pm-def0761c.png" alt="Slide 2: Joint learning of query-ad relevance matching and CTR prediction" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-4-52-19-pm-e1577186592437-0d6dcb9d.png" alt="Slide 3: Cold-start and semantic limitations of feature-engineered CTR models" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-4-53-26-pm-f9f6296e.png" alt="Slide 4: DSM architecture advantages and key contributions on 1B Yahoo query-ad samples" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-4-53-51-pm-1fa65a4d.png" alt="Slide 5: Related work across RNNs, attention, bi-RNNs, temporal CNNs, and deep supervision" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-4-54-58-pm-902b93c4.png" alt="Slide 6: Full DSM neural block diagram showing dual bi-LSTM towers and classification head" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-4-55-22-pm-25fe8466.png" alt="Slide 7: Joint logistic loss P(W) and matching loss Q(W) formulation" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-4-56-03-pm-b8d5fd5f.png" alt="Slide 8: Cohort negative sampling graph from user query-ad impression sessions" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-4-56-33-pm-7a00af8e.png" alt="Slide 9: Baseline models including Linear Model, VDCNN, DeepMatch, and MatchTensor" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-4-56-56-pm-a593e9a2.png" alt="Slide 10: Experimental results section divider" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-4-57-18-pm-527263f0.png" alt="Slide 11: Benchmark table comparing DSM against MT, DM, VDCNN, and LM on AUC, Bias, and Accuracy" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-4-58-12-pm-fd746347.png" alt="Slide 12: NDCG@K and Precision@K curves for query-to-ad matching" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-4-58-37-pm-ff42cfce.png" alt="Slide 13: Robustness ablation across vanilla, loss-normalized, and batch-normalized DSM variants" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-4-59-03-pm-b399fa2d.png" alt="Slide 14: Key observations confirming dual-loss gains across scales and ad positions" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-4-59-42-pm-5d5e2c92.png" alt="Slide 15: Closing thank-you slide" loading="lazy" />
</div>

<p>Hope this technical breakdown helps anyone studying semantic matching in ads ranking! Read <a href="/research-reading-approaches-to-click-through-rate-estimation-1-x/">Part 1 (Bing GBDT + DNN)</a> or continue to <a href="/research-reading-approaches-to-click-through-rate-estimation-3-x/">Part 3: Alibaba's Deep Interest Evolution Network (DIEN)</a> 👋🏻</p>
