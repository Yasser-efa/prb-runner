"""Nombre d'apparitions de chaque mot d'un texte, avec ou sans dictionnaire."""


def compter_mots(texte: str) -> dict[str, int]:
    """
    Compte combien de fois chaque mot apparait dans un texte.

    :param texte: des mots séparés par des espaces
    :return: le nombre d'apparitions de chaque mot
    """
    apparitions = {}
    for mot in texte.split():
        apparitions[mot] = apparitions.get(mot, 0) + 1
    return apparitions


def compter_mots_listes(texte: str) -> tuple[list[str], list[int]]:
    """
    Compte combien de fois chaque mot apparait dans un texte, dans deux listes parallèles.

    :param texte: des mots séparés par des espaces
    :return: les mots dans l'ordre de leur première apparition, puis leurs nombres d'apparitions
    """
    mots = []
    compteurs = []
    for mot in texte.split():
        if mot in mots:
            compteurs[mots.index(mot)] += 1
        else:
            mots.append(mot)
            compteurs.append(1)
    return mots, compteurs
