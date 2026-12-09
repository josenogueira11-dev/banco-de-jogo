from pathlib import Path
root=Path('public')
def edit(file, pairs):
 p=root/file
 s=p.read_text()
 for old,new in pairs:
  assert old in s, (file,old)
  s=s.replace(old,new,1)
 p.write_text(s)
edit('match.js',[
 ('const W=320,H=180,S=1.5','const W=320,H=180,S=2'),
 ('6.50+clamp(dy,-34,34)*.032','5.25+clamp(dy,-34,34)*.026'),
 ('100+dy*4.25-z','100+dy*3.55-z'),
 ('160/6.5','160/5.25'),('160/6.5','160/5.25'),
 ('cy-24','cy-28'),('cy+19','cy+23'),
 ('22.5,77.5','29,71'),('16.5,48.5','23,41'),
 ('fit*.91','fit*1.04')
])
edit('reference-sprites.js',[
 ("const key=uniform.color+':'+f.x+':'+f.y;", "const key=uniform.color+':'+f.x+':'+f.y+':'+selected.look;"),
 ('if(ink){data[i]=ink[0];data[i+1]=ink[1];data[i+2]=ink[2];}', '''if(!ink && r>g+12 && g>b+7 && r>b+25){
     const skinPixel=r>=125 && g>=75;
     if(skinPixel){
      const tone=[1,.84,.68,.53][selected.look%4];
      ink=[r*tone,g*tone,b*tone].map(Math.round);
     }else if(r<125 && g<85){
      const hairPal=[[1,1,1],[.55,.65,.85],[1.45,1.42,1.22],[1.25,.78,.62]][Math.floor(selected.look/4)%4];
      ink=[r,g,b].map((v,j)=>Math.min(255,Math.round(v*hairPal[j])));
     }
    }
    if(ink){data[i]=ink[0];data[i+1]=ink[1];data[i+2]=ink[2];}
    // Crisp pixel clusters, without interpolated edges.
    for(let k=0;k<3;k++)data[i+k]=Math.min(255,Math.round(data[i+k]/8)*8);
    data[i+3]=data[i+3]>=128?255:0;'''),
 ('return {kit,action,index,frame:clip.frames[index],uniform:player.uniform,source,paint};', '''const identity=String(player.id??player.name??player.num??0);
  let hash=2166136261;
  for(const ch of identity)hash=Math.imul(hash^ch.charCodeAt(0),16777619)>>>0;
  return {kit,action,index,frame:clip.frames[index],uniform:player.uniform,source,paint,look:hash%16,body:(hash>>>8)%5};'''),
 ('Math.round(f.w*scale)),height=Math.max(1,Math.round(f.h*scale))','Math.round(f.w*scale*[.91,1,1.08,1.12,.96][selected.body??1])),height=Math.max(1,Math.round(f.h*scale*[.94,1,1.06,.98,1.1][selected.body??1]))')
])
edit('style.css',[('max-height:44vh;object-fit:contain','max-height:60vh;object-fit:contain')])
edit('sw.js',[('banco-jogo-v17','banco-jogo-v18')])
print('Banco de Jogo v2.7: visual patch applied')

edit('match.js',[
 ('const tempo=focused&&active?Math.min(normal,tag[active.kind][1]*(speed>=4?.74:1)):normal;', 'const inFocus=focused&&!!active;\n  const tempo=inFocus?Math.min(normal,tag[active.kind][1]*(speed>=4?.74:1)):normal*(speed===1?.85:1);')
])
edit('reference-sprites.js',[
 ("+selected.look;", "+selected.look+':'+selected.hair;"),
 ('look:hash%16,body:', 'look:hash%16,hair:(hash>>>16)%12,hairColor:(hash>>>24)%6,body:'),
 ('  if(cache.size>=448)resetUniforms();', '''  // Locate the head by its uppermost warm skin pixels, then alter the hair silhouette.
  let top=f.h,left=f.w,right=-1;
  for(let y=0;y<f.h;y++)for(let x=0;x<f.w;x++){
   const i=(y*f.w+x)*4,r=data[i],g=data[i+1],b=data[i+2];
   if(data[i+3]&&r>g+8&&g>b+5&&r>=72){top=Math.min(top,y);}
  }
  if(top>=5&&top<f.h-12){
   for(let y=top;y<Math.min(top+7,f.h);y++)for(let x=0;x<f.w;x++){
    const i=(y*f.w+x)*4,r=data[i],g=data[i+1],b=data[i+2];
    if(data[i+3]&&r>g+8&&g>b+5&&r>=72){left=Math.min(left,x);right=Math.max(right,x);}
   }
   if(right-left>=3&&right-left<=20){
    const mid=Math.round((left+right)/2), style=selected.hair;
    const hair=[[48,32,24],[24,24,28],[112,80,40],[88,42,24]][Math.floor(selected.look/4)%4];
    const put=(x,y,c)=>{if(x<0||x>=f.w||y<0||y>=f.h)return;const i=(y*f.w+x)*4;data.set([...c,255],i);};
    const clear=(x,y)=>{if(x>=0&&x<f.w&&y>=0&&y<f.h)data[(y*f.w+x)*4+3]=0;};
    if(style===1||style===2){
     for(let y=top-4;y<top+1;y++)for(let x=left-2;x<=right+2;x++)if(y<top-1)clear(x,y);
     for(let x=left;x<=right;x++)put(x,top-1,style===1?[104,72,48]:hair);
    }else if(style>=3){
     for(let x=left;x<=right;x++){
      const d=Math.abs(x-mid), span=Math.max(1,(right-left)/2);
      const h=style===3?(d<span*.5?4:1):style===4?(x%3===0?4:2):style===5?(d<span*.7?5:3):style===6?(x<mid?4:2):(d<span*.35?5:1);
      for(let y=top-h;y<top;y++)put(x,y,y===top-h?[32,26,24]:hair);
     }
    }
   }
  }
  if(cache.size>=448)resetUniforms();''')
])
edit('sw.js',[('banco-jogo-v18','banco-jogo-v19')])
print('v2.8: hairstyles and independent non-focus speed')

