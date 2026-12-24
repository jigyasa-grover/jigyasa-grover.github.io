{% raw %}
Following [Part 1 (Microsoft Bing's GBDT + DNN ensembles)](https://jigyasa-grover.github.io/research-reading-approaches-to-click-through-rate-estimation-1-x/) and [Part 2 (Yahoo! Research's Deeply Supervised Semantic Model)](https://jigyasa-grover.github.io/research-reading-approaches-to-click-through-rate-estimation-2-x/), this third installment breaks down [Deep Interest Evolution Network for Click-Through Rate Prediction (DIEN)](https://www.aaai.org/ojs/index.php/AAAI/article/view/4545) by *Alibaba Group* (AAAI 2019).

>
> Alibaba's Deep Interest Evolution Network (DIEN) upgrades static behavior-attention rankers like DIN with two sequential layers: a GRU Interest Extractor supervised at every step by next-click auxiliary loss (`L_aux`), and a target-ad Attentional Update Gate GRU (`AUGRU`) that tracks evolving intent while suppressing unrelated drift, lifting Taobao online CTR by +20.7% and eCPM by +17.1%.

*Seven years on (December 2026):* Treating raw clicks as noisy clues to an evolving user intent, and gating that sequence against the candidate ad, still anchors production ads and feed ranking. What changed is the sequence engine underneath: recurrent GRU and AUGRU cells have largely given way to two-stage long-sequence retrieval and Transformer target-attention stacks (like SIM, TWIN, and generative rankers such as HSTU) that attend across thousands of past interactions inside strict serving budgets.

![Alibaba Deep Interest Evolution Network (DIEN, AAAI 2019) architecture flowing from chronological user behavior embeddings through a GRU Interest Extractor with auxiliary next-click loss and a target-ad AUGRU Interest Evolving layer to final MLP CTR prediction, paired with offline AUC and Taobao online A/B test gains.](https://jigyasa-grover.github.io/assets/images/opt/ctr-alibaba-dien.svg)

*Architecture and empirical results of Alibaba's Deep Interest Evolution Network (Zhou et al., AAAI 2019). Combining step-wise auxiliary supervision (L_aux) with target-aware AUGRU gating lifts Amazon Electronics AUC to 0.7792, Alibaba industrial AUC to 0.6541, and live Taobao display-ad CTR by +20.7% (+17.1% eCPM, -3.0% PPC) over the base embedding+MLP model.*

## From DIN to DIEN: Why Static Behavior Attention Is Not Enough

In display advertising and recommendation feeds, users rarely type an explicit search query. Ranking models must infer latent intent from historical click logs. Alibaba's earlier **Deep Interest Network (DIN, KDD 2018)** improved on flat pooling by applying target-ad attention over historical clicks so items related to the candidate ad received higher weight.

However, DIN still has two structural blind spots: it treats raw clicked items directly as interest representations (ignoring the latent intent behind each click), and it ignores chronological ordering, missing how user interests drift and evolve over time (for example, progressing from browsing running shoes to marathon gear while simultaneously browsing unrelated household goods).

## Module 1: Interest Extractor Layer (GRU + Auxiliary Loss)

DIEN first sorts a user's historical behaviors chronologically (`[e(1), e(2), ..., e(T)]`) and feeds them through a Gated Recurrent Unit (GRU) to extract sequential hidden interest states `h_t`. Left alone, standard CTR negative log-likelihood (`L_target`) only supervises the final prediction at time `T`, leaving earlier hidden states weakly supervised.

To force every intermediate state `h_t` to represent true user interest at step `t`, DIEN introduces a step-wise **Auxiliary Loss (`L_aux`)** that treats the user's actual next clicked item `e_b[t+1]` as a positive example and a randomly sampled non-clicked item from the catalog as a negative example. Training optimizes the joint loss `L = L_target + α · L_aux`, which stabilizes long-sequence gradients and sharpens embedding quality.

## Module 2: Interest Evolving Layer (Why AUGRU Beats AI-GRU and A-GRU)

Because users maintain multiple parallel interests, naive recurrent modeling allows unrelated clicks (interest drift) to dilute the state relevant to the candidate ad `e_a`. DIEN computes target-aware attention weights `a_t = exp(h_t W e_a) / Σ exp(h_j W e_a)` over extracted interest states and compares three ways to inject attention into a second GRU layer:

- **AI-GRU (Attentional Input):** Scales GRU inputs directly (`i'_t = h_t * a_t`). Even when `a_t` approaches zero, an ordinary GRU still updates its hidden state, allowing unrelated drift to perturb evolution.

- **A-GRU (Attention-Based Update Gate):** Replaces the entire vector update gate `u'_t` with scalar `a_t`, suppressing unrelated steps cleanly yet discarding per-dimension gating flexibility.

- **AUGRU (GRU with Attentional Update Gate, winning design):** Scales the vector update gate element-wise by the attention score (`ũ'_t = a_t · u'_t`). When a historical click matches the candidate ad, the update gate advances the target-specific interest trajectory; when unrelated, `ũ'_t` shrinks toward zero and preserves the prior relevant hidden state intact.

## Offline Benchmarks & Taobao Live Online A/B Test

Across both the public Amazon Electronics benchmark and Alibaba's industrial display-advertising dataset, DIEN consistently beat static, feature-crossing, and attention-only baselines:

- **Amazon Electronics (Public AUC):** DIEN reached **0.7792 ± 0.00243**, outperforming Two-layer GRU Attention (0.7605), DIN (0.7603), PNN (0.7543), Wide & Deep (0.7456), and BaseModel (0.7435).

- **Alibaba Industrial Dataset (AUC):** Adding GRU + AUGRU lifted BaseModel from 0.6350 to 0.6493 (already ahead of DIN's 0.6428), and adding the auxiliary loss `L_aux` pushed full DIEN to **0.6541**.

- **Taobao Live Online A/B Test (June 7 to July 12, 2018):** Deployed on main display-ad traffic, DIEN improved **CTR by +20.7%** and **eCPM by +17.1%** while lowering **PPC by -3.0%** over BaseModel (more than doubling DIN's +8.9% CTR and +6.7% eCPM lift).

## Original 2019 Reading-Group Slide Deck

Step through the 31 original slides from my December 2019 reading-group walkthrough of Zhou et al. (AAAI 2019), click any slide to zoom full-screen, or toggle the 16:9 contact sheet:

![Slide 1: Deep Interest Evolution Network (DIEN) for CTR Prediction title slide](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-26-26-pm-c1bc640f.png)

![Slide 2: AAAI 2019 paper citation and abstract for Zhou et al.](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-27-06-pm-b8f67f32.png)

![Slide 3: Why capturing latent evolving user interest matters in non-search display ads](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-27-26-pm-a1c9ba59.png)

![Slide 4: Recap of Deep Interest Network (DIN) target-item attention](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-28-00-pm-de0621ce.png)

![Slide 5: Two limitations of DIN regarding raw behaviors and dynamic interest drift](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-28-19-pm-8f895547.png)

![Slide 6: Transition slide introducing DIEN architecture](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-28-47-pm-2db530b0.png)

![Slide 7: DIEN two key modules: Interest Extractor Layer and Interest Evolving Layer](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-29-07-pm-b3fee472.png)

![Slide 8: Base model setup transition slide](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-29-34-pm-7a14b943.jpg)

![Slide 9: BaseModel feature representation for user profile, behavior sequence, ad, and context](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-30-39-pm-f2cfd541.png)

![Slide 10: BaseModel embedding pooling and MLP architecture](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-31-08-pm-982a3921.png)

![Slide 11: BaseModel negative log-likelihood target loss function](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-31-33-pm-bf8c725e.png)

![Slide 12: DIEN deep dive transition slide](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-31-54-pm-8fd3d574.png)

![Slide 13: Full DIEN architecture diagram from behavior layer to AUGRU and MLP](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-32-19-pm-8244e76c.png)

![Slide 14: Interest Extractor Layer GRU notation and behavior inputs](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-32-46-pm-21f06496.png)

![Slide 15: Standard GRU update gate, reset gate, and hidden state equations](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-33-07-pm-c0c1ca14.png)

![Slide 16: Motivation for step-wise auxiliary loss on intermediate hidden states](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-33-28-pm-1499da39.png)

![Slide 17: Positive next-click and negative sampled sequence construction for auxiliary loss](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-33-50-pm-a4618b71.png)

![Slide 18: Mathematical formulation of auxiliary loss L_aux and global loss L](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-34-17-pm-d9321930.png)

![Slide 19: Passing extracted hidden interest sequence to the Interest Evolving Layer](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-34-38-pm-b7b4aa98.png)

![Slide 20: DIEN architecture recap highlighting the Interest Evolving Layer](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-32-19-pm-8244e76c.png)

![Slide 21: Part two transition slide to Interest Evolving Layer](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-35-26-pm-43219b7d.png)

![Slide 22: Handling interest drift across diverse user categories](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-35-47-pm-7cb9a6ce.png)

![Slide 23: Combining GRU sequential learning with target-item local activation](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-36-04-pm-68c6a855.png)

![Slide 24: Target-ad attention score equation a_t over interest sequence](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-36-21-pm-9d1dae7d.png)

![Slide 25: Equations comparing AI-GRU, A-GRU, and AUGRU update gating](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-36-40-pm-e66f400d.png)

![Slide 26: Experimental evaluation section divider](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-37-09-pm-69683069.png)

![Slide 27: Compared baseline models including BaseModel, Wide and Deep, and PNN](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-37-30-pm-c2a9cd2b.png)

![Slide 28: Offline AUC benchmark tables on public Amazon Electronics and industrial Alibaba datasets](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-37-54-pm-e1577189332110-ab43ec09.png)

![Slide 29: Key offline takeaways comparing Wide and Deep, PNN, DIN, and DIEN](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-38-44-pm-cacde6b6.png)

![Slide 30: Taobao live online A/B test results showing +20.7% CTR and +17.1% eCPM for DIEN](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-5-39-11-pm-a0d3f710.png)

![Slide 31: Closing thank-you slide](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-4-59-42-pm-5d5e2c92.png)

Explore the full three-part CTR estimation series: [Part 1 (Bing GBDT + DNN)](https://jigyasa-grover.github.io/research-reading-approaches-to-click-through-rate-estimation-1-x/), [Part 2 (Yahoo! Semantic DSM)](https://jigyasa-grover.github.io/research-reading-approaches-to-click-through-rate-estimation-2-x/), and my newer look at pairing ranking with generative creatives in [Hyper-Personalized Ads with Generative AI](https://jigyasa-grover.github.io/HyperPersonalizedAdsGenAI/).
{% endraw %}
