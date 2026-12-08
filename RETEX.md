## Ce qui a bien fonctionné
Le fait de choisir mon algorithme dès le début m'a grandement aidé à avoir des tests assez complet avant de passer à la réalisation.
J'ai régulièrement demandé à une IA de review mon code et de m'expliquer ce qui allait pas et ce que je devais corriger ce qui m'a permis d'avoir plus de confiance concernant la pertinance de mes tests actuels et de la manière dont c'était fait.
J'ai parfois communiqué avec mes camarades pour voir ou il se situaient en terme de tests pour savoir ou j'en était.
A la fin j'ai utilisé l'IA pour double check tout ce que j'avais ce qui m'a beaucoup aidé à détecter des petites erreurs.

## Difficultés rencontrées
J'ai eu du mal à bien comprendre le sujet dès le début car j'ai préférer commencer à réfléchir au tests dès le début, donc au début mon plan manquait un peu de cohérence mais j'ai réussi à un peu réctifié le tir avant de passer à la réalisation des tests. Pendant un certain temps je suis resté bloqué à 25 tests. Pour faire l'algorithme de delaunay j'ai du m'aider d'une IA afin de bien comprendre comment faire l'algorithme. J'ai aussi eu du mal à comprendre comment mettre en place le format binaire en python car il ne suffisait pas de mettre "0010" en dur donc j'ai aussi du demander à une IA.
J'ai commencé sur un dossier vide et donc sans les fichiers donnée, je les ai rajouté à la fin. Donc j'ai eu beaucoup plus d'erreurs ruff comme je n'avais pas pyproject.toml.

## Écart entre le plan et le résultat
Mon plan de tests contenait une bonne base, mais certains tests que j’avais prévu n’étaient pas vraiment cohérent avec le fonctionnement du projet. Par exemple, j’ai ajouté des tests sur le format binaire plus précis, comme les données trop courtes ou les indices de triangles invalides. Pour l’algorithme, j’ai aussi testé des cas que je n’avais pas prévu au début, comme les points en double, les points à l’intérieur d’un ensemble ou la propriété de Delaunay.
J’ai rendu les tests de performance plus précis en testant plusieurs tailles de données.

## Ce que je ferais différemment
Lire le sujet plusieurs fois avant de passer à la réalisation.