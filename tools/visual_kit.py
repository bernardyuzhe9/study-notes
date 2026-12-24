"""Build a visual study-notes page (index.html) and notes.md from a content dict."""
import html, json, re

def _ic(C):
    """Icon variant for a certification: huawei, aws, or the default blue."""
    v = str(C.get("vendor", "") or C.get("code", "")).lower()
    return "-huawei" if ("huawei" in v or v.startswith("h1")) else "-aws" if ("aws" in v or "-c0" in v) else ""


def e(s): return html.escape(str(s), quote=True)
def rich(s):
    """Escape, then allow **bold** and `code`."""
    s = e(s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    return re.sub(r'`(.+?)`', r'<code>\1</code>', s)
def plain(s): return re.sub(r'\*\*(.+?)\*\*', r'**\1**', str(s))

CSS = """
:root{color-scheme:light dark;--bg:light-dark(#fff,#111318);--ink:light-dark(#15171c,#eef0f4);--soft:light-dark(#555b66,#aab1bd);--zone:light-dark(VZL,VZD);--line:light-dark(#e2e5ea,#2a2f38);--c:light-dark(VCL,VCD);--on:light-dark(#fff,#111318);--hot:light-dark(#8a5300,#ffc163);--hotbg:light-dark(#fff3dc,#33240f);--ok:light-dark(#0b7a3b,#5fd08f)}
*{box-sizing:border-box;min-width:0}html{scroll-padding-top:60px}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 Inter,system-ui,sans-serif;overflow-x:clip}
h1,h2,h3,.big{font-family:Sora,system-ui,sans-serif;font-weight:600;line-height:1.15;margin:0;text-wrap:balance}
h1{font-size:clamp(30px,5vw,48px)}h2{font-size:clamp(26px,4vw,38px)}h3{font-size:20px;margin-bottom:12px}p{margin:0}
code{font:14px ui-monospace,Menlo,monospace;background:var(--zone);padding:1px 5px;border-radius:3px}
#home-link{display:block;padding:10px max(5vw,16px);background:#0b0d14;color:#fff;text-decoration:none;font-size:15px}
header{background:VCL;color:#fff;padding:clamp(30px,5vw,56px) max(5vw,16px)}
.in{max-width:1200px;margin:auto}.hero p{margin-top:14px;max-width:62ch;font-size:17px}
.pass{display:inline-flex;align-items:center;gap:8px;background:#fff;color:#0b7a3b;font:600 14px Inter;padding:6px 12px;border-radius:999px;margin-bottom:16px}
.fmt{display:flex;flex-wrap:wrap;gap:4px;margin-top:24px}.fmt div{background:rgba(0,0,0,.22);padding:10px 12px;font-size:14px;line-height:1.3;flex:1 1 180px}.fmt b{display:block;font:600 18px Sora,sans-serif}
nav{background:var(--bg);border-bottom:1px solid var(--line);display:flex;gap:2px;overflow-x:auto;padding:0 max(5vw,16px);position:sticky;top:0;z-index:2}
nav a{flex:none;color:var(--ink);text-decoration:none;padding:12px 10px;min-height:44px;font-size:15px;font-weight:500}nav a:hover{color:var(--c)}
section{padding:clamp(30px,5vw,56px) max(5vw,16px);border-bottom:1px solid var(--line)}section:nth-of-type(even){background:var(--zone)}
.lede{color:var(--soft);max-width:68ch;margin-top:10px;font-size:17px}
.g{display:grid;gap:34px 32px;grid-template-columns:repeat(auto-fit,minmax(min(100%,460px),1fr));margin-top:28px}.blk.wide{grid-column:1/-1}
.flow{display:flex;flex-wrap:wrap;gap:8px;align-items:stretch}.flow>div{flex:1 1 140px;background:var(--bg);border:2px solid var(--c);border-radius:6px;padding:10px 12px;position:relative;font-size:14px;line-height:1.35}
.flow>div b{display:block;color:var(--c);font:600 15px Sora,sans-serif;margin-bottom:2px}.flow>div:not(:last-child)::after{content:"→";position:absolute;right:-8px;top:50%;transform:translate(50%,-50%);color:var(--c);font-weight:700;z-index:1}
.cards{display:grid;gap:8px;grid-template-columns:repeat(auto-fill,minmax(min(100%,200px),1fr))}.cards>div{background:var(--bg);border:1px solid var(--line);border-left:5px solid var(--line);padding:10px 12px;border-radius:4px;font-size:14px;line-height:1.4}
.cards>div b{display:block;font:600 15px Sora,sans-serif;margin-bottom:3px}.cards>div.hl{border-left-color:var(--c)}.cards>div.hl b{color:var(--c)}
.tw{overflow-x:auto;border:1px solid var(--line);border-radius:4px;background:var(--bg)}table{border-collapse:collapse;width:100%;font-size:14px;line-height:1.35}
th,td{padding:8px 10px;text-align:left;vertical-align:top;border-bottom:1px solid var(--line)}th{background:var(--c);color:var(--on);font-weight:600;white-space:nowrap}td:first-child{font-weight:600}tr:last-child td{border-bottom:0}
.bars{display:grid;gap:8px}.bars>div{display:grid;grid-template-columns:minmax(0,10em) minmax(0,1fr);gap:10px;align-items:center;font-size:14px;line-height:1.25}
.bars i{display:block;height:24px;background:var(--c);color:var(--on);font:600 12px/24px Inter;font-style:normal;padding-left:6px;border-radius:2px;white-space:nowrap;min-width:max-content;padding-right:6px}.bars small{display:block;color:var(--soft);font-size:12.5px;margin-top:2px}
.ladder{display:grid;gap:4px}.ladder>div{display:grid;grid-template-columns:2.2em minmax(0,1fr);gap:10px;align-items:center;background:var(--bg);padding:9px 12px;border-radius:4px;font-size:14px;line-height:1.35;border:1px solid var(--line)}
.ladder>div span{display:grid;place-items:center;width:2em;height:2em;border-radius:50%;background:var(--c);color:var(--on);font:600 14px Sora,system-ui,sans-serif}.ladder b{font-family:Sora,sans-serif}
.lcap{display:flex;justify-content:space-between;font-size:12.5px;color:var(--soft);margin:2px 4px}
.pick{display:grid;gap:5px}.pick>div{display:grid;grid-template-columns:minmax(0,1.2fr) auto minmax(0,1fr);gap:10px;align-items:center;background:var(--bg);border:1px solid var(--line);padding:8px 12px;border-radius:4px;font-size:14px;line-height:1.35}
.pick>div>span:nth-child(2){color:var(--c);font-weight:700}.pick>div>span:last-child{font-weight:600;color:var(--c)}
.trap{background:var(--hotbg);padding:10px 14px;border-radius:4px;margin-top:12px;font-size:15px}.trap b:first-child{color:var(--hot)}
.cap{font-size:14px;color:var(--soft);margin-top:8px}
details.more{margin-top:28px;border-top:3px solid var(--c)}details.more>summary{cursor:pointer;list-style:none;font:600 17px Sora,sans-serif;padding:14px 0;min-height:44px;color:var(--c)}details.more>summary::before{content:"+ "}details.more[open]>summary::before{content:"− "}
.mg{display:grid;gap:16px 28px;grid-template-columns:repeat(auto-fit,minmax(min(100%,380px),1fr))}.mg h4{margin:0 0 6px;font:600 16px Sora,sans-serif}.mg ul{margin:0;padding-left:1.2em;font-size:15px}.mg li{margin:3px 0}
.xbar{display:flex;flex-wrap:wrap;gap:8px;align-items:center;justify-content:space-between;padding:10px max(5vw,16px);background:var(--zone);font-size:15px}
.btn{border:2px solid var(--c);color:var(--c);background:var(--bg);border-radius:4px;padding:6px 14px;min-height:40px;font:600 14px Inter;cursor:pointer}
.fc{display:grid;gap:8px;grid-template-columns:repeat(auto-fill,minmax(min(100%,220px),1fr));margin-top:20px}.fc button{background:var(--bg);border:2px solid var(--c);border-radius:6px;padding:14px;min-height:96px;text-align:left;font:15px/1.35 Inter;color:var(--ink);cursor:pointer}
.fc button b{display:block;font:600 15px Sora,system-ui,sans-serif;color:var(--c);margin-bottom:4px}.fc button .a{display:none}.fc button.on{background:var(--c);color:var(--on)}.fc button.on b{color:var(--on)}.fc button.on .a{display:block}.fc button.on .q{display:none}
.pairs{display:grid;gap:8px;margin-top:20px}.pairs>div{display:grid;grid-template-columns:minmax(0,1fr) 2.2em minmax(0,1fr);gap:6px;align-items:stretch}.pairs>div>div{background:var(--bg);border:1px solid var(--line);padding:10px 12px;border-radius:4px;font-size:14px;line-height:1.35}
.pairs>div>div b{display:block;font:600 15px Sora,system-ui,sans-serif;color:var(--c)}.pairs>div>span{display:grid;place-items:center;font:600 13px Inter;color:var(--soft)}
.q{background:var(--bg);border:1px solid var(--line);border-radius:6px;padding:14px;margin-top:10px}.q p{font-weight:600;margin-bottom:8px}.q .o{display:flex;flex-wrap:wrap;gap:6px}
.q .o button{border:1px solid var(--line);background:var(--zone);border-radius:4px;padding:8px 12px;min-height:40px;text-align:left;font:14px Inter;color:var(--ink);cursor:pointer}
.q .o button.y{background:var(--ok);color:#fff;border-color:var(--ok)}.q .o button.n{background:#b3261e;color:#fff;border-color:#b3261e}.q .w{display:none;margin-top:8px;font-size:14px;color:var(--soft)}.q.done .w{display:block}
#score{font:600 18px Sora,system-ui,sans-serif}
footer{padding:28px max(5vw,16px);font-size:14px;color:var(--soft)}
@media (max-width:640px){.flow>div{flex-basis:100%}.flow>div:not(:last-child)::after{content:"↓";right:50%;top:auto;bottom:-14px;transform:translateX(50%)}.flow{gap:14px}
.pick>div{grid-template-columns:1fr}.pick>div>span:nth-child(2){display:none}.bars>div{grid-template-columns:1fr}.pairs>div{grid-template-columns:1fr}.pairs>div>span{display:none}}
@media (prefers-reduced-motion:reduce){*{transition:none!important}}
"""

def block(kind, *a):
    if kind == 'flow':
        return '<div class="flow">' + ''.join(f'<div><b>{rich(t)}</b>{rich(x)}</div>' for t, x in a[0]) + '</div>'
    if kind == 'cards':
        return '<div class="cards">' + ''.join(
            f'<div class="{"hl" if len(c) > 2 and c[2] else ""}"><b>{rich(c[0])}</b>{rich(c[1])}</div>' for c in a[0]) + '</div>'
    if kind == 'table':
        hd, rows = a[0], a[1]
        return ('<div class="tw"><table><thead><tr>' + ''.join(f'<th>{rich(h)}</th>' for h in hd) + '</tr></thead><tbody>' +
                ''.join('<tr>' + ''.join(f'<td>{rich(c)}</td>' for c in r) + '</tr>' for r in rows) + '</tbody></table></div>')
    if kind == 'bars':
        items, mx = a[0], a[1]
        return '<div class="bars">' + ''.join(
            f'<div><span>{rich(l)}{f"<small>{rich(n)}</small>" if n else ""}</span><i style="width:{max(4, v / mx * 100):.0f}%">{e(lab)}</i></div>'
            for l, v, lab, n in items) + '</div>'
    if kind == 'ladder':
        items, lo, hi = a[0], (a[1] if len(a) > 1 else ''), (a[2] if len(a) > 2 else '')
        cap = f'<div class="lcap"><span>{e(lo)}</span><span>{e(hi)}</span></div>' if lo or hi else ''
        return cap + '<div class="ladder">' + ''.join(f'<div><span>{i+1}</span><div><b>{rich(t)}</b> — {rich(x)}</div></div>' for i, (t, x) in enumerate(items)) + '</div>'
    if kind == 'pick':
        return '<div class="pick">' + ''.join(f'<div><span>{rich(s)}</span><span>→</span><span>{rich(t)}</span></div>' for s, t in a[0]) + '</div>'
    raise ValueError(kind)

def md_block(kind, *a):
    L = []
    if kind == 'flow': L.append(' → '.join(f'**{t}** ({x})' if x else f'**{t}**' for t, x in a[0]))
    elif kind in ('cards',): L += [f'- **{c[0]}**: {c[1]}' for c in a[0]]
    elif kind == 'table':
        L.append('| ' + ' | '.join(a[0]) + ' |'); L.append('|' + '---|' * len(a[0]))
        L += ['| ' + ' | '.join(str(c).replace('|', '/') for c in r) + ' |' for r in a[1]]
    elif kind == 'bars': L += [f'- **{l}**: {lab}' + (f' ({n})' if n else '') for l, v, lab, n in a[0]]
    elif kind == 'ladder': L += [f'{i+1}. **{t}**: {x}' for i, (t, x) in enumerate(a[0])]
    elif kind == 'pick': L += [f'- {s} → **{t}**' for s, t in a[0]]
    return '\n'.join(L)

def build(C, out_html, out_md):
    zl, zd, cl, cd = C['colors']
    css = CSS.replace('VZL', zl).replace('VZD', zd).replace('VCL', cl).replace('VCD', cd)
    H = [f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">',
         f'<title>{e(C["code"])} {e(C["title"])} notes</title>',
         f'<link rel="icon" href="../../../icon{_ic(C)}.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="../../../apple-touch-icon{_ic(C)}.png"><meta name="theme-color" content="{ {"-huawei": "#c7000b", "-aws": "#e2620b"}.get(_ic(C), "#2f5bff") }">',
         '<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600&family=Sora:wght@600&display=swap" rel="stylesheet">',
         f'<style>{css}</style></head><body>',
         '<a id="home-link" href="../../../">← All study notes</a>',
         f'<header><div class="in hero"><span class="pass">✓ Passed{(" · " + e(C["passed"])) if C.get("passed") else ""}</span>',
         f'<h1>{e(C["title"])}, in pictures</h1><p>{rich(C["intro"])}</p>',
         '<div class="fmt">' + ''.join(f'<div><b>{rich(a)}</b>{rich(b)}</div>' for a, b in C['facts']) + '</div></div></header>',
         '<div class="xbar"><span>Each section: pictures first, then a <b>deeper detail</b> panel. Flashcards, confused pairs and a quiz are at the end.</span><button class="btn" id="xall" type="button">Open all detail</button></div>',
         '<nav aria-label="Sections">' + ''.join(f'<a href="#{s["id"]}">{e(s["nav"])}</a>' for s in C['sections']) +
         '<a href="#cards">Cards</a><a href="#pairs">Pairs</a><a href="#quiz">Quiz</a></nav><main>']
    M = [f'# {C["code"]} {C["title"]}', '', f'Status: passed{(" (" + C["passed"] + ")") if C.get("passed") else ""}. Visual page: index.html in this folder.', '', C['intro'], '']
    for s in C['sections']:
        H.append(f'<section id="{s["id"]}"><div class="in"><h2>{e(s["title"])}</h2><p class="lede">{rich(s["lede"])}</p><div class="g">')
        M += [f'## {s["md"]}', '', s['lede'], '']
        for b in s['blocks']:
            h, kind, args = b[0], b[1], b[2:]
            wide = (kind == 'table' and len(args[0]) > 2) or (kind == 'flow' and len(args[0]) > 4)
            trap = ''
            if args and isinstance(args[-1], dict):
                opt = args[-1]; args = args[:-1]; trap = opt.get('trap', ''); wide = opt.get('wide', wide); cap = opt.get('cap', '')
            else: cap = ''
            H.append(f'<div class="blk{" wide" if wide else ""}"><h3>{rich(h)}</h3>{block(kind, *args)}' +
                     (f'<p class="cap">{rich(cap)}</p>' if cap else '') + (f'<p class="trap"><b>Trap:</b> {rich(trap)}</p>' if trap else '') + '</div>')
            M += [f'### {h}', '', md_block(kind, *args), '']
            if cap: M += [cap, '']
            if trap: M += [f'> **Trap:** {trap}', '']
        H.append('</div>')
        if s.get('detail'):
            H.append('<details class="more"><summary>Deeper detail</summary><div class="mg">' + ''.join(
                f'<div><h4>{rich(t)}</h4><ul>' + ''.join(f'<li>{rich(x)}</li>' for x in xs) + '</ul></div>' for t, xs in s['detail']) + '</div></details>')
            M += ['### Deeper detail', '']
            for t, xs in s['detail']: M += [f'**{t}**', ''] + [f'- {x}' for x in xs] + ['']
        H.append('</div></section>')
    # cards, pairs, quiz
    H.append(f'<section id="cards"><div class="in"><h2>Flashcards</h2><p class="lede">Tap a card to flip it. {len(C["cards"])} cards.</p><div class="fc">' +
             ''.join(f'<button type="button"><span class="q"><b>{rich(q)}</b>Tap to reveal</span><span class="a"><b>{rich(q)}</b>{rich(a)}</span></button>' for q, a in C['cards']) + '</div></div></section>')
    M += ['## Flashcards', ''] + [f'- **{q}**: {a}' for q, a in C['cards']] + ['']
    H.append('<section id="pairs"><div class="in"><h2>Confused pairs</h2><p class="lede">The exam likes to put these side by side.</p><div class="pairs">' +
             ''.join(f'<div><div><b>{rich(a)}</b>{rich(ad)}</div><span>vs</span><div><b>{rich(b)}</b>{rich(bd)}</div></div>' for a, ad, b, bd in C['pairs']) + '</div></div></section>')
    M += ['## Confused pairs', ''] + [f'- **{a}** ({ad}) vs **{b}** ({bd})' for a, ad, b, bd in C['pairs']] + ['']
    H.append(f'<section id="quiz"><div class="in"><h2>Quiz</h2><p class="lede">{len(C["quiz"])} questions. Tap an answer to check it.</p><p id="score" aria-live="polite"></p><div id="qs"></div><p style="margin-top:14px"><button class="btn" id="reset" type="button">Reset quiz</button></p></div></section></main>')
    M += ['## Self-test', '']
    for i, (q, o, a, w) in enumerate(C['quiz'], 1): M += [f'{i}. {q}', f'   - Answer: **{o[a]}**. {w}']
    H.append(f'<footer><div class="in">Personal revision notes made from the {e(C["source"])}. Course slides are not included.</div></footer>')
    H.append('<script>const Q=' + json.dumps(C['quiz'], ensure_ascii=False) + r""";
const $=i=>document.getElementById(i),E=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c])).replace(/\*\*(.+?)\*\*/g,'<b>$1</b>');
let n=0,r=0;const sc=()=>$('score').textContent=n?`${r} right, ${n} of ${Q.length} answered`:`0 of ${Q.length} answered`;
function draw(){n=r=0;$('qs').innerHTML=Q.map((q,i)=>`<div class="q" data-i="${i}"><p>${i+1}. ${E(q[0])}</p><div class="o">${q[1].map((o,j)=>`<button type="button" data-j="${j}">${E(o)}</button>`).join('')}</div><p class="w">${E(q[3])}</p></div>`).join('');sc()}
$('qs').onclick=ev=>{const b=ev.target.closest('button');if(!b)return;const d=b.closest('.q');if(d.classList.contains('done'))return;const q=Q[d.dataset.i],j=+b.dataset.j;d.classList.add('done');n++;if(j===q[2])r++;else b.classList.add('n');d.querySelectorAll('button')[q[2]].classList.add('y');sc()};
$('reset').onclick=()=>{draw();$('quiz').scrollIntoView()};draw();
document.querySelectorAll('.fc button').forEach(b=>b.onclick=()=>b.classList.toggle('on'));
let xo=false;$('xall').onclick=()=>{xo=!xo;document.querySelectorAll('details.more').forEach(d=>d.open=xo);$('xall').textContent=xo?'Close all detail':'Open all detail'};
</script></body></html>""")
    open(out_html, 'w').write('\n'.join(H))
    open(out_md, 'w').write('\n'.join(M) + '\n')
