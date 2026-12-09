# Retour d'expérience

## Ce qui a bien fonctionné

Le fait d'écrire les tests avant de commencer l'implémentation m'a permis de
mieux savoir dans quelle direction avancer. En définissant les comportements
attendus à l'avance, j'ai pu créer les fonctions plus facilement et vérifier
progressivement qu'elles répondaient aux besoins.

Le choix de l'algorithme de Delaunay m'a donné un objectif concret pour concevoir
les tests de triangulation. J'ai également testé séparément les fonctions
géométriques, les conversions binaires et l'API. Pour les tests de l'API, les
simulations du PointSetManager m'ont permis de vérifier plusieurs réponses,
y compris les erreurs, sans dépendre du service externe.

Ruff m'a permis de détecter plusieurs anomalies dans le projet et de vérifier
la qualité du code au fur et à mesure. Les échanges avec mes camarades et les
revues de code par une IA m'ont aussi aidé à repérer des erreurs et à prendre
du recul sur mes choix. Ces retours m'ont été utiles, tout en me laissant la
responsabilité de comprendre et de vérifier les corrections.

## Difficultés rencontrées

Au début, j'ai commencé à réfléchir aux tests avant d'avoir suffisamment
clarifié le sujet. Mon premier plan manquait donc de cohérence. J'ai dû le
reprendre avant de poursuivre, et je suis resté un moment bloqué sur le nombre
de tests à écrire.

La compréhension de l'algorithme de Delaunay et du format binaire m'a également
demandé du travail. En particulier, j'ai compris qu'une représentation binaire
ne consiste pas à écrire des caractères comme « 0010 » : il faut encoder les
valeurs selon la structure et le format attendus.

Enfin, j'ai commencé dans un dossier vide, sans les fichiers fournis et sans
configuration Ruff. J'ai ajouté ces éléments plus tard, ce qui a compliqué la
mise en place et entraîné plusieurs signalements de Ruff pendant cette étape.

## Écarts entre le plan et le résultat

Mon plan initial m'a donné une première base pour couvrir l'encodage, la
triangulation et les réponses de l'API. Cependant, certains cas sont apparus
plus clairement pendant l'implémentation et ont été ajoutés ensuite.

Pour le format binaire, j'ai notamment ajouté des vérifications sur les données
trop courtes ou trop longues, les triangles mal formés et les indices hors
limites. Pour la triangulation, j'ai testé les points en double, les points
intérieurs, les points alignés sur le bord et la propriété de Delaunay. Les
tests de performance couvrent aussi plusieurs tailles de pointsets, ainsi que
la triangulation.

Le plan était donc utile pour démarrer, mais il n'était pas exhaustif. Les tests
ont évolué au contact de l'implémentation, ce qui m'a permis de mieux prendre en
compte les cas limites et les erreurs possibles.

## Ce que je ferais différemment

Je lirais le sujet et les spécifications plus attentivement avant de rédiger le
plan, afin de mieux comprendre l'architecture, les formats binaires et les
comportements attendus de l'API. Je préparerais également les fichiers du
projet et la configuration des outils dès le début, plutôt que de les ajouter
en cours de route.

Je garderais ensuite la démarche test-first, en avançant par étapes : définir
un comportement, écrire les tests correspondants, puis implémenter les
fonctions. Je mettrais aussi le plan à jour au fur et à mesure, pour qu'il reste
fidèle aux tests réellement nécessaires.
