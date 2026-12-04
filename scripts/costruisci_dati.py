"""Rigenera i CSV delle dataviz da data/fonte. Uso: python -I scripts/costruisci_dati.py"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import re
import pandas as pd
from comune import BASE, unisci, giorni, esclusioni, proclamanti

d = unisci()
d.drop(columns=['s', 'e', 'naz']).to_csv(BASE.parent / 'cgsse_scioperi_2022_2026.csv', index=False)
ef = d[~d.revocato]

# ---- Scioperi generali: una riga per giornata ----
g = ef[ef.settore.str.contains('Generale nazionale', na=False)].copy()
g['proc'] = g.sindacato.map(proclamanti)
rows = []
for day, gr in g.groupby('s'):
    ex = [(p, esclusioni(m)) for p, m in zip(gr.proc, gr.modalita)]
    escl_txt = ' · '.join(p + ': esclusi ' + ' e '.join(e) for p, e in ex if e)
    rows.append({
        'data': day.strftime('%Y-%m-%d'),
        'proclamazioni': len(gr),
        'cgil': 'sì' if gr.proc.str.contains(r'(?i)\bcgil\b').any() else 'no',
        'grandi_sindacati': 'sì' if gr.proc.str.contains(r'(?i)\b(?:cgil|cisl|uil|usb|cub)\b').any() else 'no',
        'sindacati': ', '.join(dict.fromkeys(', '.join(gr.proc).split(', '))),
        # il settore è coinvolto se almeno una proclamazione non lo esclude
        'treni_coinvolti': 'sì' if any('treni' not in e for _, e in ex) else 'no',
        'aerei_coinvolti': 'sì' if any('aerei' not in e for _, e in ex) else 'no',
        'esclusioni': escl_txt,
        'giornata_intera': 'sì' if 'intera giornata' in ' '.join(gr.modalita.fillna('').str.lower()) else 'no',
    })
gen = pd.DataFrame(rows)
gen.to_csv(BASE / 'data' / 'scioperi_generali.csv', sep=';', index=False)

# ---- Giorni di sciopero di treni e aerei ----
rows = []
for k, pat in [('treni', 'Trasporto ferroviario'), ('aerei', 'Trasporto aereo')]:
    for _, r in ef[ef.settore.str.contains(pat, na=False)].iterrows():
        lab = (str(r.azienda) if r.naz else str(r.ambito_geografico)).split(',')[0].strip().title()
        for t in giorni(r):
            rows.append((t, k, 'naz' if r.naz else 'loc', lab))
x = pd.DataFrame(rows, columns=['g', 's', 'a', 'lab'])
gmap = gen.set_index('data')
out = []
for day in sorted(set(x.g) | set(pd.to_datetime(gen.data))):
    gr = x[x.g == day]
    o = {'data': day.strftime('%Y-%m-%d')}
    for k in ['treni', 'aerei']:
        for a in ['naz', 'loc']:
            q = gr[(gr.s == k) & (gr.a == a)]
            u = list(dict.fromkeys(q.lab))
            o[f'{k}_{a}'] = len(q)
            o[f'{k}_{a}_dove'] = ' · '.join(u[:4]) + (' …' if len(u) > 4 else '')
    gk = o['data']
    o['generale_treni'] = gmap.treni_coinvolti.get(gk, 'no')
    o['generale_aerei'] = gmap.aerei_coinvolti.get(gk, 'no')
    o['generale_sindacati'] = gmap.sindacati.get(gk, '')
    out.append(o)
pd.DataFrame(out).to_csv(BASE / 'data' / 'giorni_sciopero_treni_aerei.csv', sep=';', index=False)
print('ok', len(d), 'schede;', len(gen), 'giornate generali;', len(out), 'giorni nel calendario')

# ---- Giorni di sciopero per giorno della settimana (fino a OGGI) ----
from comune import OGGI
GG = ['Lunedì', 'Martedì', 'Mercoledì', 'Giovedì', 'Venerdì', 'Sabato', 'Domenica']
cal = pd.DataFrame(out)
cal['dt'] = pd.to_datetime(cal.data)
cal = cal[cal.dt <= OGGI]
serie = {
    'treni': cal[(cal.treni_naz + cal.treni_loc) > 0].dt,
    'aerei': cal[(cal.aerei_naz + cal.aerei_loc) > 0].dt,
    'generali': pd.to_datetime(gen.data)[pd.to_datetime(gen.data) <= OGGI],
}
tot_gg = pd.Series(pd.date_range('2022-01-01', OGGI)).dt.dayofweek.value_counts()
w = pd.DataFrame({'giorno': GG, 'giorni_calendario': [tot_gg[i] for i in range(7)]})
for k, s in serie.items():
    w[k] = [int((s.dt.dayofweek == i).sum()) for i in range(7)]
w.to_csv(BASE / 'data' / 'giorni_settimana.csv', sep=';', index=False)
print(w.to_string(index=False))

# ---- Scioperi del 2025 per giorno di inizio ----
y = ef[ef.s.dt.year == 2025]
tr = y.settore.str.contains('Trasport', na=False)
grp = {'tutti': y, 'nazionali': y[y.naz], 'trasporti': y[tr],
       'treni': y[y.settore.str.contains('Trasporto ferroviario', na=False)]}
w5 = pd.DataFrame({'giorno': GG})
for k, s in grp.items():
    w5[k] = [int((s.s.dt.dayofweek == i).sum()) for i in range(7)]
w5.to_csv(BASE / 'data' / 'scioperi_settimana_2025.csv', sep=';', index=False)
print(w5.to_string(index=False))
