// Reçoit une contribution (code et/ou fichiers), la vérifie, puis ouvre une Pull Request.
// Variables d’environnement (Netlify) : GITHUB_TOKEN, GITHUB_REPO (ex. "haydenv2710-debug/Claude-Vault")

const API = "https://api.github.com";
const CATEGORIES = ["roblox", "minecraft", "outil", "lecon", "autre"];
const TEXTE = ["lua", "luau", "js", "ts", "py", "json", "mcfunction", "md", "txt", "html", "css",
  "yml", "yaml", "toml", "java", "kt", "cs", "csv", "rbxmx"];
const BINAIRE = ["rbxm", "png", "jpg", "jpeg", "gif", "webp", "ogg", "mcpack", "mcaddon", "mcstructure"];
const IMAGES = ["png", "jpg", "jpeg", "gif", "webp"];
const MAX_TOTAL = 4 * 1024 * 1024; // fichiers joints, tous ensemble
const MAX_APERCU = 2 * 1024 * 1024;
const SECRETS = [
  /ghp_[A-Za-z0-9]{20,}/, /github_pat_[A-Za-z0-9_]{20,}/, /sk-[A-Za-z0-9_-]{20,}/,
  /AKIA[0-9A-Z]{16}/, /-----BEGIN [A-Z ]*PRIVATE KEY-----/,
  /(api[_-]?key|secret|token|password)\s*[:=]\s*["'][^"']{8,}["']/i,
];
const essais = new Map(); // limite simple par IP (au mieux : la mémoire est vidée quand la fonction s’endort)

const slug = (s) => s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "")
  .replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "").slice(0, 50);
const extension = (nom) => nom.split(".").pop().toLowerCase();
const nomValide = (nom) => /^[A-Za-z0-9_-][A-Za-z0-9_.-]{0,59}$/.test(nom) && nom.includes(".");

// Vérifie que le contenu correspond bien à son extension (pas un exécutable renommé).
function signatureOk(ext, b) {
  const s = (a, z) => b.subarray(a, z).toString("latin1");
  if (ext === "png") return b.subarray(0, 4).equals(Buffer.from([0x89, 0x50, 0x4e, 0x47]));
  if (ext === "jpg" || ext === "jpeg") return b.subarray(0, 3).equals(Buffer.from([0xff, 0xd8, 0xff]));
  if (ext === "gif") return s(0, 4) === "GIF8";
  if (ext === "webp") return s(0, 4) === "RIFF" && s(8, 12) === "WEBP";
  if (ext === "rbxm") return s(0, 8) === "<roblox!";
  if (ext === "rbxmx") return b.subarray(0, 300).toString("utf8").includes("<roblox");
  if (ext === "ogg") return s(0, 4) === "OggS";
  if (ext === "mcpack" || ext === "mcaddon") return s(0, 2) === "PK";
  return true;
}

function verifier(d) {
  const e = [];
  const fichiers = [];
  const t = (k) => (typeof d[k] === "string" ? d[k].trim() : "");
  if (d.site) e.push("Envoi refusé.");
  if (t("titre").length < 5 || t("titre").length > 80) e.push("Le titre doit faire entre 5 et 80 caractères.");
  if (!CATEGORIES.includes(d.categorie)) e.push("Catégorie inconnue.");

  if (t("code")) {
    const nom = t("fichier");
    if (!nomValide(nom) || !TEXTE.includes(extension(nom))) e.push("Nom du fichier de code invalide. Extensions acceptées : " + TEXTE.join(", ") + ".");
    else if (t("code").length < 30 || t("code").length > 100000) e.push("Le code doit faire entre 30 et 100 000 caractères.");
    else fichiers.push({ nom, buf: Buffer.from(t("code")) });
  }

  const pieces = Array.isArray(d.pieces) ? d.pieces : [];
  if (pieces.length > 3) e.push("3 fichiers joints au maximum.");
  let total = 0;
  for (const p of pieces.slice(0, 3)) {
    const nom = p && typeof p.nom === "string" ? p.nom.trim() : "";
    const ext = extension(nom);
    if (!nomValide(nom) || ![...TEXTE, ...BINAIRE].includes(ext)) { e.push("Fichier refusé : « " + nom.slice(0, 40) + " ». Types acceptés : " + [...TEXTE, ...BINAIRE].join(", ") + "."); continue; }
    const buf = Buffer.from(typeof p.base64 === "string" ? p.base64 : "", "base64");
    total += buf.length;
    if (!buf.length) e.push("Le fichier « " + nom + " » est vide.");
    else if (!signatureOk(ext, buf)) e.push("Le contenu de « " + nom + " » ne correspond pas à son type.");
    else fichiers.push({ nom, buf });
  }
  if (total > MAX_TOTAL) e.push("Les fichiers joints dépassent 4 Mo au total.");

  if (pieces.length) {
    const a = d.apercu;
    const nom = a && typeof a.nom === "string" ? a.nom.trim() : "";
    const ext = extension(nom);
    const buf = Buffer.from(a && typeof a.base64 === "string" ? a.base64 : "", "base64");
    if (!nom || !IMAGES.includes(ext) || !buf.length) e.push("Ajoute une image ou un GIF d’aperçu (png, jpg, gif, webp) pour montrer ce que ça donne.");
    else if (buf.length > MAX_APERCU) e.push("L’aperçu dépasse 2 Mo.");
    else if (!signatureOk(ext, buf)) e.push("L’aperçu n’est pas une vraie image.");
    else fichiers.push({ nom: "apercu." + ext, buf });
  }

  if (!fichiers.length && !e.length) e.push("Ajoute du code ou au moins un fichier.");
  const noms = fichiers.map((f) => f.nom.toLowerCase());
  if (new Set(noms).size !== noms.length) e.push("Deux fichiers portent le même nom.");
  if (t("usage").length < 40) e.push("Explique à quoi ça sert (40 caractères minimum).");
  if (t("pourquoi").length < 60) e.push("Explique pourquoi c’est utile à d’autres (60 caractères minimum).");
  if (t("notes").length < 80) e.push("Les notes précises sont trop courtes (80 caractères minimum) : version, dépendances, comment tu l’as testé, limites connues.");
  if (!["complet", "partiel"].includes(d.teste)) e.push("Indique si le contenu a été testé.");
  if (d.droits !== true) e.push("Confirme que tu as le droit de partager ce contenu et qu’il ne contient aucun secret.");

  const lisibles = fichiers.filter((f) => TEXTE.includes(extension(f.nom))).map((f) => f.buf.toString("utf8"));
  const tout = ["titre", "usage", "pourquoi", "notes"].map(t).concat(lisibles).join("\n");
  if (SECRETS.some((r) => r.test(tout))) e.push("Le contenu ressemble à une clé, un token ou un mot de passe. Retire-le.");
  return { erreurs: e, fichiers };
}

