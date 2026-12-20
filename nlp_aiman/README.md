# Aiman's NLP Project Workspace

This folder is reserved for Aiman Fatima's contribution to the Roman Urdu Sentiment Analysis project.

## Scope
- Download and inspect the UCI Roman Urdu Data Set (id 458).
- Verify labels, class counts, missing values, and duplicates.
- Prepare original and spelling-normalized text versions.
- Build TF-IDF features.
- Train Logistic Regression and Linear SVM.
- Evaluate using accuracy, precision, recall, macro-F1, confusion matrices, and five-fold cross-validation for classical models.

## Expected files
- `01_data_preprocessing.ipynb`
- `02_tfidf_logistic_regression.ipynb`
- `03_linear_svm.ipynb`
- `requirements.txt`
- `results/classical_model_comparison.csv`

## Dataset integrity
Do not invent dataset records, class counts, evaluation metrics, or results. Record the exact dataset version/download date and report counts only after inspecting the downloaded UCI file. Remove exact duplicate comments before the shared stratified train/test split. Preserve negation terms such as `nahi` and `nahin`.

## Note
This is a workspace guide only. It does not claim that models have been trained or evaluated.