import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from kit import Face
from pathlib import Path
name='Richard Perez Jr.'
ivory='#FFFAEE'
amber='#FFBA56'
sans=Face(100,550,'Inter.ttf')
def words(f,txt,size,x,y,space=0,c=ivory):
 return f'<path fill="{c}" d="{f.d(txt,size,lambda a,b:(x+a,y-b),space)}"/>'
def types(n,wt,m=False):
 f=Face(100,wt,n+'.ttf')
 size=(661 if m else 536)/f.width(name,1,-.014)
 print(n,wt,round(size,1))
 if m:
  return words(f,name,size,37,106,-size*.014)+words(sans,'SOFTWARE ENGINEERING',46,42,176,2.2,amber)+words(sans,'· RESEARCH',46,42,237,2.2,amber)
 return words(f,name,size,58,139,-size*.014)+words(sans,'SOFTWARE ENGINEERING · RESEARCH',19,62,191,2.9,amber)
faces=[('LibreBaskerville',400,'Libre Baskerville'),('Lora',450,'Lora'),('CormorantGaramond',500,'Cormorant Garamond'),('PlayfairDisplay',450,'Playfair Display'),('SourceSerif4',450,'Source Serif 4')]
out='<svg xmlns="http://www.w3.org/2000/svg" width="880" height="820"><rect width="880" height="820" fill="#101E38"/>'
for j,(n,w,label) in enumerate(faces):
 y=164*j
 out+=words(sans,label+'  /  '+str(w),16,23,y+41,0,'#BCCDE2')
 out+=f'<g transform="translate(215,{y-26}) scale(.706)">'+types(n,w)+'</g>'
 out+=f'<g transform="translate(672,{y+39}) scale(.244)">'+types(n,w,True)+'</g>'
 out+=f'<path d="M23 {y+163}h834" stroke="#34435c"/>'
Path('studies/specimen.svg').write_text(out+'</svg>')

for m in [True,False]:
 Path('letters'+str(int(m))+'.txt').write_text(types('CormorantGaramond',500,m))


