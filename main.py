from sklearn.linear_model import LogisticRegression
import numpy as np

# 1. Préparation du Dataset (X = indicateurs, y = État)
# [Température, Vibrations, Intensité, Heures]
X = np.array([
    [45, 1.1, 12, 100],
    [50, 1.5, 13, 500],
    [75, 4.8, 18, 1200],
    [82, 5.5, 20, 3000],
    [65, 3.2, 25, 4500]
])

# État : 0 pour Normal, 1 pour Panne/Surcharge
y = np.array([0, 0, 1, 1, 1])

# 2. Création et entraînement du modèle
# On utilise la Régression Logistique pour la classification
model = LogisticRegression()
model.fit(X, y)

# 3. Prédiction demandée
# Moteur : 70°C, 3.0 mm/s, 15A, 2000h
nouveau_moteur = np.array([[70, 3.0, 15, 2000]])
prediction = model.predict(nouveau_moteur)
probabilite = model.predict_proba(nouveau_moteur)

# Affichage des résultats
etat = "PANNE (1)" if prediction[0] == 1 else "NORMAL (0)"

print(f"Prédiction pour le moteur : {etat}")
print(f"Probabilité de panne : {probabilite[0][1]*100:.2f}%")