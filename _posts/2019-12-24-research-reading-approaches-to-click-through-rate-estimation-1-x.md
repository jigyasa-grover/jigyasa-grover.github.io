---
layout: post
type: blog
title: "Research Reading: Approaches to click-through rate estimation (1/x) 🤓"
date: "2019-12-24T08:44:57+00:00"
last_modified_at: 2026-12-24
description: "As a Machine Learning Engineer, I got to read/present a couple of research papers pertaining to my domain at work this year so I thought why not share…"
original_url: "https://jigyasagrover.wordpress.com/2019/12/24/research-reading-approaches-to-click-through-rate-estimation-1-x/"
og_image: "/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-1-49-01-pm-e1577176734426-3e41577c.png"
redirect_from:
  - /ctr-estimation-bing-gbdt-dnn/
archival: false
---

<p>As a Machine Learning Engineer, I got to read and present a couple of research papers pertaining to my domain at work this year, so I thought why not share them here on my blog as well 💁🏻‍♀️</p>
<p>In this first part of the series, I dissect click-through rate (CTR) estimation through <a href="https://www.microsoft.com/en-us/research/wp-content/uploads/2017/04/main-1.pdf">Model Ensemble for Click Prediction in Bing Search Ads</a> by <em>Microsoft Bing</em> and <em>Microsoft Research</em> (WWW 2017).</p>

<blockquote class="ed-lead-thesis"><p>In Microsoft Bing's sponsored search ranking pipeline (<code>bid × pClick</code>), combining a parametric neural network with non-parametric Gradient Boosted Decision Trees via residual boosting (<code>NN+GBDT</code>) outperforms standalone models, Facebook-style leaf cascading (<code>GBDT2LR</code>), and score averaging, lifting Position <code>ML1</code> AUC by +0.40% and Relative Information Gain (RIG) by +2.81%.</p></blockquote>

<aside class="ed-revisit"><p><em>Revisiting this in December 2026:</em> Combining smooth dense representations with non-linear feature interactions, and watching calibration through Relative Information Gain (RIG) next to AUC, remains everyday ranking discipline. Most hyperscale search and feed stacks have since moved past shallow 30-unit MLPs and offline tree cascades to end-to-end multi-task interaction networks (DCNv2, DLRM, and sequence transformers), though residual boosted trees still punch above their weight in tabular and cold-start verticals.</p></aside>

<p>According to <a href="https://support.google.com/google-ads/answer/2615875?hl=en">Google Ads Help</a>, <em><strong>CTR is a ratio showing how often people who see your ad end up clicking it</strong>. It can be used to gauge how well your keywords and ads are performing.</em></p>
<blockquote><p>By definition: CTR is the number of clicks that your ad receives divided by the number of times your ad is shown: CTR = clicks ÷ impressions. For example, if you had 5 clicks and 100 impressions, then your CTR would be 5%. Each of your ads and keywords have their own CTRs that you can see listed in your account. A high CTR is a good indication that users find your ads helpful and relevant. CTR also contributes to your keyword&#8217;s expected CTR, which is a component of Ad Rank. Note that a good CTR is relative to what you&#8217;re advertising and on which networks.</p>
<p>Reference: <a href="https://support.google.com/google-ads/answer/2615875?hl=en">Google Ads Help</a></p></blockquote>

{% include figure-svg.html file="ctr-bing-gbdt-dnn.svg" title="Microsoft Bing Search Ads: NN+GBDT Residual Boosting & Benchmarks" alt="Architecture and offline benchmark table for Microsoft Bing's NN+GBDT residual boosting CTR ensemble (Ling et al., WWW 2017), showing NN+GBDT achieving +0.40% AUC and +2.81% Relative Information Gain at Position ML1 over the baseline neural network." caption="Winning residual boosting architecture (NN+GBDT) and offline benchmark summary from Ling et al. (Microsoft Bing, WWW 2017). Initializing GBDT with the DNN's base logit score delivers the strongest Position ML1 AUC (+0.40%) and Relative Information Gain (+2.81%), outperforming standalone GBDT, GBDT2LR leaf cascading, and score averaging." %}

<h2>Feature Architecture &amp; Baseline Model</h2>
<p>Bing ranks search ads by expected revenue (<code>bid × pClick</code>), formulating click prediction as a supervised binary classification problem over three distinct feature groups:</p>
<ul>
<li><strong>One-hot sparse features:</strong> Extremely high-dimensional categorical identifiers (queries, keywords, ad IDs) that constrain model size, training throughput, and online serving latency.</li>
<li><strong>Dense statistic features:</strong> Counting statistics, semantic similarity signals, and intermediate Logistic Regression (LR) prediction scores already trained on the sparse one-hot features.</li>
<li><strong>Position features:</strong> Explicit ad-slot position bias terms (evaluated with default top-slot position <code>ML1</code> vs. <code>ALL</code> positions) kept independent of historical counting features.</li>
</ul>
<p>Because jointly fitting one massive linear model over millions of sparse indicators alongside a handful of dense statistics degrades calibration, Bing's production baseline feeds sparse-feature LR scores, dense statistic features, and position bias into a compact single-hidden-layer neural network (30 hidden units). Simply adding deeper layers or wider hidden units produced offline gains that failed to translate reliably online while inflating serving cost.</p>

