# Arachnophobia mode

Mod pour **Devil May Cry 1 — Devil May Cry HD Collection**, sur PC (Steam).
Version 0.1 · Création et développement : **TakuDev**.

[English](README_EN.md) · [Accueil](README.md) · [Téléchargements](https://github.com/jojo58fr/DMC1_Arachnophobia_Mode_0.1/releases/latest)

## Ce que fait le mod

Remplace une partie centrale des deux modèles ciblés par une sphère rouge/orange et masque les autres parties de leur maillage. Les animations, les attaques et les collisions hors maillage ne sont pas modifiées.

Cette version a été testée en jeu par TakuDev, qui confirme que le remplacement fonctionne. Elle ne supprime pas encore toutes les araignées.

## Installation sans Python

1. Fermer le jeu et son lanceur.
2. Extraire entièrement le ZIP `Arachnophobia_mode_0.1_PC.zip` dans un dossier.
3. Ouvrir `Arachnophobia_mode.exe`. Aucune installation de Python n’est nécessaire.
4. Choisir `FR` dans la fenêtre. L’installateur recherche le jeu dans les bibliothèques Steam. Si nécessaire, cliquer sur **Parcourir…** et sélectionner `data\dmc1\dmc1-0.nbz` dans le dossier du jeu.
5. Cliquer sur **Vérifier**, puis **Installer** et confirmer. Attendre le message de fin avant de lancer le jeu.

Prévoir environ trois fois la taille de l’archive en espace libre. En cas d’accès refusé, fermer l’installateur et le relancer par clic droit → **Exécuter en tant qu’administrateur**.

L’installateur vérifie les empreintes des modèles, prépare une archive temporaire et contrôle son intégrité. Il conserve l’original à côté du fichier du jeu sous le nom `dmc1-0.nbz.arachno-backup`. Ne pas supprimer cette sauvegarde.

![Capture de l’installateur Arachnophobia mode — interface en anglais](docs/images/installer.png)

## Désinstallation et mise à jour

Fermer le jeu, ouvrir le même installateur, sélectionner la même archive, puis cliquer sur **Restaurer** et confirmer. La sauvegarde du prototype 0.1 utilise le même nom et reste compatible si les modèles correspondent.

Si le mod est déjà installé, restaurer avant de le réinstaller. Après une mise à jour du jeu ou une modification des mêmes modèles par un autre mod, la restauration peut être refusée : utiliser alors la vérification d’intégrité de Steam. Celle-ci peut retirer d’autres modifications du jeu.

## Limites connues

- **Petites araignées encore visibles en mission 2, juste avant la fin**, selon le retour de TakuDev. Leur correction reste à faire ; cette version ne les modifie pas.
- Les cinématiques ne sont pas modifiées. Les effets et les attaques restent d’origine.
- Le patch cible uniquement `Emd/em00.emd` et `Emd/em001.emd`, pour les empreintes reconnues. Les autres versions du jeu ne sont pas garanties compatibles.

## Crédits

**TakuDev** — création, développement du mod et tests en jeu.
Devil May Cry et ses ressources appartiennent à leurs ayants droit respectifs. Mod non officiel. Aucun fichier original du jeu n’est distribué dans ce paquet.

## Sources et compilation

Les sources sont conservées dans le dossier de développement. `installer.py` contient le moteur réversible ; `installer_gui.py` fournit la fenêtre FR/EN ; `patch.json` contient les opérations de remplacement.
Pour reconstruire le paquet sous Windows, exécuter `build.ps1` avec Python 3.10 ou plus récent installé sur la machine de développement. Le script crée un environnement de compilation local et utilise PyInstaller. Python n’est requis que pour développer/compiler, pas pour utiliser le paquet PC.
Les messages techniques détaillés du moteur restent en français, y compris dans l’interface anglaise.

## Aperçus des modèles

Voir les [aperçus des modèles originaux et de remplacement](README.md#aperçus--previews). Ils proviennent des vrais maillages locaux : ce sont des rendus sans textures ni animations, pas des captures en jeu. La pose, l’éclairage et la couleur en jeu peuvent différer.

## Transparence sur l’utilisation de l’IA

Un agent LLM, **ChatGPT 6.1 Sol**, a aidé TakuDev à comprendre rapidement la structure du jeu et à localiser les modèles 3D d’araignées afin d’y intégrer les modèles de remplacement. L’agent a aussi aidé à préparer l’installateur, les tests, les aperçus, la documentation et le dépôt. TakuDev porte le projet et a effectué les tests en jeu.

Déclaration complète : [AI_DISCLOSURE.md](AI_DISCLOSURE.md).

## Licence

Les contributions originales de TakuDev sont placées sous **CC0 1.0 Universal** : voir [LICENSE](LICENSE). Cette déclaration ne s’applique pas aux ressources, modèles, captures ou marques du jeu, ni aux composants tiers de l’exécutable. Voir [NOTICE.md](NOTICE.md).
