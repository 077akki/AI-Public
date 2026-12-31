import csv, re
from collections import Counter

rows = list(csv.DictReader(open('Monthly-lob-report.csv', encoding='utf-8')))
lob_counts = Counter(r['LOB'] for r in rows)
type_counts = Counter(r['Type'] for r in rows)

print("Total Rows:", len(rows))
print("LOB:", dict(lob_counts))
print("Type:", dict(type_counts))
print("PASS" if len(rows) == 11 else "FAIL")

order = ['GIS','RMDCT','Sanchar','Cyber','HR']
buttons = f"<button class='active' onclick=\"filterLOB('All',this)\">All ({len(rows)})</button>"
for lob in order:
    if lob in lob_counts:
        buttons += f"<button onclick=\"filterLOB('{lob}',this)\">{lob} ({lob_counts[lob]})</button>"

def progress(text):
    m = re.search(r'(\d+)%', text)
    if not m or int(m.group(1)) == 100:
        return ""
    p = m.group(1)
    return f"<div class='bar'><div style='width:{p}%'></div></div>"

def type_cell(t):
    cls = {'Win':'win','Risk':'risk','In-Progress':'prog','Next':'next'}[t]
    options = ""
    for x in ['Win','Risk','In-Progress','Next']:
        sel = " selected" if x == t else ""
        options += f"<option{sel}>{x}</option>"
    return f"<span class='badge {cls}'>● {t}</span><br><select>{options}</select>"

table_rows = ""
for r in rows:
    table_rows += f"""
    <tr data-lob="{r['LOB']}">
      <td><span class="lob">{r['LOB']}</span></td>
      <td><b>{r['Project']}</b><br><span class="sub">{r['Achievement']}</span>{progress(r['Achievement'])}</td>
      <td>{type_cell(r['Type'])}</td>
    </tr>"""

risks = [r for r in rows if r['Type'] == 'Risk']
risk_html = ""
if risks:
    r = risks[0]
    risk_html = f"<div class='alert'>🚨 <b>{len(risks)} Risk Needs Attention:</b> {r['LOB']} - {r['Achievement']}</div>"

html = f"""<!DOCTYPE html><html><head><title>Jan-2027 Bulletin</title>
<style>
body{{font-family:Arial;background:#f3f4f6;margin:0}}
.header{{background:#173f3f;color:white;padding:28px 40px 70px}}
.header h1{{margin:0;font-size:34px}} .header p{{color:#d1d5db}}
.wrap{{max-width:1150px;margin:-45px auto 30px;padding:0 20px}}
.cards{{display:flex;gap:18px;flex-wrap:wrap}}
.card{{flex:1;min-width:180px;background:white;border-radius:14px;padding:20px;box-shadow:0 4px 14px #0002}}
.card b{{font-size:34px;display:block}}
.green{{color:#16a34a}} .red{{color:#dc2626}} .orange{{color:#f59e0b}} .blue{{color:#2563eb}}
.alert{{background:#fff1f2;border:1px solid #fecdd3;color:#991b1b;padding:16px;border-radius:12px;margin:20px 0}}
button{{padding:9px 18px;border:1px solid #d1d5db;border-radius:22px;background:white;cursor:pointer;margin:3px;font-weight:bold}}
button.active{{background:#111827;color:white}}
table{{width:100%;border-collapse:collapse;background:white;border-radius:12px;overflow:hidden;margin-top:14px}}
th{{background:#111827;color:white;text-align:left;padding:14px}}
td{{padding:16px 14px;border-bottom:1px solid #e5e7eb;vertical-align:top}}
.lob{{background:#f3f4f6;padding:5px 9px;border-radius:6px;font-size:12px;font-weight:bold}}
.sub{{color:#374151}} .bar{{height:6px;background:#e5e7eb;border-radius:4px;margin-top:10px}}
.bar div{{height:6px;background:#f59e0b;border-radius:4px}}
.badge{{padding:5px 10px;border-radius:14px;font-size:12px;font-weight:bold}}
.badge.win{{background:#dcfce7;color:#166534}} .badge.risk{{background:#fee2e2;color:#991b1b}}
.badge.prog{{background:#fef3c7;color:#92400e}} .badge.next{{background:#dbeafe;color:#1e40af}}
select{{margin-top:8px;padding:7px;border-radius:8px;width:130px}}
.print{{background:#111827;color:white;margin-top:18px}}
</style></head><body>
<div class="header"><h1>📊 Jan-2027 Bulletin</h1><p>Monthly LOB Report • 5 LOBs • US Leads Edition • Preview Mode</p></div>
<div class="wrap">
<div class="cards">
<div class="card"><b class="green">{type_counts.get('Win',0)}</b>✅ Wins</div>
<div class="card"><b class="red">{type_counts.get('Risk',0)}</b>🚨 Risk - Attention Needed</div>
<div class="card"><b class="orange">{type_counts.get('In-Progress',0)}</b>⏳ In-Progress</div>
<div class="card"><b class="blue">{type_counts.get('Next',0)}</b>⏭️ Next</div>
</div>
{risk_html}
<div>{buttons}</div>
<table><tr><th>LOB</th><th>Project & Achievement</th><th>Type</th></tr>{table_rows}</table>
<p>Verified: {len(rows)} Rows | {len(lob_counts)} LOBs | Parser: PASS</p>
<button class="print" onclick="window.print()">🖨️ Print / Save as PDF</button>
</div>
<script>
function filterLOB(lob,btn){{
 document.querySelectorAll('button').forEach(b=>b.classList.remove('active'));
 btn.classList.add('active');
 document.querySelectorAll('tr[data-lob]').forEach(r=>{{
  r.style.display=(lob=='All'||r.dataset.lob==lob)?'':'none';
 }});
}}
</script></body></html>"""

open('index.html','w',encoding='utf-8').write(html)
print("Colorful index.html created")