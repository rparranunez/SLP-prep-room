import re, pathlib
T=pathlib.Path(__file__).parent; R=T.parent.parent
FONT='<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Lexend:wght@400;500;600;700;800&display=swap" rel="stylesheet">'
OVR='''<style>
/* SLP Prep Room look */
:root{--ink:#22192f;--green:#22192f;--mint:#fff0e8;--bg:#fff8f4;--paper:#fffdfb;--line:#ecdcd3;--muted:#5c5160;--accent:#b8321a;--terracotta:#b8321a;--soft:#fff1ec;--white:#fff}
body{font-family:"Lexend",system-ui,sans-serif!important;color:#22192f}
h1,h2,h3,h4,.brand,.timer,.num,.home-card .num{font-family:"Lexend",system-ui,sans-serif!important}
h1{font-weight:800!important;letter-spacing:-.03em!important}
h2,h3{font-weight:800}
header{background:linear-gradient(135deg,#ff7a52,#ffb38a)!important;border-bottom:0!important;color:#22192f!important}
header .brand small,header p:first-child{color:#22192f!important;opacity:.8}
.btn,button{border-radius:999px!important}
.btn:not(.secondary),main button:not(.secondary):not(.chip):not(.part-btn):not(.hint):not(.flash){background:#22192f;border-color:#22192f;color:#fff}
.btn:not(.secondary):hover{background:#b8321a!important;border-color:#b8321a!important}
.btn.secondary,button.secondary{background:#fff!important;color:#22192f!important;border:1.5px solid #d6ccc6!important}
.btn.secondary:hover,button.secondary:hover{border-color:#22192f!important}
nav button{border-radius:12px!important}
nav button[aria-current=page]{background:#22192f!important;color:#fff!important}
nav a{border-color:#ecdcd3!important;border-radius:999px!important;background:#fff}
.card,.exercise,.model,details,.vocab-wrap{border-radius:18px!important}
.feature,.note{background:#fff0e8!important;border-radius:18px!important}
.route b,.pill,.chip{background:#fff1ec!important;border-color:#ffd9cc!important}
.eyebrow,.score,.start-label{color:#b8321a!important}
.vocab th{background:#fff0e8!important}
.example{border-left-color:#ff7a52!important;background:#fff8f4!important}
.notice,.warning{border-left-color:#ff5a3c!important;background:#fff1ec!important}
progress{accent-color:#ff5a3c!important}
.timer{color:#22192f}
.slpbar{display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap;background:#22192f;color:#fff;padding:8px max(4vw,16px);font:600 14px/1.4 "Lexend",system-ui,sans-serif}
.slpbar a{color:#fff;text-decoration:none;background:rgba(255,255,255,.14);padding:4px 12px;border-radius:999px}
.slpbar a:hover{background:rgba(255,255,255,.25)}
.slpbar span{opacity:.75}
@media print{.slpbar{display:none!important}}
</style>'''
FILES=[('describe-your-world','Speaking','speaking'),('describe-an-object','Speaking','speaking')]
for slug,label,anchor in FILES:
    s=(T/f'{slug}.src.html').read_text()
    s=re.sub(r'<style id="scite-extension-fonts">.*?</style>','',s,flags=re.S)
    s=re.sub(r'<div id="diigo-video-capture".*?</body>','</body>',s,flags=re.S)
    s=s.replace('</head>',FONT+OVR+'</head>',1)
    s=re.sub(r'<body>','<body><div class="slpbar"><a href="/#%s">← SLP Prep Room · %s</a><span>Created by Raquel Parra Núñez</span></div>'%(anchor,label),s,count=1)
    if slug=='more-than-a-face':
        # the saved file contains the already-rendered exercises; the script builds them again
        s=re.sub(r'(<nav aria-label="Exercise sections" id="nav">).*?(</nav>)',r'\1\2',s,flags=re.S)
        s=re.sub(r'(<div id="exercises">).*?(</div><section id="speaking">)',r'\1\2',s,flags=re.S)
    pj=T.parent/'art'/f'{slug}.patch.js'
    if pj.exists():
        code=pj.read_text()
        for name in ('objects','places','people'):
            code=code.replace('/*%s_ART*/'%name.upper(),(T.parent/'art'/f'{name}.js').read_text() if (T.parent/'art'/f'{name}.js').exists() else '')
        i=s.rindex('</body>');s=s[:i]+'<script>'+code+'</script>'+s[i:]
    out=R/'activities'/'speaking'/f'{slug}.html';out.write_text(s);print('ok',slug,len(s))