<h2>Cascading vs. Residual Boosting Ensembles</h2>
<p>Rather than bagging homogeneous models (which gave marginal lift once neural network complexity was regularized) or attempting joint co-training between differentiable neural nets and non-differentiable trees, the paper compares two practical ways to combine parametric models (LR, DNN) with non-parametric Gradient Boosted Decision Trees (GBDT):</p>
<ul>
<li><strong>Cascading (<code>GBDT2LR</code>, <code>LR2GBDT</code>, <code>GBDT2NN</code>, <code>NN2GBDT</code>):</strong> One model's output becomes an input feature for the downstream model. For example, Facebook-style <code>GBDT2LR</code> treats each tree's leaf index as a one-hot categorical feature for Logistic Regression, while <code>NN2GBDT</code> feeds the neural network's predicted probability as a dense input feature to GBDT.</li>
<li><strong>Residual Boosting (<code>LR+GBDT</code>, <code>NN+GBDT</code>) &amp; Averaging (<code>GBDT+DNN</code>):</strong> Instead of feeding probabilities as an extra feature, <code>NN+GBDT</code> initializes GBDT directly with the neural network's base logit score so every subsequent decision tree explicitly fits the residual error between the DNN prediction and the observed click label.</li>
</ul>

<h2>Evaluation Metrics &amp; Empirical Takeaways</h2>
<p>The authors evaluate every variant with two complementary metrics: <strong>Area Under the ROC Curve (AUC)</strong> to measure pairwise rank ordering, and <strong>Relative Information Gain (RIG)</strong> (<code>LL_predict / LL_empirical - 1</code>) to measure probability calibration independently of average empirical CTR. Four core conclusions stand out across the 12 tested configurations:</p>
<ul>
<li><strong>Standalone GBDT beats standalone LR and NN</strong> on dense + LR-score features (<code>+0.14%</code> AUC / <code>+0.36%</code> RIG at <code>ML1</code>), while Logistic Regression consistently trails neural networks (<code>-1.97%</code> AUC / <code>-16.14%</code> RIG).</li>
<li><strong>Heterogeneous ensembles outperform homogeneous ones:</strong> Combining parametric (DNN) and non-parametric (GBDT) learners consistently yields stronger lift than widening a single model family.</li>
<li><strong>Residual boosting beats cascading:</strong> <code>NN+GBDT</code> reaches <code>+0.40%</code> AUC and <code>+2.81%</code> RIG at <code>ML1</code>, decisively beating <code>NN2GBDT</code> cascading (<code>+0.25%</code> AUC / <code>+0.15%</code> RIG) and Facebook-style <code>GBDT2LR</code> (<code>+0.06%</code> AUC / <code>-0.17%</code> RIG, where position bias plays a smaller role in feed ads than in sponsored search).</li>
<li><strong>Score averaging (<code>GBDT+DNN</code>) remains competitive on <code>ALL</code> positions</strong> (<code>+0.15%</code> AUC / <code>+1.52%</code> RIG), making simple logit averaging a strong low-complexity fallback when sequential residual training is inconvenient.</li>
</ul>

<h2>Original 2019 Reading-Group Slide Deck</h2>
<p>Step through the 15 original slides from my December 2019 reading-group walkthrough of Ling et al. (WWW 2017), click any slide to zoom full-screen, or toggle the 16:9 contact sheet:</p>

<div class="ed-deck" data-deck-title="Bing Search Ads: Model Ensembles (WWW 2017)">
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-1-49-01-pm-e1577176734426-3e41577c.png" alt="Slide 1: Model Ensemble for Click Prediction in Bing Search Ads title slide" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-1-51-38-pm-dbc39dd2.png" alt="Slide 2: CTR prediction as supervised classification in sponsored search" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-1-53-28-pm-c12c633c.png" alt="Slide 3: Industry CTR ensemble comparison across Google, Facebook, Yandex, and Bing" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-1-54-33-pm-3b099a0c.png" alt="Slide 4: Bing ads system overview and sparse, statistic, and position feature groups" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-1-55-20-pm-6fa65525.png" alt="Slide 5: Baseline single-hidden-layer neural network architecture" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-1-55-51-pm-de6c99c6.png" alt="Slide 6: Baseline neural network scaling trade-offs and LR sparse score inputs" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-1-56-48-pm-03eceaed.png" alt="Slide 7: Ensemble approaches covering bagging, boosting, stacking, and cascading" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-1-57-23-pm-b1236dce.png" alt="Slide 8: Five ensemble design principles for parametric and non-parametric models" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-1-57-55-pm-55524b5f.png" alt="Slide 9: Cascading ensemble variants GBDT2LR, LR2GBDT, GBDT2NN, and NN2GBDT" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-1-58-32-pm-a46aaf36.png" alt="Slide 10: Boosting and averaging variants LR+GBDT, GBDT+DNN, and DNN+GBDT" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-1-59-07-pm-cd5f8c9f.png" alt="Slide 11: AUC and Relative Information Gain (RIG) metric formulas" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-2-00-19-pm-8f14e483.png" alt="Slide 12: Winner reveal slide for Bing CTR ensembles" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-2-01-08-pm-c247bea1.png" alt="Slide 13: Winning DNN+GBDT residual boosting architecture diagram" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-2-01-42-pm-9064e57d.png" alt="Slide 14: Complete comparison table of 12 Bing ensemble models on ML1 and ALL positions" loading="lazy" />
<img src="/assets/images/wp-archive/2019/screen-shot-2019-12-24-at-2-02-12-pm-b0eb6936.png" alt="Slide 15: Summary observations comparing GBDT, LR, NN, cascading, and boosting" loading="lazy" />
</div>

<p>This reading gave me sharp intuition for how cascading and residual boosting combine parametric neural nets with non-parametric decision trees to improve ranking accuracy and calibration. Continue the series with <a href="/research-reading-approaches-to-click-through-rate-estimation-2-x/">Part 2: Yahoo! Research's Deeply Supervised Semantic Model (DSM)</a> and <a href="/research-reading-approaches-to-click-through-rate-estimation-3-x/">Part 3: Alibaba's Deep Interest Evolution Network (DIEN)</a> 👋🏻</p>
