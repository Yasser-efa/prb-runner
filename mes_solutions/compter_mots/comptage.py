def compter_mots(texte: str) -> dict[str, int]:
    """
    Compte l'occurence de chaque mots d'une phrase
    :param texte: la phrase/texte
    :return: dictionnaire des occurences
    """
    occurence = {}
    for mot in texte.split():
        occurence[mot] = occurence.get(mot, 0) + 1
    return occurence


def compter_mots_listes(texte: str) -> tuple[list[str], list[int]]:
    """
    compter_mots mais avec une liste
    :param texte: texte
    :return: tuple des listes
    """
    mots = texte.split()
    mots_nettoye = []
    occurences = []
    for iteration, mot in enumerate(mots):
        if mot not in mots_nettoye:
            mots_nettoye.append(mot)
            occurences.append(1)
        else:
            occurences[mots.index(mot)] += 1
    return mots_nettoye, occurences
