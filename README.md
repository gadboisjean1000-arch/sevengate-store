# Supela

Page statique qui présente trois dépôts publics :

- [omega-zero-4d](https://github.com/gadboisjean1000-arch/omega-zero-4d) — moteur de vérification décrit dans son README
- [Supela-K3-Omega](https://github.com/gadboisjean1000-arch/Supela-K3-Omega) — monolithe formel compagnon
- [supela-aims-audit](https://github.com/gadboisjean1000-arch/supela-aims-audit) — dossier d'audit candidat, brouillon, non ratifié

Le texte de la page s'en tient aux README et aux fichiers `LICENSE` de ces dépôts. Il ne revendique aucune certification.

La publication visée est GitHub Pages, à l'adresse du dépôt, sans domaine personnalisé. Voir [DEPLOIEMENT.md](DEPLOIEMENT.md).

Les anciens fichiers de démonstration et de déploiement sont conservés tels quels dans [quarantine/](quarantine/README.md). Ils ne sont pas le site publié : Jekyll les exclut de la sortie Pages. Le `CNAME` n'est pas à la racine.

Aperçu local :

```bash
python3 -m http.server 8080
```

Puis ouvrir `http://127.0.0.1:8080/`.
