/* Le registre des mythologies. Chacune a son fichier js/mythos/<id>.js et son dossier data/<id>/.
   Pour en ajouter une : voir docs/AJOUTER-UNE-MYTHOLOGIE.md. */
const REG = {}, MYTHOS = {}, SIGLE = {};
function mythologie(id, x) { REG[id] = x; MYTHOS[id] = x.nom; SIGLE[id] = x.sigle; }
const parMytho = k => Object.fromEntries(Object.entries(REG).map(([id, x]) => [id, x[k]]));
