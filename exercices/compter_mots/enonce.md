# Compter les mots d'un texte

> Exercice de début de séance du 25/11 : « Comptez combien de fois chaque mot apparait dans un
> texte. » Dans `salut ca va comment ca va bien et toi`, les mots `ca` et `va` apparaissent deux
> fois, les autres une seule fois.

## Organisation

Un seul module, à la racine : `comptage.py`.

## Hypothèses

- Les mots sont séparés par une ou plusieurs espaces. Le texte peut commencer ou finir par des
  espaces, et il peut être vide.
- Le texte ne contient ni ponctuation, ni tabulation, ni retour à la ligne.
- Les majuscules comptent : `Ca` et `ca` sont deux mots différents.

## Tâche 1 – `compter_mots(texte)`

Cette fonction renvoie un dictionnaire : les clés sont les mots du texte, les valeurs le nombre de
fois que chaque mot apparait.

```
>>> compter_mots('salut ca va comment ca va bien et toi')
{'salut': 1, 'ca': 2, 'va': 2, 'comment': 1, 'bien': 1, 'et': 1, 'toi': 1}
>>> compter_mots('')
{}
```

## Tâche 2 (variante sans dictionnaire) – `compter_mots_listes(texte)`

Même travail, sans dictionnaire : la fonction renvoie un tuple de deux listes parallèles,
`(mots, compteurs)`. La liste `mots` contient chaque mot une seule fois, dans l'ordre de sa
première apparition dans le texte. `compteurs[i]` est le nombre de fois que `mots[i]` apparait.

**Contrainte :** pas de `dictionnaire` dans cette fonction (ni `{}`, ni `dict()`), et pas d'appel à
`compter_mots`.

```
>>> compter_mots_listes('salut ca va comment ca va bien et toi')
(['salut', 'ca', 'va', 'comment', 'bien', 'et', 'toi'], [1, 2, 2, 1, 1, 1, 1])
>>> compter_mots_listes('le chat et le chien')
(['le', 'chat', 'et', 'chien'], [2, 1, 1, 1])
```

## Contraintes

- `break`, `continue`, `try` et `while True` sont interdits.
- La méthode `.count` et le module `collections` sont interdits : c'est à vous de compter.
- Chaque fonction est documentée (docstring Sphinx).
