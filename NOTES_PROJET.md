# Birds — note de reprise du projet

À donner en début de nouvelle conversation pour reprendre le travail.

## État au 28 novembre 2026 (pour reprendre dans une nouvelle conversation)

Dire à Claude : « reprends le projet Birds, lis NOTES_PROJET.md dans le dépôt StFrantic82/Birds ». Tout est publié : l'artefact et la branche `main` contiennent le même code.

Derniers changements (25 au 26 novembre) :

- **Cartes** : Reliques OB1, OB4, OB5, OB7, OP6, OP8 et Oiseau R13 (Warlord) mis à jour ; les tags joker comptent dans tous les effets « pour chaque tag X » ; le joueur choisit l'ordre des effets de Couvée.
- **IA** : anticipation profonde + fonction de valeur apprise (voir la section IA). 82 % de victoires à 2 contre l'ancienne IA ; environ 19 manches en moyenne contre elle-même à 2. Les simulations de l'onglet Statistiques utilisent cette même IA (environ 6 s par partie) ; les anciennes simulations de l'IA simple sont conservées mais non comptées.
- **Objectifs bleus** : C02, C03, C04, C06 comptent les îles ; seuils C01 3/4 et 3, C02, C03, C05 4/5 et 4, C04 et C06 5/6 et 5. Une Étoile bleue par joueur au maximum, les seuils sont ceux du 1er, 2e, 3e… joueur à réussir.
- **Objectifs personnels « Recommandés »** : départs recalculés d'après la force des tags (tableau plus bas), 6 graines et 6 fruits au total, images `perso2/` à jour. Base : 3 Poussins en réserve + 1 sur l'île de départ ; « −1 Poussin » = 2 en réserve.

Reste à faire ou à surveiller :

