import os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'studies'))
from kit import text,Face
from pathlib import Path
N='Richard Perez Jr.'
T='Software Engineer & Independent Researcher'
def txt(s,x,y,z,c,b=600,align='l',track=0):
 return text(s,x,y,z,c,100,b,align,track)
def path(d,c='none',w=3,f='none'):
 return f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'
def r(x,y,a,b,f,c='none',w=3,rx=0):return f'<rect x="{x}" y="{y}" width="{a}" height="{b}" fill="{f}" stroke="{c}" stroke-width="{w}" rx="{rx}"/>'
def o(x,y,t,f,c='none',w=3):return f'<circle cx="{x}" cy="{y}" r="{t}" fill="{f}" stroke="{c}" stroke-width="{w}"/>'
def group(tr,v):return f'<g transform="{tr}">{v}</g>'
def save(n,b,v):
 Path(n+'.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="280" viewBox="0 0 1200 280"><title>Richard Perez Jr. — Software Engineer &amp; Independent Researcher</title>'+r(0,0,1200,280,b)+v+'</svg>')
for m in [False,True]:
 suffix='-phone' if m else ''
 bg='#103D35'; c='#F4FAF7';g='#89DFBC';d='#092D27'
 v=r(39,26,206,126,d,c,4,8)+path('M39 130H245M130 153L126 171H159L154 153M109 172H177',c,4)+o(143,141,2.7,g)
 v+=path('M70 91H217M94 91C113 90 102 61 126 61H162C184 61 174 91 195 91',g,4)
 for x,y in [(72,91),(115,91),(153,91),(213,91),(126,61),(162,61)]:v+=o(x,y,6,d,g,3.6)
 v+=r(262,61,72,157,d,c,4,7)+path('M272 77H304',c)+o(322,77,3,g)
 for y in [119,178]:
  v+=o(298,y,23,bg,c,3)+o(298,y,5,g)
  for a in range(0,360,90):v+=group(f'rotate({a} 298 {y})',path(f'M298 {y-6}q-10 -2 -6 -11',g,2.6))
 v+=r(156,184,87,34,d,c,4,5)+o(229,201,3,g)+path('M167 198h22m-22 7h22',g,2.5)
 v+=path('M19 190h107l11 28H6Z',c,4,d)+path('M25 199h94M20 208h37m6 0h26m8 0h26',c,2.6)+path('M-4 219H359',c,4)
 if m:v=group('translate(847 29) scale(.91)',v)+txt(N,38,113,95,c,700,track=-3)+txt('Software Engineer &',42,183,52,'#C1DCD2',500)+txt('Independent Researcher',42,241,52,'#C1DCD2',500)
 else:v=group('translate(783 14) scale(1.04)',v)+txt(N,53,140,74,c,700,track=-2.5)+txt(T,56,193,31,'#C1DCD2',500)
 save('A'+suffix,bg,v)
 bg='#2639A5';c='#F5F8FF';g='#98E4FA';a='#FFBD65'
 icons=[]
 v=r(-30,-30,60,60,'none',c,5,7)+r(-15,-15,30,30,'none',g,4,2)
 for i in range(4):
  v+=group(f'rotate({i*90})',path('M-17 -39v9M0 -39v9M17 -39v9',c,5))
 icons.append(v)
 v=path('M-19 -23V25M-19 18C-19 -8 21 11 21 -18',c,6)
 for x,y in [(-19,-27),(-19,28),(21,-23)]:v+=o(x,y,9,bg,g,5)
 icons.append(v)
 icons.append(o(0,0,55,a)+txt('RP',-1,15,46,bg,850,'m',-3))
 v=''
 for y in [-19,19]:
  for z in [-31,0,31]:v+=path(f'M-32 {y}L0 {z}L32 {y}',c,3)
 for x,ys in [(-32,[-19,19]),(0,[-31,0,31]),(32,[-19,19])]:
  for y in ys:v+=o(x,y,7,g)
 icons.append(v)
 icons.append(path('M0 31Q-15 18 -39 21V-28Q-17 -31 0 -19Q17 -31 39 -28V21Q15 18 0 31ZM0 -19V31',c,5)+path('M-27 -12l15 3m-15 10 15 3M27 -12L12 -9M27 1L12 4',g,4))
 v=''.join(group(f'translate({600+(i-2)*220} {58 if m else 78}) scale({.84 if m else 1})',v) for i,v in enumerate(icons))
 v+=txt(N,600,192,93 if m else 64,c,700,'m',-2)+txt(T,600,257 if m else 241,49 if m else 31,c,500,'m')
 save('B'+suffix,bg,v)
 bg='#FFACBE';c='#421730'
 f=Face(100,650,'Fraunces.ttf')
 z=940/f.width(N,1)
 v='<path fill="'+c+'" d="'+f.d(N,z,lambda x,y:(60+x,153-y))+'"/>'
 v+=txt(T,70,234 if m else 226,48 if m else 36,c,500,track=-.6)
 v+=group('translate(1044 72) rotate(9)',path('M0 0V83L22 63 38 96 54 88 38 56H70Z',c,5,'#FFF5DC')+path('M-16 -14l-15 -15M-24 7h-21M6 -23v-20',c,6))
 save('C'+suffix,bg,v)
 bg='#101E38'; c='#FFFAEE';g='#FFBA56';blue='#466DA6'
 v=o(969,115,84,g)
 for x,y,b in [(505,264,36),(550,243,54),(609,223,35),(653,230,43),(697,191,49),(750,156,54),(807,171,51),(862,117,43),(910,218,35),(945,194,33),(978,179,68),(1052,144,39),(1100,122,66),(1172,90,32)]:
  v+=r(x,y,b,280-y,blue)
 v+=path('M824 180L837 79L842 68L845 20L849 68L855 79L865 180Z','none',0,blue)
 v+=path('M630 280L630 246H713V201H748V230H798V204H885V236H940V212H1014V177H1078V185H1144V159H1200V280Z','none',0,'#243D67')
 for x,y in [(718,220),(819,222),(1026,188),(1151,170)]:
  for j in range(4):v+=r(x+j*6,y,3,5,g)
 v+=path('M659 280Q845 266 1030 104Q1119 161 1208 163M731 280Q898 262 1065 104Q1136 147 1208 151',c,3)
 for x in range(734,1020,20):
  t=(x-659)/371;yy=280-28*t-148*t*t
  v+=path(f'M{x} {yy}V{315-(x-575)*.225}',c,1.7)
 for x in range(1085,1201,18):
  t=(x-1030)/178
  v+=path(f'M{x} {104+114*t-55*t*t}V{315-(x-575)*.225}',c,1.7)
 for x in [1025,1060]:v+=path(f'M{x} 280V98h11v182',c,2,c)
 v+=path('M1028 119H1063M1028 139H1063M575 315L1206 173',c,8)
 v+=path('M956 55q8 -4 13 3q5 -7 13 -5M927 80q6 -4 11 2q4 -6 10 -4',bg,3)
 if m:v=group('translate(312 73) scale(.74)',v)+txt(N,41,108,96,c,730,track=-3)+txt('Software Engineer &',45,179,53,g,500)+txt('Independent Researcher',45,240,53,g,500)
 else:v+=txt(N,51,133,79,c,730,track=-3)+txt(T,55,190,31,g,500)
 save('D'+suffix,bg,v)

