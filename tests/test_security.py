import csv
import tempfile
import unittest
from pathlib import Path
from io import BytesIO
from openpyxl import load_workbook
from src.processing import FIELDS, export_csv, safe_csv_cell, normalize_rows
from src.reports import safe_cell, assessment, workbook_bytes
from src.generate_data import generate

class SecurityTests(unittest.TestCase):
    def test_csv_formula_prefixes(self):
        for value in ['=1+1','+SUM(1,1)','@SUM(1,1)','-HYPERLINK("x")','  =1+1']:
            self.assertTrue(safe_csv_cell(value).startswith("'"))
        self.assertEqual(safe_csv_cell('Phoenix'),'Phoenix')
    def test_exported_csv_is_escaped(self):
        row=generate(1)[0]
        row['first_name']='=1+1'
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'report.csv'
            export_csv([row],p)
            with p.open(newline='') as f:
                parsed=list(csv.DictReader(f))
            self.assertEqual(parsed[0]['first_name'],"'=1+1")
    def test_xlsx_injection_in_workforce(self):
        row=generate(1)[0]
        row['first_name']='=1+1'
        wb=load_workbook(BytesIO(workbook_bytes(assessment([row],'Demo','Test'))))
        self.assertNotEqual(wb['Filtered Workforce']['B2'].data_type,'f')
        self.assertTrue(wb['Filtered Workforce']['B2'].value.startswith("'"))
    def test_unknown_headers_fail(self):
        with self.assertRaises(ValueError):
            normalize_rows([{'unknown':'data'}])
    def test_report_scope_empty(self):
        wb=load_workbook(BytesIO(workbook_bytes(assessment(generate(),'Demo','',state='ZZ'))))
        self.assertEqual(wb['Executive Summary']['B15'].value,0)

if __name__=='__main__':unittest.main()
