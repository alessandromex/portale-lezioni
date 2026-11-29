# Portale lezioni – prof. Messina

Raccolta di lezioni, esercizi e attività, divise per materia e argomento.
Il sito si aggiorna da solo a ogni modifica (GitHub Actions → GitHub Pages).

## Come aggiungere una pagina

### 1. Dal sito di GitHub (nessun programma da installare)
1. Apri la cartella `lezioni/<Materia>/<Argomento>/` (se l'argomento non c'è, vedi sotto).
2. **Add file → Upload files**, trascina il file `.html`, poi **Commit changes**.
3. Dopo circa un minuto la pagina compare nel portale.

Per creare una **nuova materia o un nuovo argomento**: dentro `lezioni/` usa
**Add file → Upload files** e trascina una *cartella* con il nome dell'argomento,
oppure carica il file indicando il percorso, es. `lezioni/Sistemi e Reti/U5 - VPN/vpn.html`.

### 2. Un collegamento (pagine di Claude, Drive, video…)
Nella cartella dell'argomento apri o crea `collegamenti.txt` e aggiungi una riga:

    Titolo | indirizzo | tipo | classe

### 3. Un PDF
Carica il `.pdf` nella cartella dell'argomento: compare da solo (titolo = nome del file).
Per dargli titolo, tipo e classe aggiungi in `collegamenti.txt` una riga con il nome del file
al posto dell'indirizzo, es. `Guida al laboratorio | guida-lab.pdf | guida | 5A`.

### 4. Chiedendolo a Claude
"Pubblica questa lezione nel portale, materia TPSIT, argomento U3".

## Informazioni facoltative dentro la pagina
Nel `<head>` del file HTML:

```html
<meta name="portale-tipo" content="esercizio">   <!-- lezione, esercizio, verifica, presentazione, attività, progetto, guida, docente -->
<meta name="portale-classe" content="4A">
<meta name="portale-descrizione" content="Una riga di descrizione">
```
Se mancano, il titolo viene dal `<title>` e il tipo è "lezione".

## Attenzione
Il sito è **pubblico** (chi conosce l'indirizzo può aprirlo; i motori di ricerca sono
esclusi con `robots.txt`). Non caricare pagine con nomi o dati degli studenti.