- Accueil (2 décembre) : choix de langue discret FR / EN / IT en haut à droite (`.langbar`, même principe que Magister), Tutoriel et Statistiques côte à côte sous « Lancer la partie », haut de la carte plus coupé sur petit écran (`justify-content:safe center`).
- Statistiques (2 décembre) : sur GitHub Pages (pas de base), « Envoyer mes parties à l'éditeur » exporte un fichier `birds-parties-<nom>-<date>.json` (parties humaines seulement) que le joueur envoie à l'éditeur ; l'éditeur l'importe avec « 📥 Importer des parties reçues » (doublons ignorés, gardées dans le navigateur sous `birds_recv_v1`, filtre « Reçues des joueurs », bouton pour les retirer). Accepte aussi un tableau copié avec « Copier les données (JSON) ». Bouton « 🤖 Effacer les parties IA » : supprime les simulations et les parties sans humain, garde les parties humaines.
- Caravan Leader (G8) : la capacité Écaille coûte maintenant 3 Écailles (au lieu de 2) ; nouvelle image de carte (30 novembre).
- Fin de partie (30 novembre) : la fenêtre des résultats propose « Voir la table » (ferme la fenêtre ; bouton 🏆 en haut et bouton dans le cadre d'action pour la rouvrir) et « Statistiques de la partie » (tableau par joueur : Étoiles avec la manche, Colonies, objectif perso, actions, cartes en jeu, bâtiments, Runes, Anciens, nourriture… ; `gameStatsHTML` dans ui.js, lu dans l'état du jeu donc aussi pour un invité en ligne). Traduit EN / IT.
- Chameleon (A1) : la capacité à 5 Écailles fait rejouer un tour complet (et non plus une action au choix), puis la carte est sacrifiée (`p.extraTurn`, `extraTurnNow` dans engine.js, aussi dans les simulations de l'IA). Corrigé le 30 novembre.
- Jeu en ligne, mise en place avancée : l'invité ne voyait pas les objectifs proposés au draft (l'hôte envoyait l'indice au lieu de l'objectif). Corrigé le 30 novembre (`PV`/`serQ` dans ui.js).
- C01 à 3-4 joueurs : seuil corrigé à 3 3 3 3 le 30 novembre (confirmé par l'auteur, l'image était juste).
- Plateau 3-4 joueurs (15 décembre) : nouvelle illustration (nouvelle icône de Ruine, îles redessinées). Toutes les positions de `BOARDS.p34` recalées sur la nouvelle image (Poussins = carrés, bâtiments = ronds de pierre, Terrains, Ruines, Nuées, cartes, tuiles et étoiles d'objectifs) par détection d'images + corrections à la main (Montagne surtout) ; silhouettes `icons/shade_p34_*.png` et `SHADES.p34` refaites ; position de l'Étoile de Colonie par plateau (`settleOff`). Images versionnées par `IMGV` dans ui.js (à changer si une image du plateau change). Sur le nouveau plateau, les icônes autour du Chemin des Anciens ne sont pas des cases (dans l'app, le Chemin est un panneau à part). Le plateau 2 joueurs n'a pas changé.
- Étoiles des objectifs réduites (CSS `.pstar .st3`) ; carte de la rangée Montagne-Toundra décalée de 2 % vers la gauche sur les deux plateaux pour ne plus cacher les compteurs de présence de la Montagne (23 décembre).
- Étoiles de Colonie sur les Nuées réduites d'environ 20 % (CSS `.settle .st3` dans index.html), 23 décembre.
- Objectifs bleus (23 décembre) : nouveaux visuels C01-C06 (dos = 3-4 j → `_34.jpg`, face = 2 j → `_2.jpg`), valeurs inchangées. Images d'objectifs versionnées par `IMGV`.
- Plateau 2 joueurs (23 décembre) : refait dans le style du plateau 3-4 (fond nuageux, île centrale, Nuées, cadres de cartes et colonne d'objectifs repris du 3-4 ; îles 2j redessinées avec les textures du 3-4, falaises, lignes blanches, ronds de pierre, Ruines et pastilles du 3-4). Formes des îles, régions et emplacements inchangés. `p2.flock`, `p2.cards`, `p2.parch` (tuiles du 3-4, 2 étoiles au centre, tileW 9.4) et `p2.settleOff` alignés sur le 3-4. Scripts de génération dans outils/plateau2p/ (travail fait dans /home/claude/work/b2 ; à adapter si on les relance).
- Plateau 3-4 joueurs (23 décembre) : 3e version de l'illustration (Montagne en terrain volcanique, Marais repeint, symboles d'îles dans des pastilles). Ruines et emplacements de la Montagne redisposés (positions et 2 Poussins corrigés), petits recalages au Marais, Désert, Toundra et sur les ronds de pierre. Régions inchangées. `IMGV` = 20261223.
- Objectifs personnels (19 décembre) : choix Classiques / Recommandés retiré de l'accueil ; on joue toujours avec les Recommandés (`persoSet='new'` fixe dans ui.js). Le filtre des stats garde l'option pour les anciennes parties.
- Plateau 3-4 joueurs (19 décembre) : nouvelle version de l'illustration (fond, nuages autour de l'île centrale, colonne de droite sans cadres ni aide de jeu). Îles inchangées ; bâtiments (ronds de pierre) recalés de quelques pixels, tuiles et étoiles d'objectifs décalées de +0,156 % en x. `IMGV` = 20261219.
- Règles (4 décembre) : Google Doc « EN Rules » relu et corrigé (coquilles, Étoiles de l'objectif personnel et des objectifs communs, objectifs bleus en îles, Mouettes, Chemin des Anciens ; vocabulaire de la version éditée : **Terrains** Rocks / Fields / Forest au lieu d'arbres, **Ruin** et pas Lake). Livret PDF mis en page `regles/Birds_Rules_EN.pdf` (11 pages A4, anglais), bouton « 📄 Règles (PDF) » sur l'accueil. Source : `outils/regles/rules.html` ; régénérer avec `python3 outils/regles/prep.py` puis `python3 outils/regles/mkpdf.py`.
- Queen (Y14) : si vous avez un Oiseau de coût 3- en jeu, jouez gratuitement 1 Oiseau de n'importe quel coût (texte de la carte corrigé). Prince (Y10) : Oiseau de coût 4+ gratuit. Ritualist (P3) : Oiseau gratuit. Les trois ne proposent plus que des Oiseaux (avant : aussi des Reliques et des Alliés). Corrigé le 4 décembre.
- Équilibre des 10 objectifs personnels « Recommandés » (3 décembre, objectifs attribués au hasard, `col.js` option `forceAll`) : IA simple, tous entre 49,3 et 51,5 % à 2 joueurs (12 235 parties, ±2), entre 30 et 36 % à 3 joueurs (4 000, ±2,7) et 23 à 27 % à 4 joueurs (3 000, ±2,5), sans objectif fort ou faible d'un nombre de joueurs à l'autre. Vraie IA à 2 (248 parties, ±13) : 31 à 64 %, Swans 49 % (le 59 % d'avant était du hasard), Falcons le plus bas (31 % ±13, écart d'étoiles −0,75) : à surveiller, pas assez de parties pour conclure.
- L'auteur gagnait trop souvent contre l'IA : attendre son retour sur la nouvelle. Piste suivante : réentraîner `AIV` sur des parties de la nouvelle IA (`outils/vdata.js`, `outils/vfit.js`).
- Les mesures fines d'équilibrage (écarts de 1 point) ne sont possibles qu'avec l'IA simple (`NOLA=1`), 60 000 parties en 3 minutes ; la vraie IA demande environ 6 s par partie à 2 joueurs.

