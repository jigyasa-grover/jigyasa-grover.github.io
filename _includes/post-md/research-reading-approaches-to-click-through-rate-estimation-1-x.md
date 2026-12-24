{% raw %}
As a Machine Learning Engineer, I got to read and present a couple of research papers pertaining to my domain at work this year, so I thought why not share them here on my blog as well 💁🏻‍♀️

In this first part of the series, I dissect click-through rate (CTR) estimation through [Model Ensemble for Click Prediction in Bing Search Ads](https://www.microsoft.com/en-us/research/wp-content/uploads/2017/04/main-1.pdf) by *Microsoft Bing* and *Microsoft Research* (WWW 2017).

>
> In Microsoft Bing's sponsored search ranking pipeline (`bid × pClick`), combining a parametric neural network with non-parametric Gradient Boosted Decision Trees via residual boosting (`NN+GBDT`) outperforms standalone models, Facebook-style leaf cascading (`GBDT2LR`), and score averaging, lifting Position `ML1` AUC by +0.40% and Relative Information Gain (RIG) by +2.81%.

*Revisiting this in December 2026:* Combining smooth dense representations with non-linear feature interactions, and watching calibration through Relative Information Gain (RIG) next to AUC, remains everyday ranking discipline. Most hyperscale search and feed stacks have since moved past shallow 30-unit MLPs and offline tree cascades to end-to-end multi-task interaction networks (DCNv2, DLRM, and sequence transformers), though residual boosted trees still punch above their weight in tabular and cold-start verticals.

According to [Google Ads Help](https://support.google.com/google-ads/answer/2615875?hl=en), ***CTR is a ratio showing how often people who see your ad end up clicking it**. It can be used to gauge how well your keywords and ads are performing.*

>
> By definition: CTR is the number of clicks that your ad receives divided by the number of times your ad is shown: CTR = clicks ÷ impressions. For example, if you had 5 clicks and 100 impressions, then your CTR would be 5%. Each of your ads and keywords have their own CTRs that you can see listed in your account. A high CTR is a good indication that users find your ads helpful and relevant. CTR also contributes to your keyword’s expected CTR, which is a component of Ad Rank. Note that a good CTR is relative to what you’re advertising and on which networks.

> Reference: [Google Ads Help](https://support.google.com/google-ads/answer/2615875?hl=en)

![Architecture and offline benchmark table for Microsoft Bing's NN+GBDT residual boosting CTR ensemble (Ling et al., WWW 2017), showing NN+GBDT achieving +0.40% AUC and +2.81% Relative Information Gain at Position ML1 over the baseline neural network.](https://jigyasa-grover.github.io/assets/images/opt/ctr-bing-gbdt-dnn.svg)

*Winning residual boosting architecture (NN+GBDT) and offline benchmark summary from Ling et al. (Microsoft Bing, WWW 2017). Initializing GBDT with the DNN's base logit score delivers the strongest Position ML1 AUC (+0.40%) and Relative Information Gain (+2.81%), outperforming standalone GBDT, GBDT2LR leaf cascading, and score averaging.*

## Feature Architecture & Baseline Model

Bing ranks search ads by expected revenue (`bid × pClick`), formulating click prediction as a supervised binary classification problem over three distinct feature groups:

- **One-hot sparse features:** Extremely high-dimensional categorical identifiers (queries, keywords, ad IDs) that constrain model size, training throughput, and online serving latency.

- **Dense statistic features:** Counting statistics, semantic similarity signals, and intermediate Logistic Regression (LR) prediction scores already trained on the sparse one-hot features.

- **Position features:** Explicit ad-slot position bias terms (evaluated with default top-slot position `ML1` vs. `ALL` positions) kept independent of historical counting features.

Because jointly fitting one massive linear model over millions of sparse indicators alongside a handful of dense statistics degrades calibration, Bing's production baseline feeds sparse-feature LR scores, dense statistic features, and position bias into a compact single-hidden-layer neural network (30 hidden units). Simply adding deeper layers or wider hidden units produced offline gains that failed to translate reliably online while inflating serving cost.

## Cascading vs. Residual Boosting Ensembles

Rather than bagging homogeneous models (which gave marginal lift once neural network complexity was regularized) or attempting joint co-training between differentiable neural nets and non-differentiable trees, the paper compares two practical ways to combine parametric models (LR, DNN) with non-parametric Gradient Boosted Decision Trees (GBDT):

- **Cascading (`GBDT2LR`, `LR2GBDT`, `GBDT2NN`, `NN2GBDT`):** One model's output becomes an input feature for the downstream model. For example, Facebook-style `GBDT2LR` treats each tree's leaf index as a one-hot categorical feature for Logistic Regression, while `NN2GBDT` feeds the neural network's predicted probability as a dense input feature to GBDT.

- **Residual Boosting (`LR+GBDT`, `NN+GBDT`) & Averaging (`GBDT+DNN`):** Instead of feeding probabilities as an extra feature, `NN+GBDT` initializes GBDT directly with the neural network's base logit score so every subsequent decision tree explicitly fits the residual error between the DNN prediction and the observed click label.

## Evaluation Metrics & Empirical Takeaways

The authors evaluate every variant with two complementary metrics: **Area Under the ROC Curve (AUC)** to measure pairwise rank ordering, and **Relative Information Gain (RIG)** (`LL_predict / LL_empirical - 1`) to measure probability calibration independently of average empirical CTR. Four core conclusions stand out across the 12 tested configurations:

- **Standalone GBDT beats standalone LR and NN** on dense + LR-score features (`+0.14%` AUC / `+0.36%` RIG at `ML1`), while Logistic Regression consistently trails neural networks (`-1.97%` AUC / `-16.14%` RIG).

- **Heterogeneous ensembles outperform homogeneous ones:** Combining parametric (DNN) and non-parametric (GBDT) learners consistently yields stronger lift than widening a single model family.

- **Residual boosting beats cascading:** `NN+GBDT` reaches `+0.40%` AUC and `+2.81%` RIG at `ML1`, decisively beating `NN2GBDT` cascading (`+0.25%` AUC / `+0.15%` RIG) and Facebook-style `GBDT2LR` (`+0.06%` AUC / `-0.17%` RIG, where position bias plays a smaller role in feed ads than in sponsored search).

- **Score averaging (`GBDT+DNN`) remains competitive on `ALL` positions** (`+0.15%` AUC / `+1.52%` RIG), making simple logit averaging a strong low-complexity fallback when sequential residual training is inconvenient.

## Original 2019 Reading-Group Slide Deck

Step through the 15 original slides from my December 2019 reading-group walkthrough of Ling et al. (WWW 2017), click any slide to zoom full-screen, or toggle the 16:9 contact sheet:

![Slide 1: Model Ensemble for Click Prediction in Bing Search Ads title slide](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-1-49-01-pm-e1577176734426-3e41577c.png)

![Slide 2: CTR prediction as supervised classification in sponsored search](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-1-51-38-pm-dbc39dd2.png)

![Slide 3: Industry CTR ensemble comparison across Google, Facebook, Yandex, and Bing](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-1-53-28-pm-c12c633c.png)

![Slide 4: Bing ads system overview and sparse, statistic, and position feature groups](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-1-54-33-pm-3b099a0c.png)

![Slide 5: Baseline single-hidden-layer neural network architecture](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-1-55-20-pm-6fa65525.png)

![Slide 6: Baseline neural network scaling trade-offs and LR sparse score inputs](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-1-55-51-pm-de6c99c6.png)

![Slide 7: Ensemble approaches covering bagging, boosting, stacking, and cascading](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-1-56-48-pm-03eceaed.png)

![Slide 8: Five ensemble design principles for parametric and non-parametric models](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-1-57-23-pm-b1236dce.png)

![Slide 9: Cascading ensemble variants GBDT2LR, LR2GBDT, GBDT2NN, and NN2GBDT](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-1-57-55-pm-55524b5f.png)

![Slide 10: Boosting and averaging variants LR+GBDT, GBDT+DNN, and DNN+GBDT](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-1-58-32-pm-a46aaf36.png)

![Slide 11: AUC and Relative Information Gain (RIG) metric formulas](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-1-59-07-pm-cd5f8c9f.png)

![Slide 12: Winner reveal slide for Bing CTR ensembles](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-2-00-19-pm-8f14e483.png)

![Slide 13: Winning DNN+GBDT residual boosting architecture diagram](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-2-01-08-pm-c247bea1.png)

![Slide 14: Complete comparison table of 12 Bing ensemble models on ML1 and ALL positions](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-2-01-42-pm-9064e57d.png)

![Slide 15: Summary observations comparing GBDT, LR, NN, cascading, and boosting](https://jigyasa-grover.github.io/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-2-02-12-pm-b0eb6936.png)

This reading gave me sharp intuition for how cascading and residual boosting combine parametric neural nets with non-parametric decision trees to improve ranking accuracy and calibration. Continue the series with [Part 2: Yahoo! Research's Deeply Supervised Semantic Model (DSM)](https://jigyasa-grover.github.io/research-reading-approaches-to-click-through-rate-estimation-2-x/) and [Part 3: Alibaba's Deep Interest Evolution Network (DIEN)](https://jigyasa-grover.github.io/research-reading-approaches-to-click-through-rate-estimation-3-x/) 👋🏻
{% endraw %}