from pathlib import Path
root=Path('public')
def edit(f,a,b):
 p=root/f;s=p.read_text();assert a in s,(f,a);p.write_text(s.replace(a,b,1))
edit('pitch.js','function matchTraits(p,ratings){','''const BEHAVIOURS=['Finalizador','Oportunista','Rematador de longe','Criativo','Driblador','Conservador'];
function personality(p){
 if(Array.isArray(p.behaviour)&&p.behaviour.length===6&&p.behaviour.every(Number.isFinite))return p.behaviour.map(v=>clamp(Math.round(v),1,99));
 let h=2166136261;for(const c of String(p.id))h=Math.imul(h^c.charCodeAt(0),16777619);
 const base={GR:[20,25,20,45,20,75],DEF:[35,40,40,45,35,65],MED:[48,45,55,70,60,55],AVA:[72,70,55,45,60,35]}[p.pos||p.slot]||[50,50,50,50,50,50];
 return base.map(v=>{h^=h<<13;h^=h>>>17;h^=h<<5;return clamp(v+(h>>>0)%51-25,1,99)});
}
function matchTraits(p,ratings){''')
edit('pitch.js','const ratings=cfg.version>=6,','const modern=cfg.version>=7,ratings=cfg.version>=6,')
edit('pitch.js','return {value,path,openness,d};','''return {value:value+(modern?(mode==='posse'?Math.min(path,8)*.7-d*.22:mode==='direto'?forward*.28:0):0),path,openness,d};''')
edit('pitch.js','const range=Math.abs(gx(p.i)-p.x), angle=Math.abs(p.y-32);','''const range=Math.abs(gx(p.i)-p.x), angle=Math.abs(p.y-32);
   if(modern&&p.row>0&&held>=2&&(held%3===0||held>=15)&&range<30&&angle<21){
    const [fin,opp,long,creative,dribble,retain]=personality(p), mode=C[p.i].tactic;
    const keeper=live(1-p.i).find(o=>o.row===0), target={x:gx(p.i),y:32};
    const dx=target.x-p.x,dy=target.y-p.y,den=dx*dx+dy*dy||1;
    let lane=5;for(const o of live(1-p.i).filter(o=>o.row>0)){const t=((o.x-p.x)*dx+(o.y-p.y)*dy)/den;if(t>.08&&t<.98)lane=Math.min(lane,D(o.x-p.x-t*dx,o.y-p.y-t*dy));}
    const quality=clamp(1-range/35-angle/32,0,1)*.65+Math.min(gap/6,1)*.15+Math.min(lane/4,1)*.15+Math.min(Math.abs((keeper?.y??32)-32)/8,1)*.05;
    const clear=range<13&&angle<9&&lane>1.3&&gap>1.5;
    const technical=(range>19?p.longShot:p.finish)/99;
    const instinct=(range>19?long:held<7?(fin+opp)/2:fin)/99;
    const tactic=mode==='posse'?.35:mode==='direto'?.7:.5;
    const score=.45*quality+.25*technical+.20*instinct+.10*tactic;
    const chance=clear?clamp(.65+score*.35,.65,.95):clamp((score-.40)*.85,0,range>19?.12:.35);
    if(r()<chance){shoot(p);write();continue;}
    if(!clear&&gap>3&&held<12&&r()<Math.max(0,(dribble-creative-retain*.25)/180)){write();continue;}
   }''')
edit('pitch.js','else if(p.row>0&&decision&&range<29','else if(!modern&&p.row>0&&decision&&range<29')
edit('pitch.js','else if(held>=27&&p.row>0&&range<26&&angle<19)','else if(held>=27&&p.row>0&&range<(modern?17:26)&&angle<(modern?12:19))')
edit('pitch.js','return {simulate,traits,FIELD','return {simulate,traits,personality,BEHAVIOURS,FIELD')
edit('engine.js',"contra:'Contra-ataque'","contra:'Contra-ataque',posse:'Posse de bola',direto:'Jogo direto'")
edit('engine.js','const {overall,attributes,ATTRIBUTE_KEYS}=PitchAI;','const {overall,attributes,ATTRIBUTE_KEYS,personality,BEHAVIOURS}=PitchAI;\nconst profileName=p=>BEHAVIOURS[personality(p).indexOf(Math.max(...personality(p)))];')
edit('engine.js','  rows.push({id:p.id','''  if(focus!=='descanso'){const b=personality(p);const k=focus==='tatico'? (s.tactic==='direto'?0:s.tactic==='posse'?5:3):p.pos==='AVA'?0:p.pos==='MED'?4:5;b[k]=clamp(b[k]+1,1,99);p.behaviour=b;}
  rows.push({id:p.id''')
