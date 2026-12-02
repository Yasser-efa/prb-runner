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
    iteration = 1
    nbr = 0
    while iteration < len(compresse):
        if compresse[iteration].isnumeric():
            nbr = nbr * 10 + int(compresse[iteration])
        else:
            output.append((car, nbr))
            car = compresse[iteration]
            nbr = 0
        iteration += 1
    output.append((car, nbr))
    return output


def decompresser(compresse: str) -> str:
    """
    Decompresse un str
    :param compresse: version compressée
    :return: version décompressée
    """
    couples = obtenir_couples(compresse)
    output = ""
    for couple in couples:
        output += couple[0] * couple[1]
    return output


def taille_decompressee(compresse: str) -> int:
    """
    renvoie la longueur de la version décompressée sans la décompresser
    :param compresse: str compressée
    :return: longueur de la version décompressée
    """
    return len("".join(compresse[i] * int(compresse[i + 1]) for i in range(0, len(compresse), 2)))
