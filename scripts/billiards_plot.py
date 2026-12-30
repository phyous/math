def gain(a):
    if a <= 0.5:
        return a * (2 - 3 * a) / (3 * (1 - a * a))
    return (1 - a) ** 2 * (3 * a - 1) / (3 * (1 + a) * a * a)


def billiard_chart(data):
    for row in data("billiards", "profiles")[:201]:
        assert abs((1 - gain(float(row["offset"]))) / 2 - float(row["near_half"])) < 1e-12

    def pos(a):
        return (156 + a * 178, 135 - 650 * gain(a))

    p = "M" + "L".join(f"{u:.2f} {v:.2f}" for u, v in (pos(i / 400) for i in range(401)))
    x, y = pos(0.382)
    return (
        f'''<div class="billiard"><svg viewBox="0 0 350 178" role="img" aria-label="The top exit is fixed. Moving the bottom exit by 0.382 of an exit width gives the biggest reduction in late survivors.">
    <g fill="#2c4942" font-size="13">
    <text x="65" y="19" text-anchor="middle">Fixed exit</text>
    <g fill="none" stroke-width="6"><circle cx="65" cy="87" r="52" fill="#ffffff" stroke="#24524b"/>
    <path d="M51.54 36.77 A52 52 0 0 1 78.46 36.77" stroke="#e6f1ed" stroke-width="9"/>
    <path d="M51.54 36.77 A52 52 0 0 1 78.46 36.77" stroke="#00745f"/>
    <path d="M65 35V145" stroke="#53736b" stroke-dasharray="3 3" stroke-width="1.5"/>
    <g id="bl-slot" transform="rotate(11.46 65 87)">
    <path d="M51.54 137.23 A52 52 0 0 0 78.46 137.23" stroke="#e6f1ed" stroke-width="10"/>
    <path d="M51.54 137.23 A52 52 0 0 0 78.46 137.23" stroke="#b64c13"/>
    <circle cx="65" cy="139" r="3.1" fill="#b64c13" stroke="#fffefa" stroke-width="1.3"/></g></g>
    <text x="65" y="164" fill="#973807" text-anchor="middle">Movable exit</text>
    <text x="156" y="19">Fewer still inside</text>
    <g stroke="#9ebeb1" stroke-width="1"><path d="M156 42V135H334" fill="none"/><path d="M156 70H334" stroke-dasharray="3 3"/></g>
    <text x="152" y="74" text-anchor="end" font-size="12">10%</text>
    <text x="152" y="138" text-anchor="end" font-size="12">0%</text>
    <text x="156" y="153" text-anchor="middle">0</text><text x="245" y="153" text-anchor="middle">½</text><text x="334" y="153" text-anchor="middle">1</text>
    <text x="245" y="173" text-anchor="middle">Shift in exit widths</text>
    <path d="{p}" stroke-width="3" stroke="#006d59" fill="none"/><path d="M{x} 43V135" id="bl-pin" stroke="#973807" stroke-dasharray="3 2"/><circle id="bl-dot" cx="{x}" cy="{y}" r="5.5" fill="#b64c13" stroke="#fff" stroke-width="1.7"/></g></svg>
    <div class="celltool"><label for="bl-shift">Shift from opposite <output id="bl-offset" for="bl-shift">0.382 widths</output></label><input id="bl-shift" type="range" min="0" max="1000" value="382" step="1" aria-valuetext="0.382 exit widths"/></div>
    <div class="echo"><div class="filters"><button type="button" id="bl-zero" aria-pressed="false">Opposite</button>
    <button type="button" id="bl-best" aria-pressed="true">Best shift</button></div></div>
    <div id="bl-score" aria-live="polite" style="font-variant-numeric:tabular-nums;font-size:1.08rem;color:#005747;line-height:1.32;font-weight:600">12.73% fewer late survivors</div></div>
    '''
        + """<script>
    (()=>{
      const item=x=>document.getElementById('bl-'+x), slider=item('shift');
      function display(v){
        slider.value=v;
        const a=v/1000, g=a<=.5?a*(2-3*a)/(3*(1-a*a)):(1-a)**2*(3*a-1)/(3*(1+a)*a*a);
        const x=156+a*178,y=135-650*g;
        item('slot').setAttribute('transform','rotate('+(a*30)+' 65 87)');
        item('dot').setAttribute('cx',x);item('dot').setAttribute('cy',y);
        item('pin').setAttribute('d','M'+x+' '+y+'V135');
        item('score').textContent=g===0?'Same as opposite exits':(g<.00005?'Under 0.01':(g*100).toFixed(2))+'% fewer late survivors';
        item('offset').textContent=(a===0||a===1?String(a):a.toFixed(3))+(a===1?' width':' widths');
        slider.setAttribute('aria-valuetext',item('offset').textContent);
        item('zero').setAttribute('aria-pressed',v===0);item('best').setAttribute('aria-pressed',v===382);
      }
      slider.oninput=()=>display(+slider.value);
      item('zero').onclick=()=>display(0);item('best').onclick=()=>display(382);
      display(+slider.value);
    })()
    </script>"""
    )
