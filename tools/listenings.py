import json, pathlib, re
B = pathlib.Path('/home/claude/slp-prep-room/tools'); REPO = pathlib.Path('/home/claude/slp-prep-room')
css = (B/'common.css').read_text(); js = (B/'common.js').read_text()

# script: list of (speaker 'p'|'r', [sentences]). Vocabulary: [[word|id]]
LS = [
dict(n=1, slug='world-cheese-awards', em='🧀', topic='Food & culture', title="The world's best cheese",
 fmt='Radio news · presenter and reporter', date='19 November 2026', audio='/audio/listening-1-world-cheese-awards.mp3',
 names={'p':'Presenter','r':'Reporter'},
 sources=[('Euronews','https://www.euronews.com/2026/11/19/french-comte-crowned-worlds-best-at-the-2026-world-cheese-awards')],
 script=[
  ('p',["And finally, some news from the world of food.","This year's World Cheese Awards took place in Córdoba, in southern Spain, and the winner was… French!","Our reporter Emma is there.","Emma, tell us more."]),
  ('r',["Yes, it was a huge competition.","Over four days, two hundred and seventy judges from fifty-one countries tasted more than five thousand three hundred cheeses.","They gave points for appearance, texture, smell and taste.","In the end, the top prize went to a Comté from the Jura mountains in eastern France.","It was [[aged|v1]] for twenty-four months in the [[cellars|v2]] of an old military fort."]),
  ('p',["And what did the judges like about it?"]),
  ('r',["One of them said it was its complexity.","And there was good news for Spain too: a Spanish cheese, Curado Fuente La Sierra, [[made it into|v3]] the final top fourteen."]),
  ('p',["Emma, thank you."])],
 q=dict(type='Detail', stem='What do we learn about the winning cheese?',
  opts=[("It was made in Spain.","No: the competition was in Spain, but the winning cheese is <b>French</b>. A Spanish cheese was only in the top 14."),
        ("It was the oldest cheese in the competition.","The reporter says it was aged for 24 months, but she never compares it with the other cheeses."),
        ("It got the best score for its appearance.","The judges gave points for appearance, texture, smell and taste, but we don't know its score for each one."),
        ("It matured in an old fort for two years.","Correct. It was <b>aged for twenty-four months in the cellars of an old military fort</b>. 24 months = two years.")],
  a=3, hl=[8]),
 vocab=[
  dict(id='v1', q='“It was <b>aged</b> for twenty-four months.” For a cheese or a wine, <i>aged</i> means…', opts=['made','sold','left to mature','eaten'], a=2, es='aged = curado, madurado (queso); envejecido (vino)', why='The cheese is kept for a long time so that its flavour develops. Also <i>matured</i>.'),
  dict(id='v2', q='<b>Cellars</b> are…', opts=['rooms under a building','kitchens','shops','fields'], a=0, es='cellar = sótano, bodega', why='A <i>wine cellar</i> = una bodega. Don\'t confuse it with <i>seller</i> (vendedor), which sounds the same!'),
  dict(id='v3', q='“The Spanish cheese <b>made it into</b> the top fourteen” means it…', opts=['was made for the top fourteen','managed to get a place in the top fourteen','won the competition','was rejected'], a=1, es='make it into = conseguir entrar en, colarse en', why='Common in sport and competitions: <i>Spain made it into the final</i>.')]),
]
TIPS={'Detail':'In detail questions, the recording often mentions <b>several</b> options. Listen for the exact fact the question asks about, not just a word you recognise.'}

def build(l):
    k=0; parts=[]; plain=[]
    for who,sents in l['script']:
        ss=[]
        for s in sents:
            h=re.sub(r'\[\[(.+?)\|(v\d)\]\]', r'<span class="vw" data-v="\2">\1</span>', esc(s) if False else s)
            ss.append(f'<span class="sent" data-s="{k}">{h}</span>'); plain.append(re.sub(r'\[\[(.+?)\|v\d\]\]',r'\1',s)); k+=1
        parts.append(f'<div class="line {who}" data-who="{who}"><span class="who">{l["names"][who]}</span><span class="txt">{" ".join(ss)}</span></div>')
    return '\n'.join(parts), ' '.join(plain)
def esc(s): return s

TPL=(B/'listening_tpl.html').read_text()
for l in LS:
    html_script, plain = build(l); wc=len(plain.split()); secs=round(wc/150*60/5)*5
    if l['audio']:
        import subprocess
        d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(REPO)+l['audio']]).decode())
        secs=round(d/5)*5
    n=l['n']; prev=LS[n-2] if n>1 else None; nxt=LS[n] if n<len(LS) else None
    nav=(f'<a class="btn btn-secondary" href="listening-{prev["n"]}-{prev["slug"]}.html">← Listening {prev["n"]}</a>' if prev else '<span></span>')+(f'<a class="btn btn-primary" href="listening-{nxt["n"]}-{nxt["slug"]}.html">Listening {nxt["n"]} →</a>' if nxt else '<a class="btn btn-primary" href="/#listening">More listening →</a>')
    data=dict(q=l['q'],vocab=l['vocab'],tip=TIPS[l['q']['type']],audio=l['audio'])
    waves=''.join(f'<i style="animation-delay:{(i*0.13)%1:.2f}s"></i>' for i in range(28))
    html=(TPL.replace('/*COMMON_CSS*/',css).replace('/*COMMON_JS*/',js).replace('{{N}}',str(n)).replace('{{EM}}',l['em']).replace('{{TOPIC}}',l['topic'])
      .replace('{{TITLE}}',l['title']).replace('{{FORMAT}}',l['fmt']).replace('{{DATE}}',l['date']).replace('{{SECS}}',str(secs)).replace('{{WAVES}}',waves)
      .replace('{{SCRIPT}}',html_script).replace('{{NAV}}',nav).replace('{{DATA}}',json.dumps(data,ensure_ascii=False))
      .replace('{{SOURCES}}',' · '.join(f'<a href="{u}" target="_blank" rel="noopener">{t}</a>' for t,u in l['sources'])))
    out=REPO/'activities'/'listening'/f'listening-{n}-{l["slug"]}.html'; out.parent.mkdir(parents=True,exist_ok=True); out.write_text(html)
    post=dict(title=f'Listening {n}: {l["title"]}', skill='listening', kind='activity', level='SLP 2',
      tags=['listening','current-affairs','multiple-choice','vocabulary','slp-listening','news'],
      summary=f'A short radio news item (about {secs} seconds) with one SLP-style question, the transcript and vocabulary practice. Topic: {l["topic"].lower()}.',
      body=f'A real news story from {l["date"]}, presented as a short radio report, like the recordings in the STANAG listening test.\n\n## Inside\n- **A recording of about {secs} seconds** that you can play **twice**, like in the exam (or as many times as you want in practice mode).\n- **One exam-style question** with four options. When you answer, you see why each option is right or wrong.\n- The **transcript** opens after you answer, with the key sentence highlighted.\n- **Three vocabulary questions** with the Spanish translation.\n\nThe script was written for SLP Prep Room from real news reports; the source is linked on the page.',
      url=f'/activities/listening/listening-{n}-{l["slug"]}.html', date='2026-11-30', pinned=False)
    (REPO/'content'/'posts'/f'2026-11-30-listening-{n}-{l["slug"]}.json').write_text(json.dumps(post,ensure_ascii=False,indent=2))
    print(n, wc, 'words ≈', secs, 's')
