# Gestion des clés

Ce document est un objectif, en convergence vers ISO/IEC 27001:2022 A.8.24 et ITSG-33 / NIST SP 800-53 SC-12. Aucune certification. Il ne doit pas être lu comme une conformité FIPS, ni comme la preuve d'un module cryptographique.

## Constat

Le site publié est une page statique. Ce dépôt ne contient pas de clé privée, de jeton, ni de mot de passe à inventorier. Il ne doit pas en contenir. Aucune cryptographie n'est mise en œuvre ici, et aucune ne doit être inventée pour remplir ce document.

## Règles

Un secret ne doit pas être committé. Un futur secret, s'il devient nécessaire, doit être posé par le titulaire dans les réglages du dépôt, pas dans git. Cette règle ne crée pas ce secret et ne modifie aucun réglage.

Il n'y a pas de garde de clés hors site, parce qu'il n'y a pas de clé. Le jour où une clé existerait, le titulaire devrait en définir la garde. Ce document ne doit pas être cité comme si cette garde existait déjà.
