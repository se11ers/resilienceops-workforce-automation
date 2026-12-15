"""Standardize and analyze fictional workforce CSV reports using Python stdlib."""
import csv
from collections import Counter
from pathlib import Path

FIELDS = ('employee_id','first_name','last_name','email','manager_id','department','city','state')
ALIASES = {
    'employee_id': ('employee_id','Employee ID'),
    'first_name': ('first_name','First Name'),
    'last_name': ('last_name','Last Name'),
    'email': ('email','Work Email'),
    'manager_id': ('manager_id','Manager ID'),
    'department': ('department','Business Department'),
    'city': ('city','Office City'),
    'state': ('state','Office State'),
}

def normalize_rows(rows):
    """Return canonical records; fail loudly on missing required headers."""
    rows = list(rows)
    if not rows:
        return []
    headers = set(rows[0])
    mapping = {}
    for canonical, variants in ALIASES.items():
        present = [name for name in variants if name in headers]
        if not present:
            raise ValueError(f'Missing required column: {canonical}')
        mapping[canonical] = present[0]
    return [{field: str(row.get(mapping[field], '') or '').strip() for field in FIELDS} for row in rows]

def load_csv(path):
    with open(path, newline='', encoding='utf-8-sig') as file:
        reader = csv.DictReader(file)
        if not reader.fieldnames:
            raise ValueError('CSV file must contain headers')
        # Validate headers even for files with no data rows.
        records = list(reader)
        if not records:
            normalize_rows([{name: '' for name in reader.fieldnames}])
            return []
        return normalize_rows(records)

def validate_rows(rows):
    """Produce non-sensitive, row-level warnings for missing values and duplicate IDs."""
    warnings = []
    seen = set()
    for line, row in enumerate(rows, start=2):
        for field in FIELDS:
            if not row.get(field, '').strip():
                warnings.append(f'Row {line}: missing {field}')
        identifier = row.get('employee_id','')
        if identifier and identifier in seen:
            warnings.append(f'Row {line}: duplicate employee_id')
        seen.add(identifier)
    return warnings

def analyze(rows, state=None, city=None, department=None):
    """Return counts for selected potential geographic exposure, not confirmed impact."""
    def matches(row):
        return all(not value or row[key].casefold() == value.strip().casefold()
                   for key, value in [('state',state),('city',city),('department',department)])
    selected = [row for row in rows if matches(row)]
    return {
        'total_employees': len(rows),
        'potentially_exposed': len(selected),
        'unique_managers': len({r['manager_id'] for r in selected if r['manager_id']}),
        'by_state': dict(sorted(Counter(r['state'] or 'Unknown' for r in selected).items())),
        'by_department': dict(sorted(Counter(r['department'] or 'Unknown' for r in selected).items())),
        'selected_rows': selected,
    }

def safe_csv_cell(value):
    """Escape spreadsheet formula prefixes in exported text fields."""
    text = str(value or '')
    if text.lstrip().startswith(('=', '+', '-', '@', '\t', '\r', '\n')) or (text.lstrip().startswith('-') and not text.lstrip()[1:].replace('.', '', 1).isdigit()):
        return "'" + text
    return text

def export_csv(rows, path):
    with open(path, 'w', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows({key: safe_csv_cell(row.get(key, "")) for key in FIELDS} for row in rows)
