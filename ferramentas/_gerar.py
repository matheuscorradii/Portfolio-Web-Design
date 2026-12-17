# Gera as imagens leves e cases/dados.js a partir de "Clientes".
# Rodar de qualquer lugar: python ferramentas/_gerar.py
import os; os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
import os,json,glob,re
from PIL import Image,ImageOps,ImageChops
Image.MAX_IMAGE_PIXELS=None
SRC='../../03-Clientes'; SITE='.'
LAMB='../../07-Estudo-de-caso/01'  # estudo de caso Lambuza (marca fictícia), fora de 03-Clientes
def nat(s): return [int(t) if t.isdigit() else t.lower() for t in re.split(r'(\d+)',s)]
def files(d,pat='*',skip=()):
    return sorted([p.replace('\\','/') for p in glob.glob(f'{SRC}/{d}/{pat}') if os.path.isfile(p) and os.path.basename(p) not in skip],key=nat)
R='restaurante'
M=f'{LAMB}/03-aplicacoes/mockups'
# slug, nome, tipo, categorias, capa, pecas, destaque (ordem na home)
C=[
('jenifer','Jenifer Fotografia','Criativos para tráfego',['criativos'],'Jenifer fotografia/ad feed 3.png',files('Jenifer fotografia')),
('saitta','Saitta Contabilidade','Página e criativos',['paginas','criativos'],'saitta contabilidade/Group 64.png',files('saitta contabilidade','Group*')+files('saitta contabilidade','ad*')),
('pomaretto','Pomaretto','Criativos para tráfego',['criativos'],'Geleia gourmet/ad feed 26.png',files('Geleia gourmet')),
('maria-guimaraes','Maria Guimarães','Páginas',['paginas'],'Maria guimaraes/Group 23.png',files('Maria guimaraes')),
('bergamin','Bergamin Advogados','Social media',['social'],'Gilberto ADV/Slice 1.png',files('Gilberto ADV')),
('comissao-relampago','Comissão Relâmpago','Página e área de membros',['paginas'],'Comissao relampago/pagina.png',files('Comissao relampago')+files('Comissao relampago/area de membros')),
('richter','Richter Dermatologia','Social media',['social'],'richer/Instagram post - 11.png',files('richer')),
('recepcao-calouros','Recepção de Calouros','Criativos de evento',['criativos'],'Evento festa/save the date.jpg',files('Evento festa',skip=('ingressos.jpg',))),
('medexperts','Agência MedExperts','Identidade visual',['identidade'],'Identidades visuais/Group 22.png',[f'{SRC}/Identidades visuais/Group 22.png']),
('ela-no-turismo','Ela no Turismo','Identidade visual',['identidade'],'Identidades visuais/Group 52.png',[f'{SRC}/Identidades visuais/Group 52.png']),
('emporio-estacio','Empório Estácio','Criativos para tráfego',['criativos'],f'{R}/ad 06.png',files(R,'ad 0[1-6].png')+[f'{SRC}/{R}/ad 10.png',f'{SRC}/{R}/AD 07.png',f'{SRC}/{R}/AD 9.png']),
# fora da home
('lambuza','Lambuza','Estudo de caso · identidade visual',['identidade'],f'{M}/03-copo-na-mao.jpeg',[f'{M}/{n}.jpeg' for n in ('09-fachada','01-vitrine','03-copo-na-mao','04-copos-p-m-g','05-avental','06-tampa-pote','02-pote-20kg','07-flatlay-kit','08-fidelidade-adesivos','10-cartaz','11-casquinha')]+[f'{LAMB}/04-brandbook/pagina/img/sabores.webp']),
('simposio','Simpósio de Medicina da Obesidade','Página e identidade de evento',['paginas','identidade'],'simposio/pag - tem a identidade dela na pasta identidade visual.png',files('simposio')+[f'{SRC}/Identidades visuais/Group 10.png']),
('gericlass','Gericlass','Página',['paginas'],'gericlass/Group 39.png',files('gericlass')),
('leo-pivotto','Leo Pivotto','Página',['paginas'],'leo pivotto/Frame 1.png',files('leo pivotto')),
('milhas','Página de milhas','Página',['paginas'],'pagina milhas/Group 73.png',files('pagina milhas')),
('captura-netflix','Captura estilo streaming','Página de captura',['paginas'],'pagina de captura estilo netflix/Group 13.png',files('pagina de captura estilo netflix')),
('purple-kitchen','Purple Kitchen','Criativos para tráfego',['criativos'],f'{R}/AD 2.png',[f'{SRC}/{R}/AD {n}.png' for n in (1,2,8,14)]),
('mood-in-box','Mood in Box','Criativos para loja online',['criativos'],'Mood in box - venda shopfy/ad 6.png',files('Mood in box - venda shopfy')),
('andre-veiculos','André Veículos','Criativos para tráfego',['criativos'],'carros venda/ad1.jpg',files('carros venda')),
('capas-membros','Capas de área de membros','Criativos',['criativos'],'Capa para area de membros/capa 2.png',files('Capa para area de membros')),
('totrip','ToTrip','Social media',['social'],'totrip app/Instagram post - 2.png',files('totrip app')),
('instituto-medexperts','Instituto MedExperts','Identidade visual',['identidade'],'Identidades visuais/Group 36.png',[f'{SRC}/Identidades visuais/Group 36.png']),
('nassir-ghaemi','Dr. Nassir Ghaemi','Identidade visual',['identidade'],'Identidades visuais/Group 23.png',[f'{SRC}/Identidades visuais/Group 23.png']),
]
def load(p):
    im=Image.open(p).convert('RGBA'); bg=Image.new('RGB',im.size,(255,255,255)); bg.paste(im,mask=im); return bg
