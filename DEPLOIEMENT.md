# Publication

Ce dépôt est une page statique : `index.html` à la racine. Rien ici n'écoute un port en production. GitHub Pages sert le fichier tel quel.

Adresse prévue, sans domaine personnalisé :

`https://gadboisjean1000-arch.github.io/sevengate-store/`

Le chemin contient `sevengate-store` parce que c'est le nom du dépôt GitHub. Le changer se fait dans les réglages du dépôt (Rename). Cette page ne le fait pas. Tant que le dépôt garde ce nom, l'adresse Pages le garde aussi.

## Réglage GitHub Pages

1. Dépôt → Settings → Pages.
2. Source : Deploy from a branch, branche `main`, dossier `/` (root).
3. Custom domain : laisser le champ vide. Ne pas enregistrer `sevengate.store`.
4. Après la publication, ouvrir l'adresse `github.io` ci-dessus. Elle doit afficher la page Supela, sans redirection vers un autre domaine.

Le fichier `.nojekyll` à la racine demande à Pages de ne pas passer le site par Jekyll.

## Pourquoi le fichier CNAME a été retiré

Le fichier `CNAME` contenait `sevengate.store` et `www.sevengate.store`. GitHub Pages l'avait pris comme domaine personnalisé : `https://gadboisjean1000-arch.github.io/sevengate-store/` répondait par une redirection vers ce domaine.

Ce domaine était servi par Squarespace (enregistrements A vers les adresses Squarespace, `www` en CNAME vers `ext-sq.squarespace.com`, noms de serveurs `ns-cloud-d*.googledomains.com`). Le forfait Squarespace est terminé, et la marque SevenGate n'est plus utilisée.

Le fichier `CNAME` est donc retiré. Il ne faut pas le remettre tant qu'un domaine n'est pas choisi et pointé exprès vers GitHub Pages. Aucun changement DNS n'est demandé pour la mise en ligne sur `github.io`.

Si, après fusion de la branche, l'adresse `github.io` redirige encore vers l'ancien domaine, le champ Custom domain est resté enregistré dans Settings → Pages : le vider, enregistrer, et laisser le build Pages se refaire.

## Ce qui a été retiré de la racine

Ces fichiers ne décrivaient pas les dépôts Supela, ou ne peuvent pas tourner sur GitHub Pages. Leurs octets d'origine sont conservés dans `quarantine/`, avec le statut de chacun dans `quarantine/README.md`. Ils ne sont pas relancés.

- l'API Flask de démonstration (`api_cloud.py`, `api_server_simple.py`, `api/`) et ses dépendances
- `vercel.json`, `railway.json`, `Procfile`
- les guides qui citaient un dossier `www/`, Docker, ou un DNS Squarespace à suivre
- `START.bat` et `TUNNEL.bat`
- la copie de `CNAME`, uniquement sous `quarantine/CNAME`

Vercel et Railway ne sont pas utilisés. Il n'y a pas de serveur à configurer, ni de secret à poser. Le fichier `CNAME` ne doit pas revenir à la racine : Pages le lirait comme domaine personnalisé.
