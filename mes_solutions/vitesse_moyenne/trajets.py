def vitesse_aller_retour(vitesse_aller, vitesse_retour):
    """
    Calcule la vitesse moyenne d'un aller-retour par la même route.

    :param vitesse_aller: vitesse à l'aller (km/h)
    :type vitesse_aller: float
    :param vitesse_retour: vitesse au retour (km/h)
    :type vitesse_retour: float
    :return: vitesse moyenne sur l'aller-retour (km/h)
    :rtype: float
    """
    return 2 / (1 / vitesse_aller + 1 / vitesse_retour)


def vitesse_moyenne(troncons):
    """
    Calcule la vitesse moyenne sur un trajet composé de plusieurs tronçons.

    :param troncons: liste non vide de tronçons (distance en km, vitesse en km/h)
    :type troncons: list[tuple[float, float]]
    :return: vitesse moyenne sur tout le trajet (km/h)
    :rtype: float
    """
    distance_totale = sum(distance for distance, vitesse in troncons)
    temps_total = sum(distance / vitesse for distance, vitesse in troncons)
    return distance_totale / temps_total