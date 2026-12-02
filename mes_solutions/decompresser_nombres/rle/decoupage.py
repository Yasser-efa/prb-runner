def obtenir_couples(compresse: str) -> list[tuple[str, int]]:
    """
    À partir d'un string compressé, obtenir les couples
    :param compresse: string compressé
    :return: couples
    """
    output = []
    if not compresse:
        return output
    car = compresse[0]
    i = 1
    nbr = 0
    while i < len(compresse):
        if compresse[i].isnumeric():
            nbr = nbr * 10 + int(compresse[i])
        else:
            output.append((car, nbr))
            car = compresse[i]
            nbr = 0
        i += 1
    output.append((car, nbr))
    return output
