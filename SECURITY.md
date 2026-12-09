# Sécurité

## Signaler une vulnérabilité

Ne pas ouvrir d'issue publique pour une faille de sécurité.

Le signalement se fait en privé, pour ce dépôt, par le Private Vulnerability Reporting de GitHub. Cela ouvre un Security Advisory :

<https://github.com/gadboisjean1000-arch/sevengate-store/security/advisories/new>

Décrire le fichier ou l'URL concerné, les étapes pour reproduire, et l'effet observé. Le site publié est une page statique. Les fichiers sous `quarantine/` ne sont pas exécutés. GitHub Pages sert la racine de la branche, donc ces fichiers restent lisibles à leur chemin.

## Délai de réponse

Une seule personne maintient ce dépôt. L'accusé de réception est visé sous 7 jours. Un correctif, s'il y a lieu, suit selon la gravité et le temps disponible. Ce délai est un objectif, pas un engagement de service.

## Versions prises en charge

La seule version prise en charge est la branche `main`, publiée telle quelle par GitHub Pages (`index.html` à la racine). Il n'y a pas de numéro de version.

Les fichiers sous `quarantine/` sont des copies historiques. Ils ne sont pas exécutés et ne sont pas pris en charge. Ils restent dans le dépôt. Pages les sert avec le reste de la racine. `robots.txt` demande de ne pas indexer `/quarantine/`.

## Certification

Aucune certification. Ce dépôt n'est pas certifié ISO/IEC 27001, ITSG-33, ISO/IEC 42001, ni un autre référentiel. Un document peut écrire « en convergence vers » pour nommer un objectif. Cette formule n'est pas une déclaration de conformité.
