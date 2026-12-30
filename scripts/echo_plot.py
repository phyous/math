import csv
import json
from pathlib import Path


def echo():
    with open(Path(__file__).resolve().parents[1] / "studies/echo/steer.csv") as f:
        rows = list(csv.reader(f))[1:]
    assert rows[11][0] == "45" and rows[0][0] == "center" and all(len(r) == 260 for r in rows)
    data = []
    for a, k, c, e, *m in rows:
        m = [float(v) for v in m]
        scale = max(map(abs, m))
        data.append(
            {
                "a": a,
                "rank": int(k),
                "err": None if not e else round(100 * float(e), 2),
                "v": [round(x * 100 / scale) for x in m],
            }
        )
    return """<div class="echo">
 <div class="filters" role="group" aria-label="Readout"><button id="ec-base" type="button" aria-pressed="true">Centers</button><button id="ec-pair" type="button" aria-pressed="false">Two sides</button></div>
 <div class="echo-out">
 <canvas width="320" height="320" id="ec-img" role="img" aria-label="The sensors report the same signal"></canvas>
 <div aria-live="polite"><b id="ec-count">1</b> <span>of 1,024 combinations recovered</span>
 <div id="ec-noise">All sensors agree.</div></div></div>
 <div class="celltool"><label for="ec-angle">Angle from vertical <output id="ec-direction">Center</output></label><input type="range" value="0" min="0" max="21" step="1" id="ec-angle" aria-label="Change reading angle">
 <div class="angles"><span>Center</span><span>45°</span><span>90°</span></div></div>
 </div><script>
 (function(){
 const data=DATA_INSERT;
 const el=id=>document.getElementById('ec-'+id);
 const c=el('img'),ctx=c.getContext('2d'),inp=el('angle');
 let last=11;
 function render(i){
 const r=data[i],label=i?r.a+'°':'Center';if(i)last=i;
 el('base').setAttribute('aria-pressed',String(!i));el('pair').setAttribute('aria-pressed',String(!!i));
 el('count').innerText=r.rank.toLocaleString('en-US');el('direction').textContent=label;
 inp.value=i;inp.setAttribute('aria-valuetext',label);
 el('noise').textContent=i===0?'All sensors agree.':r.err===null?'Half the information is lost.':'With 1% noise, expect about '+r.err+'% error.';
 ctx.fillStyle='#fcfcf8';ctx.fillRect(0,0,320,320);
 c.setAttribute('aria-label',label+', '+r.rank+' independent combinations');
 r.v.forEach((v,j)=>{ctx.globalAlpha=Math.abs(v)/100;ctx.fillStyle=v>0?'#056c5c':'#c15b26';ctx.fillRect(20*(j%16),20*Math.floor(j/16),19,19);ctx.globalAlpha=1;});
 }
 el('base').onclick=()=>render(0);el('pair').onclick=()=>render(last);
 inp.oninput=()=>render(+inp.value);
 render(0);
 })();
 </script>""".replace("DATA_INSERT", json.dumps(data, separators=(",", ":")))
