import numpy as np

def local_stiffness_matrix(E, A, I, L):
    """
    Calcule la matrice de rigidité locale [k] (6x6) d'une barre 2D (poutre/poteau).
    Unités cohérentes requises (ex: E en kN/m², A en m², I en m⁴, L en m).
    Ordre des DDL : [u1, v1, theta1, u2, v2, theta2]
    """
    # Calcul des 5 coefficients de base
    ea_l = (E * A) / L
    ei_l3 = (12 * E * I) / (L ** 3)
    ei_l2 = (6 * E * I) / (L ** 2)
    ei_l_4 = (4 * E * I) / L
    ei_l_2 = (2 * E * I) / L

    # Construction de la matrice 6x6
    k = np.array([
        [ ea_l,      0,       0, -ea_l,      0,       0],
        [    0,  ei_l3,   ei_l2,     0, -ei_l3,   ei_l2],
        [    0,  ei_l2,  ei_l_4,     0, -ei_l2,  ei_l_2],
        [-ea_l,      0,       0,  ea_l,      0,       0],
        [    0, -ei_l3,  -ei_l2,     0,  ei_l3,  -ei_l2],
        [    0,  ei_l2,  ei_l_2,     0, -ei_l2,  ei_l_4]
    ], dtype=float)

    return k