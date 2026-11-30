import json, pathlib, re
B = pathlib.Path('/home/claude/slp-prep-room/tools'); REPO = pathlib.Path('/home/claude/slp-prep-room')
css = (B/'common.css').read_text(); js = (B/'common.js').read_text()

# script: list of (speaker 'p'|'r', [sentences]). Vocabulary: [[word|id]]
LS = [
dict(n=1, slug='remote-job-offer', em='💻', topic='Work', title='The remote job offer',
 fmt='Conversation · two friends', date='', audio='/audio/listening-1-remote-job-offer.mp3',
 names={'p':'Friend','r':'Tom'}, gender={'p':'f','r':'m'},
 credit='Audio created with ElevenLabs.', kind='Everyday conversation', sources=[],
 tags=['listening','conversation','work','multiple-choice','vocabulary','slp-listening'],
 script=[
  ('p',["So, Tom, did you decide about that job offer?","The one that's fully remote?"]),
  ('r',["Honestly, I'm still [[torn|v1]].","Working from home sounds great, but I'm worried I'd miss my colleagues."]),
  ('p',["I get that.","Though you'd save so much time.","No more commute every morning."]),
  ('r',["True, that's a big plus.","But last year, when I worked from home, I found it hard to [[switch off|v2]] in the evenings."]),
  ('p',["Really?","I'd have thought it would be the opposite.","Maybe you could set some strict working hours?"]),
  ('r',["That's a good point.","And the company does offer an [[allowance|v3]] for a co-working space, so I could get out of the house."]),
  ('p',["Well, that sounds like the best of both worlds, doesn't it?"]),
  ('r',["It does, actually.","I think I'll accept it, as long as they agree to a trial period."])],
 q=dict(type='Final decision', stem='What does Tom decide in the end?',
  opts=[("He will turn down the offer because he would miss his colleagues.","He mentions this worry at the beginning, but it is not his final decision."),
        ("He will accept the job and work in a co-working space every day.","The company offers money for a co-working space, but Tom never says he will go there every day."),
        ("He will accept the job if he can try it first for a while.","Correct. He says <b>I think I'll accept it, as long as they agree to a trial period</b>. A trial period is a time to try the job before deciding."),
        ("He will ask the company to set strict working hours for him.","It's his friend who suggests strict working hours, and the idea is that Tom sets them himself.")],
  a=2, hl=[16]),
 vocab=[
  dict(id='v1', q='“Honestly, I\'m still <b>torn</b>.” This means Tom…', opts=['is very tired','can\'t decide between two options','is angry about the offer','has already said yes'], a=1, es='be torn (between) = estar dividido/a, no decidirse', why='<i>Torn</i> comes from <i>tear</i> (romper): you feel pulled in two directions. <i>I\'m torn between the two jobs.</i>'),
  dict(id='v2', q='“I found it hard to <b>switch off</b> in the evenings.” Here, <i>switch off</i> means…', opts=['turn off the computer','stop thinking about work and relax','go to bed early','leave the house'], a=1, es='switch off = desconectar', why='Literally it\'s for machines (<i>switch off the light</i>), but we also use it for people who need to relax.'),
  dict(id='v3', q='The company offers an <b>allowance</b> for a co-working space. An <i>allowance</i> is…', opts=['a permission','an office','an amount of money for a specific purpose','a type of contract'], a=2, es='allowance = asignación, ayuda económica, plus', why='Common at work: <i>a travel allowance</i>, <i>a meal allowance</i>. Don\'t confuse it with <i>allow</i> (permitir).')]),
dict(n=2, slug='games-in-class', em='🎲', topic='Education', title='Games in the classroom',
 fmt='Radio report · VOA Learning English', date='', audio='/audio/listening-2-games-in-class.mp3',
 names={'p':'Reporter','r':'Reporter'}, gender={'p':'f','r':'f'}, kind='Real audio',
 credit='Real audio: the first part of <a href="https://learningenglish.voanews.com/a/teachers-use-games-for-more-enjoyable-learning/6474764.html" target="_blank" rel="noopener">“Teachers Use Games for More Enjoyable Learning”</a> by Jill Robbins, VOA Learning English (public domain).', sources=[],
 tags=['listening','real-audio','voa','education','multiple-choice','vocabulary','slp-listening'],
 script=[
  ('p',["Wordle has become one of the most popular online games in the United States since it came out last October.",
        "Players get six chances to [[guess|v1]] and learn a five-letter word for the day.",
        "Many are sharing their game results on social media, adding more interest in the game.",
        "Creative teachers have long found games could make their classes more [[enjoyable|v2]] for students.",
        "During the pandemic, many have looked for new ways or games to help their students learn.",
        "It is part of a learning theory called “gamification” to [[keep students' interest|v3]]."])],
 q=dict(type='Detail', stem='According to the report, what did many teachers do during the pandemic?',
  opts=[("They looked for new games to help their students learn.","Correct. The reporter says <b>during the pandemic, many have looked for new ways or games to help their students learn</b>."),
        ("They shared their students' results on social media.","It's the <b>players</b> of Wordle who share their results on social media, not the teachers."),
        ("They stopped using online games in their classes.","The report says the opposite: teachers are using <b>more</b> games."),
        ("They created a new five-letter word game.","Wordle uses five-letter words, but the report doesn't say that teachers created it.")],
  a=0, hl=[4]),
 vocab=[
  dict(id='v1', q='“Players get six chances to <b>guess</b> the word.” To <i>guess</i> means to…', opts=['give an answer without being sure','write something down','win a prize','explain a word'], a=0, es='guess = adivinar', why='<i>Guess what!</i> = ¡Adivina! A <i>guess</i> is also a noun: <i>Have a guess!</i>'),
  dict(id='v2', q='Games make classes more <b>enjoyable</b>. <i>Enjoyable</i> means…', opts=['difficult','long','pleasant and fun','quiet'], a=2, es='enjoyable = ameno, agradable', why='From the verb <i>enjoy</i> (disfrutar). Remember: <i>enjoy + -ing</i>: <i>I enjoy playing games.</i>'),
  dict(id='v3', q='Gamification is used to <b>keep students\' interest</b>. This means…', opts=['to make students pay for classes','to make students stay interested','to test students','to give students more homework'], a=1, es='keep someone\'s interest = mantener el interés de alguien', why='Also: <i>lose interest</i> (perder el interés), <i>show interest in</i> (mostrar interés por).')]),
]
TIPS={'Final decision':'In conversations, people often change their mind. Listen <b>until the end</b>: the final decision usually comes last, and it may have a condition (<i>if</i>, <i>as long as</i>, <i>unless</i>).','Detail':'In detail questions, the recording often mentions <b>several</b> options. Listen for the exact fact the question asks about, not just a word you recognise.'}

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
    data=dict(q=l['q'],vocab=l['vocab'],tip=TIPS[l['q']['type']],audio=l['audio'],names=l['names'],gender=l.get('gender'))
    waves=''.join(f'<i style="animation-delay:{(i*0.13)%1:.2f}s"></i>' for i in range(28))
    html=(TPL.replace('/*COMMON_CSS*/',css).replace('/*COMMON_JS*/',js).replace('{{N}}',str(n)).replace('{{EM}}',l['em']).replace('{{KIND}}',l.get('kind','Current affairs')).replace('{{TOPIC}}',l['topic'])
      .replace('{{TITLE}}',l['title']).replace('{{FORMAT}}',l['fmt']).replace('{{DATELINE}}',(l['date']+' · ') if l['date'] else '').replace('{{CREDIT}}',l.get('credit') or ('Script written for this site from real news reports: '+' · '.join(f'<a href="{u}" target="_blank" rel="noopener">{t}</a>' for t,u in l['sources']))).replace('{{SECS}}',str(secs)).replace('{{WAVES}}',waves)
      .replace('{{SCRIPT}}',html_script).replace('{{NAV}}',nav).replace('{{DATA}}',json.dumps(data,ensure_ascii=False))
      .replace('{{SOURCES}}',' · '.join(f'<a href="{u}" target="_blank" rel="noopener">{t}</a>' for t,u in l['sources'])))
    out=REPO/'activities'/'listening'/f'listening-{n}-{l["slug"]}.html'; out.parent.mkdir(parents=True,exist_ok=True); out.write_text(html)
    post=dict(title=f'Listening {n}: {l["title"]}', skill='listening', kind='activity', level='SLP 2',
      tags=l.get('tags') or ['listening','current-affairs','multiple-choice','vocabulary','slp-listening','news'],
      summary=f'{l["fmt"].split(" · ")[0]} of about {secs} seconds with one SLP-style question, the transcript and vocabulary practice. Topic: {l["topic"].lower()}.',
      body=f'{l["fmt"].split(" · ")[0]} ({l["fmt"].split(" · ")[1]}) like the recordings in the STANAG listening test.\n\n## Inside\n- **A recording of about {secs} seconds** that you can play **twice**, like in the exam (or as many times as you want in practice mode).\n- **One exam-style question** with four options. When you answer, you see why each option is right or wrong.\n- The **transcript** opens after you answer, with the key sentence highlighted.\n- **Three vocabulary questions** with the Spanish translation.\n\n'+(l.get('credit') or 'The script was written for SLP Prep Room from real news reports; the source is linked on the page.'),
      url=f'/activities/listening/listening-{n}-{l["slug"]}.html', date='2026-11-30', pinned=False)
    (REPO/'content'/'posts'/f'2026-11-30-listening-{n}-{l["slug"]}.json').write_text(json.dumps(post,ensure_ascii=False,indent=2))
    print(n, wc, 'words ≈', secs, 's')
