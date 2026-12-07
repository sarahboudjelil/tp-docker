
# TP Docker — Compte rendu

## Exercice 1 : Découverte de Docker

### Partie A — Installation et vérification

**Q1. Que se passe-t-il lors de l'exécution de docker run hello-world ?**

Docker vérifie si l'image existe localement. Si elle n'existe pas, il la télécharge depuis Docker Hub, crée un conteneur, exécute le programme et affiche le résultat.

### Partie B — Manipulation des conteneurs

**Q2. Différence entre -i et -t**

- -i maintient l'entrée standard ouverte.
- -t crée un terminal virtuel.

**Q3. Pourquoi le conteneur s'arrête-t-il après exit ?**

Parce que le processus principal sh se termine. Docker arrête alors le conteneur.

**Q4. Le fichier existe-t-il après l'arrêt du conteneur ?**

Oui, il reste dans le système de fichiers du conteneur arrêté.

**Q5. Pourquoi le fichier disparaît-il après la suppression du conteneur ?**

Parce que la suppression du conteneur supprime sa couche écrivable.

**Q6. Rôle de --rm**

Cette option supprime automatiquement le conteneur après son arrêt.

### Partie C — Nginx

**Q7. Expliquer l'adresse IP et la correspondance des ports.**

Le conteneur possède une adresse IP interne sur le réseau Docker. Le port 8081 de la machine hôte est redirigé vers le port 80 du conteneur Nginx. Le port 8080 étant utilisé par Oracle, nous avons utilisé 8081.

**Q8. Différence entre docker run et docker exec**

- docker run crée et démarre un nouveau conteneur.
- docker exec exécute une commande dans un conteneur déjà démarré.

**Q9. Pourquoi la modification de la page disparaît-elle après la suppression du conteneur ?**

La modification était enregistrée dans la couche écrivable du conteneur. Sa suppression entraîne la perte de cette modification. Un volume ou un bind mount permet de conserver les données.

### Partie D — Création d'une image personnalisée

**Q10. Que se passe-t-il sans -it ?**

Le programme ne dispose pas d'une entrée interactive pour recevoir les réponses. L'instruction input() peut provoquer une erreur EOFError.

**Q11. Différence entre une image et un conteneur**

Une image est un modèle contenant l'application et son environnement. Un conteneur est une instance créée à partir de cette image pour exécuter l'application.
















*************************************************************************

Q1. Pourquoi le fichier a-t-il disparu ?

Le fichier data.txt a disparu parce qu'il était enregistré dans la couche inscriptible du conteneur. Lorsque le conteneur est supprimé, cette couche est également supprimée. Les données ne sont donc pas conservées.

Q1. Pourquoi le fichier a-t-il disparu ?

Le fichier data.txt a disparu parce qu'il était enregistré dans la couche inscriptible du conteneur. Lorsque le conteneur est supprimé, cette couche est également supprimée. Les données ne sont donc pas conservées.

Partie B — Volume nommé

Q2. Le fichier message.txt a-t-il été retrouvé ? Pourquoi ?

Oui, le fichier a été retrouvé avec son contenu persistant. Il est enregistré dans le volume nommé mes-donnees. Un volume est indépendant du conteneur : les données restent disponibles même après la suppression du conteneur.

Q3. Donnez un exemple réel d'utilisation d'un volume partagé entre deux conteneurs.

Un serveur web et un service de sauvegarde peuvent partager le même volume. Le serveur web y enregistre les fichiers envoyés par les utilisateurs, tandis que le service de sauvegarde peut accéder aux mêmes fichiers pour les sauvegarder.



Q4. La modification du fichier HTML est-elle visible immédiatement ? Pourquoi ?

Oui. Après avoir enregistré le fichier et actualisé la page avec Ctrl + F5, la modification apparaît sans redémarrer Nginx. Le bind mount relie directement le dossier de Windows au dossier du conteneur. Les modifications réalisées sur l'hôte sont donc visibles dans le conteneur.

Q5. Pourquoi la commande d'écriture échoue-t-elle ?

La commande échoue parce que le dossier a été monté avec l'option :ro, qui signifie read-only (lecture seule). Le conteneur peut lire les fichiers, mais il ne peut pas les modifier ni en créer de nouveaux dans ce dossier.

Q6. Quelle est la différence entre un volume nommé et un bind mount ?

Critère                           Volume nommé                                Bind mount

Gestion                           Géré par Docker                             Géré par l'utilisateur
  
Emplacement                          Répertoire géré par Docker        Chemin précis sur la machine hôte    
Utilisation

Conservation des données, par exemple Postg     Développement et partage de fichiers du projet
 

