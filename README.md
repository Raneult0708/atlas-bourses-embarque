# Atlas des bourses embarqué, IoT et robotique

Masters financés et bourses en systèmes embarqués, IoT, robotique et électronique, pour les étudiants du Bénin et d'Afrique.

## Comment ça marche
- `data/bourses.json` : les fiches. C'est le seul fichier à modifier pour corriger ou ajouter une bourse.
- `scripts/update.py` : relit chaque jour les pages officielles, confirme les dates, signale les nouvelles et relève les appels de la DBAU et du catalogue Erasmus Mundus.
- `.github/workflows/maj.yml` : lance la mise à jour chaque jour, puis publie le site.
- `index.html` : le site, sans dépendance.

## Fiabilité des dates
`officiel` : lue sur la page du programme. `secondaire` : source tierce. `estime` : d'après les années passées. `auto` : ajoutée par l'IA, à vérifier.

## Option IA
Sans clé, tout fonctionne gratuitement. Avec un secret GitHub `ANTHROPIC_API_KEY` (Settings > Secrets and variables > Actions), Claude lit aussi les pages modifiées et cherche de nouvelles bourses chaque lundi. Ne mets jamais la clé dans un fichier, et fixe une limite de dépense dans la Console.

## En local
    python3 -m http.server 8000
    python3 scripts/update.py
    python3 scripts/test_update.py

Idée inspirée de l'Atlas des bourses IA d'Arix.
