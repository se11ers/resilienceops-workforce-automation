"""ResilienceOps v1.0 | Portfolio dashboard."""
import csv
from io import StringIO
from pathlib import Path
import pandas as pd
import streamlit as st
from src.processing import FIELDS, analyze, normalize_rows, load_csv, validate_rows, safe_csv_cell
from src.reports import assessment, workbook_bytes, notification_draft

st.set_page_config(page_title='ResilienceOps | Workforce Intelligence',page_icon='🌐',layout='wide')
st.markdown("""<style>
.block-container {padding-top:1.7rem;max-width:1350px}
[data-testid="stMetric"] {background:#eaf4f4;border:1px solid #c5e0df;border-radius:12px;padding:14px 18px}
[data-testid="stMetricLabel"] {color:#254b5c}
[data-testid="stMetricValue"] {color:#12354b}
@media (prefers-color-scheme: dark) {
[data-testid="stMetric"] {background:#173440;border-color:#31545c}
[data-testid="stMetricLabel"] {color:#d2e9e8}
[data-testid="stMetricValue"] {color:#ffffff}
}
</style>""",unsafe_allow_html=True)
st.title('ResilienceOps')
st.markdown('**Workforce exposure intelligence**  |  Geographic analysis · Quality assurance · Incident reporting')
st.info('PORTFOLIO DEMO: All bundled records are fictional. Location matches indicate potential exposure, not confirmed impact.')

@st.cache_data
def bundled_rows():
    return load_csv(Path(__file__).parent/'sample_data'/'workforce_original.csv')

with st.sidebar:
    st.header('01  |  Data source')
    uploaded=st.file_uploader('Upload a synthetic workforce CSV',type=['csv'],help='Never upload real or confidential workforce records.')
    st.caption('The bundled example contains 1,000 fictional employees.')
try:
    if uploaded is None:
        rows=bundled_rows()
        source='Built-in synthetic workforce dataset'
    else:
        if uploaded.size>5_000_000:raise ValueError('File exceeds 5 MB demo limit.')
        content=uploaded.getvalue().decode('utf-8-sig')
        reader=csv.DictReader(StringIO(content))
        if not reader.fieldnames:raise ValueError('A CSV header row is required.')
        raw=list(reader)
        if len(raw)>100_000:raise ValueError('Dataset exceeds 100,000 rows.')
        if not raw:
            normalize_rows([{h:'' for h in reader.fieldnames}])
            rows=[]
        else:rows=normalize_rows(raw)
        source=uploaded.name
except (UnicodeDecodeError,csv.Error,ValueError) as error:
    st.error(f'Unable to process CSV: {error}')
    st.stop()

with st.sidebar:
    st.header('02  |  Exposure filters')
    states=sorted({r['state'] for r in rows if r['state']})
    state=st.selectbox('State',['All states']+states)
    scoped=[r for r in rows if state=='All states' or r['state']==state]
    cities=sorted({r['city'] for r in scoped if r['city']})
    city=st.selectbox('City',['All cities']+cities)
    scoped=[r for r in scoped if city=='All cities' or r['city']==city]
    departments=sorted({r['department'] for r in scoped if r['department']})
    department=st.selectbox('Department',['All departments']+departments)
    st.caption('Selections cascade from state to city to department.')
    st.divider()
    st.caption('No emails sent · No external company integrations')

result=analyze(rows,state=None if state=='All states' else state,
               city=None if city=='All cities' else city,
               department=None if department=='All departments' else department)
selected=result['selected_rows']
warnings=validate_rows(rows)
st.caption('Source: '+source)
metrics=st.columns(4)
for col,label,value in zip(metrics,['Employees reviewed','Potentially exposed','Unique manager IDs','Quality warnings'],
                           [result['total_employees'],result['potentially_exposed'],result['unique_managers'],len(warnings)]):
    col.metric(label,f'{value:,}')
if result['total_employees']:
    st.caption(f"Potential exposure share: {result['potentially_exposed']/result['total_employees']:.1%} of reviewed records")

t1,t2,t3,t4=st.tabs(['Overview','Workforce records','Data quality','Incident assessment'])
with t1:
    left,right=st.columns(2)
    with left:
        st.subheader('Exposure by department')
        if result['by_department']:
            data=pd.Series(result['by_department'],name='Employees').sort_values()
            st.bar_chart(data,horizontal=True,color='#008b8b')
        else:st.info('No matching records.')
    with right:
        st.subheader('Exposure by state')
        if result['by_state']:
            data=pd.Series(result['by_state'],name='Employees').sort_values()
            st.bar_chart(data,horizontal=True,color='#3278a8')
        else:st.info('No matching records.')
    st.subheader('Top locations in selection')
    if selected:
        location=(pd.DataFrame(selected).assign(city=lambda d:d['city'].replace('', 'Unknown'))
                  .groupby(['state','city'],dropna=False).size().reset_index(name='Employees')
                  .sort_values('Employees',ascending=False).head(10))
        st.dataframe(location,width='stretch',hide_index=True)
    else:st.caption('No locations to display.')
with t2:
    st.subheader('Filtered workforce')
    st.dataframe(pd.DataFrame(selected,columns=FIELDS),width='stretch',hide_index=True)
    stream=StringIO();writer=csv.DictWriter(stream,fieldnames=FIELDS)
    writer.writeheader();writer.writerows({key: safe_csv_cell(row.get(key, "")) for key in FIELDS} for row in selected)
    st.download_button('Download filtered CSV',stream.getvalue().encode('utf-8-sig'),
                       file_name='resilienceops_filtered_workforce.csv',mime='text/csv')
with t3:
    st.subheader('Data quality monitoring')
    if warnings:
        st.warning(f'{len(warnings)} warnings found across the full dataset.')
        st.dataframe(pd.DataFrame({'Warning':warnings}),width='stretch',hide_index=True)
    else:st.success('No missing values or duplicate IDs detected.')
    st.caption('Warnings do not automatically alter the source data.')
with t4:
    st.subheader('Prepare a fictional incident assessment')
    name=st.text_input('Incident name','Fictional weather disruption',max_chars=100)
    desc=st.text_area('Incident description','Synthetic scenario for portfolio demonstration.',max_chars=1000)
    item=assessment(rows,name,desc,state=None if state=='All states' else state,
                    city=None if city=='All cities' else city,
                    department=None if department=='All departments' else department)
    st.write(f"**Scope:** {item['state']} / {item['city']} / {item['department']}")
    st.write(f"**Potentially exposed:** {result['potentially_exposed']:,} of {result['total_employees']:,}")
    st.download_button('Download formatted Excel assessment',workbook_bytes(item),
                       file_name='resilienceops_incident_assessment.xlsx',
                       mime='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    draft=notification_draft(item)
    st.text_area('Notification draft for human review',draft,height=260)
    st.download_button('Download notification draft',draft.encode('utf-8'),
                       file_name='resilienceops_notification_draft.txt',mime='text/plain')
    st.warning('No messages are sent. Human review and authorization are required.')
st.divider()
st.caption('ResilienceOps v1.0 | Independent Python portfolio project | Fictional demonstration data only')