Q7. Les données sont-elles toujours présentes après la suppression et la recréation du conteneur ? Expliquez.

Oui. Après avoir supprimé le conteneur PostgreSQL et l'avoir recréé avec le même volume pgdata, les étudiants Amine et Lina étaient toujours présents dans la table etudiants.

Cela s'explique par le fait que les données sont enregistrées dans le volume nommé pgdata, qui est indépendant du conteneur. La suppression du conteneur ne supprime donc pas le volume.

Q8. Où est stocké le volume pgdata sur l'hôte ?

La commande docker volume inspect pgdata affiche le chemin suivant :

/var/lib/docker/volumes/pgdata/_data

Avec Docker Desktop sous Windows, ce chemin correspond à l'environnement Linux interne de Docker.


Commande utilisée pour sauvegarder le volume PostgreSQL :

MSYS_NO_PATHCONV=1 docker run --rm -v pgdata:/data:ro -v "$(pwd):/backup" alpine sh -c "tar czf /backup/pgdata-backup.tgz -C /data ."

Cette commande utilise un conteneur Alpine temporaire pour accéder au volume pgdata en lecture seule et créer une archive compressée pgdata-backup.tgz dans le dossier courant.

Vérification :

ls -lh pgdata-backup.tgz

****************************************************************************************
# Exercice 3 — Les réseaux Docker

## Partie A — Découverte

**Q1. Quel est le rôle des réseaux bridge, host et none ?**

- **Bridge :** permet aux conteneurs de communiquer entre eux grâce à un réseau virtuel Docker.
- **Host :** le conteneur partage directement la pile réseau de la machine hôte.
- **None :** désactive la connectivité réseau du conteneur, à l'exception de l'interface locale.

Informations obtenues avec `docker network inspect bridge` :

- Subnet : `172.17.0.0/16`
- Gateway : `172.17.0.1`

## Partie B — Réseau bridge par défaut

**Q2. Pourquoi le ping par nom échoue-t-il sur le réseau par défaut ?**

Sur le réseau `bridge` par défaut, Docker ne fournit pas la résolution DNS automatique des noms de conteneurs. La communication peut donc être réalisée en utilisant leurs adresses IP, mais pas automatiquement avec leurs noms.

## Partie C — Réseau défini par l'utilisateur

**Q3. Pourquoi le ping par nom fonctionne-t-il maintenant ?**

Le réseau personnalisé `tp-net` possède un DNS intégré qui permet aux conteneurs de se reconnaître automatiquement par leur nom. Le conteneur `c1` peut donc communiquer avec `c2` en utilisant son nom.

## Partie D — Serveur web et client

**Q4. Pourquoi cela fonctionne-t-il alors qu'aucun port n'est publié ?**

Le client et le serveur Nginx appartiennent au même réseau Docker `tp-net`. Ils peuvent communiquer directement à travers le réseau interne Docker, sans publication de port.

**Q5. La page est-elle accessible depuis l'hôte ? Pourquoi ?**

Non. La page n'est pas accessible depuis l'hôte avec `http://localhost:8082`, car aucun port n'a été publié avec l'option `-p`. Après avoir publié le port avec `-p 8082:80`, la page devient accessible depuis le navigateur.

**Q6. Quelle est la différence entre l'accès par nom de conteneur et l'accès par port publié ?**

- **Accès par nom :** permet à un conteneur de communiquer avec un autre conteneur du même réseau en utilisant son nom, par exemple `http://web`.
- **Accès par port publié :** permet aux applications extérieures au réseau Docker, comme le navigateur de l'hôte, d'accéder au service avec une adresse et un port, par exemple `http://localhost:8082`.

## Partie E — Isolation entre réseaux

**Q7. Quel est l'intérêt de l'isolation par réseaux dans une application réelle ?**

L'isolation permet de limiter les communications entre les différents services d'une application et d'améliorer la sécurité.

Par exemple, une application peut utiliser un réseau pour le frontend, un autre pour le backend et un réseau réservé à la base de données. Seuls les services autorisés communiquent entre eux.

## Schéma de la partie E

Situation après la connexion de `intrus` aux deux réseaux :

```text
       RESEAU tp-net
    +-------------------+
    |                   |
    |   [web - Nginx]   |
    |                   |
    |   [intrus]        |
    +--------+----------+
             |
             | intrus connecté aux deux réseaux
             |
    +--------+----------+
    |                   |
    |   [intrus]        |
    |                   |
    +-------------------+
      RESEAU autre-net
```

Après la déconnexion de `intrus` du réseau `tp-net`, il reste uniquement dans `autre-net` et ne peut plus communiquer avec `web` par son nom.








******************************************************************************************




