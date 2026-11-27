"""Contrasta el archivo original con la retranscripción de las tablas oficiales.
Dependencia de cálculo: scipy. No consulta internet ni realiza apuestas.
"""
from pathlib import Path
from collections import Counter
from datetime import date, timedelta
import json
import math
import re
from scipy.stats import chi2

BASE = Path(__file__).resolve().parent
ORIGINAL = BASE.parent / 'baloto_100_sorteos_auditoria_2026-09-12.txt'
text = ORIGINAL.read_text(encoding='utf-8')
original_rows = []
for line in text.splitlines():
    m = re.fullmatch(r'(2026-\d{2}-\d{2})\s+((?:\d{2}\s+){5})(\d{2})\s+(https?://\S+)', line)
    if m:
        original_rows.append((m[1], list(map(int, m[2].split())), int(m[3]), m[4]))
official_rows = []
for line in (BASE / 'oficial_retranscrito.txt').read_text().splitlines():
    parts = line.split()
    if len(parts) != 7:
        raise ValueError(f'Fila inválida: {line}')
    official_rows.append((parts[0], list(map(int, parts[1:6])), int(parts[6])))
assert len(original_rows) == len(official_rows) == 100
mismatches = [i + 1 for i, (a, b) in enumerate(zip(original_rows, official_rows)) if a[:3] != b]
assert not mismatches, f'Filas discrepantes: {mismatches}'
actual_dates = [date.fromisoformat(row[0]) for row in official_rows]
assert len(set(actual_dates)) == 100
assert actual_dates == sorted(actual_dates, reverse=True)
start, stop = date(2026, 1, 21), date(2026, 9, 9)
calendar_dates = {start + timedelta(days=i) for i in range((stop-start).days+1) if (start+timedelta(days=i)).weekday() in (0, 2, 5)}
assert set(actual_dates) == calendar_dates
assert all(len(set(r[1])) == 5 and all(1 <= v <= 43 for v in r[1]) and 1 <= r[2] <= 16 for r in official_rows)

windows = [official_rows, official_rows[:20], official_rows[:50], official_rows[50:]]
main_counts = [Counter(v for r in window for v in r[1]) for window in windows]
sb_counts = [Counter(r[2] for r in window) for window in windows]
# Contrasta también las 236 cifras de las tablas completas del archivo original.
main_section = text.split('FRECUENCIAS PRINCIPALES')[1].split('FRECUENCIAS SUPERBALOTA')[0]
sb_section = text.split('FRECUENCIAS SUPERBALOTA')[1].split('REFERENCIA PROBABILÍSTICA')[0]
checked_cells = 0
for section, counts, categories in ((main_section, main_counts, 43), (sb_section, sb_counts, 16)):
    table = [list(map(int, line.split())) for line in section.splitlines() if re.fullmatch(r'\s*\d+(?:\s+\d+){4}\s*', line)]
    assert len(table) == categories
    for row in table:
        number, *observed = row
        expected = [counter[number] for counter in counts]
        assert observed == expected, (number, observed, expected)
        checked_cells += 4
c, b = main_counts[0], sb_counts[0]
assert sum(c.values()) == 500 and sum(b.values()) == 100
E_main = 500 / 43
Q_main = sum((c[i]-E_main)**2/E_main for i in range(1,44))
Q_adjusted = Q_main * 42 / 38
E_sb = 100 / 16
Q_sb = sum((b[i]-E_sb)**2/E_sb for i in range(1,17))
top_main = sorted(c, key=lambda i:(-c[i],i))[:5]
top_sb = sorted(b, key=lambda i:(-b[i],i))[0]
result = {
    'rows_compared': 100,
    'row_mismatches': mismatches,
    'numerical_draw_entries_compared': 600,
    'frequency_cells_checked': checked_cells,
    'earliest_draw': min(actual_dates).isoformat(),
    'latest_draw': max(actual_dates).isoformat(),
    'main_expected_count': E_main,
    'main_pearson_unadjusted': Q_main,
    'main_pearson_adjusted': Q_adjusted,
    'main_degrees_freedom': 42,
    'main_p_asymptotic': float(chi2.sf(Q_adjusted,42)),
    'sb_expected_count': E_sb,
    'sb_pearson': Q_sb,
    'sb_degrees_freedom': 15,
    'sb_p_asymptotic': float(chi2.sf(Q_sb,15)),
    'main_combinations': math.comb(43,5),
    'jackpot_combinations': math.comb(43,5)*16,
    'jackpot_probability_percent': 100/(math.comb(43,5)*16),
    'descriptive_main_selection': sorted(top_main),
    'descriptive_sb_selection': top_sb,
    'method': 'Retranscripción de las 100 filas Baloto visibles en las páginas oficiales 1 a 20 mediante navegador; cotejo programático contra el archivo original. No se auditaron videos, baloteras ni independencia temporal.'
}
(BASE / 'resultado_verificacion.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(result,ensure_ascii=False,indent=2))
