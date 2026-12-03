# Copycat

Copie un serveur Discord vers un autre avec un bot : rôles, salons, forums, permissions, émojis, icône et bannière. Application Windows en Python 3.12 et CustomTkinter.

## Télécharger

**[DiscordServerCloner.exe](https://github.com/finism/copycat/releases/latest)**, rien à installer. Windows peut afficher un avertissement SmartScreen (exécutable non signé) : « Informations complémentaires » puis « Exécuter quand même ».

## Avant de commencer

Crée un bot sur https://discord.com/developers/applications et active **Server Members Intent**. Invite-le sur les deux serveurs (source et cible) avec la permission Administrateur, ou au moins gérer les rôles, les salons et les émojis. Sinon une partie de l'export ou de l'import échouera.

## Utilisation

1. Colle le token du bot et clique sur **connecter** (ou Entrée). Les serveurs du bot s'affichent, **actualiser la liste** les recharge.
2. Choisis la source, puis **exporter la source** : un fichier JSON est créé dans `backups/`.
3. Choisis la cible, **importer vers la cible**, sélectionne le JSON et confirme.
4. Tout s'affiche dans le journal (boutons **copier** et **effacer** en haut à droite).

**vider la cible** (en rouge) supprime tous les rôles, salons et émojis de la cible, pratique pour réutiliser un serveur de test. C'est irréversible : il faut confirmer, puis retaper le nom exact du serveur.

**se souvenir du token** garde le token pour le prochain lancement, en clair dans `.copycat_token`. Ne partage jamais ce fichier. Décoche la case et reconnecte-toi pour l'oublier.

## Ce qui est copié

Nom, icône et bannière du serveur (la bannière demande assez de boosts sur la cible), rôles avec couleur, permissions et ordre, catégories, salons texte et vocaux, forums, salons de conférence, émojis, et les permissions par rôle de chaque salon.

Pas copiés : messages, membres, invitations, webhooks, threads, tags de forum, et les permissions données à un membre précis.

Sur un gros serveur l'import prend du temps : le bot attend un peu entre chaque création pour ne pas se faire limiter par Discord.

## Depuis le code

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Pour refaire le .exe :

```bash
pip install pyinstaller
pyinstaller build.spec
```

Il sort dans `dist/DiscordServerCloner.exe`, avec l'icône `assets/icon.ico`.