data=[]; used=set()
for i,(slug,nome,tipo,cats,capa,pecas) in enumerate(C):
    out=f'{SITE}/img/clientes/{slug}'; os.makedirs(out,exist_ok=True)
    capa=capa if capa.startswith('..') else f'{SRC}/{capa}'
    im=load(capa); w,h=im.size
    if h/w>1.25: nh=int(w*1.25); top=0 if h/w>2 else (h-nh)//2; im=im.crop((0,top,w,top+nh))
    else: nw=int(h*.8); im=im.crop(((w-nw)//2,0,(w-nw)//2+nw,h))
    im.resize((800,1000),Image.LANCZOS).save(f'{out}/capa.webp',quality=80)
    gal=[]
    for n,p in enumerate(pecas,1):
        used.add(p); im=load(p); w,h=im.size; longa=h/w>2 or slug=='captura-netflix' or (slug=='leo-pivotto' and h>w)
        lim=1400 if longa else 1080
        if w>lim: im=im.resize((lim,round(h*lim/w)),Image.LANCZOS)
        if im.height>16000: im=im.resize((round(im.width*16000/im.height),16000),Image.LANCZOS)
        im.save(f'{out}/{n}.webp',quality=80)
        gal.append({'src':f'img/clientes/{slug}/{n}.webp','w':im.width,'h':im.height,'longa':longa})
    data.append({'slug':slug,'nome':nome,'tipo':tipo,'cats':cats,'capa':f'img/clientes/{slug}/capa.webp','destaque':slug in ('jenifer','saitta','pomaretto','maria-guimaraes','bergamin','comissao-relampago','richter','recepcao-calouros','ela-no-turismo','emporio-estacio','gericlass','captura-netflix','lambuza'),'pecas':gal})
open(f'{SITE}/cases/dados.js','w',encoding='utf8').write('// Lista de trabalhos. A ordem dos destaques é a ordem do carrossel.\n// Para depoimento, adicione: depoimento: {texto:"...", nome:"...", cargo:"..."}\nwindow.CASES = '+json.dumps(data,ensure_ascii=False,indent=1)+';\n')
allf=[p.replace('\\','/') for p in glob.glob(f'{SRC}/**/*',recursive=True) if os.path.isfile(p)]
print('fora:',[p for p in allf if p not in used])

# ---- grade final da identidade (como o fim do reel), só com peças do próprio cliente ----
# caixa: (x0,y0,x1,y1) na imagem original. 'p' = encaixa sem cortar (completa com a cor do fundo); 'c' = preenche cortando
TAM={'logo':(1760,496),'icone':(556,446),'visual':(1158,446),'logo2':(1158,448),'pattern':(536,448),'foto':(1760,798)}
I='Identidades visuais/Group %d.png'
def y(i,a,b,c,d): return (a,i*1080+b,c,i*1080+d)
SIMP='simposio/pag - tem a identidade dela na pasta identidade visual.png'
B={
'medexperts':(['#042338','#FD8E46','#F5337C','#FFFFFF','#292929'],I%22,{
 'logo':('p',y(4,460,90,1460,610)),'icone':('p',y(4,840,60,1080,412)),'visual':('c',y(3,0,70,1920,820)),
 'logo2':('p',y(7,300,150,940,510)),'pattern':('c',y(11,360,40,1560,1040)),'foto':('c',y(10,0,0,1920,1080))}),
'instituto-medexperts':(['#182C42','#2A4B73','#1D1D1D','#FFFFFF'],I%36,{
 'logo':('p',y(3,1080,750,1800,970)),'icone':('p',y(3,1270,150,1610,390)),'visual':('c',y(10,0,0,1920,1080)),
 'logo2':('p',y(3,140,750,820,960)),'pattern':('c',y(1,0,0,1300,1080)),'foto':('c',y(14,0,0,1920,1080))}),
'nassir-ghaemi':(['#99CFAF','#40777A','#142328','#F4F4F4','#1C1C1C'],I%23,{
 'logo':('p',y(7,1100,640,1780,980)),'icone':('p',y(3,1180,240,1700,840)),'visual':('c',y(5,0,0,1920,1080)),
 'logo2':('p',y(8,1130,40,1750,500)),'pattern':('p',y(10,80,270,600,810)),'foto':('c',y(0,0,0,1920,1080))}),
'ela-no-turismo':(['#607AB3','#BEC4E4','#E9E2F4','#FEEFF6','#FCE0E1','#E8C6C7','#C39EAF'],I%52,{
 'logo':('p',y(3,1285,300,1700,720)),'icone':('p',y(8,1200,640,1590,880)),'visual':('c',y(15,0,170,1920,910)),
 'logo2':('p',y(7,1090,340,1530,750)),'pattern':('c',y(17,400,120,1330,900)),'foto':('c',y(14,0,100,1920,970))}),
'simposio':(['#0A2540','#1991EB','#F5F7FA','#FFFFFF','#5DB075'],I%10,{
 'logo':('p',(40,1660,960,1935)),'icone':('p',(40,1665,230,1925)),'visual':('p',(10,2485,945,2670)),
 'logo2':('p',(498,2502,940,2662)),'pattern':('c',(43,3775,327,4061)),'foto':('c',(SIMP,(0,0,1920,1000)))}),
}
for c in data:
    if c['slug'] not in B: continue
    cores,arq,cel=B[c['slug']]; base=load(f'{SRC}/{arq}'); q={'cores':cores}
    for nome,(modo,cx) in cel.items():
        im=load(f'{SRC}/{cx[0]}').crop(cx[1]) if isinstance(cx[0],str) else base.crop(cx)
        W,H=TAM[nome]
        if modo=='c': im=ImageOps.fit(im,(W,H),Image.LANCZOS)
        else:
            bg=im.getpixel((2,2))
            if nome in ('logo','icone','logo2'):
                d=ImageChops.difference(im,Image.new('RGB',im.size,bg)).convert('L').point(lambda v:255 if v>24 else 0)
                im=im.crop(d.getbbox()); im=ImageOps.expand(im,border=round(max(im.height*.18,im.width*.08)),fill=bg)
            im=ImageOps.pad(im,(W,H),Image.LANCZOS,color=im.getpixel((2,2)))
        rel=f"img/clientes/{c['slug']}/q-{nome}.webp"; im.save(f'{SITE}/{rel}',quality=85); q[nome]=rel
    c['quadro']=q
# quadro da Lambuza: logo, mascote e mockups do próprio estudo de caso
def tile(p,nome,modo,bg):
    im=Image.open(p).convert('RGBA'); W,H=TAM[nome]
    if modo=='p':
        im=im.crop(im.getchannel('A').getbbox()); f=Image.new('RGB',im.size,bg); f.paste(im,mask=im)
        im=ImageOps.expand(f,border=round(max(im.height*.18,im.width*.08)),fill=bg); return ImageOps.pad(im,(W,H),Image.LANCZOS,color=bg)
    return ImageOps.fit(im.convert('RGB'),(W,H),Image.LANCZOS,centering=(.5,.38))
CREME,CHOC,MENTA=(254,235,202),(58,33,24),(154,217,190)
E=f'{LAMB}/02-logo'
for c in data:
    if c['slug']!='lambuza': continue
    q={'cores':['#FDC928','#3A2118','#FEEBCA','#EE6A5B','#9AD9BE','#FFF6E2']}
    for nome,modo,arq,bg in [('logo','p',f'{E}/exportar/logo-principal.png',CREME),('icone','p',f'{E}/mascote-sem-fundo/mascote-4.png',MENTA),
        ('visual','c',f'{M}/07-flatlay-kit.jpeg',None),('logo2','p',f'{E}/exportar/logo-negativo.png',CHOC),
        ('pattern','c',f'{M}/08-fidelidade-adesivos.jpeg',None),('foto','c',f'{M}/09-fachada.jpeg',None)]:
        rel=f"img/clientes/lambuza/q-{nome}.webp"; tile(arq,nome,modo,bg).save(f'{SITE}/{rel}',quality=85); q[nome]=rel
    c['quadro']=q
open(f'{SITE}/cases/dados.js','w',encoding='utf8').write('// Lista de trabalhos. A ordem dos destaques é a ordem do carrossel.\n// Para depoimento, adicione: depoimento: {texto:"...", nome:"...", cargo:"..."}\nwindow.CASES = '+json.dumps(data,ensure_ascii=False,indent=1)+';\n')

# capa da Ela no Turismo: só o primeiro quadro (logo sobre o avião)
load(f'{SRC}/Identidades visuais/Group 52.png').crop((528,0,1392,1080)).resize((800,1000),Image.LANCZOS).save(f'{SITE}/img/clientes/ela-no-turismo/capa.webp',quality=82)
