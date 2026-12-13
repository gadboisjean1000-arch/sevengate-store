# Quarantaine

Copies exactes des fichiers retirés de la racine par la pull request #1, reprises du commit `2bf4cb2`. Le fichier `.nojekyll`, vide, a été déplacé ici ensuite pour que Pages construise avec Jekyll. Elles ne sont pas le site publié. GitHub Pages sert `index.html` à la racine. `.nojekyll` ne doit pas revenir à la racine. Aucun de ces fichiers n'est une commande de déploiement active.

`robots.txt` demande aux robots de ne pas indexer `/quarantine/`. Les fichiers restent lisibles dans le dépôt.

Le dossier `www/` cité par l'ancien guide n'a jamais été commité. Il n'y a donc rien à restaurer sous ce nom. L'ancienne page `index.html` a été réécrite sur place : elle n'est pas recopiée ici, pour que Pages ne republie pas l'ancienne vitrine.

| Fichier | Statut | Pourquoi |
| --- | --- | --- |
| `CNAME` | Obsolète. Interdit à la racine. | Il déclarait `sevengate.store` et `www.sevengate.store`. Pages ne lit un `CNAME` qu'à la racine du site. Le recopier ici ne change pas le domaine. Le recopier à la racine renverrait `github.io` vers l'ancien domaine. |
| `CLOUDFLARE` | Obsolète. Pas une configuration. | Une ligne de commentaire, sans réglage applicable. |
| `DEPLOYMENT_GUIDE.md` | Obsolète. Non suivi. | Il décrit `www/`, Docker, `docker-compose.yml` et `api/main.py`, absents du dépôt à l'époque comme aujourd'hui. |
| `DNS_SETUP.md` | Obsolète. Non suivi. | Il demandait des enregistrements DNS pour `sevengate.store`. Le site publié est l'adresse `github.io`, sans domaine personnalisé. |
| `vercel.json` | Obsolète. Non déployé. | Il pointait vers `api_server.py`, fichier qui n'existait pas, et vers des secrets non utilisés par le code. Pages ne lance pas cette configuration. |
| `railway.json` | Obsolète. Non déployé. | Il déclarait un builder PHP pour un code Python. Pages ne lance pas Railway. |
| `Procfile` | Obsolète. Non déployé. | Il lançait Gunicorn sur `api_cloud:app`. Pages ne lance pas de processus. |
| `requirements.txt` | Obsolète. Non installé par Pages. | Dépendances Flask et Gunicorn de la démonstration. |
| `requirements_cloud.txt` | Obsolète. Non installé par Pages. | Variante incomplète des mêmes dépendances. |
| `api_cloud.py` | Obsolète. Non exécuté. | API Flask de démonstration, réponses préparées, sans lien avec les dépôts Supela publiés. |
| `api_server_simple.py` | Obsolète. Non exécuté. | Serveur HTTP de démonstration, même rôle, et un appel vers un Ollama local. |
| `api/finance.py` | Obsolète. Non exécuté. | Module financier de démonstration, données écrites en dur. |
| `api/status.json` | Obsolète. Non servi comme statut du site. | Instantané JSON de l'ancienne vitrine. |
| `START.bat` | Obsolète. Non utilisé. | Il lançait `www\api\api_server_simple.py`, chemin qui n'a jamais existé. |
| `TUNNEL.bat` | Obsolète. Non utilisé. | Tunnel SSH vers une adresse fixe. Ce n'est pas un déploiement Pages. |
| `.nojekyll` | Retiré de la racine. Conservé ici. | Il empêchait Jekyll. Sans Jekyll, Pages publiait aussi `quarantine/`. |
