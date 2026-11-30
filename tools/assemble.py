import sys,pathlib
b=pathlib.Path('/home/claude/slp-prep-room/tools');css=(b/'common.css').read_text();js=(b/'common.js').read_text()
for src,dst in [('would-you-rather.html','activities/speaking/would-you-rather.html'),('opinions.html','activities/speaking/opinions-and-negotiating.html'),('military.html','activities/vocabulary/military-expressions.html'),('linkers.html','activities/writing/linkers.html')]:
    p=b/src
    if not p.exists(): continue
    out=pathlib.Path('/home/claude/slp-prep-room')/dst;out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(p.read_text().replace('/*COMMON_CSS*/',css).replace('/*COMMON_JS*/',js));print('wrote',dst)
