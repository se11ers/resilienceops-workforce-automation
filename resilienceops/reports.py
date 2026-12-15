"""Safe, formatted incident reports from synthetic workforce analysis."""
from collections import Counter
from io import BytesIO
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from src.processing import FIELDS, analyze, validate_rows

NAVY = '17324D'
TEAL = '007F86'
PALE = 'E8F5F4'
MUTED = '52657A'

def safe_cell(value):
    """Escape formula-like strings before writing user-controlled data to Excel."""
    text = str(value or '')
    if text.lstrip().startswith(('=', '+', '-', '@', '\t', '\r', '\n')) or (text.lstrip().startswith('-') and not text.lstrip()[1:].replace('.','',1).isdigit()):
        return "'" + text
    return text

def assessment(rows, incident_name, description, state=None, city=None, department=None):
    return {
        'name': (incident_name or '').strip()[:100] or 'Fictional incident assessment',
        'description': (description or '').strip()[:1000],
        'state': state or 'All', 'city': city or 'All', 'department': department or 'All',
        'result': analyze(rows, state=state, city=city, department=department),
        'warnings': validate_rows(rows),
    }

def _table(wb, name, headers, records, widths):
    ws=wb.create_sheet(name)
    ws.append(headers)
    for record in records:
        ws.append([safe_cell(v) if isinstance(v,str) else v for v in record])
    ws.freeze_panes='A2'
    ws.sheet_view.showGridLines=False
    ws.auto_filter.ref=ws.dimensions
    ws.row_dimensions[1].height=31
    for cell in ws[1]:
        cell.fill=PatternFill('solid',fgColor=NAVY)
        cell.font=Font(name='Aptos',size=11,bold=True,color='FFFFFF')
        cell.alignment=Alignment(vertical='center',wrap_text=True)
    for row in ws.iter_rows(min_row=2):
        for cell in row:
            cell.font=Font(name='Aptos',size=10,color=NAVY)
            cell.alignment=Alignment(vertical='center',wrap_text=True)
            if cell.row % 2 == 0:
                cell.fill=PatternFill('solid',fgColor='F2F7FA')
    for index,width in enumerate(widths,1):
        ws.column_dimensions[get_column_letter(index)].width=width
    ws.sheet_properties.pageSetUpPr.fitToPage=True
    ws.page_setup.fitToWidth=1
    return ws