edit('engine.js','attrs:attributes(p).map','behaviour:personality(p),attrs:attributes(p).map')
edit('engine.js','const cfg={version:6','const cfg={version:7')
edit('engine.js','  p.energy=clamp(Math.round(p.energy+10-cost),45,100);','''  p.energy=clamp(Math.round(p.energy+10-cost),45,100);
  if(minutes>=45){p.behaviourMinutes=(p.behaviourMinutes||0)+minutes;if(p.behaviourMinutes>=450){p.behaviourMinutes-=450;const b=personality(p),k=b.indexOf(Math.max(...b));b[k]=clamp(b[k]+1,1,99);p.behaviour=b;}}''')
edit('engine.js','return {LEAGUES,POS,FORM,TACTICS,TRAIN','return {LEAGUES,POS,FORM,TACTICS,TRAIN,personality,BEHAVIOURS,profileName')
edit('app.js',' experience(p)+',""" experience(p)+
 '<section class="rating-groups"><h3>Personalidade · '+H(E.profileName(p))+'</h3>'+E.personality(p).map((n,i)=>'<div class="rating-row"><div><span>'+H(E.BEHAVIOURS[i])+'</span><strong>'+n+'</strong></div><div class="rating-meter"><i style="width:'+n+'%"></i></div></div>').join('')+'</section>'+""")
edit('app.js',"function market(){","let behaviourFilter='Todos';\nfunction market(){")
edit('app.js',"(fMarket==='Todos'||o.pos===fMarket)","(fMarket==='Todos'||o.pos===fMarket)&&(behaviourFilter==='Todos'||E.profileName(p)===behaviourFilter)")
edit('app.js',"choicePos('market-filter',fMarket)+panel", """choicePos('market-filter',fMarket)+'<label>Perfil comportamental<select id="behaviour-filter">'+['Todos',...E.BEHAVIOURS].map(v=>'<option '+(v===behaviourFilter?'selected':'')+'>'+H(v)+'</option>').join('')+'</select></label>'+panel""")
edit('app.js',"p.age+' anos · '+H(o.free", "p.age+' anos · '+H(E.profileName(p))+' · '+H(o.free")
edit('app.js',"if(el.id==='formation'", "if(el.id==='behaviour-filter'){behaviourFilter=el.value;render()}else if(el.id==='formation'")
edit('sw.js','banco-jogo-v19','banco-jogo-v32')


# v3.3: continuous parries and dead-ball presentation
edit('pitch.js','if(r()<.48*parry){touchBy=p;flight=null;skipTouchUntil=tick+3;mustTouch=null;const to=gx(from.i);ball.vx=(to-ball.x+dir(from.i)*1.6)*1.18;ball.vy=((ball.y<32?22:42)-ball.y)*1.23;return}', '''if(r()<.48*parry){
      touchBy=p;flight=null;skipTouchUntil=tick+3;mustTouch=null;
      const side=ball.y<32?-1:1, incoming=D(ball.vx,ball.vy);
      ball.vx=dir(from.i)*clamp(incoming*.23,1.1,3.2);
      ball.vy=side*clamp(incoming*.36,2.1,5.1);
      if(physical){ball.z=Math.max(.15,receiveHeight*.8);ball.vz=.45+r()*.65;}
      return;
     }''')
edit('pitch.js',"restart('corner',attack,gx(attack),ball.y>32?60:4,9);",'''const exit={x:ball.x,y:ball.y,z:ball.z,vx:ball.vx,vy:ball.vy};
    restart('corner',attack,gx(attack),ball.y>32?60:4,12);
    kick.retrieval={...exit,start:tick};
    ball.x=exit.x;ball.y=exit.y;ball.z=exit.z;''')
edit('pitch.js','const run=kick;','''const run=kick;
   if(run.retrieval){
    const a=run.retrieval,age=tick-a.start,side=run.x>50?1:-1;
    const ox=clamp(a.x+side*Math.min(1.6,Math.abs(a.vx)*.6),1,99);
    const oy=clamp(a.y+a.vy*.5,1,63);
    if(age<=3){const t=1-Math.pow(1-age/3,2);ball.x=a.x+(ox-a.x)*t;ball.y=a.y+(oy-a.y)*t;ball.z=a.z*(1-t);}
    else {const t=clamp((age-3)/7,0,1),u=t*t*(3-2*t);ball.x=ox+(run.x-ox)*u;ball.y=oy+(run.y-oy)*u;ball.z=0;}
   }''')
edit('match.js','z=Math.max(0,height-2)*1.12','z=Math.max(0,height)*1.12')
edit('match.js',"const spin=Math.floor(t*13)%4;",'''const spin=Math.floor(t*13)%4;
  px(x-1.6*scale,yy+.55*scale,1.1*scale,1.05*scale,'#48525a');
  px(x+.85*scale,yy-1.75*scale,1.05*scale,.85*scale,'#48525a');''')
