# Arachnophobia mode

Un mod de **TakuDev** pour **Devil May Cry 1 — HD Collection**, sur PC / Steam.

[Guide français](README_FR.md) · [English guide](README_EN.md) · [Téléchargements / Downloads](https://github.com/jojo58fr/DMC1_Arachnophobia_Mode_0.1/releases/latest)

Le mod remplace les maillages arachnéens ciblés par une sphère rouge/orange. La version 0.1 a été testée en jeu par TakuDev. **Les petites araignées de la mission 2 restent visibles ; les cinématiques sont inchangées.**

Replaces the targeted spider-like meshes with a red/orange sphere. Version 0.1 was tested in game by TakuDev. **Small spiders in mission 2 remain visible; cutscenes are unchanged.**

## Installer / Install

Télécharger le ZIP PC depuis les [Releases](https://github.com/jojo58fr/DMC1_Arachnophobia_Mode_0.1/releases/latest), l’extraire, puis ouvrir `Arachnophobia_mode.exe`. Interface FR/EN, sauvegarde automatique et restauration. **Python n’est pas requis.**

Download the PC ZIP from [Releases](https://github.com/jojo58fr/DMC1_Arachnophobia_Mode_0.1/releases/latest), extract it, then open `Arachnophobia_mode.exe`. FR/EN interface, automatic backup and restore. **No Python installation required.**

![Capture de l’installateur Arachnophobia mode / Arachnophobia mode installer screenshot](docs/images/installer.png)

## Aperçus / Previews

Rendus des vrais maillages patchés, sans textures ni animations. Ce ne sont pas des captures en jeu ; la couleur, la pose et l’éclairage peuvent différer.

Renders of the actual patched meshes, without textures or animation. These are not in-game screenshots; color, pose and lighting may differ.

| `em00.emd` | `em001.emd` |
| --- | --- |
| ![Replacement mesh em00](docs/images/em00-replacement.png) | ![Replacement mesh em001](docs/images/em001-replacement.png) |

<details>
<summary>Modèles originaux / Original models — araignées visibles / visible spiders</summary>

![Original mesh em00](docs/images/em00-original.png)
![Original mesh em001](docs/images/em001-original.png)

</details>

## Transparence IA / AI disclosure

Un agent LLM, **ChatGPT 6.1 Sol**, a aidé TakuDev à comprendre rapidement la structure du jeu et à localiser les modèles 3D d’araignées pour y intégrer les modèles de remplacement. Il a aussi aidé à préparer l’installateur, la documentation et le dépôt. TakuDev porte le projet et a réalisé les tests en jeu.

The LLM agent **ChatGPT 6.1 Sol** helped TakuDev quickly understand the game’s structure and locate the 3D spider models for integration of replacement models. It also helped prepare the installer, documentation and repository. TakuDev leads the project and performed the in-game tests.

Déclaration complète / Full disclosure: [AI_DISCLOSURE.md](AI_DISCLOSURE.md).

## Développement / Development

Windows, Python 3.10+:

```powershell
python -m unittest -v test_installer
.\build.ps1
```

Le ZIP prêt à distribuer est généré dans `dist/`. Les fichiers du jeu et les sauvegardes ne sont jamais inclus dans le dépôt. Voir [CONTRIBUTING.md](CONTRIBUTING.md) pour contribuer et [CHANGELOG.md](CHANGELOG.md) pour l’état de la version.

The distributable ZIP is generated in `dist/`. Game files and backups are never included in the repository. See [CONTRIBUTING.md](CONTRIBUTING.md) and [CHANGELOG.md](CHANGELOG.md).

## Licence / License

**CC0 1.0 Universal** pour les contributions originales de TakuDev. [Texte complet / Full text](LICENSE).

Les ressources, modèles et marques de Devil May Cry restent la propriété de leurs ayants droit. Les aperçus des ressources du jeu et les composants tiers de l’exécutable sont exclus de cette déclaration CC0. Mod non officiel, sans affiliation avec Capcom. Aucun fichier original du jeu n’est distribué.

**CC0 1.0 Universal** for TakuDev’s original contributions. Game assets, models and trademarks remain the property of their respective rights holders. Game asset previews and third-party executable components are excluded from this CC0 dedication. Unofficial mod, unaffiliated with Capcom. No original game files are distributed.

Voir / See [NOTICE.md](NOTICE.md).
