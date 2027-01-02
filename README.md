<p align="center"><img src="captures/en-jeu.png" width="820" alt="Fox Craft 360, pack Automne des renards"></p>

# Fox Craft 360

*Par FoxFlashFR. [English below](#english).*

<a href="https://recomplauncher.com"><picture><source media="(prefers-color-scheme: dark)" srcset="https://recomplauncher.com/assets/press/launcher/badge-light.svg"><img alt="Get it on RecompLauncher" src="https://recomplauncher.com/assets/press/launcher/badge-dark.svg" height="48"></picture></a>

Minecraft: Xbox 360 Edition sur PC, à partir de **ton propre disque**.

**Aucun fichier du jeu n'est fourni**, ni ici, ni dans les releases. L'appli lit ton disque, traduit le jeu puis le compile sur ton PC. Le résultat est pour toi : ne le partage pas.

## Jouer

1. Prends le `.zip` dans les [Releases](../../releases/latest) et sors **tout** dans un dossier.
2. Ouvre `Fox Craft 360.exe`, page MES FICHIERS, et choisis l'image (`.iso`) de ton disque. Ajoute la dernière mise à jour (TU75) si tu l'as.
3. PRÉPARER LE JEU, puis JOUER. La préparation se fait une seule fois : quelques minutes sur un PC récent, plus sur un vieux.

Avec **RecompLauncher**, tout ça se fait depuis sa page : le `.zip` contient `recomplauncher.json`.

## Ce que ça apporte

- Une vraie appli au clavier, à la souris et à la manette, en français et en anglais.
- Ultrawide, DLSS, FSR 3.1, TAA, FXAA, images par seconde débloquées.
- Quatre joueurs en écran partagé, et jeu en ligne entre amis avec un code.
- Profils, copies de secours des mondes, captures, succès, compteur (F9).
- 48 skins (dont les packs Hiver et Halloween) et 6 packs de textures originaux, à choisir dans les menus du jeu.
- Tes propres skins et packs de textures.

## Ce qu'il faut

- Windows 10 ou 11, 64 bits.
- Une carte graphique avec Vulkan 1.2.
- 4 Go libres, et ton disque de Minecraft: Xbox 360 Edition.

## Merci

- **[MCX360 Edition](https://github.com/DevZer0D4Y/MCX360-EDITION)**, par DevZer0D4Y (BSD 3-Clause) : la base de la partie jeu.
- **[ReXGlue](https://github.com/rexglue/rexglue-sdk)** et **Xenia** : le traducteur et le moteur. Nos changements sont dans `moteur/rexglue.patch`.
- **[Pixel Perfection CE](https://github.com/Athemis/PixelPerfectionCE)**, par XSSheep et ses contributeurs (CC BY-SA 4.0) : les dessins de départ des 6 packs de textures. Nos versions transformées sont sous la même licence.
- SDL, Dear ImGui, Monocraft, AMD FidelityFX, NVIDIA DLSS (© NVIDIA Corporation), Zig. Détails dans `moteur/licences.txt`.

## Fabriquer soi-même

Sous Ubuntu 24.04 : `bash construire.sh` (la liste des paquets est en haut du fichier). Chaque release est fabriquée par GitHub à partir de ce dépôt.

## English

Minecraft: Xbox 360 Edition on PC, from **your own disc**. **No game files are included**, here or in the releases: the app reads your disc, translates the game and builds it on your PC. The result is for you only, please don't share it.

Unzip everything from the [latest release](../../releases/latest), open `Fox Craft 360.exe`, go to MY FILES, choose your disc image, then SET UP THE GAME. With **RecompLauncher**, the setup runs from the game's page.

---

Minecraft est une marque de Mojang et Microsoft. Projet de fans, ni officiel ni approuvé par eux. / Minecraft is a trademark of Mojang and Microsoft. Fan project, neither official nor approved by them.