edit('sw.js','banco-jogo-v32','banco-jogo-v33')


# v3.4: automatic focus, uniform slow playback at 1x, classic football
p=root/'match.js'
s=p.read_text()
a=s.index(" const focus=live?element(")
b=s.index("\n const callout=",a)
s=s[:a]+s[b:]
a=s.index("  const inFocus=focused")
b=s.index("\n",s.index("const tempo=",a))
s=s[:a]+"""  const focusTempo=Math.min(...Object.values(tag).map(v=>v[1]).filter(v=>Number.isFinite(v)&&v>0));
  const tempo=speed===1?Math.min(normal,active?tag[active.kind][1]:focusTempo):active?Math.min(normal,tag[active.kind][1]*(speed>=4?.74:1)):normal;"""+s[b:]
a=s.index(" function drawBall(")
b=s.index(" function map(",a)
s=s[:a]+""" function drawBall(ball,height,t,large=false){
  const [x,y]=project(...ball),z=Math.max(0,height)*1.12,yy=y-1-z,scale=large?1.18:1;
  px(x-3.1-z*.08,y-.4,6.2+z*.16,1.8,z>4?'#173c3655':'#163b3899');
  const rows=['..####..','.##ww##.','#wwwww##','#wwkkww#','#wwkkww#','##wwwwk#','.##gg##.','..####..'];
  const colors={'#':'#20282c',w:'#f7f7ef',k:'#30373d',g:'#a9b5b4'};
  const spin=Math.floor(t*10)%4;
  for(let j=0;j<8;j++)for(let i=0;i<8;i++){
   let c=rows[j][i];if(c==='.')continue;
   if(c==='k'&&j<5)c='w';
   if(j>=2&&j<=5&&i>=2&&i<=5&&((i+spin)%4===1)&&((j+spin)%4<2))c='k';
   px(x+(i-4)*.85*scale,yy+(j-4)*.85*scale,.85*scale,.85*scale,colors[c]);
  }
 }
"""+s[b:]
p.write_text(s)
edit('sw.js','banco-jogo-v33','banco-jogo-v34')


# v3.5: effective pitch dimensions in normalized coordinates
edit('pitch.js','const dx=p.tx-p.x,dy=p.ty-p.y,targetDist=D(dx,dy)||1;', 'const dx=p.tx-p.x,dy=p.ty-p.y,targetDist=D(dx*1.25,dy*1.15)||1;')
edit('pitch.js','if(Math.abs(dx)>2.0||Math.abs(dy)>2.0)continue;', 'if(Math.abs(dx)>1.6||Math.abs(dy)>1.74)continue;')
edit('pitch.js','if(dist<2){xsum+=dx/dist*(2-dist)*.60;ysum+=dy/dist*(2-dist)*.60}', 'if(dist<1.7){xsum+=dx/dist*(1.7-dist)*.60;ysum+=dy/dist*(1.7-dist)*.60}')
# Modern proportions and clean pixel clusters, preserving animation atlas
edit('reference-sprites.js','[.91,1,1.08,1.12,.96][selected.body??1]', '[.76,.81,.86,.90,.80][selected.body??1]')
edit('reference-sprites.js','[.94,1,1.06,.98,1.1][selected.body??1]', '[.96,1.03,1.08,1.01,1.12][selected.body??1]')
edit('reference-sprites.js','Math.round(data[i+k]/8)*8','Math.round(data[i+k]/16)*16')
edit('sw.js','banco-jogo-v34','banco-jogo-v35')


edit('pitch.js','const long=v.d>27,','const long=v.d>23,')
edit('pitch.js','power:high?7.2+v.d*.085:7.9+v.d*.13','power:high?7.2+v.d*.10:7.9+v.d*.15')
edit('sw.js','banco-jogo-v35','banco-jogo-v36')

# v3.7: restore drawn animation atlas pending replacement, increase 1x
edit('match.js','speed===1?Math.min(normal,active?tag[active.kind][1]:focusTempo)','speed===1?Math.min(normal,active?tag[active.kind][1]:focusTempo)*1.15')
edit('sw.js','banco-jogo-v36','banco-jogo-v37')


