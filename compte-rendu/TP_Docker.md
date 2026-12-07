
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
