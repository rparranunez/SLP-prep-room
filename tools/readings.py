import json, pathlib, re
B = pathlib.Path('/home/claude/slp-prep-room/tools')
REPO = pathlib.Path('/home/claude/slp-prep-room')
css = (B/'common.css').read_text(); js = (B/'common.js').read_text()

# Text: list of sentences. Vocabulary words are marked [[word|id]].
R = [
dict(n=1, slug='marquez-retires', em='🏍️', topic='Sport', title='Márquez says goodbye',
 headline='Márquez stuns MotoGP with surprise retirement',
 date='27 November 2026',
 sources=[('MotoGP.com','https://www.motogp.com/es/news/2026/11/27/marc-marquez-anuncia-su-retirada-de-motogp/1268528'),('France 24 / AFP','https://www.france24.com/es/deportes/20261127-marc-m%C3%A1rquez-anuncia-su-retirada-y-conmociona-al-mundo-del-motociclismo')],
 text=["Marc Márquez has surprised the motorcycling world by announcing his [[retirement|v2]].",
  "The 33-year-old Spanish rider made the announcement on 27 November, just five days after winning his eighth MotoGP world title in Portugal.",
  "That victory [[equalled|v1]] the record held by the Italian legend Giacomo Agostini.",
  "Márquez, who rides for Ducati, said the Valencia Grand Prix would be his final race as a professional.",
  "[[Few|v3]] people expected the news.",
  "Despite a long history of serious injuries, especially to his right shoulder, he had recently signed a contract to stay with Ducati until 2028."],
 q=dict(type='Detail', stem='Why did the announcement surprise people?',
  opts=[("He had just lost the world title in Portugal.","No: the text says he <b>won</b> his eighth title in Portugal five days before."),
        ("He had broken Giacomo Agostini's record.","Careful! He <b>equalled</b> (matched) the record; he didn't break it. And this is not why people were surprised."),
        ("He had recently agreed to continue racing for Ducati.","Correct. He had <b>recently signed a contract to stay with Ducati until 2028</b>, so nobody expected him to stop now."),
        ("His shoulder had finally stopped giving him problems.","The text mentions his shoulder injuries, but it never says they had stopped.")],
  a=2, hl=[5]),
 vocab=[
  dict(id='v1', q='“That victory <b>equalled</b> the record” means the victory…', opts=['broke the record','matched the record','lost the record','created a new record'], a=1, es='equal a record = igualar un récord', why='To <i>equal</i> a record is to reach the same number. To <i>break</i> a record is to go beyond it.'),
  dict(id='v2', q='Which word from the text means <i>retirada / jubilación</i>?', opts=['announcement','contract','retirement','injury'], a=2, es='retirement = retirada, jubilación', why='Verb: <i>retire</i>. Noun: <i>retirement</i>. Someone who has retired is <i>retired</i>.'),
  dict(id='v3', q='“<b>Few</b> people expected the news.” This means…', opts=['nobody expected it','not many people expected it','some people expected it','everybody expected it'], a=1, es='few = pocos · a few = unos pocos, algunos', why='<i>Few</i> is negative (not many). <i>A few</i> is positive (some). It\'s a small word with a big difference!')]),
dict(n=2, slug='us-midterm-elections', em='🗳️', topic='Politics', title='The US midterm elections',
 headline='Democrats take control of US Congress',
 date='4 November 2026',
 sources=[('NBC News','https://www.nbcwashington.com/elections/election-day-after-2026-midterms-congress-results-live-updates/4177248/'),('Gray DC / Live 5 News','https://www.live5news.com/2026/11/04/midterm-election-results-three-things-know/')],
 text=["On 3 November, American voters went to the polls in the midterm elections, held [[halfway through|v3]] a president's four-year term.",
  "President Donald Trump's Republican Party suffered a major defeat, losing control of both the House of Representatives and the Senate.",
  "Democrats won seats even in traditionally Republican states such as Texas, where they won a Senate seat for the first time since 1988.",
  "[[Turnout|v1]] was also remarkable: more than 124 million [[ballots were cast|v2]], beating the previous midterm record of about 119 million, set in 2018.",
  "Analysts say rising prices were a key reason for the result."],
 q=dict(type='Detail', stem='What does the text say about the number of people who voted?',
  opts=[("It was lower than in 2018.","No: 124 million is <b>higher</b> than the 119 million of 2018."),
        ("It was the highest ever for a midterm election.","Correct. It was <b>beating the previous midterm record</b>, so it is now the highest for this type of election."),
        ("It was exactly 119 million.","119 million is the <b>old</b> record from 2018, not this year's number."),
        ("It was the highest in any American election.","Careful! The record is only for <b>midterm</b> elections. The text says nothing about presidential elections.")],
  a=1, hl=[3]),
 vocab=[
  dict(id='v1', q='<b>Turnout</b> is…', opts=['the result of an election','the number of people who vote','a change of government','a political party'], a=1, es='turnout = participación (electoral)', why='<i>High / low turnout</i> = alta / baja participación.'),
  dict(id='v2', q='“124 million <b>ballots were cast</b>” means that 124 million…', opts=['votes were counted as invalid','people refused to vote','votes were given','candidates took part'], a=2, es='cast a ballot / a vote = emitir un voto, votar', why='<i>Cast</i> is irregular: cast – cast – cast. A <i>ballot</i> is a voting paper.'),
  dict(id='v3', q='“<b>halfway through</b> a president\'s four-year term” means…', opts=['at the start','in the middle','at the end','after the end'], a=1, es='halfway through = a mitad de', why='The midterms take place after two of the four years: in the middle of the term.')]),
dict(n=3, slug='storms-portugal', em='🌧️', topic='Environment', title='Record storms in Portugal',
 headline='Storms Bruna and Charles break weather records',
 date='18 November 2026',
 sources=[('Euronews','https://www.euronews.com/2026/11/18/storms-bruna-and-charles-bring-record-rain-and-winds-to-portugal-and-madeira'),('Portugal Resident','https://www.portugalresident.com/more-storms-heading-for-portugal-after-charles-defies-forecasts/')],
 text=["Two Atlantic storms, Bruna and Charles, broke several weather records in Portugal in early November.",
  "According to the national weather institute, IPMA, the storms hit [[mainland|v3]] Portugal and the island of Madeira between 7 and 12 November, bringing record rainfall and [[wind gusts|v1]] for the month.",
  "On Madeira, one weather station measured more than 500 millimetres of rain in just 24 hours, a national record.",
  "Hundreds of flights were cancelled, and in Lisbon, the Web Summit technology conference had to stop for a day.",
  "However, Storm Charles was less destructive than the government had [[feared|v2]]."],
 q=dict(type='Inference', stem='What does the last sentence suggest?',
  opts=[("The government had expected a worse situation.","Correct. If the storm was <b>less destructive than the government had feared</b>, the government was preparing for something worse."),
        ("Storm Charles caused more damage than expected.","It's the opposite: it was <b>less</b> destructive than expected."),
        ("Storm Charles did not reach Lisbon.","The text says the Web Summit in Lisbon had to stop, so the storm did affect the city."),
        ("Storm Charles was weaker than Storm Bruna.","The text doesn't compare the two storms.")],
  a=0, hl=[4]),
 vocab=[
  dict(id='v1', q='<b>Wind gusts</b> are…', opts=['long periods without wind','sudden, strong blows of wind','winds from the sea','weather warnings'], a=1, es='wind gust = racha de viento', why='You often hear it in weather forecasts: <i>gusts of up to 100 km/h</i>.'),
  dict(id='v2', q='“less destructive than the government had <b>feared</b>”. Here <i>feared</i> means…', opts=['hoped','been afraid of','reported','forgotten'], a=1, es='fear = temer', why='<i>Fear</i> can be a noun (<i>miedo</i>) or a verb (<i>temer</i>).'),
  dict(id='v3', q='“<b>mainland</b> Portugal” is…', opts=['the capital, Lisbon','the islands of Portugal','the part of Portugal that is not an island','the coast of Portugal'], a=2, es='mainland = territorio continental, la península', why='<i>Mainland Spain</i> = la España peninsular, as opposed to the Balearic and Canary Islands.')]),
dict(n=4, slug='antibiotic-resistance', em='💊', topic='Health', title='Antibiotics that stop working',
 headline='Antibiotic-resistant infections reach record levels in England',
 date='12 November 2026',
 sources=[('UK Health Security Agency (GOV.UK)','https://www.gov.uk/government/publications/english-surveillance-programme-for-antimicrobial-utilisation-and-resistance-espaur/espaur-report-2025-to-2026-lay-summary'),('Euronews','https://www.euronews.com/2026/11/12/antibiotic-resistant-infections-hit-400-a-week-in-england-despite-falling-drug-use')],
 text=["Antibiotic resistance continues to grow in England, according to a new report by the UK Health Security Agency.",
  "In 2025, there were more than 21,000 blood infections that common antibiotics could not treat effectively: an average of 406 cases a week, and almost 17% more than in 2019.",
  "Surprisingly, this happened while the health service was [[actually|v1]] using fewer antibiotics.",
  "Experts say that reducing antibiotic use is not enough [[on its own|v2]].",
  "Preventing infections, improving access to vaccines and developing new medicines will also be essential.",
  "People in the poorest areas are the most [[affected|v3]]."],
 q=dict(type='Main idea', stem='What is the main message of the text?',
  opts=[("Doctors in England are prescribing too many antibiotics.","The text says the opposite: the health service is using <b>fewer</b> antibiotics."),
        ("Resistant infections have fallen since 2019.","No: they have <b>increased</b> by almost 17% since 2019."),
        ("Vaccines have solved the problem of resistant infections.","Vaccines are only mentioned as one of several things that will be <b>necessary in the future</b>."),
        ("Using fewer antibiotics will not solve the problem by itself.","Correct. Experts say that <b>reducing antibiotic use is not enough on its own</b>: other measures are needed too.")],
  a=3, hl=[3,4]),
 vocab=[
  dict(id='v1', q='“the health service was <b>actually</b> using fewer antibiotics”. <i>Actually</i> means…', opts=['currently','in fact','finally','probably'], a=1, es='actually = en realidad, de hecho (¡no “actualmente”!)', why='False friend! <i>Actualmente</i> = <i>currently</i> or <i>nowadays</i>.'),
  dict(id='v2', q='“not enough <b>on its own</b>” means not enough…', opts=['by itself','at the moment','in England','for everyone'], a=0, es='on its own = por sí solo', why='Also: <i>on my own</i> = solo/a, sin ayuda. <i>I live on my own.</i>'),
  dict(id='v3', q='“People in the poorest areas are the most <b>affected</b>.” This means they…', opts=['are the most worried','suffer the most from the problem','receive the most help','use the most antibiotics'], a=1, es='affected = afectado/a', why='Don\'t confuse <i>affect</i> (verb) with <i>effect</i> (noun): <i>The problem <b>affects</b> them. It has a big <b>effect</b>.</i>')]),
dict(n=5, slug='antonelli-youngest-champion', em='🏎️', topic='Sport', title='The youngest F1 champion',
 headline='Antonelli, 20, becomes youngest champion in Formula 1 history',
 date='2 November 2026',
 sources=[('Al Jazeera','https://www.aljazeera.com/sports/2026/11/2/kimi-antonelli-becomes-formula-ones-youngest-world-champion-in-mexico-city'),('Bernama / Anadolu','https://www.bernama.com/tv/news.php?id=2628734')],
 text=["At just 20 years and 68 days old, Italian driver Kimi Antonelli has become the youngest world champion in Formula 1 history.",
  "He won the title on 1 November at the Mexico City Grand Prix, where finishing third was enough to make it impossible for his rivals to [[catch|v2]] him, with four races [[still to go|v1]].",
  "Antonelli, who drives for Mercedes, broke the record held by Sebastian Vettel.",
  "He is also the first Italian champion since Alberto Ascari in 1953.",
  "[[Remarkably|v3]], it was only his second season in Formula 1."],
 q=dict(type='True or false', stem='Which statement is TRUE according to the text?',
  opts=[("Antonelli won the race in Mexico City.","No: he finished <b>third</b>. That was enough to win the championship, not the race."),
        ("The championship was decided before the end of the season.","Correct. He won the title <b>with four races still to go</b>."),
        ("Antonelli is the first Italian to become world champion.","No: Alberto Ascari won in 1953. Antonelli is the first <b>since</b> Ascari."),
        ("Antonelli has been racing in Formula 1 for many years.","No: it was <b>only his second season</b>.")],
  a=1, hl=[1]),
 vocab=[
  dict(id='v1', q='“with four races <b>still to go</b>” means…', opts=['four races had been cancelled','there were four races left','he had won four races','four races had finished'], a=1, es='with X still to go = a falta de X, quedando X', why='Very common in sport: <i>with ten minutes still to go</i> = a falta de diez minutos.'),
  dict(id='v2', q='“impossible for his rivals to <b>catch</b> him” means impossible to…', opts=['beat him in a race','reach the same number of points','stop him from driving','pass him on the track'], a=1, es='catch (up with) = alcanzar', why='In a championship, to <i>catch</i> someone is to get as many points as them.'),
  dict(id='v3', q='The word <b>remarkably</b> shows that the writer thinks the fact is…', opts=['surprising and impressive','sad','not very important','already well known'], a=0, es='remarkably = sorprendentemente, extraordinariamente', why='<i>Remarkable</i> = worth noticing because it is unusual. A great word for your own writing!')]),
]

