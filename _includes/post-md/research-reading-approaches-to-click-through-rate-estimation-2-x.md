{% raw %}
Continuing [Part 1 (Microsoft Bing's GBDT + DNN ensembles)](https://jigyasa-grover.github.io/research-reading-approaches-to-click-through-rate-estimation-1-x/), this second installment examines [Deeply Supervised Semantic Model for Click-Through Rate Prediction in Sponsored Search](https://arxiv.org/pdf/1803.10739.pdf) by *Yahoo! Research* and *Temple University* (2018).

> Traditional feature-engineered CTR models break on unseen queries and cold-start ads because ID counts carry no textual semantics. Yahoo! Research's Deeply Supervised Semantic Model (DSM) fixes this with dual bi-LSTM and attention towers jointly trained on cohort-negative matching loss `Q(W)` and logistic CTR loss `P(W)`, reaching 0.775 AUC and 0.991 calibration bias across ~1 billion query-ad pairs.

> *Looking back from December 2026:* Supervising semantic query-ad similarity alongside calibrated click probability, while mining implicit negatives from real shown-but-unclicked cohorts, still saves sponsored search on cold-start tail queries. The main swap since 2018 is the encoder tower itself: word-level bi-LSTMs have largely been replaced by pretrained Transformer and multimodal LLM embeddings distilled into fast dual-tower vector retrieval and cross-encoder rankers.

According to [Google Ads Help](https://support.google.com/google-ads/answer/2615875?hl=en), ***CTR is a ratio showing how often people who see your ad end up clicking it**. It can be used to gauge how well your keywords and ads are performing.*

![Yahoo! Research Deeply Supervised Semantic Model (DSM) dual-tower bi-LSTM and attention architecture with intermediate cohort negative sampling matching loss Q(W) and top-layer logistic CTR loss P(W), achieving 0.775 AUC, 0.991 bias, and 0.742 accuracy.](https://jigyasa-grover.github.io/assets/images/opt/ctr-yahoo-semantic-ads.svg)

*Yahoo! Research's Deeply Supervised Semantic Model (Gligorijevic et al., 2018): dual query and ad bi-LSTM + attention towers receive intermediate semantic supervision via cohort negative sampling Q(W) before final fully connected layers optimize calibrated click probability P(W), outperforming DeepMatch, MatchTensor, VDCNN, and Linear baselines.*

## Why Feature-Engineered CTR Models Break on Cold-Start Ads

In sponsored search, query-ad relevance matching and CTR prediction have historically been built as separate pipelines. Classical CTR rankers depend heavily on historical click counts and hand-crafted cross features, which fail to generalize to tail queries or newly launched ads with zero click history. Conversely, standalone semantic matching models capture textual similarity between queries and ad copy, yet output uncalibrated relevance scores rather than calibrated click probabilities needed for expected-revenue bidding.

## DSM Architecture & Dual Loss with Cohort Negative Sampling

DSM unifies semantic representation learning and calibrated CTR prediction in one end-to-end neural network requiring zero manual feature engineering:

- **Dual-tower text encoders:** Both the search query and candidate ad pass through word embeddings, a linear projection, a bidirectional LSTM (bi-LSTM), and an attention learning block to produce dense semantic vectors `h_q` and `h_a`.

- **Deep intermediate supervision (`Q(W)`):** Rather than relying solely on gradients flowing down from the final click layer, DSM enforces an intermediate matching loss directly on `(h_q, h_a)` so semantically matched pairs cluster closely while mismatched pairs stay separated.

- **Cohort negative sampling:** Random artificial negatives can accidentally pair semantically related queries and ads. Instead, DSM builds natural positive and implicit negative sets directly from impression cohorts served to real users: clicked ads form positives, while displayed-but-unclicked ads plus cross-query unshown pairings inside the cohort supply realistic negatives.

- **Joint objective (`L(W) = P(W) + Q(W)`):** Top-level interaction, ReLU, max-pooling, and fully connected layers minimize binary cross-entropy logistic loss `P(W)` for calibrated click probability prediction alongside the intermediate matching loss `Q(W)`.

## Empirical Results & Normalization Robustness

Evaluated across roughly 1 billion Yahoo! sponsored search query-ad impressions against four baselines (Linear Model over embeddings, Very Deep CNN / VDCNN, DeepMatch, and MatchTensor), DSM led across every offline ranking and calibration metric:

- **CTR discrimination and calibration:** DSM achieved **0.775 AUC** (vs. 0.755 for DeepMatch, 0.745 for MatchTensor, 0.744 for VDCNN, and 0.711 for Linear Model), **0.742 Accuracy**, and the cleanest calibration **Bias of 0.991** (where 1.000 represents zero over- or under-prediction bias).

- **Query-to-ad relevance matching:** On ranking metrics (`NDCG@K` and `Precision@K`), DSM consistently outperformed BM25, MatchTensor, DeepMatch, VDCNN, and 1,000-tree GBDT baselines across cutoffs.

- **Loss and layer normalization stability:** Testing four variants (vanilla `DSM`, loss-normalized `DSM_n`, batch-normalized `DSM_bn`, and combined `DSM_n,bn`) confirmed that the dual-loss lift held reliably across data scales, query frequencies, ad positions, and pretrained vs. task-learned embeddings.

## Original 2019 Reading-Group Slide Deck

Step through the 15 original slides from my December 2019 reading-group walkthrough of Gligorijevic et al. (2018), click any slide to zoom full-screen, or toggle the 16:9 contact sheet:

![Slide 1: Deeply Supervised Semantic Model for CTR Prediction in Sponsored Search title slide](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-4-50-59-pm-5ff2dd16.png)

![Slide 2: Joint learning of query-ad relevance matching and CTR prediction](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-4-51-43-pm-def0761c.png)

![Slide 3: Cold-start and semantic limitations of feature-engineered CTR models](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-4-52-19-pm-e1577186592437-0d6dcb9d.png)

![Slide 4: DSM architecture advantages and key contributions on 1B Yahoo query-ad samples](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-4-53-26-pm-f9f6296e.png)

![Slide 5: Related work across RNNs, attention, bi-RNNs, temporal CNNs, and deep supervision](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-4-53-51-pm-1fa65a4d.png)

![Slide 6: Full DSM neural block diagram showing dual bi-LSTM towers and classification head](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-4-54-58-pm-902b93c4.png)

![Slide 7: Joint logistic loss P(W) and matching loss Q(W) formulation](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-4-55-22-pm-25fe8466.png)

![Slide 8: Cohort negative sampling graph from user query-ad impression sessions](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-4-56-03-pm-b8d5fd5f.png)

![Slide 9: Baseline models including Linear Model, VDCNN, DeepMatch, and MatchTensor](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-4-56-33-pm-7a00af8e.png)

![Slide 10: Experimental results section divider](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-4-56-56-pm-a593e9a2.png)

![Slide 11: Benchmark table comparing DSM against MT, DM, VDCNN, and LM on AUC, Bias, and Accuracy](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-4-57-18-pm-527263f0.png)

![Slide 12: NDCG@K and Precision@K curves for query-to-ad matching](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-4-58-12-pm-fd746347.png)

![Slide 13: Robustness ablation across vanilla, loss-normalized, and batch-normalized DSM variants](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-4-58-37-pm-ff42cfce.png)

![Slide 14: Key observations confirming dual-loss gains across scales and ad positions](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-4-59-03-pm-b399fa2d.png)

![Slide 15: Closing thank-you slide](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-4-59-42-pm-5d5e2c92.png)

Hope this technical breakdown helps anyone studying semantic matching in ads ranking! Read [Part 1 (Bing GBDT + DNN)](https://jigyasa-grover.github.io/research-reading-approaches-to-click-through-rate-estimation-1-x/) or continue to [Part 3: Alibaba's Deep Interest Evolution Network (DIEN)](https://jigyasa-grover.github.io/research-reading-approaches-to-click-through-rate-estimation-3-x/) 👋🏻
{% endraw %}
