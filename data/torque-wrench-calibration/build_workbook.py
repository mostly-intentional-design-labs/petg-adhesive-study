"""Rebuild the calibration workbook using Python stdlib and LibreOffice."""
from pathlib import Path
import csv
import os
import subprocess
import tempfile
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent
NS = dict(office='urn:oasis:names:tc:opendocument:xmlns:office:1.0',
          table='urn:oasis:names:tc:opendocument:xmlns:table:1.0',
          text='urn:oasis:names:tc:opendocument:xmlns:text:1.0',
          style='urn:oasis:names:tc:opendocument:xmlns:style:1.0',
          fo='urn:oasis:names:tc:opendocument:xmlns:xsl-fo-compatible:1.0')
for prefix, uri in NS.items():
    ET.register_namespace(prefix, uri)
def tag(prefix, name):
    return '{' + NS[prefix] + '}' + name
def attrs(**kw):
    return {tag(key.split('__')[0], key.split('__')[1].replace('_', '-')): str(value) for key, value in kw.items()}

POINTS = [
    (3, [2.8, 2.8, 2.7], 2.77), (5, [4.8, 4.7, 4.8], 4.77),
    (10, [9.7, 9.7, 9.7], 9.70), (15, [14.7, 14.7, 14.7], 14.70),
    (20, [19.7, 19.7, 19.6], 19.67), (25, [24.6, 24.6, 24.6], 24.60),
    (44, [43.5, 43.4, 43.5], 43.47),
    (132, [129.0, 129.1, 129.1], 129.07),
    (220, [215.2, 215.0, 215.3], 215.17),
]
doc = ET.Element(tag('office', 'document'), attrs(office__version='1.3', office__mimetype='application/vnd.oasis.opendocument.spreadsheet'))
doc.set('xmlns:of', 'urn:oasis:names:tc:opendocument:xmlns:of:1.2')
styles = ET.SubElement(doc, tag('office', 'automatic-styles'))
for name, width in [('wide', '9cm'), ('normal', '3.4cm')]:
    st = ET.SubElement(styles, tag('style', 'style'), attrs(style__name=name, style__family='table-column'))
    ET.SubElement(st, tag('style', 'table-column-properties'), attrs(style__column_width=width))
st = ET.SubElement(styles, tag('style', 'style'), attrs(style__name='header', style__family='table-cell'))
ET.SubElement(st, tag('style', 'table-cell-properties'), attrs(fo__background_color='#dceaf7', fo__wrap_option='wrap'))
ET.SubElement(st, tag('style', 'text-properties'), attrs(fo__font_weight='bold'))
body = ET.SubElement(doc, tag('office', 'body'))
book = ET.SubElement(body, tag('office', 'spreadsheet'))
def sheet(name, columns, wide=False):
    tab = ET.SubElement(book, tag('table', 'table'), attrs(table__name=name))
    for _ in range(columns):
        ET.SubElement(tab, tag('table', 'table-column'), attrs(table__style_name='wide' if wide else 'normal'))
    return tab
def row(tab, values, header=False):
    r = ET.SubElement(tab, tag('table', 'table-row'))
    for value in values:
        a = attrs(table__style_name='header') if header else {}
        if isinstance(value, tuple):
            a.update(attrs(table__formula='of:=' + value[0], office__value_type='float', office__value=value[1]))
            displayed = str(value[1])
        elif isinstance(value, (int, float)):
            a.update(attrs(office__value_type='float', office__value=value)); displayed = str(value)
        else:
            a.update(attrs(office__value_type='string')); displayed = str(value)
        c = ET.SubElement(r, tag('table', 'table-cell'), a)
        ET.SubElement(c, tag('text', 'p')).text = displayed

notes = sheet('Notes', 2, True)
row(notes, ['Champ', 'Description'], True)
for k, v in [
    ('Source', 'Transcat Calibration report 2026-10-07.pdf; certificat 1133405, pages 1–2.'),
    ('Instrument', 'SOARFLY, capacité 220 N·m, numéro de série 20260702093.'),
    ('Calibration', '2026-10-07; procédure CP-15 du 2021-11-15; sens horaire (CW).'),
    ('Conditions', '20 ± 1 °C; humidité relative 35–55 %.'),
    ('État reçu', 'Out of Specifications'),
    ('État retourné', 'Out of Specifications, limited use'),
    ('Note du laboratoire', 'La clé dynamométrique est hors tolérance. Procédure de réglage introuvable. Étalonnage limité selon les exigences du client.'),
    ('Incertitude du certificat', '±1 % de la lecture; incertitude élargie, k=2, environ 95 %. TUR 1:1 selon le client.'),
    ('Transcription', 'Toutes les 27 lectures et 9 moyennes publiées sont conservées, avec As Found et As Left identiques. # signifie hors tolérance.'),
    ('Modèle', 'Correction OLS non pondérée: couple nominal = a × indication As Found + b, sur les 18 lectures aux couples nominaux 3 à 25 N·m inclus.'),
    ('Moyennes', 'Les moyennes arrondies du certificat ne sont pas ajoutées aux observations du modèle.'),
    ('Domaine', '3–25 N·m désigne le couple nominal; indications observées: 2,7–24,6 N·m. Points ≥44 N·m exclus du modèle.'),
    ('Interprétation', 'Le résidu est le nominal moins la valeur corrigée; le résidu relatif utilise la valeur corrigée au dénominateur. Le RMSE décrit le fit; il ne remplace pas une incertitude de mesure.'),
    ('Usage', 'Correction appliquée aux résultats PETG le 2026-10-14 sous hypothèse de stabilité instrumentale depuis les essais. Cette stabilité n’est pas démontrée par le certificat. Le statut hors tolérance demeure.'),
]: row(notes, [k, v])

