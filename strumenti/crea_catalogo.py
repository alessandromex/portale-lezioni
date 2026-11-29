"""Crea catalogo.json leggendo la cartella lezioni/.

Struttura: lezioni/<Materia>/<Argomento>/<file>.html
- Il titolo viene dal tag <title> della pagina.
- Facoltativi, nel <head>:
    <meta name="portale-tipo" content="lezione">   (lezione, esercizio, verifica, presentazione, attività, progetto, guida, docente)
    <meta name="portale-classe" content="4A">
    <meta name="portale-descrizione" content="Una riga che descrive la pagina">
- Collegamenti esterni (es. pagine di Claude o Drive): file collegamenti.txt nella cartella
  dell'argomento, una riga per collegamento:  Titolo | indirizzo | tipo | classe
Uso: python3 strumenti/crea_catalogo.py
"""
import json
import os
import re
import subprocess
from datetime import datetime, timezone

RADICE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LEZIONI = os.path.join(RADICE, "lezioni")


def meta(html: str, nome: str) -> str:
    m = re.search(rf'<meta\s+name="{nome}"\s+content="([^"]*)"', html, re.I)
    return m.group(1).strip() if m else ""


def data_file(percorso: str) -> str:
    """Data dell'ultimo commit del file (se il repository è disponibile), altrimenti data di modifica."""
    try:
        out = subprocess.run(["git", "log", "-1", "--format=%cs", "--", percorso], cwd=RADICE,
                             capture_output=True, text=True, timeout=10).stdout.strip()
        if out:
            return out
    except Exception:
        pass
    return datetime.fromtimestamp(os.path.getmtime(percorso), timezone.utc).strftime("%Y-%m-%d")


voci = []
for materia in sorted(os.listdir(LEZIONI)):
    pm = os.path.join(LEZIONI, materia)
    if not os.path.isdir(pm) or materia.startswith((".", "_")):
        continue
    for argomento in sorted(os.listdir(pm)):
        pa = os.path.join(pm, argomento)
        if not os.path.isdir(pa) or argomento.startswith((".", "_")):
            continue
        for nome in sorted(os.listdir(pa)):
            p = os.path.join(pa, nome)
            if nome.lower().endswith((".html", ".htm")):
                html = open(p, encoding="utf-8", errors="ignore").read()
                t = re.search(r"<title[^>]*>(.*?)</title>", html, re.S | re.I)
                titolo = re.sub(r"\s+", " ", t.group(1)).strip() if t else os.path.splitext(nome)[0].replace("-", " ")
                voci.append({
                    "materia": materia, "argomento": argomento, "titolo": titolo,
                    "url": "/".join(["lezioni", materia, argomento, nome]),
                    "tipo": meta(html, "portale-tipo") or "lezione",
                    "classe": meta(html, "portale-classe"),
                    "descrizione": meta(html, "portale-descrizione"),
                    "esterno": False, "data": data_file(p),
                })
            elif nome == "collegamenti.txt":
                for riga in open(p, encoding="utf-8"):
                    riga = riga.strip()
                    if not riga or riga.startswith("#"):
                        continue
                    parti = [x.strip() for x in riga.split("|")] + ["", "", ""]
                    if not parti[1]:
                        continue
                    voci.append({
                        "materia": materia, "argomento": argomento, "titolo": parti[0],
                        "url": parti[1], "tipo": parti[2] or "lezione", "classe": parti[3],
                        "descrizione": "", "esterno": True, "data": data_file(p),
                    })

with open(os.path.join(RADICE, "catalogo.json"), "w", encoding="utf-8") as fh:
    json.dump({"aggiornato": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M"), "voci": voci},
              fh, ensure_ascii=False, indent=1)
print(f"catalogo.json: {len(voci)} voci")
