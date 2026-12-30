import csv
import json
from pathlib import Path


def signpanel():
    source = Path(__file__).resolve().parent.parent / "studies/billiards/signs.csv"
    records = list(csv.DictReader(source.open()))
    by = [
        [
            {"n": int(r["N"]), "p": float(r["pair"]), "l": float(r["low"]), "h": float(r["high"])}
            for r in records
            if r["series"] == s
        ]
        for s in ["difference", "raw"]
    ]
    assert all(len(a) == 22 and all(v["l"] * v["h"] > 0 for v in a) for a in by)
    assert [sum(r["p"] * r["l"] > 0 for r in a) for a in by] == [22, 11]
    return (
        """<section id="signs" class="grid signpanel" aria-labelledby="sg-heading"><div>
    <div class="key">A closer look · 44 tests</div>
    <h3 id="sg-heading">Can we predict which way the count will miss?</h3>
    <p>Even a very good estimate can leave you with a few more or fewer particles than expected. A number from the Riemann zeta function predicts that the error should alternate between positive and negative at particular exit sizes.</p>
    <p>We chose the sizes first, then calculated what happens. At one size at a time, the error stayed positive on all 22 tests. Combining four sizes removes a background trend. <b>All 22 signs then matched.</b></p>
    <p class="minor">Each method predicts its own set of sizes. We tested ideal trajectories by calculation. A tiny measurement error could flip the hardest case. These checks can’t settle the Riemann hypothesis.</p>
    </div><figure class="chart">
    <div class="echo"><div class="filters"><button id="sg-mix" aria-pressed="true">Four sizes</button><button id="sg-single" aria-pressed="false">One size</button></div></div>
    <div class="sub" id="sg-total">22 of 22 signs matched</div>
    <svg id="sg-plot" role="img" viewBox="0 0 332 160" aria-label="Each bar is the calculated error. The orange dots predict the sign."></svg>
    <div class="celltool">
    <label for="sg-pick">Inspect test <output id="sg-number" for="sg-pick">1 of 22</output></label>
    <input type="range" min="1" step="1" max="22" value="1" id="sg-pick">
    </div>
    <div class="report" aria-live="polite">
    <div>Predicted <b id="sg-p"></b></div>
    <div>Calculated <b id="sg-y"></b></div>
    <strong id="sg-status"></strong><span id="sg-size"></span>
    </div><figcaption>The bars show the calculated error after scaling. Orange dots show the prediction from the first zeta zero. A match means both lie on the same side of zero.</figcaption>
    </figure>
    <script>(()=>{const series="""
        + json.dumps(by, separators=(",", ":"))
        + """,q=s=>document.getElementById('sg-'+s),sel=q('pick'),chart=q('plot');
    let mode=0;
    const pretty=v=>v.toLocaleString('en-US'),label=v=>(v<0?'Negative':'Positive')+' ('+(v<0?'−':'+')+Math.abs(v).toFixed(3)+')';
    const render=()=>{
        const all=series[mode],i=Number(sel.value)-1;
        const f=all[i],mid=(f.l+f.h)/2,ok=mid*f.p>0;
        const y=v=>mode===0?(79-273*v):(127-245*v);
        q('mix').setAttribute('aria-pressed',mode===0);q('single').setAttribute('aria-pressed',mode===1);
        q('number').textContent=(i+1)+' of 22';sel.setAttribute('aria-valuetext','Test '+(i+1)+' out of 22');
        q('total').textContent=all.filter(r=>r.p*r.l>0).length+' of 22 signs matched';
        let svg='<rect x="'+(23.5+13.8*i)+'" y="5" width="13" height="135" fill="#c8dcd1" rx="3"/>';
        for(const u of (mode===0?[.2,0,-.2]:[.4,.2,0])){
           svg+='<path d="M23 '+y(u)+'H329" stroke="'+(u?'#c6d6cf':'#2e5045')+'"/><text x="20" y="'+(y(u)+4)+'" text-anchor="end" font-size="11" fill="#354c44">'+(u===0?'0':u<0?'−.2':String(u).slice(1))+'</text>';
        }
        all.forEach((r,j)=>{
           const x=30+13.8*j;
           svg+='<path d="M'+x+' '+y(0)+'V'+y((r.h+r.l)/2)+'" stroke="'+(j===i?'#002f29':'#06755e')+'" stroke-width="6"/><circle cx="'+x+'" cy="'+y(r.p)+'" r="3.1" fill="#b74910" stroke="white" stroke-width="1"/>';
        });
        chart.innerHTML=svg+'<text x="24" y="154" fill="#294d45" font-size="12">Wider exits</text><text x="329" y="154" text-anchor="end" fill="#294d45" font-size="12">Narrower exits →</text>';
        q('p').textContent=label(f.p);q('y').textContent=label(mid);
        q('status').textContent=ok?'Signs match':'Signs differ';q('status').style.color=ok?'#005c48':'#9d3a0c';
        q('size').textContent='Divide the wall into '+pretty(f.n)+' equal arcs.'+(mode?' Each exit is one arc wide.':' Test exits of 1, ½, ¼ and ⅛ of an arc.');
    };
    sel.oninput=render;q('mix').onclick=()=>{mode=0;render()};q('single').onclick=()=>{mode=1;render()};render()
    })()</script></section>"""
    )