TIPS = {
 'Detail': 'Detail questions ask about one specific fact. Find the key words of the question in the text, then read that sentence <b>very carefully</b>: distractors often use words from the text with a different meaning.',
 'Inference': 'Inference questions ask what the text <b>suggests</b>, not what it says directly. Your answer must be a logical conclusion from the text, not your opinion or general knowledge.',
 'Main idea': 'Main idea questions ask about the <b>whole text</b>. Wrong options are often true details, or ideas the text contradicts. Ask yourself: what is the writer\'s main point?',
 'True or false': 'Check each option against the text. One small word (<i>first</i>, <i>since</i>, <i>only</i>…) can make an option false.'}

def render_text(sents):
    out=[]
    for i,s in enumerate(sents):
        h=re.sub(r'\[\[(.+?)\|(v\d)\]\]', r'<span class="vw" data-v="\2">\1</span>', s)
        out.append(f'<span class="sent" data-s="{i}">{h}</span>')
    return ' '.join(out)

def words(sents): return len(re.sub(r'\[\[(.+?)\|v\d\]\]', r'\1', ' '.join(sents)).split())

TPL = (B/'reading_tpl.html').read_text()
for r in R:
    wc = words(r['text']); assert wc <= 100, (r['n'], wc)
    n=r['n']
    prev = R[n-2] if n>1 else None; nxt = R[n] if n<len(R) else None
    nav = (f'<a class="btn btn-secondary" href="reading-{prev["n"]}-{prev["slug"]}.html">← Reading {prev["n"]}</a>' if prev else '<span></span>') + \
          (f'<a class="btn btn-primary" href="reading-{nxt["n"]}-{nxt["slug"]}.html">Reading {nxt["n"]} →</a>' if nxt else '<a class="btn btn-primary" href="/#reading">More readings →</a>')
    data = dict(q=r['q'], vocab=r['vocab'], tip=TIPS[r['q']['type']])
    html = (TPL.replace('/*COMMON_CSS*/', css).replace('/*COMMON_JS*/', js)
      .replace('{{N}}', str(n)).replace('{{EM}}', r['em']).replace('{{TOPIC}}', r['topic'])
      .replace('{{TITLE}}', r['title']).replace('{{HEADLINE}}', r['headline']).replace('{{DATE}}', r['date'])
      .replace('{{TEXT}}', render_text(r['text'])).replace('{{WC}}', str(wc))
      .replace('{{SOURCES}}', ' · '.join(f'<a href="{u}" target="_blank" rel="noopener">{t}</a>' for t,u in r['sources']))
      .replace('{{NAV}}', nav).replace('{{DATA}}', json.dumps(data, ensure_ascii=False)))
    out = REPO/'activities'/'reading'/f'reading-{n}-{r["slug"]}.html'
    out.parent.mkdir(parents=True, exist_ok=True); out.write_text(html)
    post = dict(title=f'Reading {n}: {r["title"]}', skill='reading', kind='activity', level='SLP 2',
      tags=['reading','current-affairs','multiple-choice','vocabulary','slp-reading', r['topic'].lower()],
      summary=f'A short news text ({wc} words) with one SLP-style question, full explanations and vocabulary practice. Topic: {r["topic"].lower()}.',
      body=f'**{r["headline"]}**\n\nA real news story from {r["date"]}, written in under 100 words, like the texts in the STANAG reading test.\n\n## Inside\n- **One exam-style question** ({r["q"]["type"].lower()}): four options, only one is correct.\n- When you answer, the **key sentence lights up in the text** and you see **why each option is right or wrong**.\n- **Three vocabulary questions** with the Spanish translation.\n- An **exam tip** for this type of question.\n\nThe text was written for SLP Prep Room using news reports; the original sources are linked on the page.',
      url=f'/activities/reading/reading-{n}-{r["slug"]}.html', date='2026-11-30', pinned=False)
    (REPO/'content'/'posts'/f'2026-11-30-reading-{n}-{r["slug"]}.json').write_text(json.dumps(post, ensure_ascii=False, indent=2))
    print(n, wc, 'words', out.name)
