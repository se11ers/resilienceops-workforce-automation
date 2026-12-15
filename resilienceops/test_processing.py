import csv
import tempfile
import unittest
from pathlib import Path
from src.generate_data import generate, write_samples
from src.processing import analyze, load_csv, normalize_rows, validate_rows, export_csv

class ProcessingTests(unittest.TestCase):
    def test_generator_reproducible(self):
        self.assertEqual(generate(),generate())
        self.assertEqual(len(generate()),1000)
        self.assertEqual(len({r['state'] for r in generate()}),10)
        self.assertEqual(len({(r['state'],r['city']) for r in generate() if r['city']}),20)
        self.assertEqual(len({r['manager_id'] for r in generate() if r['manager_id']}),50)
    def test_formats_equivalent(self):
        with tempfile.TemporaryDirectory() as d:
            write_samples(d)
            self.assertEqual(load_csv(Path(d)/'workforce_original.csv'),load_csv(Path(d)/'workforce_alternate.csv'))
    def test_filtering(self):
        rows=generate()
        result=analyze(rows,state='AZ',city='Phoenix')
        self.assertEqual(result['total_employees'],1000)
        self.assertEqual(result['potentially_exposed'],50)
        self.assertEqual(analyze(rows,state='zz')['potentially_exposed'],0)
    def test_validation(self):
        warnings=validate_rows(generate())
        self.assertTrue(any('missing manager_id' in w for w in warnings))
        self.assertTrue(any('missing city' in w for w in warnings))
    def test_missing_column(self):
        with self.assertRaisesRegex(ValueError,'Missing required column'):
            normalize_rows([{'employee_id':'1'}])
    def test_empty_header_only_csv(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'empty.csv'
            p.write_text('employee_id,first_name,last_name,email,manager_id,department,city,state\n')
            self.assertEqual(load_csv(p),[])
    def test_export_roundtrip(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'export.csv'
            export_csv(generate(3),p)
            self.assertEqual(len(load_csv(p)),3)
    def test_duplicate_id(self):
        rows=generate(2)
        rows[1]['employee_id']=rows[0]['employee_id']
        self.assertTrue(any('duplicate' in w for w in validate_rows(rows)))

if __name__ == '__main__':unittest.main()