# v3.8: use approved drawn frames, stored as compressed indexed pixels.
import base64,lzma,json
import hashlib
encoded=Path('assets/modern-tiles-v4.b64').read_bytes()
assert hashlib.sha256(encoded).hexdigest()=='71b5af243a6503bca9815ca69b4cccceae7e83caf7b899b4e72cc29b54c141ca'
data=lzma.decompress(base64.b64decode(encoded))
assert len(data)==31*48*60
p=root/'reference-sprites.js'
s=p.read_text()
a=s.index(' function draw(ctx,selected,x,y,scale){')
b=s.index('\n load();',a)
s=s[:a]+''' const modernPixels=Uint8Array.from(atob("'''+base64.b64encode(data).decode()+'''"),c=>c.charCodeAt(0));
 const modernPalette=['000000','15151c','303039','545461','8f919d','c4c6ce','f1f2f3','35221b','503021','72452b','9b633e','c17b48','edaa6a','ffd099','a45b33','d98a50','f0bb83','ffdfb3','102f65','18478f','2868c2','458be0','86b8f5','5c3a04','a06b06','dba00c','f8ca20','ffe67b'].map(h=>rgb('#'+h));
 const sequences={idle:[1],walk:[4,5,6,7,8,9],run:[4,5,6,7,8,9],kick:[13,14,15,16],slide:[17,18],fall:[17,18],header:[19],jump:[19],tackle:[17,18],block:[1],celebrate:[20]};
 const keeperSequences={idle:[22],walk:[25,26,25,24],run:[25,26,25,24],dive:[26,27,28],scoop:[28,24],hold:[24],distribute:[24,29,25],punt:[24,30],kick:[24,30],fall:[28,24],block:[24],tackle:[26],celebrate:[21]};
 const headBoxes=[[11,8,34,21],[11,9,34,21],[12,9,34,22],[12,10,34,22],[18,15,37,28],[17,14,37,25],[18,17,38,31],[19,16,38,26],[16,14,35,24],[15,15,34,25],[12,12,33,26],[14,14,34,26],[14,11,33,23],[15,16,33,28],[15,15,34,27],[15,16,34,26],[14,16,33,27],[8,25,27,38],[5,29,24,41],[12,19,27,32],[11,14,29,27],[16,6,31,12],[15,6,31,17],[16,6,31,19],[16,14,29,26],[22,13,38,30],[22,23,37,33],[24,26,37,34],[24,26,37,34],[25,11,41,19],[13,8,29,17]];
 const hairVariants=new Map();
 function hairstyle(id,style){
  const k=id*12+style;if(hairVariants.has(k))return hairVariants.get(k);
  const a=modernPixels.slice(id*2880,(id+1)*2880);
  if(style===0)return a;
  const [l,t,r,b]=headBoxes[id],cx=(l+r)/2,hw=(r-l+1)/2,hh=Math.max(1,b-t);
  const hair=n=>n>=7&&n<=10;
  const at=(x,y)=>x>=0&&x<48&&y>=0&&y<60?a[y*48+x]:0;
  const put=(x,y,n)=>{if(x>=0&&x<48&&y>=0&&y<60)a[y*48+x]=n;};
  const original=a.slice();
  const isHair=(x,y)=>hair(original[y*48+x]);
  // Use hand-measured head bounds per pose. Keep skin, eyes and body untouched.
  if([1,2,3,4,5,11].includes(style)){
   for(let y=t;y<=b;y++)for(let x=l;x<=r;x++){
    if(!isHair(x,y))continue;
    const d=Math.abs(x-cx)/hw,z=(y-t)/hh;
    if(style===2){put(x,y,z<.45?16:15);continue;}
    if(style===1&&z<.35)put(x,y,16);
    if(style===3&&d>.60&&z>.25)put(x,y, z>.65?15:10);
    if(style===4&&x<cx-2&&z<.4)put(x,y,16);
    if(style===5&&z<.35&&(x-l)%4>=2)put(x,y,16);
    if(style===11&&d>.30&&z<.70)put(x,y,z>.5?15:16);
   }
   if([1,2,11].includes(style)){
    for(let y=Math.max(0,t-2);y<t+Math.max(1,Math.floor(hh*.23));y++)for(let x=l-2;x<=r+2;x++){
     const n=at(x,y);
     const d=Math.abs(x-cx)/hw;
     if((hair(n)||n===1||n===2||n===16)&&(style!==11||d>.30)&&y<t+2)put(x,y,0);
    }
    const cut=t+2;
    for(let x=l;x<=r;x++)if(at(x,cut)!==0&&at(x,cut-1)===0)put(x,cut-1,1);
   }
  }
  // Draw only into clear pixels, never across facial features or kits.
  const added=[];
  function extra(x,y,n=8){
   if(x<1||x>=47||y<1||y>=59)return;
   if(at(x,y)===0){put(x,y,n);added.push([x,y]);}
  }
  if([4,5,6,7,11].includes(style)){
   for(let x=l;x<=r;x++){
    const d=Math.abs(x-cx)/hw;
    const rise=style===4?(x>cx?4:1):style===5?((x-l)%5<2?4:1):style===6?Math.round(5*Math.sqrt(Math.max(0,1-d*d))):style===7?Math.round(2+Math.sin(x*.65)*2):d<.30?5:0;
    let top=t;while(top<=b&&!isHair(x,top))top++;
    if(top>b)continue;
    for(let y=top-rise;y<top;y++)extra(x,y,(x+y)%5===0?10:8);
   }
   if(style===6)for(let y=t+3;y<b-2;y++){extra(l-1,y,8);extra(r+1,y,8);}
  }
  if([7,8,9,10].includes(style)){
   const rear=id===3||id===23,back=l+1;
   if(style===7||style===8||style===10){
    const len=style===7?4:style===8?10:8;
    for(let y=b-4;y<=b+len;y++){
     const width=style===10?2:style===8?4:2;
     for(let q=0;q<width;q++){extra(back-q-1,y,style===10&&y%3===0?10:8);if(rear)extra(r+q,y,8);}
    }
   }
   if(style===9){
    for(let y=t+4;y<=b+8;y++){
     const d=Math.max(0,y-(t+5)),x=l-Math.min(5,Math.round(d*.35));
     extra(x,y,8);extra(x-1,y,7);extra(x-2,y,9);
    }
    extra(l-1,t+5,5);
   }
   if(style===10)for(let y=t+2;y<=b;y++)for(let x=l+1;x<r;x++)if(isHair(x,y)&&((x-l+Math.floor(y/3))%5===0))put(x,y,10);
  }
  // Outline extensions using the same dark ink as the original sprites.
  for(const [x,y] of added)for(const [dx,dy] of [[-1,0],[1,0],[0,-1],[0,1]])if(at(x+dx,y+dy)===0)put(x+dx,y+dy,1);
  hairVariants.set(k,a);return a;
 }
 const modernCache=new Map();
 function draw(ctx,selected,x,y,scale){
  if(!selected||!available())return null;
  const keeper=selected.kit.startsWith('keeper'),action=selected.action;
  const f=selected.frame, direction=selected.direction||'E';
  // Original selector retains event timing and contact-frame semantics.
  const seq=(keeper?keeperSequences:sequences)[action];
  if(!seq||action==='throwReady'||action==='throw'){
   const p=atlas.pivot,w=Math.round(f.w*scale),h=Math.round(f.h*scale),dx=Math.round(x-p.x*w/f.w),dy=Math.round(y-p.y*h/f.h),r=colored(selected);
   ctx.drawImage(r?.canvas||image,r?.x??f.x,r?.y??f.y,f.w,f.h,dx,dy,w,h);
   const ball=f.ballOffset;return {socket:ball?{x:dx+(p.x+ball.x)*w/f.w,y:dy+(p.y+ball.y)*h/f.h}:null};
  }
  const clips=atlas.variants[selected.kit].animations[action];
  const clip=clips?.[direction]||clips?.E;
  const fraction=selected.index/Math.max(1,(clip?.frames.length||1)-1);
  let id=seq[Math.min(seq.length-1,Math.floor(fraction*seq.length))];
  if(direction==='N'&&['idle','walk','run'].includes(action))id=keeper?23:3;
  const u=selected.uniform?.colors|| (keeper?['#edb82b','#a97716','#edb82b','#f2d86c']:selected.kit==='away'?['#b92c39','#791f28','#eeeef0','#b92c39']:['#3069c4','#20448d','#ffffff','#3069c4']);
  const key=id+':'+u.join(':')+':'+selected.look+':'+selected.hair+':'+selected.hairColor;
  let tile=modernCache.get(key);
  if(!tile){
   tile=buffer(48,60);if(!tile.ctx)return null;
   const pixels=tile.ctx.createImageData(48,60),main=rgb(u[0]),dark=rgb(u[1]),shorts=rgb(u[2]),socks=rgb(u[3]);
   const indexed=hairstyle(id,selected.hair??0);
   for(let j=0;j<2880;j++){
    const n=indexed[j];if(!n)continue;
    let col=modernPalette[n];
    if(n>=18){
     const shade=keeper?(n-23)/4:(n-18)/4;
     const row=Math.floor(j/48), garment=row>=48?socks:row>=37?shorts:main;
     col=shade<.5?blend(dark,garment,Math.max(0,shade*2)):blend(garment,[245,245,245],(shade-.5)*.8);
    }else if(n>=11&&n<=17){
     const tone=[1,.85,.69,.52][selected.look%4];col=col.map(v=>Math.round(v*tone));
    }else if(n>=7&&n<=10){
     const tone=[[1,1,1],[.57,.65,.76],[1.55,1.45,1.20],[1.37,.78,.62],[1.16,1.12,1.04],[.87,1.04,1.27]][selected.hairColor??0];col=col.map((v,k)=>Math.min(255,Math.round(v*tone[k])));
    }
    pixels.data.set([...col,255],j*4);
   }
   tile.ctx.putImageData(pixels,0,0);
   if(modernCache.size>384)modernCache.clear();
   modernCache.set(key,tile);
  }
  const w=Math.round(36*scale*1.73),h=Math.round(45*scale*1.73),dx=Math.round(x-w/2),dy=Math.round(y-h*58/60);
  ctx.save();ctx.imageSmoothingEnabled=false;
  if(direction==='W'){ctx.translate(dx+w,dy);ctx.scale(-1,1);ctx.drawImage(tile.canvas,0,0,w,h);}
  else ctx.drawImage(tile.canvas,dx,dy,w,h);
  ctx.restore();
  const ball=f.ballOffset;return {socket:ball?{x:x+(direction==='W'?-1:1)*w*.15,y:y-h*.46}:null};
 }'''+s[b:]
