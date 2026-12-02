def nombre_pesees(nb_boules: int) -> int:
    """
    Renvoie le nombre de pesées nécessaire
    :param nb_boules: nombre de boules
    :return: nombre de pesées
    """
    pesees = 0
    nv_nb_boules = nb_boules
    while pesees < nb_boules and nv_nb_boules > 1:
        nv_nb_boules /= 3
        pesees += 1
    return pesees


def boules_maximum(nb_pesees: int) -> int:
    """
    Renvoie le plus grand nombre de boules parmis lesquelles on peut trouver la plus lourde
    en nb_pesees pesées
    :param nb_pesees: entier positif ou nul
    :return: nb du pg nb de boules
    """
    return 3 ** nb_pesees
