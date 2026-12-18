# Progressive Feature Reduction for Network Intrusion Detection

A MSc dissertation project examining whether smaller predictor sets preserve overall detection performance and detection of individual attack categories.

The study evaluates Logistic Regression, Random Forest and XGBoost separately on corrected CICIDS2017 and RT-IoT2022.

[View the experimental notebook](Progressive_Feature_Reduction_CICIDS2017_RT_IoT2022.ipynb)

## Research question

Can progressive feature reduction satisfy an overall performance tolerance while substantially weakening detection of particular attacks?

The contribution is a controlled comparison between selection based on overall binary macro-F1 and selection that additionally constrains attack-category recall.

Models classify traffic as benign or attack. Category-level recall measures whether records from each attack category are detected as attacks; this is not multiclass attack-type prediction.

## Datasets

| Dataset | Records | Source |
|---|---:|---|
| Corrected CICIDS2017 | 2,099,976 | DistriNet, CNS2022 release |
| RT-IoT2022 | 123,117 | UCI Machine Learning Repository |

- [Corrected CICIDS2017 and labelling guidance](https://intrusion-detection.distrinet-research.be/CNS2022/Dataset_Download.html)
- [RT-IoT2022 dataset](https://archive.ics.uci.edu/dataset/942/rt-iot2022)

CICIDS2017 attempted flows are assigned the modelling label BENIGN following the corrected dataset creators' recommendation for individual-flow analysis. Source labels and archives remain unchanged.

## Experimental design

- Group identical full predictor vectors before creating approximately 70% training, 15% validation and 15% test partitions.
- Fit predictor filtering, imputation, encoding and scaling using training data only.
- Use 82 retained original predictors for each primary full-feature reference.
- Construct model-specific rankings using absolute Logistic Regression coefficients, Random Forest impurity importance and XGBoost gain importance.
- Keep all encoded columns belonging to a selected original categorical predictor together.
- Evaluate budgets of 9, 17, 25, 33, 41, 50, 58, 66, 74 and 82 predictors.
- Keep selected model settings, partitions and the probability threshold of 0.5 fixed during the primary reduction experiments.

Training uses an unweighted baseline without resampling. Its limitations are documented; the study does not establish that this weighting policy is optimal.

## Feature-selection rules

**Overall:** validation binary macro-F1 loss must not exceed 0.001 relative to the corresponding full-feature reference.

**Combined:** satisfy the Overall rule and limit recall loss for every attack category to five percentage points.

Each rule selects the smallest passing tested budget. These descriptive tolerances do not establish statistical equivalence or identify a globally minimal feature subset.

## Primary validation selections

| Dataset | Model | Overall predictors | Combined predictors |
|---|---|---:|---:|
| CICIDS2017 | Logistic Regression | 58 | 82 |
| CICIDS2017 | Random Forest | 17 | 17 |
| CICIDS2017 | XGBoost | 9 | 9 |
| RT-IoT2022 | Logistic Regression | 74 | 74 |
| RT-IoT2022 | Random Forest | 33 | 33 |
| RT-IoT2022 | XGBoost | 25 | 25 |

For CICIDS2017 Logistic Regression, 58 predictors satisfy the overall tolerance, but Slowhttptest detections fall from 188 to 151 out of 261 validation records: 37 additional misses and a 14.18-percentage-point recall loss. The Combined rule therefore retains the full reference.

On the original test sets, five of the six distinct reduced configurations meet the macro-F1 tolerance. Only RT-IoT2022 Logistic Regression with 74 predictors and Random Forest with 33 meet both tolerances.

Small attack-category supports require cautious interpretation. Passing validation constraints does not guarantee preservation on test data.

## Additional methodological checks

The notebook includes:

- Overlap audits after preprocessing and feature reduction.
- Paired group-bootstrap intervals using 2,000 resamples.
- Thirty random-subset controls: five draws per dataset–model combination.
- An alternative development-split check for CICIDS2017 Logistic Regression.
- Thirty training-only ranking-stability fits using five group-aware subsets per model and dataset, with estimator seeds fixed.
- A retrospective chronological sensitivity analysis for CICIDS2017.

The chronological analysis trains on Monday–Wednesday and evaluates Thursday–Friday. Macro-F1 falls to approximately 0.651 for the full reference and 0.648 for the reduced model. Evaluated attack categories are absent from chronological training, so temporal and category-distribution effects cannot be isolated.

No chronological generalisation claim is made for RT-IoT2022 because the inspected table lacks verified absolute timestamps.

## Execution and reproducibility

The notebook was developed in Google Colab and executed in stages.

Start with the configuration cell and review the dataset and Google Drive paths. Checkpoint-recovery sections require compatible saved files from the original workflow. Dataset archives and runtime checkpoints are external dependencies.

The workflow uses Python, NumPy, pandas, SciPy, scikit-learn, XGBoost, joblib and Matplotlib. Recorded environment versions are available in the notebook's saved checkpoint-compatibility output.

Saved outputs document completed experiments. Subsequent source refactoring was checked for syntax and with targeted small-data tests. A complete end-to-end rerun after the latest refactoring has not yet been performed.

## Reproducibility and Notebook Versions

The repository contains two notebooks:

- **Dissertation_Charalampia_Kalyva.ipynb** – The original experimental notebook containing the recorded results presented in the dissertation.

- **Kalyva_Feature_Reduction_Reproduction.ipynb** – A revised notebook designed to reproduce the experiments directly from the source datasets without requiring pre-existing session files, personal Google Drive directories or external recovery scripts.

### Supporting Files

- **requirements.txt** – Python package dependencies and versions.
- **check_notebook.py** – Basic code and consistency checks.

### How to Reproduce the Experiments

1. Open Kalyva_Feature_Reduction_Reproduction.ipynb in Google Colab.
2. Start a fresh runtime with sufficient memory and storage.
3. Run all cells in sequential order.

The notebook automatically downloads and verifies both datasets, performs preprocessing, trains the models and evaluates their performance.

### Verification Status

The revised workflow was rerun in Google Colab. Following a runtime interruption, execution resumed from saved intermediate results. All six held-out model comparisons, chronological evaluation results and ranking stability summaries matched the original results.

A complete uninterrupted execution of the revised notebook remains unverified.

## Author

Charalampia Kalyva  
MSc dissertation project
