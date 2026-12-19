# Format des données (data/nordique/*.json)

Tous les fichiers sont du JSON valide, UTF-8, indenté de 2 espaces. Texte en français. Dans les textes : paragraphes séparés par `\n\n`, mise en gras possible avec `**mot**` (rien d'autre : pas de HTML, pas de lien).

Les identifiants (id) sont en minuscules, sans accent, avec des tirets. Utiliser EXACTEMENT les id listés ci-dessous pour les références croisées.

## lecons.json — tableau de leçons

```json
{
  "id": "creation",
  "chapitre": 1,
  "titre": "Au commencement : Ymir et le Ginnungagap",
  "accroche": "Une phrase qui donne envie (max 140 caractères).",
  "duree": 5,
  "sections": [
    { "titre": "Le grand vide", "texte": "80 à 140 mots par section, 3 à 5 sections." }
  ],
  "a_retenir": ["3 à 5 phrases courtes"],
  "personnages": ["ymir", "audhumla", "odin"],
  "histoires": ["id d'histoires annexes liées"],
  "quiz": [
    { "q": "Question ?", "choix": ["A", "B", "C", "D"], "bonne": 0, "explication": "Une phrase." }
  ],
  "sources": ["Edda de Snorri, Gylfaginning, ch. 4-8", "Edda poétique, Völuspá, str. 3"]
}
```
4 questions de quiz par leçon, la bonne réponse pas toujours en position 0.

### Chapitres et id des leçons (dans l'ordre)
1. Les origines : `creation`, `yggdrasil`, `ases-vanes`
2. Les dieux : `odin`, `frigg`, `thor`, `loki`, `freyja`, `freyr-njord`, `tyr`, `heimdall`
3. Le monde des mythes : `geants-nains-elfes`, `enfants-loki`, `valkyries-valhalla`, `nornes-destin`
4. La fin des temps : `mort-baldr`, `chatiment-loki`, `ragnarok`, `monde-apres`

## histoires.json — tableau d'histoires annexes

```json
{
  "id": "oeil-odin",
  "titre": "Comment Odin perdit son œil",
  "accroche": "Une phrase (max 140 caractères).",
  "temps": 2,
  "texte": "180 à 350 mots, en paragraphes courts, raconté comme un conte.",
  "le_savais_tu": "Une anecdote vraie et sourcée, une ou deux phrases.",
  "personnages": ["odin", "mimir"],
  "lecon": "odin",
  "source": "Edda poétique, Völuspá str. 28 ; Edda de Snorri, Gylfaginning ch. 15"
}
```

### Id des histoires
`oeil-odin`, `odin-runes`, `hydromel-poesie`, `muraille-asgard`, `tresors-nains`, `thor-utgarda-loki`, `thor-mariee`, `peche-thor`, `thor-hrungnir`, `chevres-thor`, `fenrir-enchaine`, `pommes-idunn`, `skadi-pieds`, `njord-skadi-mariage`, `freyr-gerd`, `brisingamen`, `pari-frigg-odin`, `larmes-freyja`, `tete-mimir`, `lokasenna`, `hermod-chez-hel`, `soleil-lune-loups`, `rig-trois-peuples`, `rancon-otr`, `ask-embla`, `corbeaux-odin`, `ratatosk`, `geirrod-thor`

(`geirrod-thor` = Thor chez le géant Geirröd, Skáldskaparmál : le fleuve Vimur, Gríd lui prête ceinture, gants et bâton, les filles Gjálp et Greip.)

## personnages.json — tableau de personnages

```json
{
  "id": "odin",
  "nom": "Odin",
  "autres_noms": ["Le Père de tout", "Grímnir"],
  "groupe": "Ase",
  "role": "Dieu de la sagesse, de la guerre, de la poésie et des morts (max 80 caractères)",
  "resume": "60 à 110 mots.",
  "attributs": ["Gungnir, sa lance", "Sleipnir, cheval à huit jambes"],
  "pere": "borr",
  "mere": "bestla",
  "conjoints": ["frigg"],
  "enfants": ["baldr", "thor"],
  "monde": "asgard",
  "indices": ["indice vague", "indice moyen", "indice clair (sans dire le nom)"],
  "lecon": "odin",
  "sources": ["Edda de Snorri, Gylfaginning ch. 9"]
}
```
`groupe` parmi : `Ase`, `Vane`, `Géant`, `Créature`, `Nain`, `Norne`, `Humain`, `Autre`. `pere`/`mere` = id ou null. Ne mettre dans les liens familiaux que des id existant dans la liste ci-dessous.

### Id des personnages
odin, frigg, thor, sif, loki, sigyn, baldr, nanna, hod, tyr, heimdall, bragi, idunn, vidar, vali, forseti, ull, hermod, njord, freyr, freyja, skadi, gerd, hel, fenrir, jormungand, sleipnir, huginn-muninn, ymir, audhumla, buri, borr, bestla, surt, mimir, thjazi, thrym, utgarda-loki, aegir, ran, nornes, valkyries, nidhogg, ratatosk, kvasir, brokk-eitri, angrboda, farbauti, laufey, magni, modi, garm, ask-embla, skoll-hati

## mondes.json — les neuf mondes
`{ "id", "nom", "nom_norrois", "niveau": "haut|milieu|bas", "habitants", "description" (50-90 mots), "personnages": [id], "lieux": ["Valhalla", ...] }`
Id : `asgard`, `vanaheim`, `alfheim`, `midgard`, `jotunheim`, `svartalfheim`, `niflheim`, `muspellheim`, `hel`.

## frise.json — la grande histoire dans l'ordre
`{ "id", "titre", "texte" (25-50 mots), "lecon": id }`, 14 à 18 étapes de la création à après le Ragnarök.

## runes.json — les 24 runes du Futhark ancien
`{ "rune": "ᚠ", "nom": "fehu", "son": "f", "sens": "bétail, richesse" }` dans l'ordre du Futhark.
