"""Apply the documented calibration correction; retain all original indications."""
import csv
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
A = Decimal('1.00714625141646')
B = Decimal('0.209242607011005')
SOURCE = ROOT / 'data/torsional-screening-results.csv'
with SOURCE.open(newline='', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    fields = list(reader.fieldnames)
    records = list(reader)
key = 'corrected_peak_torque_Nm'
if key not in fields:
    fields.insert(fields.index('indicated_peak_torque_Nm') + 1, key)
audit = []
for record in records:
    raw = Decimal(record['indicated_peak_torque_Nm'])
    assert Decimal('2.7') <= raw <= Decimal('24.6'), 'Outside observed calibration domain'
    corrected = A * raw + B
    record[key] = str(corrected.quantize(Decimal('0.1'), rounding=ROUND_HALF_UP))
    audit.append({
        'assembly_id': record['assembly_id'],
        'indicated_peak_torque_Nm': str(raw),
        'corrected_peak_torque_unrounded_Nm': str(corrected),
        'corrected_peak_torque_Nm': record[key],
        'correction_Nm': str(corrected - raw),
        'torque_result_type': record['torque_result_type'],
    })
with SOURCE.open('w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=fields, lineterminator='\n')
    writer.writeheader(); writer.writerows(records)
with (Path(__file__).parent / 'experimental-correction-audit.csv').open('w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=list(audit[0]), lineterminator='\n')
    writer.writeheader(); writer.writerows(audit)
for record in audit:
    print(record['assembly_id'], record['indicated_peak_torque_Nm'], '->', record[key])