Outils (dossier `outils/`, à lancer avec node depuis ce dossier) : `bench.js` + `par.sh` (duel entre deux réglages d'IA), `col.js` (collecte de parties ; `NOLA=1` pour l'IA simple ; options JSON `blues`, `blueTh`, `persoRes`, `forceAll`, `force`, `neutral`), `ana.js` (objectifs bleus, rouges, personnels, sources d'Étoiles), `fam.js` (force des familles et des objectifs personnels), `vdata.js` / `vfit.js` / `feats.js` (entraînement de la fonction de valeur), `fuzz3.py` (partie complète au hasard dans le navigateur, Playwright).

## Où se trouve le jeu

- **Dépôt GitHub** : https://github.com/StFrantic82/Birds (branche `main`)
- **Jeu en ligne** : https://stfrantic82.github.io/Birds/ (GitHub Pages, branche `main`, dossier racine)
- **Artefact Claude** : https://claude.ai/artifact/DuE9tPBLhZZetNwvwLpwaQ (mêmes fichiers que le dépôt)
- Les auteurs du jeu, affichés sur l'accueil : Renato Ciervo & Andrea Robbiani

## Fichiers

| Fichier | Rôle |
|---|---|
| `index.html` | Page, styles, écran d'accueil. Les scripts sont chargés avec `?v=…` pour éviter le cache : changer ce numéro à chaque mise à jour. |
| `data.js` | Plateaux 2p / 3-4p (régions, emplacements Poussin, Ruines, arbres et bonus, emplacements de bâtiment, cases de Vol, cartes, parchemin), ombres des îles, 80 Oiseaux |
| `content.js` | 32 Alliés et 48 Reliques (données et effets), Reliques à Étoile (`COND_STARS`) |
| `cards.js` | Effets des 80 Oiseaux |
| `engine.js` | Règles, objectifs, IA (réglages dans `W(p)`), enregistrement des statistiques |
| `ui.js` | Affichage : plateau, plateau joueur, actions, accueil |
| `stats.js` | Onglet Statistiques (localStorage), simulations IA, export JSON et image |
| `i18n.js` | Traduction FR → EN appliquée à l'affichage, et moteur de traduction commun |
| `i18n_it.js` | Traduction FR → IT (mêmes motifs que l'anglais) |
| `train-worker.js` | Entraînement de l'IA en arrière-plan (Web Worker), lancé depuis Statistiques |
| `peerdb.js` | Jeu en ligne hors de claude.ai : imite l'API « db » au-dessus d'une connexion directe PeerJS |
| `cards/`, `obj/`, `perso/`, `icons/` | Images des 160 cartes (+ `S1`–`S4` : Mouettes niveaux 1 à 4), tuiles d'objectifs, objectifs personnels, icônes et pions |

## Vocabulaire (FR / EN / IT)

**Nuée / Flock / Stormo** (ancien nom FR : Vol), Couvée / Brood, S'étendre / Expand, Récolter / Gather, Construire / Build, Nid / Nest, Sanctuaire / Shrine (ancien nom : House), Atelier / Workshop (ancien nom : Outpost), Chemin des Anciens / Elders' Path, **Rune / Amulet** (jetons, ancien nom : Rune), **Relique / Relic** (cartes rangées dans les Sanctuaires), Écaille de dragon / Dragonscale, Colonie / **Settlement**, Ruine = Ruin (ancien nom : Lake), Discover = Expand.
Italien : Poussin / Pulcino, Œuf / Uovo, Nid / Nido, Sanctuaire / Santuario, Atelier / Laboratorio, Chemin des Anciens / Sentiero degli Antichi, Couvée / Covata, Mouette / Gabbiano, Écaille / Scaglia, Colonie / Colonia.

## Règles validées avec l'autrice

- **Mise en place** : 25 marqueurs Œuf/Poussin par joueur (2 Œufs, 3 Poussins, 1 Poussin sur l'île de départ, 19 en réserve). 4 tuiles de départ : Marais, Jungle, Désert, Toundra. **À 2 joueurs** : 1 Poussin neutre dans la région de départ de la Montagne et 1 dans celle de la Prairie. Rien de spécial à 3-4 joueurs.
- **Objectif personnel** : 2 cartes proposées, 1 gardée. 1 Étoile quand le total des deux tags atteint 5, une autre à 9 (tags joker compris). Les ressources du bas de la carte sont gagnées tout de suite.
- **Objectifs communs** : 1 tuile rouge et 1 bleue, avec les seuils du bas des tuiles. Chaque seuil est pris dans l'ordre, 1 Étoile par joueur et par tuile. Les objectifs de coût comptent toutes les cartes en jeu et les Mouettes (coût = niveau). Experienced Watchers = **total** de Poussins dans des régions avec Ruine.
- **Bâtiments** : construction **dans n'importe quel ordre**. Les effets « build your cheapest… » gardent le moins cher. Chaque bâtiment touche 2 régions. Nid 1 = 3 poussins + 1 graine, Nid 2 = + 2 graines, Nid 3 = + 3 graines (corriger l'annexe des règles, qui dit 2).
- **Nids** : 2 Œufs chacun, 3 avec l'Rune Nid. Le surplus d'Œufs pondus est perdu. La Couvée fait éclore tous les Œufs, puis pond.
- **Sanctuaires** : capacité 2 / 3 / 4 / 5 en **taille** (somme des coûts des Reliques), +1 avec l'Rune. Poser une Relique est gratuit.
- **Reliques à Étoile** : l'Étoile est posée sur la carte, puis rejoint le plateau quand la condition est remplie.
- **Mouettes** : 4 niveaux. Niv. 1 : Couvée = 1 Œuf. Niv. 2 : + 1 case Anciens. Niv. 3 : + tag joker. Niv. 4 : en l'atteignant (une seule fois), retirer de son plateau le bâtiment le moins cher **du type de son choix**. Gagner une Mouette = en prendre une nouvelle au niveau 1 **ou** en améliorer une. Une Mouette compte comme un Oiseau de coût égal à son niveau.
- **Chemin des Anciens** : 12 cases, piste infinie. Case 3 : nourriture au choix. Case 5 : gagner ou améliorer une Mouette. Case 7 : Rune. Case 9 : 1 Poussin ou jusqu'à 2 Écailles. Case 12 : Étoile. L'affichage commence à 0, la case de départ devient 12 après un tour.
- **Chameleon** : ◈ 5 Écailles = rejouer un tour complet, puis sacrifier la carte.
- **Sacrifier** = détruire une de ses cartes en jeu (une Mouette compte). **Défausser** = depuis la main.
- **Search the next X cards** : garder 1 carte, défausser les autres. Archivist = deux recherches de 3.
- **Supply Crate** : pour chaque Oiseau joué, on peut dépenser 1 graine ou 1 fruit pour réduire son coût de 2.
- **Multiplicateurs de tags** (« for each X tag », ex. B10, P7, R4) : les tags joker (Mouettes niv. 3+, Rune joker, cartes joker) comptent.
- **Couvée** : les Œufs éclosent d'abord, puis le joueur choisit l'ordre des effets (Nids, Atelier, chaque Mouette, chaque carte).
- **Étoile éclair** = « lorsque vous gagnez une Étoile ». Les cartes Feather Pouch, Messenger Pouch et Shadow Cloak ont été corrigées dans ce sens (fichiers fournis).

## Ce que fait l'application

- 2 à 4 joueurs humains ou IA sur le même écran (2 joueurs par défaut), choix de la couleur (rouge, bleu, blanc, violet), FR / EN / IT. IA toujours au niveau le plus fort et sans temps d'attente.
- **Jeu en ligne** (uniquement dans l'artefact sur claude.ai, pas sur GitHub Pages) : l'hôte crée une partie et obtient un code de 4 caractères, les amis rejoignent avec ce code ; places vides complétables par des IA. L'appareil de l'hôte fait tourner le moteur et les IA ; l'état est partagé par la base de l'artefact (`games/<code>`, `joins/<id>`, `acts/<id>`). Les amis doivent avoir l'artefact partagé en Contributeur ou Éditeur. Si l'hôte ferme la page, la partie s'arrête.
- **Ergonomie** : zone d'action et main toujours visibles en bas de l'écran ; onglets par joueur (cartes en jeu, Mouettes en cartes, plateau joueur) ; choix des cartes directement dans la main ; icônes des bâtiments à la couleur du joueur ; Poussins du plateau perso en grille ; bouton Accueil (double clic).
- **Annuler** : « ↶ Annuler mon dernier choix » (Ctrl+Z) jusqu'au début de son tour ; le tour se termine par « Finir le tour » (Entrée). Fonctionne par instantané de l'état + rejeu des choix (`Game.takeTurnUndoable`).
- **Écailles** : utilisables avant l'action, entre deux cartes jouées et en fin de tour.
- **Statistiques partagées** (artefact claude.ai) : les autres joueurs peuvent envoyer leurs parties (bouton en fin de partie, ou « Envoyer mes parties à l'auteur » dans Statistiques) ; elles arrivent dans la base (`sharedstats/<id de partie>`) et le propriétaire les voit avec le filtre « Reçues des joueurs ». En ligne, chaque invité reçoit aussi l'enregistrement de la partie.
- **Entraînement de l'IA** (Statistiques) : à chaque génération, un challenger aux réglages légèrement modifiés affronte l'IA actuelle ; adopté s'il gagne nettement plus que sa part attendue (seuil : +4 pts et 1,6 écart-type), option « parties rapides ». Les réglages adoptés sont enregistrés dans le navigateur (`birds_aiw`) et, sur claude.ai, partagés avec tous les joueurs (`ai/best` dans la base) ; bouton pour revenir aux réglages d'origine. Les poids passent par `window.AIW` (lu par `W(p)`).
- **Statistiques** : résumé par tag (icônes) = moyenne des écarts de victoire des cartes du tag, pondérée par le nombre de parties ; ligne « Sans tag » (Alliés et Reliques sans tag). Page des statistiques en FR / EN / IT.
- Plateau avec pions en bois, ombre sur les îles hors de portée du Vol, présence par île, parchemin avec les tuiles et les Étoiles.
- Plateau joueur complet : bâtiments, Œufs dans les Nids, Poussins, Runes, Étoiles, Reliques glissées sous les Sanctuaires, objectif personnel glissé au-dessus.
- Boutons d'action avec icônes, sous le Chemin des Anciens. Aide de jeu.
- **Statistiques** : parties enregistrées dans le navigateur, simulations IA, Étoiles par source, objectifs, bâtiments, Runes, Colonies, cartes (taux de victoire, aperçu au survol), export JSON et image.

## IA (réglages dans `engine.js` : `AIW_CLASSIC`, `AIW_TRAINED`, fonction `W(p)`)

Depuis novembre 2026 : poids appris par auto-apprentissage (parties IA contre IA, `AIW_TRAINED`) + **anticipation** : avant chaque action principale, elle simule 3 fins de partie pour ses 6 meilleurs choix (mains adverses et pioche redistribuées au hasard) et garde le plus gagnant (`aiMainLookahead`, `rollout`). Résultat à 2 joueurs : 6 Étoiles vers la manche 21,7 (contre 26 avant), 85 % de victoires contre l'ancienne IA, environ 0,25 s de réflexion par tour.

Depuis le 26 novembre 2026 : **anticipation profonde** (`takeTurnDeep`, `aiDeep`, `rollout2`). Chaque décision du tour de l'IA (action principale, carte à jouer, carte gardée, sacrifice, ordre de Couvée…) est évaluée par simulations : on rejoue le début du tour (graine aléatoire + liste des choix déjà faits), on force l'option testée, on simule 3 tours de table puis on note la position avec une **fonction de valeur apprise** (`AIV`, `winProb` : régression softmax sur 22 caractéristiques, entraînée sur 3 000 parties IA contre IA). Mêmes tirages pour toutes les options comparées, élimination progressive des moins bonnes. Réglage dans `ui.js` (`io.lookahead`). Mesures : 82 % de victoires à 2 contre l'IA précédente (100 parties), 85 % à 3 contre deux IA sans anticipation (56 % avant), environ 0,3 s par tour. Essais non retenus : simuler toutes les décisions jusqu'à la fin de partie (43 %, trop de bruit) ; tripler le nombre de simulations (+5 points seulement, non significatif). Piste suivante : réentraîner `AIV` sur des parties de la nouvelle IA.


Vise les Colonies, récolte ce qui débloque les cartes de sa main, saisit les Étoiles immédiates (« tempo »), couve surtout sans Poussins (double Couvée en fin de partie si elle rapporte une Étoile). Elle choisit ses Runes selon le contexte (joker en priorité) et ses Mouettes aussi (améliorer par défaut, gagner selon les objectifs, les Œufs ou les sacrifices). Elle sacrifie l'élément qui lui coûte le moins, construit de grands Sanctuaires quand les Reliques comptent, et poursuit ses objectifs (personnel, rouge, bleu, Reliques à Étoile).
Durée moyenne entre IA : environ 23 manches à 2 joueurs, 21,3 à 3, 20,8 à 4. Les parties humaines durent environ 20 manches.

## Ressources de départ des objectifs personnels : deux jeux au choix

Sur l'accueil, « Objectifs personnels : Classiques / Recommandés » (Recommandés par défaut, choix mémorisé). Classiques = ressources de la règle d'origine, images `perso/`. Recommandés = tableau ci-dessous, images `perso2/` (fournies par l'auteur). Dans `engine.js`, chaque objectif a `res` (classique) et `resNew` (recommandé) ; option de partie `persoSet`. Les statistiques enregistrent le jeu utilisé (`pset`) et ont un filtre « Objectifs perso ».

Recommandés — tous les joueurs commencent avec 2 Œufs et 3 Poussins ; l'objectif choisi ajoute (ou retire) :

| Objectif | Tags | Départ |
|---|---|---|
| Robins | Academy + Legion | +1 Poussin, 1 Ancien, 2 vers, 1 fruit |
| Swans | Academy + Court | Mouette, −1 Poussin, 1 ver |
| Storks | Academy + Guild | −1 Poussin, 2 graines, 1 Ancien, 1 ver, 1 Rune |
| Ravens | Academy + Circle | 1 graine, 1 ver, 1 fruit, 1 Rune |
| Eagles | Legion + Court | Mouette, −1 Poussin, 1 fruit |
| Kingfishers | Legion + Guild | 1 Ancien, 2 vers, 1 graine, 1 fruit |
| Falcons | Legion + Circle | +1 Poussin, 1 graine, 1 Rune |
| Woodpeckers | Court + Guild | 2 Anciens, 3 vers |
| Owls | Court + Circle | 3 vers, 1 graine, 1 fruit |
| Magpies | Guild + Circle | +1 Poussin, 1 Ancien, 2 vers, 1 fruit (sans Mouette) |

Contraintes : autant de graines que de fruits (6 et 6), 3 objectifs à Rune et 2 à Mouette au plus, combinaisons toutes différentes. Total : 39 éléments (32 dans la règle d'origine) ; l'écart vient surtout de Magpies, dont la Mouette (1 élément mais environ 4 nourritures de valeur) est remplacée par plusieurs éléments. Totaux : 16 vers, 6 graines, 6 fruits, 2 Mouettes, 6 Anciens, 3 Runes, Poussins +3 / −3. Les 10 combinaisons sont toutes différentes. Magpies a perdu sa Mouette (une Mouette vaut environ 4 nourritures, surtout grâce à ses améliorations : +12,1 pts, contre +5,4 pts si elle reste bloquée au niveau 1).
Résultat (14 000 parties IA contre IA à 2 joueurs, version finale) : chaque objectif gagne entre 47,8 % et 51,8 % quand il est choisi (objectifs classiques : 42 % à 62 %). L'écran de choix affiche aussi la ligne « Départ ».

Valeur mesurée d'une ressource ajoutée au départ (gain de victoire, 2 joueurs) : Mouette +12,5 pts ; graine +4,2 ; +1 Poussin +4,1 ; case des Anciens +3,5 ; ver +2,2 ; fruit +2,1 ; Rune +1,7 ; −1 Poussin −4,9. Ces valeurs ne s'additionnent qu'approximativement : l'équilibre final a été réglé par simulations successives. Outils : `train/` (non versionné) — `extra.js` (valeur d'une ressource), `pv_run.sh` (équilibre des objectifs).

## Points ouverts

1. **Ressources de départ des objectifs personnels** : la Mouette de départ vaut à elle seule environ 12 à 15 points de victoire (Magpies 44 %, Swans 42 %, Storks 26 %). La meilleure variante testée, sans Mouette et avec 1 ver + 1 nourriture par famille (graine pour l'Academy et la Court, ver pour la Legion et le Circle, fruit pour la Guild), ramène les victoires entre 29 et 37 %. **À faire** : proposer et simuler une variante qui garde des cases du Chemin des Anciens au départ (demande de l'autrice). Rien n'est encore appliqué dans le jeu.
2. **Objectifs bleus (26 novembre 2026)** : C02, C03, C04 et C06 comptent désormais les **îles** où le joueur a au moins 1 Poussin dans une région du type voulu (avant : le nombre de Poussins) — `islandsWith`, `blueNew` pour l'IA. Seuils : C01 3/4 à 2 joueurs, 3 à 3-4 (corrigé le 30 novembre) ; C02, C03, C05 4/5 et 4 ; C04 et C06 5/6 et 5 (un cran de plus, car chaque joueur démarre avec 1 Poussin dans une région grise à Ruine). Mesures avec la vraie IA, manche où le 1er puis le dernier joueur réussit, à 2 joueurs : C01 7 / 14 ; C02 7,5 / 18 ; C03 7 / 14 ; C04 6 / 12 ; C05 13 / 18 ; C06 7 / 14,5 (avec 4/5, C04 et C06 tombaient aux manches 3 / 8).
4. **Objectifs personnels calculés d'après la force des tags (26 novembre 2026, **appliqué** ; les 10 images `perso2/` ont été remplacées par celles de l'auteur ; version finale à 6 graines et 6 fruits : Falcons +1 Poussin, 1 graine, 1 Rune ; Woodpeckers 2 Anciens, 3 vers ; 49,6 à 50,6 % à 2 joueurs sur 60 000 parties)**. Méthode : objectif attribué au hasard (option `forcePerso`), IA simple pour la précision (30 000 à 60 000 parties à 2, marge ±1). Force propre des tags, tous avec le même départ (1 ver, 1 graine, 1 fruit) : de 48,7 % (Kingfishers) à 52,0 % (Owls) ; effet par famille : Court +0,8, Circle +0,6, Academy −0,2, Guild −0,6, Legion −0,7. Départs actuels : 49,0 à 51,5 % sauf Owls 46,9 %. Proposition testée (49,1 à 50,9 % à 2 joueurs) : Owls 3 vers, 1 graine, 1 fruit ; Eagles Mouette, −1 Poussin, 1 fruit ; Woodpeckers 2 Anciens, 1 ver, 1 fruit ; Magpies +1 Poussin, 1 Ancien, 2 vers, 1 fruit ; Falcons +1 Poussin, 2 vers, 1 Rune. Remplacer un ver par une graine vaut environ +5 points (Magpies 47,7 → 52,8 %).
3. **Objectifs personnels avec la vraie IA** (396 parties à 2) : tous entre 44 % et 59 % de victoires, marge ±11. Les deux objectifs à Mouette (Swans, Eagles) : 59 % ±8 à eux deux ; réduits à « Mouette, −1 Poussin » seuls : 43 % ±9. Rien de modifié : l'écart est trop proche de la marge. Outils : `outils/col.js` (collecte, options `blue`, `blueTh`, `persoRes`, `forcePerso` du moteur) et `outils/ana.js`.
3. **Prairie** : île la moins colonisée (grande île, pas une île de départ, bonus peu attractifs).
4. **Jeu en ligne entre amis** : fait, sur claude.ai (base de l'artefact) **et** sur GitHub Pages (connexion directe entre navigateurs, WebRTC via PeerJS chargé depuis unpkg.com, `peerdb.js` ; le code de partie sert d'adresse `birds-v1-CODE` ; aucun compte ni serveur à gérer). Sur GitHub, une partie se joue entre joueurs passant tous par GitHub ; certains réseaux très fermés (entreprise, certains mobiles) peuvent bloquer la connexion directe. L'envoi des statistiques à l'auteur reste réservé à claude.ai.
5. **Choix des cartes par l'IA** : c'est son point faible.
6. **Icône officielle « Déplacer la Nuée »** : en attente, le pion Nuée sert à la place.
7. **Tutoriel** : prévu (partie guidée avec bulles, FR / EN / IT), pas encore fait.

## Méthode de travail

À chaque changement : tests (simulations Node, partie en cliquant au hasard dans le navigateur, scan des versions anglaise et italienne), puis **les deux en même temps** : publication de l'artefact **et** commit + push sur `main` de ce dépôt, avec les mêmes fichiers. Ne jamais publier l'un sans l'autre.

### Critère d'adoption de l'entraînement (objectif : finir vite)
Le challenger est adopté s'il gagne nettement plus que sa part attendue (> attendu + max(4 %, 1,6 σ)), OU s'il est aussi fort (≥ attendu − 2 %) et atteint ses 6 étoiles au moins 1/3 de manche plus tôt que l'IA actuelle dans les mêmes parties (6 étoiles non atteintes = fin de partie + 3). Pas d'option « Parties rapides » : la vitesse fait toujours partie du critère. Le journal affiche « 6 étoiles : challenger / actuelle ».

### Statistiques : durée, rythme, boule de neige, ouverture, économie
- Durée des parties : histogramme des manches, % ≤ 18 manches (jaune), médiane/min/max.
- Rythme des étoiles : manche moyenne de la k-ième étoile (tous/gagnants/perdants), écart avec la précédente, % qui l'atteignent.
- Effet boule de neige : leader unique à mi-partie (étoiles au round floor(manches/2)) → % victoire, % remontées, % sans leader ; écart final 1er-2e.
- Ouverture : vitesse des étoiles par objectif personnel (1re/3e/6e étoile) ; 1re action et 2 premières actions (p.acts.seq, codes E/G/B/N/P/C) avec % victoires et manche de la 6e étoile.
- Économie : p.eco {start, harvest, gain, spent} + left (nourriture restante), chicks, supply (réserve), eggs.

### IA : étoiles des cartes (poids `cgoal`, 2 par défaut dans AIW_TRAINED)
`condGap(p,id)` mesure l'écart à la condition des Reliques à étoile (OB6, OB7, OG7, OP6, OR6, OR7, OY6, OY7) ; `cgB(p,id,d)` donne un bonus aux actions qui rapprochent de l'étoile (constructions, Mouettes, Runes via S'étendre, Alliés, coût des Oiseaux, tags), fort quand l'action la complète. `starCardValue` valorise la pose d'une carte à étoile selon sa faisabilité (Reliques conditionnelles, Soul Reliquary, Provision Cache, Black Codex, Guild Treasury, Ant). Écailles placées en priorité sur Guild Treasury ; besoin de nourriture pour Provision Cache. cgoal:0 = ancien comportement.
Mesure (IA rapide, 2 j) : étoiles de cartes 0,14 → 0,23 par joueur ; en duel contre l'ancienne IA 52,1 % (2 000 parties, 2 j), 34,6 % à 3 j. Restent difficiles : Master's Diploma (4 Nids), Alliance Charter (4 Alliés), Command Insignia (Mouettes niveau total 6), Soul Reliquary (rarement payable).

### Statistiques : bouton « Enregistrer en PDF »
`buildStatsPdf` lit la page de stats affichée (#statsbody : h3/h4/p/tableaux/cartes de chiffres/histogramme) et écrit un PDF texte A4 à la main (Helvetica WinAnsi, barres et histogramme en rectangles, en-têtes de tableau répétés, pied de page « Birds - Statistiques - date » + n/N). Aucune bibliothèque externe (la 1re version via html2canvas échouait sur claude.ai). Téléchargement direct + lien de secours.

### Tutoriel guidé (tuto.js)
Bouton « 🎓 Tutoriel : apprendre à jouer » sur l'accueil → partie à 2 (Vous contre IA, IA sans anticipation, 650 ms par coup, objectifs recommandés, non comptée dans les stats : `g.noStats`). La Mouette (icons/seagull.png) guide en 38 étapes FR/EN/IT : intro, objectif perso, plateau, présence/colonies, résumé joueur, objectifs communs, tour 1 Nuée + S'étendre, tour 2 Nuée + Récolter, tour 3 Jouer des cartes (sinon Nuée), tour 4 Couvée, tour 5 Nuée + Construire, puis Chemin des Anciens, Mouettes/Runes, Écailles/étoiles de cartes, fin de partie, boutons du haut, jeu libre avec conseils ponctuels (1re étoile, colonie, capacité Écaille prête, fin déclenchée, limite de main, Mouette, Rune).
Mécanique : étapes `btn` (bloque le jeu, voile), `ask` (reconnaît la question du moteur par son titre ; `off(q,o)` grise les options hors leçon ; si rien d'autorisé n'est possible, tout est permis), `wait` (tour de l'IA). `sync()` suit la question en cours (avance, ou revient au début du bloc après « Retour »). Questions hors scénario : bulle générique. ui.js appelle `BirdsTuto.off/answered/log/draw` ; texte des bulles exclu de la traduction (classe `.notr`).

### Icônes d'îles et de ressources dans les textes ; Écailles lisibles ; tutoriel v2
- `icons/isl_<île>.png` (silhouettes découpées du plateau 2 j). `FMT(s)` (ui.js) traduit puis remplace noms d'îles (FR/EN/IT) et « N ver/graine/fruit/poussin/œuf » (+ « 1 nourriture au choix ») par des icônes : titre de la question, options (paiements inclus) et journal. Le résultat est en `.notr` (pas retraduit).
- Écailles sur les cartes : une seule écaille à contour blanc + pastille numérotée (cartes et Reliques).
- Tutoriel : cadre de surbrillance à l'intérieur de la cible ; bulle placée pour éviter la cible et les zones cliquables (choix, main, plateau) ; zooms du plateau joueur (Couvée 1-2-3, zone des Ateliers), visuels des 4 Mouettes et d'une carte à Écailles.

### Mise en place avancée (option de l'accueil « Mise en place : Standard / Avancée », localStorage birds_adv)
L'île de départ est imprimée sur le plateau joueur (attribuée au hasard parmi Marais/Jungle/Désert/Toundra, comme en standard). `opts.advanced` → `Game.advancedSetup()` : 8 cartes chacun ; N+1 objectifs personnels révélés et draftés dans l'ordre inverse du tour (du dernier joueur au 1er), le dernier retourne à la boîte ; chaque joueur reçoit les ressources de départ de son objectif dès qu'il l'a choisi (dans l'ordre du draft) ; puis chacun garde 4 cartes (défausse 4). À 2 joueurs, Poussins neutres en Montagne et Prairie. Stats : champ `adv`. Le tutoriel force la mise en place standard.

### Règle de mise en place (version du 23/11/2026)
25 Poussins par joueur ; Nuée + 1 Poussin sur l'île indiquée sur le plateau joueur (Marais/Jungle/Désert/Toundra) ; l'objectif personnel indique le nombre de Poussins (zone Poussins) et d'Œufs (Nid en haut à gauche) de départ — dans l'app : 3 Poussins ± le « Poussin » de l'objectif, 2 Œufs ; puis ressources de l'objectif (nourriture, Mouette niveau 1, +1 Chemin des Anciens, Rune sur l'emplacement au choix — celui du haut coûte 1 graine ou 1 fruit).

Plateau joueur : icône de l'île de départ (p.startIsl) dans un rond, à gauche de la séquence de Couvée.
