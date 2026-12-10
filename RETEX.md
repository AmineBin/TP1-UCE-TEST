# Retour d'expérience

## Ce qui a bien fonctionné

Écrire les tests avant l'implémentation m'a aidé à clarifier la direction à prendre. En définissant les comportements attendus à l'avance, j'ai pu développer les fonctions par petites étapes et vérifier progressivement qu'elles répondaient au besoin.

Le choix de l'algorithme de Delaunay m'a donné un critère concret pour valider la triangulation, pas seulement le nombre de triangles. Par exemple, j'ai vérifié la propriété de Delaunay (aucun point dans le cercle circonscrit) ainsi que des cas limites comme les points doublons, les points intérieurs ou les points alignés. J'ai aussi séparé les tests de géométrie, du format binaire et de l'API : pour le binaire, les tests de round-trip et les cas invalides (données trop courtes/longues, indices hors limites, triangle mal formé) m'ont permis de sécuriser le format ; pour l'API, le mock du `PointSetManager` m'a permis de vérifier les réponses attendues (200, 400, 404, 500, 503) sans dépendre du service externe.

`ruff` et la mesure de couverture m'ont servi de garde-fous pour garder un code propre. La couverture atteint 100 % sur les modules principaux (51 tests unitaires), mais je l'ai surtout utilisée comme indicateur : l'intérêt venait des cas limites et des erreurs vérifiées, pas du chiffre seul. Les tests de performance, séparés avec le marqueur `perf`, m'ont aussi permis de mesurer l'encodage/décodage et la triangulation sur plusieurs tailles sans alourdir les tests unitaires.

## Difficultés rencontrées

Au début, j'ai réfléchi aux tests avant d'avoir suffisamment clarifié le sujet. Mon premier plan manquait donc de cohérence, avec des idées encore floues ou mal formulées (notamment sur le format binaire). J'ai dû le reprendre avant de poursuivre, et je suis resté un moment bloqué sur le niveau de détail attendu.

La compréhension de l'algorithme de Delaunay et du format binaire m'a demandé du travail. J'ai notamment compris qu'une représentation binaire ne consiste pas à écrire des caractères comme « 0010 », mais à encoder les valeurs selon une structure précise (tailles, ordre, types).

J'ai aussi commencé dans un dossier vide, sans les fichiers fournis ni la configuration `ruff`. Les avoir ajoutés plus tard a compliqué la mise en place et a généré plusieurs corrections de qualité en fin de parcours.

## Écarts entre le plan et le résultat

Le plan initial était utile comme base : il couvrait les grandes catégories à tester (encodage, triangulation, réponses API). En revanche, il était trop imprécis sur certains points et ne correspondait pas toujours exactement à la spécification, ce qui le rendait difficile à appliquer directement.

Pendant l'implémentation, j'ai donc reformulé et complété plusieurs tests. Pour le format binaire, j'ai ajouté des vérifications sur les données trop courtes ou trop longues, les triangles mal formés et les indices hors limites. Pour la triangulation, j'ai ajouté les cas de points doublons, point intérieur, points alignés sur le bord et la vérification explicite de la propriété de Delaunay. Côté API, j'ai mieux distingué les erreurs selon leur origine (requête invalide, PointSet absent, erreur interne, `PointSetManager` indisponible).

Le plan m'a donc servi de point de départ, mais il n'était pas suffisant : les tests ont évolué au contact du code et des cas limites réellement rencontrés.

## Ce que je ferais différemment

Je lirais le sujet et les spécifications OpenAPI plus attentivement avant de rédiger le plan, afin de mieux comprendre l'architecture, les formats binaires et les comportements attendus. Je préparerais aussi dès le début les fichiers du projet et la configuration des outils (`ruff`, `pytest`, `make`) pour éviter les ajustements tardifs.

Je garderais la démarche test-first, mais avec des tests plus précis dès le départ : un comportement attendu, un cas nominal, puis les cas d'erreur associés. Je mettrais le plan à jour au fur et à mesure pour qu'il reste fidèle aux tests réellement utiles. Avec du recul, j'aurais aussi documenté plus tôt les limites de mon implémentation, notamment le coût de la triangulation qui augmente vite (environ 330 ms pour 500 points dans mes tests de performance).
