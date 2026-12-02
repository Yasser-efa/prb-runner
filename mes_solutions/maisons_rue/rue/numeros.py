def maisons_quai(premier: int, dernier: int, bornes_comprises: bool = True) -> int:
    """
    Calcule le nombre de maisons situées entre les deux numéros d'un quai
    :param premier: numéro de début
    :param dernier: numéro de fin
    :param bornes_comprises: Boolean qui informe si les bornes sont comprises
    :return: le nombre de maisons entre les deux nombres
    """
    if not bornes_comprises and premier == dernier:
        return 0
    bornes_oui = abs(dernier - premier) + 1
    bornes_non = bornes_oui - 2
    return bornes_oui if bornes_comprises else bornes_non


def maisons_rue(premier: int, dernier: int, bornes_comprises: bool = True) -> int:
    """
    meme que maisons_quai mais pour les rues
    :param premier: premier
    :param dernier: dernier
    :param bornes_comprises: vrai ou faux
    :return: nb de maisons entre les deux
    """
    if not bornes_comprises and premier == dernier:
        return 0
    elif dernier % 2 != premier % 2:
        return -1
    bornes_oui = abs(dernier - premier) // 2 + 1
    bornes_non = bornes_oui - 2
    if bornes_comprises:
        return bornes_oui
    else:
        return bornes_non
