import unittest
from io import BytesIO
from openpyxl import load_workbook
from src.generate_data import generate
from src.reports import assessment, workbook_bytes, notification_draft, safe_cell

class ReportTests(unittest.TestCase):
    def test_report_counts_and_sheets(self):
        item=assessment(generate(),'Fictional storm','Test only',state='AZ',city='Phoenix')
        wb=load_workbook(BytesIO(workbook_bytes(item)),read_only=True,data_only=True)
        self.assertEqual(wb.sheetnames,['Executive Summary','Departments','Managers','Locations','Filtered Workforce','Data Quality'])
        self.assertEqual(wb['Filtered Workforce'].max_row,51)
        self.assertEqual(wb['Executive Summary']['B15'].value,50)
        self.assertEqual(wb['Executive Summary']['C15'].value,31)
        self.assertEqual(wb['Executive Summary']['D15'].value,3)
    def test_zero_match(self):
        item=assessment(generate(),'No matches','',state='ZZ')
        wb=load_workbook(BytesIO(workbook_bytes(item)),read_only=True)
        self.assertEqual(wb['Filtered Workforce'].max_row,1)
    def test_draft_no_send(self):
        draft=notification_draft(assessment(generate(),'Scenario','',state='AZ'))
        self.assertIn('NO MESSAGE HAS BEEN SENT',draft)
        self.assertIn('HUMAN REVIEW REQUIRED',draft)
    def test_formula_safety(self):
        for payload in ['=1+1','+SUM(1,1)','@SUM(1,1)','-HYPERLINK("x")']:
            self.assertTrue(safe_cell(payload).startswith("'"))
        item=assessment(generate(2),'=2+2','',state='AZ')
        wb=load_workbook(BytesIO(workbook_bytes(item)))
        self.assertNotEqual(wb['Executive Summary']['B6'].data_type,'f')
    def test_summary_formatting(self):
        wb=load_workbook(BytesIO(workbook_bytes(assessment(generate(),'Storm','Test'))))
        ws=wb['Executive Summary']
        self.assertEqual(ws['A1'].value,'RESILIENCEOPS  |  INCIDENT ASSESSMENT')
        self.assertEqual(ws['A1'].fill.fgColor.rgb[-6:],'17324D')
        self.assertEqual(ws['B15'].number_format,'#,##0')
    def test_quality_sheet(self):
        wb=load_workbook(BytesIO(workbook_bytes(assessment(generate(),'Storm','Test'))))
        self.assertEqual(wb['Data Quality'].max_row,4)
    def test_empty_records(self):
        wb=load_workbook(BytesIO(workbook_bytes(assessment([],'Empty','Test'))))
        self.assertEqual(wb['Executive Summary']['A15'].value,0)
if __name__=='__main__':unittest.main()
