from mes_solutions.decompresser_nombres.rle import decoupage


def decompresser(compresse: str) -> str:
    """
    Decompresse un str
    :param compresse: version compressée
    :return: version décompressée
    """
    couples = decoupage.obtenir_couples(compresse)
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
