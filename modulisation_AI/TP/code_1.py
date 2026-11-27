# Imports nécessaires
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import make_classification, make_regression
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression, LinearRegression
from sklearn.metrics import (
    confusion_matrix, accuracy_score, precision_score, 
    recall_score, f1_score, roc_curve, roc_auc_score,
    mean_squared_error, mean_absolute_error, r2_score
)
from sklearn.preprocessing import PolynomialFeatures

# # Configuration
# np.random.seed(42)
# plt.style.use('seaborn-v0_8')

# print("Imports réussis ✓")

# # Vraies valeurs et prédictions du modèle
# y_true = np.array([1, 0, 1, 1, 0, 1, 0, 0, 1, 0, 1, 1, 0, 1, 0])
# y_pred = np.array([1, 0, 1, 0, 0, 1, 1, 0, 1, 0, 1, 1, 0, 0, 0])

# print("Nombre de prédictions :", len(y_true))
# print("Vraies valeurs :", y_true)
# print("Prédictions    :", y_pred)

# # ✅ Calculer la matrice de confusion
# cm = confusion_matrix(y_true, y_pred)

# # ✅ Extraire TP, TN, FP, FN
# TN = cm[0, 0]
# FP = cm[0, 1]
# FN = cm[1, 0]
# TP = cm[1, 1]

# print("Matrice de Confusion :")
# print(cm)
# print(f"\nVrais Négatifs (TN) : {TN}")
# print(f"Faux Positifs (FP)   : {FP}")
# print(f"Faux Négatifs (FN)   : {FN}")
# print(f"Vrais Positifs (TP)  : {TP}")

# # ✅ Visualiser avec seaborn
# plt.figure(figsize=(6, 5))
# sns.heatmap(cm, annot=True, fmt='d', cmap='Blues')
# plt.xlabel('Prédit')
# plt.ylabel('Réel')
# plt.title('Matrice de Confusion')
# plt.show()

# # ✅ Calculs manuels
# total = TP + TN + FP + FN
# accuracy_manual = (TP + TN) / total
# precision_manual = TP / (TP + FP)
# recall_manual = TP / (TP + FN)
# f1_manual = 2 * (precision_manual * recall_manual) / (precision_manual + recall_manual)

# print("=== CALCULS MANUELS ===")
# print(f"Accuracy  : {accuracy_manual:.4f}")
# print(f"Precision : {precision_manual:.4f}")
# print(f"Recall    : {recall_manual:.4f}")
# print(f"F1-Score  : {f1_manual:.4f}")

# # ✅ Vérification avec sklearn
# accuracy_sklearn = accuracy_score(y_true, y_pred)
# precision_sklearn = precision_score(y_true, y_pred)
# recall_sklearn = recall_score(y_true, y_pred)
# f1_sklearn = f1_score(y_true, y_pred)

# print("\n=== VÉRIFICATION SKLEARN ===")
# print(f"Accuracy  : {accuracy_sklearn:.4f}")
# print(f"Precision : {precision_sklearn:.4f}")
# print(f"Recall    : {recall_sklearn:.4f}")
# print(f"F1-Score  : {f1_sklearn:.4f}")

print("############# exircice 2 ################# ")

# Génération de données
np.random.seed(42)
X, y = make_classification(n_samples=200, n_features=5, n_informative=3, 
                           n_redundant=0, random_state=42)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# Entraînement d'un modèle
model = LogisticRegression(random_state=42)
model.fit(X_train, y_train)

# Prédictions
y_pred = model.predict(X_test)
y_proba = model.predict_proba(X_test)[:, 1]  # Probabilités pour la classe 1

print(f"Données d'entraînement : {X_train.shape[0]} exemples")
print(f"Données de test : {X_test.shape[0]} exemples")
print(f"\nExemple de probabilités prédites : {y_proba[:5]}")

# ✅ Calculer FPR, TPR et seuils
fpr, tpr, thresholds = roc_curve(y_test, y_proba)

# ✅ Calculer l'AUC
auc = roc_auc_score(y_test, y_proba)

print(f"AUC Score : {auc:.4f}")

# ✅ Tracer la courbe ROC
plt.figure(figsize=(8, 6))
plt.plot(fpr, tpr, linewidth=2, label=f'ROC curve (AUC = {auc:.3f})')
plt.plot([0, 1], [0, 1], 'k--', linewidth=2, label='Random classifier')
plt.xlabel('False Positive Rate')
plt.ylabel('True Positive Rate')
plt.title('Courbe ROC')
plt.legend()
plt.grid(alpha=0.3)
plt.show()

# ✅ Trouver le seuil optimal (maximise TPR - FPR)
optimal_idx = np.argmax(tpr - fpr)
optimal_threshold = thresholds[optimal_idx]
optimal_fpr = fpr[optimal_idx]
optimal_tpr = tpr[optimal_idx]

print(f"Seuil optimal : {optimal_threshold:.4f}")
print(f"FPR au seuil optimal : {optimal_fpr:.4f}")
print(f"TPR au seuil optimal : {optimal_tpr:.4f}")

# ✅ Comparer avec le seuil par défaut (0.5)
y_pred_default = (y_proba >= 0.5).astype(int)
y_pred_optimal = (y_proba >= optimal_threshold).astype(int)

print(f"\nAccuracy avec seuil 0.5 : {accuracy_score(y_test, y_pred_default):.4f}")
print(f"Accuracy avec seuil optimal : {accuracy_score(y_test, y_pred_optimal):.4f}")