s=s.replace('return {kit,action,index,frame:clip.frames[index],uniform:player.uniform,source,paint,','return {kit,action,index,direction,frame:clip.frames[index],uniform:player.uniform,source,paint,')
p.write_text(s)
edit('sw.js','banco-jogo-v37','banco-jogo-v38')

# v3.9: higher native sprite resolution and 960x540 match buffer; keep field proportions
edit('match.js','const W=320,H=180,S=2','const W=320,H=180,S=3')
edit('match.js','fit*1.04','fit*1.56')
edit('match.js','const playbackRate=speed=>speed===1?.75:speed;','const playbackRate=speed=>speed===1?.85:speed;')
edit('sw.js','banco-jogo-v38','banco-jogo-v39')

# v4.0: 1280x720 render, preserve scale relative to pitch, 12 hair silhouettes
edit('match.js','const W=320,H=180,S=3','const W=320,H=180,S=4')
edit('match.js','fit*1.56','fit*2.08')
edit('sw.js','banco-jogo-v39','banco-jogo-v40')


# v4.1: broadcast presentation, frame-rate-independent camera, wider pixel view
edit('match.js','let cx,cy,before,lookX=0,lastSegment=-1;', 'let cx,cy,before,lookX=0,lastSegment=-1,zoom=1,lastRender=0;')
edit('match.js','(x-cx)*(5.25+clamp(dy,-34,34)*.026),100+dy*3.55-z','(x-cx)*(5.25+clamp(dy,-34,34)*.026)*zoom,100+(dy*3.55-z)*zoom')
edit('match.js','const fit=clamp(.97+(pt[1]-cy)*.0042,.87,1.11);','const fit=clamp(.97+(pt[1]-cy)*.0042,.87,1.11)*zoom;')
edit('match.js','Math.abs(x-cx)>33','Math.abs(x-cx)>33/zoom')
edit('match.js','Math.abs(x-cx)>33','Math.abs(x-cx)>33/zoom')
# Avoid matching the already modified first occurrence.
p=root/'match.js'
s=p.read_text().replace('33/zoom/zoom','33/zoom').replace('Math.abs(x-cx)>33)continue','Math.abs(x-cx)>33/zoom)continue')
s=s.replace('Math.abs(x+5-cx)>41','Math.abs(x+5-cx)>41/zoom').replace('Math.abs(x-cx)>29||Math.abs(y-cy)>26','Math.abs(x-cx)>29/zoom||Math.abs(y-cy)>30/zoom').replace('Math.abs(xg-cx)>36','Math.abs(xg-cx)>36/zoom').replace('Math.abs(xg-cx)>37','Math.abs(xg-cx)>37/zoom')
s=s.replace('160/5.25','160/(5.25*zoom)').replace('cy-28','cy-28/zoom').replace('cy+23','cy+23/zoom')
p.write_text(s)
edit('match.js','  if(before&&Math.abs(ball[0]-before[0])<27)lookX=lookX*.9+clamp((ball[0]-before[0])*5,-8,8)*.10;', '''  const now=performance.now(),dt=lastRender?clamp((now-lastRender)/1000,0,.10):1/60;
  lastRender=now;
  const reducedMotion=!!effects?.reduced,follow=canvas.dataset.zoom!=='wide',wanted=follow?1:.78;
  const alpha=reducedMotion?1:1-Math.exp(-dt*8.5);
  zoom=lerp(zoom,wanted,reducedMotion?1:Math.max(alpha,.12));
  if(before&&Math.abs(ball[0]-before[0])<27)lookX=lerp(lookX,clamp((ball[0]-before[0])*5,-8,8),alpha*.65);''')
