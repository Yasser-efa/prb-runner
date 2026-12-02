# Les points du Scrabble

> Exercice de début de séance n° 22 : « Au Scrabble, A, E, I, L, N, O, R, S, T et U rapportent
> 1 point ; D, G et M, 2 points ; B, C et P, 3 points ; F, H et V, 4 points ; J et Q, 8 points ;
> K, W, X, Y et Z, 10 points. Les jokers ne rapportent pas de point. Comment encoder ceci
> efficacement ? »

## Organisation

Un seul module, à la racine : `scrabble.py`.

## Hypothèses

- Un mot est écrit en lettres majuscules, sans accent. Il peut contenir des jokers, notés `?`.
- Un mot peut être vide, ou ne contenir que des jokers.

## Tâche 1 – `creer_bareme(regles=REGLES)`

Dans `scrabble.py`, écrivez d'abord la constante `REGLES` : un tuple de tuples `(lettres, points)`
qui reprend la phrase ci-dessus, un tuple par valeur, par exemple `('DGM', 2)`. Le joker n'y figure
pas.

La fonction `creer_bareme` reçoit des règles de cette forme et renvoie le *barème* : un dictionnaire
dont les clés sont les lettres et les valeurs leurs points. Par défaut, `regles` vaut `REGLES` :
`creer_bareme()` renvoie donc le barème des 26 lettres. Une lettre n'apparait jamais deux fois dans
les règles.

```
>>> creer_bareme((('AE', 1), ('Z', 10)))
{'A': 1, 'E': 1, 'Z': 10}
>>> creer_bareme(())
{}
```

## Tâche 2 – `calculer_score(mot)`

Cette fonction renvoie le nombre de points d'un mot : la somme des points de ses lettres. Un joker
vaut 0 point.

**Contrainte :** le barème n'est construit qu'une fois, au chargement du module. Rangez-le dans une
constante `BAREME`, obtenue en appelant `creer_bareme` : `calculer_score` se sert de `BAREME` et
n'appelle jamais `creer_bareme` elle-même.

```
>>> calculer_score('SCRABBLE')
14
>>> calculer_score('WHISKY')
36
>>> calculer_score('?OKER')
13
```

## Bonus, hors vérification

À partir de Python 3.15, un `frozendict` est un dictionnaire que l'on ne peut plus modifier :
`BAREME = frozendict(creer_bareme())` protégerait le barème contre une erreur. Ce n'est pas demandé :
`verifier` contrôle le code pour Python 3.14, où ce nom n'existe pas, et le dépôt serait non
recevable. Essayez-le plutôt dans la console Python.

## Contraintes

- `break`, `continue`, `try` et `while True` sont interdits.
- `creer_bareme` est appelée pour créer `BAREME`, mais jamais dans `calculer_score`.
- Chaque fonction est documentée (docstring Sphinx).
