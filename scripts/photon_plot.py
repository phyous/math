def photon_chart():
    return """<div id="ph-interactive"><p class="minor" style="margin-bottom:16px">The source always averages one photon per trial at 5 GHz. Make it shine less often and each burst gets brighter.</p>
    <div class="celltool"><label for="ph-rate">How often the source is on <output id="ph-duty" for="ph-rate">10%</output></label>
    <input id="ph-rate" type="range" min="1" max="100" value="10" step="1"/>
    </div>
    <div class="report">
    <div>5 GHz mean <b>1.0000</b></div>
    <div>20 GHz mean <b id="ph-high">0.2155</b></div>
    <span>Average photons per trial at each frequency</span></div>
    <svg viewBox="0 0 330 155" role="img" aria-label="Actual and predicted click rates on a scale from zero to fifty percent." id="ph-plot">
    <g font-size="14" fill="#294c45">
    <text x="8" y="21">Actual chance of a click</text>
    <text x="322" y="21" font-size="18" text-anchor="end" fill="#006d59" font-weight="650" id="ph-p">9.09%</text>
    <path d="M8 41H322M8 102H322" stroke="#d2e2d9" stroke-width="11"/>
    <path d="M8 41h57.09" stroke="#006d59" stroke-width="11" id="ph-actual"/>
    <text x="8" y="82">Two-reading estimate</text>
    <text x="322" y="82" font-size="18" text-anchor="end" fill="#a83f10" font-weight="650" id="ph-q">11.15%</text>
    <path d="M8 102h70" stroke="#ac4813" stroke-width="11" id="ph-predict"/>
    <text x="8" y="132">0%</text><text x="165" y="132" text-anchor="middle">25%</text><text x="322" y="132" text-anchor="end">50%</text>
    </g></svg>
    <div class="celltool" aria-live="polite" style="margin:-9px 0 13px;font-weight:600;color:#154b40" id="ph-err"></div>
    <script>(()=>{const ph=id=>document.getElementById('ph-'+id),s=ph('rate'),pct=x=>(100*x).toFixed(2)+'%';
    s.oninput=()=>{const d=s.value/100,h=1/(4+6*d+4*d*d+d**3),p=d/(1+d),q=.02131668213471375+.6528425691431696*(1-4*h);
    ph('duty').textContent=s.value+'%';s.setAttribute('aria-valuetext',s.value+' percent');
    ph('p').textContent=pct(p);ph('q').textContent=pct(q);ph('high').textContent=h.toFixed(4);
    ph('actual').setAttribute('d','M8 41h'+(628*p));ph('predict').setAttribute('d','M8 102h'+(628*q));
    ph('err').textContent='Off by '+(100*Math.abs(p-q)).toFixed(2)+' percentage points';
    ph('plot').setAttribute('aria-label','Clicks on '+pct(p)+' of trials. Estimate '+pct(q)+'.')};
    s.oninput()})()</script>
    </div>"""