def workbook_bytes(item):
    r=item['result']; selected=r['selected_rows']; warnings=item.get('warnings',[])
    wb=Workbook(); ws=wb.active; ws.title='Executive Summary'
    ws.sheet_view.showGridLines=False
    ws.column_dimensions['A'].width=32
    ws.column_dimensions['B'].width=32
    ws.column_dimensions['C'].width=32
    ws.column_dimensions['D'].width=32
    ws.merge_cells('A1:D2')
    title=ws['A1']; title.value='RESILIENCEOPS  |  INCIDENT ASSESSMENT'
    title.fill=PatternFill('solid',fgColor=NAVY)
    title.font=Font(name='Aptos Display',size=17,bold=True,color='FFFFFF')
    title.alignment=Alignment(vertical='center',indent=1)
    ws.row_dimensions[1].height=29;ws.row_dimensions[2].height=18
    ws.merge_cells('A3:D3');ws['A3']='FICTIONAL DATA  •  PORTFOLIO DEMONSTRATION  •  HUMAN REVIEW REQUIRED'
    ws['A3'].font=Font(name='Aptos',size=10,bold=True,color=TEAL)
    ws['A3'].alignment=Alignment(indent=1)
    ws.row_dimensions[3].height=27
    def section(row,text):
        ws.merge_cells(start_row=row,start_column=1,end_row=row,end_column=4)
        cell=ws.cell(row,1,text)
        cell.fill=PatternFill('solid',fgColor=TEAL)
        cell.font=Font(name='Aptos',bold=True,color='FFFFFF',size=11)
        cell.alignment=Alignment(indent=1,vertical='center')
        ws.row_dimensions[row].height=25
    section(5,'INCIDENT DETAILS')
    details=[('Incident',item['name']),('Description',item['description'] or 'Not provided'),
             ('State',item['state']),('City',item['city']),('Department',item['department'])]
    for i,(label,value) in enumerate(details,6):
        ws.cell(i,1,label).font=Font(bold=True,color=NAVY)
        ws.merge_cells(start_row=i,start_column=2,end_row=i,end_column=4)
        ws.cell(i,2,safe_cell(value)).alignment=Alignment(wrap_text=True,vertical='center')
        ws.row_dimensions[i].height=32 if i==7 else 23
    section(12,'WORKFORCE EXPOSURE METRICS')
    metrics=[('EMPLOYEES REVIEWED',r['total_employees']),('POTENTIALLY EXPOSED',r['potentially_exposed']),
             ('UNIQUE MANAGER IDS',r['unique_managers']),('DATA-QUALITY WARNINGS',len(warnings))]
    for col,(label,value) in enumerate(metrics,1):
        c=ws.cell(14,col,label);c.font=Font(name='Aptos',size=10,bold=True,color=MUTED)
        c.alignment=Alignment(horizontal='center',wrap_text=True)
        c.fill=PatternFill('solid',fgColor=PALE)
        n=ws.cell(15,col,value);n.font=Font(name='Aptos Display',size=22,bold=True,color=NAVY)
        n.alignment=Alignment(horizontal='center')
        n.fill=PatternFill('solid',fgColor=PALE)
        n.number_format='#,##0'
    ws.row_dimensions[14].height=34;ws.row_dimensions[15].height=43
    section(17,'DEPARTMENT EXPOSURE SNAPSHOT')
    dept_counts=Counter(row['department'] or 'Unknown' for row in selected)
    ws['A18']='Department';ws['B18']='Potentially exposed'
    for cell in (ws['A18'],ws['B18']):cell.font=Font(bold=True,color=NAVY)
    for i,(dept,count) in enumerate(sorted(dept_counts.items()),19):
        ws.cell(i,1,safe_cell(dept));ws.cell(i,2,count)
    section(28,'INTERPRETATION & GOVERNANCE')
    notes=[
        'Location matching indicates potential exposure only; individual impact is not confirmed.',
        'Data-quality warnings are calculated across all uploaded workforce records.',
        'No emails or notifications are sent. Review and authorization are required before any use.',
        'This workbook contains fictional demonstration data only.'
    ]
    for i,note in enumerate(notes,29):
        ws.merge_cells(start_row=i,start_column=1,end_row=i,end_column=4)
        c=ws.cell(i,1,note);c.font=Font(size=10,color=MUTED)
        c.alignment=Alignment(wrap_text=True,vertical='center',indent=1)
        ws.row_dimensions[i].height=32
    ws.freeze_panes='A4';ws.print_options.horizontalCentered=True
    ws.sheet_properties.pageSetUpPr.fitToPage=True
    ws.page_setup.fitToWidth=1
    _table(wb,'Departments',['Department','Potentially exposed'],sorted(dept_counts.items()),[34,25])
    _table(wb,'Managers',['Manager ID','Potentially exposed'],sorted(Counter(x['manager_id'] or 'Unknown' for x in selected).items()),[25,25])
    _table(wb,'Locations',['State','City','Potentially exposed'],[(s,c,n) for (s,c),n in sorted(Counter((x['state'] or 'Unknown',x['city'] or 'Unknown') for x in selected).items())],[22,30,25])
    _table(wb,'Filtered Workforce',[f.replace('_',' ').title() for f in FIELDS],[[x.get(f,'') for f in FIELDS] for x in selected],[20,20,20,38,19,26,24,16])
    _table(wb,'Data Quality',['Warning'],[(warning,) for warning in warnings],[85])
    output=BytesIO();wb.save(output);return output.getvalue()

def notification_draft(item):
    r=item['result']
    return f"""DRAFT ONLY | HUMAN REVIEW REQUIRED
Incident: {item['name']}
Description: {item['description'] or 'Not provided'}
Assessment scope: State {item['state']}; City {item['city']}; Department {item['department']}
Workforce records reviewed: {r['total_employees']}
Potentially exposed records: {r['potentially_exposed']}
Unique manager IDs in selection: {r['unique_managers']}

This is a fictional scenario based solely on workforce location matching. It does not confirm employee safety, operational disruption, or incident severity.

Before distribution: verify incident facts, review recipient lists, confirm authorization, and obtain human approval.
NO MESSAGE HAS BEEN SENT.
"""
