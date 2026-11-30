import json, pathlib, sys
T=pathlib.Path(__file__).parent; R=T.parent.parent
css=(T.parent/'common.css').read_text(); js=(T.parent/'common.js').read_text()
tcss=(T/'task_base.css').read_text(); tjs=(T/'task_base.js').read_text()
for src in sorted(T.glob('*.html')):
    s=src.read_text().replace('/*COMMON_CSS*/',css).replace('/*TASK_CSS*/',tcss).replace('/*COMMON_JS*/',js).replace('/*TASK_JS*/',tjs)
    s=s.replace('/*PEOPLE_ART*/',(T.parent/'art'/'people.js').read_text())
    s=s.replace('/*SETS*/',(T/'_people_sets.json').read_text())
    out=R/'activities'/('writing' if '<!--OUT:writing-->' in s else 'speaking-writing')/src.name;out.parent.mkdir(parents=True,exist_ok=True);out.write_text(s);print('ok',src.name)