raw = sheet('Donnees_certificat', 10)
headers = ['Position', 'Lecture', 'Nominal (N·m)', 'Minimum (N·m)', 'Maximum (N·m)', 'As Found (N·m)', 'As Left (N·m)', 'Unité source', 'Hors tolérance', 'Page PDF']
row(raw, headers, True)
records = []
for i, (nominal, readings, avg) in enumerate(POINTS, 1):
    for j, val in enumerate(readings + [avg], 1):
        page = 1 if i < 3 or (i == 3 and j == 1) else 2
        rec = [i, str(j) if j < 4 else 'avg', nominal, round(nominal*.99, 2), round(nominal*1.01, 2), val, val, 'N-m', '#', page]
        records.append(rec); row(raw, rec)
with (ROOT / 'calibration-as-found.csv').open('w', newline='', encoding='utf-8') as f:
    w = csv.writer(f, lineterminator='\n'); w.writerow(headers); w.writerows(records)

model = sheet('Modele_3_25', 6)
row(model, ['Nominal (N·m)', 'As Found (N·m)', 'Corrigé (N·m)', 'Résidu (N·m)', 'Résidu relatif (%)', 'Résidu²'], True)
for i in range(6):
    for j in range(3):
        n = 2 + i*3+j; source = 2+i*4+j
        row(model, [(f'[Donnees_certificat.C{source}]', 0), (f'[Donnees_certificat.F{source}]', 0),
                    (f'[.B{n}]*[.B22]+[.B23]', 0), (f'[.A{n}]-[.C{n}]', 0),
                    (f'100*[.D{n}]/[.C{n}]', 0), (f'[.D{n}]^2', 0)])
row(model, ['', '']) # 20
row(model, ['Statistique', 'Valeur'], True) # 21
for label, formula in [
    ('Pente a (correction)', 'SLOPE([.A2:.A19];[.B2:.B19])'),
    ('Ordonnée b (N·m)', 'INTERCEPT([.A2:.A19];[.B2:.B19])'),
    ('R²', 'RSQ([.A2:.A19];[.B2:.B19])'),
    ('RMSE (N·m), diviseur n', 'SQRT(AVERAGE([.F2:.F19]))'),
    ('Résidu absolu maximal (N·m)', 'MAX(MAX([.D2:.D19]);-MIN([.D2:.D19]))'),
    ('Écart-type résiduel (N·m), n−2', 'SQRT(SUM([.F2:.F19])/(COUNT([.A2:.A19])-2))'),
    ('Nombre de lectures', 'COUNT([.A2:.A19])'),
    ('Pente réponse indication/nominal', 'SLOPE([.B2:.B19];[.A2:.A19])'),
    ('Ordonnée réponse (N·m)', 'INTERCEPT([.B2:.B19];[.A2:.A19])'),
]: row(model, [label, (formula, 0)])
row(model, ['Équation', 'T_corrigé = a × T_indiqué + b (coefficients B22 et B23)'])
row(model, ['Ajustement', '18 lectures; aucune contrainte à zéro; aucun point ≥44 N·m.'])
row(model, ['Résidu relatif absolu maximal (%)', ('MAX(MAX([.E2:.E19]);-MIN([.E2:.E19]))', 0)])
source_csv = ROOT.parent / 'torsional-screening-results.csv'
if source_csv.exists():
    experimental = sheet('Resultats_PETG', 5)
    row(experimental, ['Assemblage', 'Indication originale (N·m)', 'Corrigé non arrondi (N·m)', 'Corrigé publié (N·m)', 'Type de résultat'], True)
    with source_csv.open(newline='', encoding='utf-8') as f:
        for n, rec in enumerate(csv.DictReader(f), 2):
            row(experimental, [rec['assembly_id'], float(rec['indicated_peak_torque_Nm']),
                               (f'[.B{n}]*[Modele_3_25.B22]+[Modele_3_25.B23]', 0),
                               (f'ROUND([.C{n}];1)', 0), rec['torque_result_type']])
with tempfile.TemporaryDirectory() as tmp:
    fods = Path(tmp) / 'transcat-calibration-2026-10-07.fods'
    ET.ElementTree(doc).write(fods, encoding='utf-8', xml_declaration=True)
    # Convert to a temporary output first; a failed conversion must not leave an old
    # workbook looking like a successful rebuild. Replace only the completed file.
    subprocess.run(['libreoffice', '-env:UserInstallation=file://' + tmp + '/profile', '--headless', '--convert-to', 'ods', '--outdir', tmp, str(fods)], check=True,
                   env={**os.environ, 'SAL_USE_VCLPLUGIN': 'svp', 'XDG_RUNTIME_DIR': tmp})
    generated = fods.with_suffix('.ods')
    if not generated.exists():
        raise RuntimeError('LibreOffice did not generate the ODS workbook')
    os.replace(generated, ROOT / generated.name)
print(ROOT / 'transcat-calibration-2026-10-07.ods')