edit('match.js','  const targetX=clamp(ball[0]*.78+lead[0]*.22+lookX,29,71);','''  const boundX=Math.min(48,29/zoom);
  const targetX=clamp(ball[0]*.78+lead[0]*.22+lookX,boundX,100-boundX);''')
edit('match.js','  const targetY=clamp(ball[1]*.83+lead[1]*.17,23,41);','''  const boundY=Math.min(31,23/zoom);
  const targetY=clamp(ball[1]*.83+lead[1]*.17,boundY,64-boundY);''')
edit('match.js','cx=lerp(cx,targetX,.15);cy=lerp(cy,targetY,.15);','cx=lerp(cx,targetX,alpha);cy=lerp(cy,targetY,alpha);')
# Camera selector; preserve existing modes and use same pixel renderer for both zooms.
edit('match.js',"const available=[...(drawPixel?[['pixel','Pixel','Câmara pixel']]:[])", "const available=[...(drawPixel?[['pixel','Próxima','Câmara pixel'],['pixelWide','Ampla','Câmara pixel ampla']]:[])")
p=root/'match.js';s=p.read_text()
s=s.replace("mode==='pixel'","(mode==='pixel'||mode==='pixelWide')").replace("mode!=='pixel'","(mode!=='pixel'&&mode!=='pixelWide')")
s=s.replace("pixels.hidden=(mode!=='pixel'&&mode!=='pixelWide');","pixels.hidden=(mode!=='pixel'&&mode!=='pixelWide');pixels.dataset.zoom=mode==='pixelWide'?'wide':'near';")
s=s.replace("{pixel:' · PIXEL',wide:","{pixel:' · PIXEL',pixelWide:' · PIXEL AMPLA',wide:")
p.write_text(s)
# Live statistics: only information from elapsed simulation ticks, excluding dead-ball restarts.
edit('match.js'," const callout=element('div','tv-call',frame);",''' const stats=live?element('section','tv-live-stats',frame):null;
 let statHome,statAway,statBar,shotHome,shotAway;
 if(stats){
  stats.setAttribute('aria-label','Estatísticas da partida');
  const possession=element('div','tv-stat-row',stats);
  statHome=element('strong','',possession,'—');element('span','',possession,'POSSE CONTROLADA');statAway=element('strong','',possession,'—');
  const meter=element('div','tv-possession-meter',stats);meter.style.setProperty('--away',kits[1].field.color);
  statBar=element('i','',meter);statBar.style.background=kits[0].field.color;statBar.style.width='50%';
  const shots=element('div','tv-stat-row',stats);
  shotHome=element('strong','',shots,'0');element('span','',shots,'REMATES');shotAway=element('strong','',shots,'0');
 }
 const controlTicks=[0,0],shotsTaken=[0,0];
 let countedTick=-1,lastStats=-1,shotIndex=0;
 const shotCues=live?(live.cues||[]).filter(q=>['shot','penalty','header'].includes(q.kind)&&Number.isInteger(q.j)&&q.j>=0&&q.j<players.length).sort((a,b)=>a.tick-b.tick):[];
 function updateStats(tick){
  if(!stats)return;
  for(let n=countedTick+1;n<=tick;n++){
   const k=n*live.stride,j=live.data[k+69]-1;
   if((live.data[k+70]&3)!==1&&j>=0&&j<players.length)controlTicks[players[j].side]++;
  }
  countedTick=Math.max(countedTick,tick);
  while(shotIndex<shotCues.length&&shotCues[shotIndex].tick<=tick){shotsTaken[players[shotCues[shotIndex++].j].side]++;}
  if(lastStats>=0&&tick-lastStats<5&&tick!==live.end)return;
  lastStats=tick;const total=controlTicks[0]+controlTicks[1],home=total?Math.round(controlTicks[0]*100/total):null;
  statHome.textContent=home===null?'—':home+'%';statAway.textContent=home===null?'—':(100-home)+'%';
  statBar.style.width=(home??50)+'%';shotHome.textContent=shotsTaken[0];shotAway.textContent=shotsTaken[1];
 }
 const callout=element('div','tv-call',frame);''')