async function gh(chemin, options = {}) {
  const r = await fetch(API + chemin, {
    ...options,
    headers: {
      Authorization: "Bearer " + process.env.GITHUB_TOKEN,
      Accept: "application/vnd.github+json",
      "Content-Type": "application/json",
      "User-Agent": "vault-contribution",
    },
  });
  const corps = await r.json().catch(() => ({}));
  if (!r.ok) throw new Error("GitHub " + r.status + " : " + (corps.message || "erreur"));
  return corps;
}

const reponse = (code, obj) => ({ statusCode: code, headers: { "Content-Type": "application/json" }, body: JSON.stringify(obj) });

exports.handler = async (event) => {
  if (event.httpMethod !== "POST") return reponse(405, { erreurs: ["Méthode non autorisée."] });
  if (!process.env.GITHUB_TOKEN || !process.env.GITHUB_REPO) return reponse(500, { erreurs: ["Serveur mal configuré."] });
  if ((event.body || "").length > 5.6 * 1024 * 1024) return reponse(413, { erreurs: ["Envoi trop volumineux (4 Mo de fichiers au maximum)."] });

  const ip = (event.headers["x-nf-client-connection-ip"] || event.headers["x-forwarded-for"] || "?").split(",")[0];
  const maintenant = Date.now();
  const recents = (essais.get(ip) || []).filter((x) => maintenant - x < 3600000);
  if (recents.length >= 5) return reponse(429, { erreurs: ["Trop d’envois. Réessaie dans une heure."] });

  let d;
  try { d = JSON.parse(event.body || "{}"); } catch { return reponse(400, { erreurs: ["Données illisibles."] }); }
  const { erreurs, fichiers } = verifier(d);
  if (erreurs.length) return reponse(400, { erreurs });

  essais.set(ip, [...recents, maintenant]);
  try {
    const repo = process.env.GITHUB_REPO;
    const base = (await gh(`/repos/${repo}/git/ref/heads/main`)).object.sha;
    const dossier = `contributions/${d.categorie}/${slug(d.titre) || "sans-titre"}-${maintenant.toString(36)}`;
    const branche = "contribution/" + dossier.split("/").pop();
    await gh(`/repos/${repo}/git/refs`, { method: "POST", body: JSON.stringify({ ref: "refs/heads/" + branche, sha: base }) });

    const notes = [
      `# ${d.titre.trim()}`, "",
      `- Catégorie : ${d.categorie}`,
      `- Fichiers : ${fichiers.map((f) => "`" + f.nom + "`").join(", ")}`,
      `- Testé : ${d.teste === "complet" ? "oui, entièrement" : "partiellement (voir les notes)"}`, "",
      "## À quoi ça sert", d.usage.trim(), "",
      "## Pourquoi c’est utile", d.pourquoi.trim(), "",
      "## Notes précises", d.notes.trim(), "",
    ].join("\n");
    fichiers.push({ nom: "NOTES.md", buf: Buffer.from(notes) });

    for (const f of fichiers) {
      await gh(`/repos/${repo}/contents/${dossier}/${f.nom}`, {
        method: "PUT",
        body: JSON.stringify({ message: "Contribution : " + d.titre.trim(), content: f.buf.toString("base64"), branch: branche }),
      });
    }
    const pr = await gh(`/repos/${repo}/pulls`, {
      method: "POST",
      body: JSON.stringify({ title: "Contribution : " + d.titre.trim(), head: branche, base: "main", body: notes }),
    });
    return reponse(200, { url: pr.html_url });
  } catch (err) {
    return reponse(502, { erreurs: ["Impossible de créer la Pull Request pour l’instant."] });
  }
};
