# Sauvegarde

Ce document est un objectif, en convergence vers ISO/IEC 27001:2022 A.8.13 et ITSG-33 / NIST SP 800-53 CP-9. Aucune certification. Il ne doit pas être lu comme une déclaration de conformité.

## Ce que le dépôt doit faire

Le workflow `.github/workflows/backup.yml` doit créer un clone miroir du dépôt, un `git bundle` de toutes les références, et l'empreinte SHA-256 de ce bundle. Dans le même job, il doit vérifier le bundle (`git bundle verify`), contrôler l'empreinte, cloner le bundle, et comparer le SHA du `HEAD` restauré à celui du miroir. Il doit déposer le bundle et l'empreinte comme artefact, conservés 90 jours.

Ce passage doit avoir lieu chaque semaine, et il doit pouvoir être lancé à la main. Il tourne aussi sur les pull requests, pour que le contrôle de restauration soit exécuté avant la fusion.

## Ce que cette copie ne doit pas être

La copie ne doit pas être présentée comme une sauvegarde hors site. Elle ne doit pas être présentée comme une copie chiffrée chez un autre fournisseur. L'artefact reste sur l'infrastructure GitHub, le même fournisseur que le dépôt.

La copie hors site, chiffrée, chez un autre hébergeur, est un écart qui reste au titulaire.
