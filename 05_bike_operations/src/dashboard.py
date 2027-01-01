"""Write a single-file, offline Plotly dashboard from the validated daily panel."""
from pathlib import Path
import pandas as pd
from plotly.offline import get_plotlyjs
root=Path(__file__).resolve().parents[1]

def build(d):
    fields=['date','day_type','month','year','morning','midday','evening','registered','casual','cnt','weekday','gap']
    data=d[fields].to_json(orient='records',date_format='iso')
    html="""<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Capital Bikeshare | Service hours</title>
<style>
*{box-sizing:border-box}body{margin:0;color:#142f46;background:#eff3f4;font:15px 'Segoe UI',sans-serif}
main{max-width:1250px;margin:auto;padding:22px 28px}
header{background:#112e45;color:#fff;padding:25px 0 21px}
header main,.row{display:flex;justify-content:space-between;gap:15px;align-items:center;flex-wrap:wrap}
header main{padding-block:0}h1{margin:4px 0;font-size:32px;font-weight:650;letter-spacing:-1px}
small{color:#88d9ce;font-weight:bold;letter-spacing:2px}label{font-size:13px;color:#bfdae4}
select{display:block;color:#142f46;border:none;background:#fff;border-radius:5px;padding:10px;font:600 15px 'Segoe UI';margin-top:5px}
.kpi,.plots{display:grid;gap:15px;grid-template-columns:repeat(4,minmax(0,1fr))}
.kpi>div,article{border:1px solid #dce5e9;background:white;border-radius:8px;padding:14px 18px}
.kpi>div{color:#486173;font-size:14px}.kpi b{display:block;font-size:29px;color:#00786e;letter-spacing:-.6px}
.plots{grid-template-columns:repeat(2,minmax(0,1fr));margin-top:15px}
h2{margin:0;font-size:18px}p{color:#4e6876;margin:4px 0 0}.chart{height:226px}
footer{margin:17px 0;color:#4e6876;font-size:13px}a{color:#00736c}
@media(max-width:750px){.plots{grid-template-columns:1fr}.kpi{grid-template-columns:1fr 1fr}main{padding:14px}.kpi b{font-size:22px}h1{font-size:25px}}
</style><script>__PLOTLY__</script>
<header><main><div><small>CAPITAL BIKESHARE &nbsp; / &nbsp; WASHINGTON, DC</small>
<h1>When do riders need bikes?</h1>Historical system demand &nbsp; · &nbsp; 2011–2012</div>
<div class="row"><label>Year<select id="year"><option value="">Both years</option><option>2011</option><option>2012</option></select></label>
<label>Schedule<select id="schedule"><option value="">All days</option><option>Workday</option><option>Day off</option></select></label></div></main></header>
<main><section class="kpi" aria-live="polite"><div>Days covered<b id="days"></b></div><div>Total rentals<b id="trips"></b></div><div>Average per day<b id="average"></b></div><div>Casual share<b id="share"></b></div></section>
<section class="plots">
<article><h2>Three service windows</h2><p>Average rentals during each observed hour</p><div class="chart" id="timing"></div></article>
<article><h2>Monthly demand</h2><p>Mean daily rentals by calendar month</p><div class="chart" id="months"></div></article>
<article><h2>Who rides each day?</h2><p>Mean daily rentals by customer type</p><div class="chart" id="mix"></div></article>
<article><h2>Morning minus midday</h2><p>Paired daily gaps in rentals. Positive means busier at 08:00.</p><div class="chart" id="gap"></div></article>
</section>
<footer id="note"></footer><footer>Days off include weekends and observed holidays. Missing hours are excluded from hourly means. The paired gaps here weight each date equally. The report weights weeks equally.<br>Sources &nbsp; <a href="https://doi.org/10.24432/C5W894">UCI Bike Sharing, CC BY 4.0</a> &nbsp; / &nbsp; <a href="https://www.opm.gov/policy-data-oversight/pay-leave/federal-holidays/">US OPM schedules</a></footer></main>
<script>
const all=__ROWS__, el=id=>document.getElementById(id), fmt=n=>Math.round(n).toLocaleString('en-US'),
sum=(rows,key)=>rows.reduce((s,r)=>s+r[key],0), mean=(rows,key)=>{let q=rows.filter(r=>r[key]!=null);return q.length?sum(q,key)/q.length:null};
const teal='#007f78',navy='#244965',orange='#c55628',blue='#4369af';
const chart=(id,traces,extra={})=>Plotly.react(el(id),traces,{margin:{t:16,l:50,r:12,b:40},barmode:'group',
font:{family:'Segoe UI, Arial',size:12,color:navy},xaxis:{fixedrange:true,showgrid:false},yaxis:{fixedrange:true,gridcolor:'#e7eef0',rangemode:'tozero',tickformat:',.0f'},legend:{orientation:'h',y:-.18},hovermode:'x unified',...extra},{displayModeBar:false,responsive:true});
function update(){
let rows=all.filter(r=>(!el('year').value||r.year==el('year').value)&&(!el('schedule').value||r.day_type==el('schedule').value));
let n=rows.length,tot=sum(rows,'cnt');el('days').textContent=fmt(n);el('trips').textContent=fmt(tot);
el('average').textContent=fmt(tot/n);el('share').textContent=(100*sum(rows,'casual')/tot).toFixed(1)+'%';
let types=['Workday','Day off'].filter(t=>rows.some(r=>r.day_type==t));
chart('timing',types.map(t=>({type:'bar',name:t,x:['08:00','13:00','17:00'],y:['morning','midday','evening'].map(k=>mean(rows.filter(r=>r.day_type==t),k)),marker:{color:t=='Workday'?teal:orange},hovertemplate:'%{y:.1f}<extra></extra>'})));
let months='Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split(' ');
chart('months',[{type:'scatter',mode:'lines+markers',x:months,y:months.map((m,i)=>mean(rows.filter(r=>r.month==i+1),'cnt')),line:{color:teal,width:3},fill:'tozeroy',fillcolor:'#e4f3f0',hovertemplate:'%{y:,.0f}<extra></extra>'}]);
let weekdays='Mon Tue Wed Thu Fri Sat Sun'.split(' ').filter((_,i)=>rows.some(r=>r.weekday==i));
chart('mix',['registered','casual'].map((k,i)=>({type:'bar',x:weekdays,name:i?'Casual':'Registered',marker:{color:i?orange:navy},y:weekdays.map(w=>mean(rows.filter(r=>r.weekday=='Mon Tue Wed Thu Fri Sat Sun'.split(' ').indexOf(w)),k)),hovertemplate:'%{y:,.0f}<extra></extra>'})),{barmode:'stack'});
let pairs=rows.filter(r=>r.gap!=null);
chart('gap',types.map(t=>({type:'histogram',name:t,marker:{color:t=='Workday'?teal:orange},opacity:.82,xbins:{start:-900,end:900,size:75},x:pairs.filter(r=>r.day_type==t).map(r=>r.gap),hovertemplate:'%{y} days<extra></extra>'})),{barmode:'overlay',xaxis:{zeroline:true,zerolinecolor:navy,fixedrange:true},yaxis:{title:{text:'Days'},fixedrange:true,gridcolor:'#e7eef0'}});
el('note').textContent=fmt(pairs.length)+' dates have both hours. Average gap across those dates is '+fmt(mean(pairs,'gap'))+' rentals.';
}
el('schedule').onchange=el('year').onchange=update;update();
</script></html>"""
    target=root/'reports'/'dashboard.html'
    target.write_text(html.replace('__PLOTLY__',get_plotlyjs()).replace('__ROWS__',data),encoding='utf8')
    return target

if __name__=='__main__':
    build(pd.read_csv(root/'data'/'daily_panel.csv',parse_dates=['date']))

