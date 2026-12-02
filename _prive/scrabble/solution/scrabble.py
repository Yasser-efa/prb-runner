"""Nombre de points des mots au Scrabble."""

REGLES = (
    ("AEILNORSTU", 1),
    ("DGM", 2),
    ("BCP", 3),
    ("FHV", 4),
    ("JQ", 8),
    ("KWXYZ", 10),
)


def creer_bareme(regles: tuple[tuple[str, int], ...] = REGLES) -> dict[str, int]:
    """
    Construit le barème à partir de groupes de lettres qui valent le même nombre de points.

    :param regles: des tuples (lettres, points)
    :return: les points de chaque lettre
    """
    bareme = {}
    for lettres, points in regles:
        for lettre in lettres:
            bareme[lettre] = points
    return bareme


BAREME = creer_bareme()


def calculer_score(mot: str) -> int:
    """
    Calcule le nombre de points d'un mot. Un joker, noté ?, ne rapporte rien.

    :param mot: un mot en majuscules, avec d'éventuels jokers
    :return: la somme des points de ses lettres
    """
    score = 0
    for lettre in mot:
        score += BAREME.get(lettre, 0)
    return score
