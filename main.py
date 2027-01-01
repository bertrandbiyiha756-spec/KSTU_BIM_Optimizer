import numpy as np
from solver import local_stiffness_matrix

# 1. Données de la poutre test (Béton B25)
b = 0.30          # Largeur (m)
h = 0.50          # Hauteur (m)
L = 4.0           # Longueur (m)
E = 30e6          # Module d'Young (kN/m²)

# 2. Propriétés géométriques de la section
A = b * h
I = (b * (h ** 3)) / 12

# 3. Appel de votre fonction du solveur
k_local = local_stiffness_matrix(E, A, I, L)

# 4. Affichage propre dans le terminal
np.set_printoptions(precision=2, suppress=True, linewidth=120)
print("--- Matrice de rigidité locale [k] (kN, m) ---")
print(k_local)

# 5. Vérification mathématique automatique (Symétrie : k == k.T)
est_symetrique = np.allclose(k_local, k_local.T)
print(f"\nVérification de symétrie : {est_symetrique}")
