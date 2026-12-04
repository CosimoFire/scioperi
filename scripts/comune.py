"""Funzioni comuni: unione dei file CGSSE, regola sulle revoche, giorni di sciopero.

Regole (dichiarate anche nelle note delle dataviz):
- Revoca anche quando la descrizione (modalita) dice che lo sciopero è stato revocato
  o precettato con ordinanza, anche se il campo revocato è falso.
- Unione: i due file di onData si sovrappongono e contengono la stessa scheda più volte.
  Una scheda (dettagli_link) è REVOCATA se risulta revocata in almeno una delle copie:
  la revoca è uno stato successivo alla proclamazione e non torna indietro.
  Per gli altri campi si tiene l'ultima copia; i settori di tutte le copie vengono uniti.
- Giorni: uno sciopero di un solo giorno conta quel giorno. Uno sciopero a cavallo di due
  giorni (tipicamente 24 ore, per esempio dalle 21 del 23 alle 21 del 24) conta UN giorno:
  quello in cui cade la maggior parte delle ore (inizio prima delle 12 -> giorno di inizio,
  altrimenti giorno di fine). Uno sciopero di tre o più giorni conta tutti i suoi giorni.
"""
import re
from pathlib import Path
import pandas as pd

BASE = Path(__file__).resolve().parent.parent
FONTE = BASE / 'data' / 'fonte'
OGGI = pd.Timestamp('2026-12-03')


def unisci():
    files = [FONTE / 'cgsse_data_2022-01-01_2025-07-28.csv', FONTE / 'cgsse_data.csv']
    c = pd.concat([pd.read_csv(f) for f in files], ignore_index=True)
    rev = c.groupby('dettagli_link').revocato.any()
    sett = c.groupby('dettagli_link').settore.agg(
        lambda s: ', '.join(dict.fromkeys(x.strip() for v in s.dropna() for x in v.split(','))))
    d = c.drop_duplicates('dettagli_link', keep='last').copy()
    d['revocato'] = d.dettagli_link.map(rev)
    # scioperi annullati per ordinanza (precettazione) ma non segnati come revocati nel calendario
    d['revocato'] = d.revocato | d.modalita.fillna('').str.lower().str.contains(r'revocat|precettazion')
    d['settore'] = d.dettagli_link.map(sett)
    d['s'] = pd.to_datetime(d.data_dal_iso.fillna(d.data_iso).fillna(d.data_sort))
    d['e'] = pd.to_datetime(d.data_al_iso.fillna(d.data_iso).fillna(d.data_sort))
    d['e'] = d.e.where(d.e >= d.s, d.s)
    d['naz'] = d.ambito_geografico.fillna('').str.strip().eq('NAZIONALE')
    return d.sort_values('s').reset_index(drop=True)


_ORA = re.compile(r'(?:dalle?|alle)?\s*ore\s*(\d{1,2})(?:[.:,](\d{2}))?')


def giorni(r):
    """Lista dei giorni attribuiti allo sciopero r (vedi regole sopra)."""
    span = (r.e - r.s).days
    if span == 1:
        m = _ORA.search(str(r.modalita).lower())
        if m:
            return [r.e] if int(m.group(1)) >= 12 else [r.s]
    return list(pd.date_range(r.s, r.e))


def esclusioni(modalita):
    """Settori di trasporto che una proclamazione dichiara esclusi."""
    m = str(modalita).lower()
    out = []
    if re.search(r'esclu[sd]\w*[^.]*(?:ferroviari|treni)', m):
        out.append('treni')
    if re.search(r'esclu[sd]\w*[^.]*(?:aere|aeroport)', m):
        out.append('aerei')
    return out


def proclamanti(s):
    s = re.sub(r'(?i)proclamante:\s*', '', str(s))
    return re.sub(r'(?i)\s*\|?\s*aderente:.*', '', s).strip()
