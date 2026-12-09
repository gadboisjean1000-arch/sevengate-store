# Sécurité

Ce texte est un objectif, en convergence vers une politique de signalement et de publication. Aucune certification. Il ne doit pas être lu comme une déclaration de conformité.

## Signaler une vulnérabilité

Une faille de sécurité ne doit pas être ouverte en issue publique.

Le signalement doit se faire en privé, pour ce dépôt, par le Private Vulnerability Reporting de GitHub. Cela ouvre un Security Advisory :

<https://github.com/gadboisjean1000-arch/sevengate-store/security/advisories/new>

Le message doit décrire le fichier ou l'URL concerné, les étapes pour reproduire, et l'effet observé.

## Délai de réponse

Une seule personne maintient ce dépôt. L'accusé de réception doit être visé sous 7 jours. Un correctif, s'il y a lieu, suit selon la gravité et le temps disponible. Ce délai est un objectif, pas un engagement de service. Il ne doit pas être présenté comme une obligation mesurée.

## Versions prises en charge

La seule version prise en charge doit être la branche `main`. Il n'y a pas de numéro de version.

## Publication

Le site publié est une page statique. Les fichiers sous `quarantine/` sont des copies historiques. Ils ne doivent pas être exécutés. Ils ne doivent pas être pris en charge. Ils doivent rester dans le dépôt. Ils ne doivent pas être copiés dans le site publié : `_config.yml` les exclut. Le fichier `.nojekyll` ne doit pas revenir à la racine : il ferait servir la racine telle quelle, y compris `quarantine/`. `robots.txt` demande de ne pas indexer `/quarantine/`. Cette demande ne suffit pas. L'exclusion à la construction est le contrôle.

## Certification

Aucune certification. Ce dépôt ne doit pas être présenté comme certifié ISO/IEC 27001, ITSG-33, ISO/IEC 42001, FIPS, ni un autre référentiel. Un document peut écrire « en convergence vers » pour nommer un objectif. Cette formule ne doit pas être lue comme une déclaration de conformité.