edit('match.js','  progress.value=tick;','  progress.value=tick;updateStats(tick);')
# Remove the referee countdown ribbon, preserving actual simulation and match notices.
edit('match.js',"const best=active.find(q=>tag[q.kind]),poses=new Map();","const best=active.find(q=>tag[q.kind]&&q.kind!=='keeperCount'),poses=new Map();")
# Cleaner broadcast-style UI, responsive to phone and desktop.
p=root/'style.css'
p.write_text(p.read_text()+'''
/* v4.1 — matchday broadcast */
#match-dialog{width:min(1120px,calc(100% - 24px));background:#101d20;border-color:#344b4c}
.tv{max-width:1080px;padding:clamp(10px,2vw,20px)}
.tv-top{border:0;padding:2px 0 9px}
.tv-board{align-items:center;gap:12px;padding:10px 14px;margin-bottom:10px;border:1px solid #374d4d;border-radius:12px;background:linear-gradient(120deg,#1c3031,#152527)}
.tv-side{font-size:clamp(.76rem,1.6vw,1.05rem)}
.tv-badge{background:var(--club);color:#14201f;border:1px solid #fff4;text-shadow:0 0 2px #fff8}
.tv-core{min-width:80px}.tv-score{font-size:clamp(1.7rem,5vw,2.7rem)}
.tv-clock{background:#203d36;padding:3px 8px;border-radius:5px}
.tv-view{max-height:62vh;border-radius:9px}
.tv-pitch{max-height:62vh}
.tv-live-stats{display:grid;gap:4px;padding:8px 12px;margin:8px 0 0;background:#192a2c;border:1px solid #33494a;border-radius:9px}
.tv-stat-row{display:grid;grid-template-columns:1fr 2fr 1fr;align-items:center;text-align:center;gap:5px;font-variant-numeric:tabular-nums}
.tv-stat-row strong:first-child{text-align:left}.tv-stat-row strong:last-child{text-align:right}
.tv-stat-row strong{font-size:.92rem}.tv-stat-row span{font-size:.64rem;letter-spacing:.07em;color:#bed0ca;font-weight:720}
.tv-possession-meter{height:5px;background:var(--away);overflow:hidden;border-radius:4px}
.tv-possession-meter i{display:block;height:100%;border-right:2px solid #192a2c}
.tv-call{min-height:48px;margin-top:8px;background:#1a2c2d;border-color:#33494a}
.tv-controls .btn{min-height:42px}
@media(max-width:480px){#match-dialog{width:calc(100% - 10px);max-height:calc(100% - 12px)}.tv{padding:9px}.tv-board{padding:8px}.tv-viewbar{gap:4px}.tv-cameras{margin-left:0;max-width:100%}.tv-choice{padding:4px 6px;font-size:.73rem}.tv-viewbar .tv-legend{font-size:.69rem}.tv-detail{font-size:.85rem}.tv-view{max-height:54vh}.tv-controls .btn{font-size:.8rem}}
''')
edit('sw.js','banco-jogo-v40','banco-jogo-v41')
# Validate all generated JavaScript modules, not just the renderer.
import subprocess
for js in root.glob('*.js'):
 subprocess.run(['node','--check',str(js)],check=True)
print('v4.1: broadcast UI, live stats, wide pixel camera; JS syntax OK')
