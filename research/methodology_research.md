# Spam Email Classification — Methodology Notes

This document is included from the original college project. It summarizes the approaches and evaluation concepts considered during the project. Performance ranges below are background estimates from the original notes, not measured results from this repository.

## 1. Approaches discussed

### BERT
- Context-aware text representations and bidirectional processing.
- Can capture semantic meaning.
- Has higher computational and training requirements.

### Bi-LSTM
- Reads sequences in forward and backward directions.
- Can learn contextual and sequential patterns.
- Requires more training resources than classical models.

### Support Vector Machine
- Works well with high-dimensional text features.
- Uses a separating decision boundary.
- Often a strong baseline for TF-IDF text classification.

## 2. Classical machine-learning models

| Algorithm | General strengths | Typical use |
|---|---|---|
| Naive Bayes | Simple, fast baseline | Smaller text datasets |
| SVM | Strong in high-dimensional feature spaces | TF-IDF classification |
| Logistic Regression | Probabilistic output and interpretable coefficients | Baseline classification |
| Random Forest | Ensemble model and feature importance | General classification |

These are general observations, not a substitute for evaluating models on a consistent held-out test set.

## 3. Feature representation

### TF-IDF
- Represents terms using term frequency and inverse document frequency.
- Works well with classical text classifiers.
- Produces sparse vectors and does not directly preserve word order.

### Word2Vec
- Learns dense word vectors.
- Can represent semantic similarity.
- Static word vectors do not change according to sentence context.

### BERT embeddings
- Produce context-aware representations.
- Can capture more complex language relationships.
- Require more compute and memory.

## 4. Text preprocessing topics
1. Clean text and normalize case.
2. Handle HTML, URLs, email addresses, and whitespace.
3. Tokenize text into words or tokens.
4. Evaluate stop-word removal.
5. Consider stemming or lemmatization.
6. Check class balance and consider stratified sampling.
7. Consider additional features such as email length, punctuation, uppercase ratio, and URL presence.

## 5. Evaluation metrics
- **Accuracy:** Overall fraction of correct predictions.
- **Precision:** Of messages predicted as spam, how many are actually spam.
- **Recall:** Of actual spam messages, how many are detected.
- **F1-score:** Harmonic mean of precision and recall.
- **Confusion matrix:** Shows true positives, true negatives, false positives, and false negatives.

Use a consistent train/test split and, where appropriate, stratified cross-validation when comparing models.

## 6. Challenges and possible responses

| Challenge | Possible response |
|---|---|
| Class imbalance | Stratified sampling, class weights, or resampling |
| High dimensionality | Feature selection or dimensionality reduction |
| Overfitting | Cross-validation, regularization, and dropout for neural networks |
| Computational cost | Begin with classical models and add deep learning when resources allow |
| Evolving spam patterns | Re-evaluate models on newer, representative data |

## 7. Project workflow suggested in the original notes
1. Establish classical TF-IDF baselines.
2. Tune model parameters and compare metrics.
3. Explore sequence models such as LSTM and Bi-LSTM.
4. Document results, visualizations, and error analysis.

## Important
The original notes mention broad expected performance ranges for algorithms. Those ranges are not results obtained by this project. Report only metrics reproduced by running the project's training notebook and evaluating on its test split.
