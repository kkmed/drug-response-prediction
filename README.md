# PrecisionRx — Drug Sensitivity Predictor

> **DISCLAIMER:** This project uses an experimental approach towards the classic drug
> sensitivity prediction problem. Instead of using regression this project uses classification
> to solve this problem. Though regression is commonly used for this problem, this project
> explores whether classification can provide clinically meaningful results by categorizing
> drug response into interpretable classes.

---

## Problem Statement

Cancer treatment is rarely straightforward. When oncologists prescribe drugs to cancer
patients, they rely on a combination of clinical judgment, pathology reports, and often
trial and error. A major challenge in oncology is predicting how a patient's cancer will
respond to a specific drug before treatment begins — knowing whether a cancer is Sensitive,
Intermediate, or Resistant to a drug can be the difference between an effective treatment
and an ineffective one that costs the patient precious time.

This project addresses that challenge by building a machine learning classifier that predicts
drug response from genomic and clinical features of cancer cell lines, using real-world data
from the Genomics of Drug Sensitivity in Cancer (GDSC) dataset.

---

## Dataset

The Genomics of Drug Sensitivity in Cancer (GDSC) dataset is a widely used resource in
cancer research and therapeutic biomarker discovery. It combines drug response data with
genomic profiles of cancer cell lines, enabling researchers to investigate the relationship
between genetic features and drug sensitivity. From the available GDSC datasets I used the
merged GDSC_DATASET CSV file which contains 19 columns and over 100,000 samples with
information about cell line features such as tissue type, cancer type, drug pathways, and
drug response measurements.

---

## Approach

### Data Preprocessing

Since this problem is framed as a classification task, the continuous target variable
LN_IC50 was converted into three balanced classes using quantile-based binning. The 33rd
and 67th percentiles of LN_IC50 were calculated and used as thresholds to create a new
feature called Response with a near-perfect 33-33-33 class distribution across Sensitive,
Intermediate, and Resistant labels.

The following features were removed during preprocessing:

- **LN_IC50, AUC, Z_SCORE** — removed to prevent data leakage since they directly encode
  drug response information
- **TCGA_DESC and GDSC Tissue Descriptor 2** — removed as they were redundant with the
  Cancer Type feature
- **COSMIC_ID, DRUG_ID, CELL_LINE_NAME, DRUG_NAME** — removed as they are identifier
  columns that would cause the model to memorize associations rather than learn
  generalizable biological patterns

Remaining categorical features were one-hot encoded. Feature scaling was not applied since
the dataset after one-hot encoding consists almost entirely of binary values (0s and 1s),
making normalization unnecessary. The dataset was split using a stratified train-test split
to preserve class balance across both sets.

### Model Selection

Three models were compared: Logistic Regression, Random Forest, and XGBoost. Each model
was tuned using hyperparameter search and evaluated using accuracy, precision, recall, F1
score, confusion matrices, Precision-Recall curves, and ROC-AUC curves. Cross-validation
was performed using stratified 5-fold CV on the training set to verify generalization.

Logistic Regression was selected as the final model for the following reasons:

- It outperformed both Random Forest and XGBoost on test F1 score (0.67) and showed zero
  gap between training and test performance, indicating strong generalization
- The feature-target relationships in the GDSC dataset are largely linear in nature —
  genomic features such as mutation status and pathway activity have approximately additive
  effects on drug sensitivity, which Logistic Regression captures effectively
- Logistic Regression is well suited to high dimensional sparse feature spaces produced by
  one-hot encoding, which is characteristic of this dataset
- Random Forest showed a small training-test gap and did not outperform Logistic Regression
  on unseen data despite higher training metrics. XGBoost, designed for complex nonlinear
  interactions, did not find additional signal beyond what the linear model captured,
  confirming that the dataset does not have strongly nonlinear structure

---

## Results

### Model Comparison (Test Data)

| Metric    | Logistic Regression | Random Forest | XGBoost |
|-----------|-------------------|---------------|---------|
| Accuracy  | 0.67              | 0.65          | 0.63    |
| Precision | 0.67              | 0.67          | 0.68    |
| Recall    | 0.67              | 0.65          | 0.63    |
| F1 Score  | 0.67              | 0.65          | 0.64    |

### Per-Class F1 Score — Logistic Regression (Test Data)

| Class        | Precision | Recall | F1 Score |
|--------------|-----------|--------|----------|
| Sensitive    | 0.76      | 0.72   | 0.74     |
| Intermediate | 0.55      | 0.60   | 0.57     |
| Resistant    | 0.71      | 0.69   | 0.70     |

> The Intermediate class consistently showed lower performance across all three models.
> This is expected — the biological boundary between Intermediate and the other two classes
> is inherently ambiguous, as drug response exists on a continuum and the Intermediate
> category represents genuinely uncertain territory between Sensitive and Resistant.

### Plots

### Confusion Matrix (Logistic Regression)

![alt text](images/image-1.png)


### ROC-AUC Curves (All 3 models)

Logistic Regression

![alt text](images/image-2.png)

![alt text](images/image-3.png)

![alt text](images/image-4.png)


Random Forest

![alt text](images/image-5.png)

![alt text](images/image-6.png)

![alt text](images/image-7.png)


XGBoost

![alt text](images/image-8.png)

![alt text](images/image-9.png)

![alt text](images/image-10.png)

### Precision - Recall Curves (All 3 models)

Logistic Regression

![alt text](images/image-11.png)

Random Forest

![alt text](images/image-12.png)

XGBoost

![alt text](images/image-13.png)


## How to Run

1. Install dependencies: pip install -r requirements.txt
2. Run the web application: python app.py