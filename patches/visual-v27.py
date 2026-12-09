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


# v4.2: independent, offline perspective voxel renderer, default full-pitch view.
(root/'match-voxel.js').write_text('''/* Banco de Jogo: perspective-projected 3D voxel scene, offline Canvas renderer. */
(function(root,factory){const api=factory();if(typeof module==='object')module.exports=api;else root.VoxelMatch=api;})(globalThis,()=>{
'use strict';
const W=1280,H=720;
const clamp=(v,a,b)=>Math.max(a,Math.min(b,v));
const skins=['#e9b282','#c88e62','#9b6447','#724934','#f2ca9c','#ad7651'];
const hairs=['#322820','#211d1e','#68442d','#a17b43','#703d28','#44382c'];
const rgb=c=>[1,3,5].map(i=>parseInt(c.slice(i,i+2),16));
function shade(c,n){return '#'+rgb(c).map(v=>Math.round(clamp(v*n,0,255)).toString(16).padStart(2,'0')).join('');}
function hash(v){let h=2166136261;for(const x of String(v))h=Math.imul(h^x.charCodeAt(0),16777619)>>>0;return h;}
function project(x,y,z=0){
 const d=.65*(124-y)+.76*(114-z),u=-.76*(y-124)+.65*(z-114);
 return [640+(x-50)*1450/d,345-u*1450/d,d];
}
function poly(c,p,color){c.beginPath();p.forEach((v,i)=>i?c.lineTo(v[0],v[1]):c.moveTo(v[0],v[1]));c.closePath();c.fillStyle=color;c.fill();}
function path(c,p,color,w=1){c.beginPath();p.forEach((v,i)=>i?c.lineTo(v[0],v[1]):c.moveTo(v[0],v[1]));c.strokeStyle=color;c.lineWidth=w;c.stroke();}
function ground(c,x,y,w,d,col,z=0){poly(c,[[x,y,z],[x+w,y,z],[x+w,y+d,z],[x,y+d,z]].map(v=>project(...v)),col);}
function line(c,a,b,col='#ece6cb',width=1.6){path(c,[project(...a),project(...b)],col,width);}
function meshBox(c,x,y,z,w,d,h,col,yaw=0,tilt=0,origin=null){
 const co=Math.cos(yaw),si=Math.sin(yaw),ct=Math.cos(tilt),st=Math.sin(tilt);
 const transform=(a,b,k)=>{
  if(origin){const by=b-origin[1],bz=k-origin[2];b=origin[1]+by*ct+bz*st;k=origin[2]-by*st+bz*ct;}
  return project(x+a*co-b*si,y+a*si+b*co,z+k);
 };
 const v=[[-w/2,-d/2,0],[w/2,-d/2,0],[w/2,d/2,0],[-w/2,d/2,0],[-w/2,-d/2,h],[w/2,-d/2,h],[w/2,d/2,h],[-w/2,d/2,h]].map(p=>transform(...p));
 const faces=[[[0,1,5,4],.77],[[1,2,6,5],.83],[[2,3,7,6],.94],[[3,0,4,7],.68],[[4,5,6,7],1.13]];
 faces.map(([ids,k])=>({pts:ids.map(i=>v[i]),k,depth:ids.reduce((s,i)=>s+v[i][2],0)/4})).sort((a,b)=>b.depth-a.depth).forEach(f=>poly(c,f.pts,shade(col,f.k)));
}
// Cuboids in the player's local coordinate system, rotated about its root.
function actorBox(c,x,y,yaw,tilt,a,b,z,w,d,h,col){
 const co=Math.cos(yaw),si=Math.sin(yaw),ct=Math.cos(tilt),st=Math.sin(tilt);
 const by=b*ct+z*st,bz=-b*st+z*ct;
 meshBox(c,x+a*co-by*si,y+a*si+by*co,bz,w,d,h,col,yaw,tilt,[0,0,0]);
}
function scene(c,m){
 c.fillStyle='#777b74';c.fillRect(0,0,W,H);
 ground(c,-36,-44,172,140,'#687362');
 ground(c,-36,-31,172,8,'#41474a');ground(c,-36,-34,172,2,'#aaa79b');
 for(let x=-32;x<134;x+=8)ground(c,x,-27.1,3.8,.15,'#c7c5b7');
 for(const x of [-18,111]){
  ground(c,x,-23,8,105,'#42484a');ground(c,x-.9,-23,.9,105,'#aaa79b');ground(c,x+8,-23,.9,105,'#aaa79b');
  for(let y=-23;y<80;y+=9)ground(c,x+3.9,y,.13,4,'#cbc8b8');
 }
 // Terraced houses, shop fronts and pitched roofs, all original geometry.
 const wall=['#a36b4f','#b98b65','#9f6b57','#d0b18a','#857e69'];
 const roof=['#743e30','#8c4a36','#60534a','#85543a'];
 function house(x,y,w,d,h,i){
  meshBox(c,x,y,0,w,d,h,wall[i%wall.length]);
  const a=[x-w/2-.35,y-d/2-.35,h],b=[x+w/2+.35,y-d/2-.35,h],cc=[x+w/2+.35,y+d/2+.35,h],dd=[x-w/2-.35,y+d/2+.35,h],e=[x-w/2-.35,y,h+2.1],f=[x+w/2+.35,y,h+2.1];
  poly(c,[a,b,f,e].map(p=>project(...p)),shade(roof[i%4],.83));
  poly(c,[e,f,cc,dd].map(p=>project(...p)),roof[i%4]);
  poly(c,[b,cc,f].map(p=>project(...p)),shade(wall[i%5],.78));
  for(let z=2.2;z<h-1;z+=2.6)for(let q=x-w/2+1.4;q<x+w/2-.7;q+=2.5){
   const yy=y+d/2+.02;
   poly(c,[[q-.72,yy,z-.7],[q+.72,yy,z-.7],[q+.72,yy,z+.8],[q-.72,yy,z+.8]].map(p=>project(...p)),'#d7cdb5');
   poly(c,[[q-.55,yy+.01,z-.52],[q+.55,yy+.01,z-.52],[q+.55,yy+.01,z+.61],[q-.55,yy+.01,z+.61]].map(p=>project(...p)),'#547983');
  }
  poly(c,[[x-.65,y+d/2+.03,0],[x+.65,y+d/2+.03,0],[x+.65,y+d/2+.03,1.8],[x-.65,y+d/2+.03,1.8]].map(p=>project(...p)),'#5e4d3e');
 }
 for(let i=0;i<13;i++)house(-12+i*10,-22,9.3,7,5.6+(i%3)*1.25,i);
 for(const side of [-1,1])for(let i=0;i<3;i++)house(side<0?-5:105,9+i*19,7,11,5.5+(i%2),i+side+2);
 // Ground perimeter, running strip, advertising panels.
 ground(c,0,-1,100,69,'#3b5d32');
 ground(c,1,1,98,63,'#365e2b');
 for(let i=0;i<12;i++)ground(c,4+i*92/12,4,92/12,56,i%2?'#3c7b31':'#458b37');
 // Pitch markings, real dimensions supplied by the existing simulator.
 const p=(a,b)=>line(c,a,b,'#f1ebd2',1.65);
 path(c,[[4,4],[96,4],[96,60],[4,60],[4,4]].map(v=>project(...v)),'#f1ebd2',2);
 p([50,4],[50,60]);
 for(const [x,dir] of [[4,1],[96,-1]]){
  for(const [bx,by] of [[m.boxX,m.boxY],[m.smallX,m.smallY]])path(c,[[x,32-by],[x+dir*bx,32-by],[x+dir*bx,32+by],[x,32+by]].map(v=>project(...v)),'#f1ebd2',1.6);
  const a=Math.acos(clamp((m.boxX-m.spot)/m.rx,-1,1));
  path(c,Array.from({length:35},(_,i)=>{const t=-a+2*a*i/34;return project(x+dir*(m.spot+m.rx*Math.cos(t)),32+m.ry*Math.sin(t));}),'#f1ebd2',1.5);
 }
 path(c,Array.from({length:65},(_,i)=>{const a=i*Math.PI/32;return project(50+m.rx*Math.cos(a),32+m.ry*Math.sin(a));}),'#f1ebd2',1.7);
 for(const x of [50,4+m.spot,96-m.spot])ground(c,x-.12,31.88,.24,.24,'#f1ebd2');
 // Main covered stand with concrete tiers and a deterministic voxel crowd.
 meshBox(c,50,-7,0,60,8,1,'#85857a');
 for(let row=4;row>=0;row--){
  const y=-3.7-row*1.35,z=row*.66;
  meshBox(c,50,y,z,59,1.42,.65,row%2?'#777b72':'#8c8d82');
  for(let j=0;j<57;j++){
   const h=hash(row*113+j*17+2);if(j%14===0||h%5===0)continue;
   const x=21.5+j*1.02,skin=skins[h%skins.length],shirt=['#788b9f','#baad81','#9e5e4d','#d5d3b6','#46665d','#4c4a50'][h%6];
   meshBox(c,x,y,z+.45,.52,.45,.62,shirt);meshBox(c,x,y,z+1.07,.42,.42,.45,skin);
   meshBox(c,x,y,z+1.45,.44,.44,.10,hairs[(h>>>7)%6]);
  }
 }
 for(const x of [20.7,40,60,79.3])meshBox(c,x,-3.3,0,.24,.25,6.1,'#535651');
 // Two roof slopes, open front.
 const roofZ=6.0;
 poly(c,[[19,-11,roofZ],[81,-11,roofZ],[81,-7,roofZ+1.7],[19,-7,roofZ+1.7]].map(v=>project(...v)),'#78483a');
 poly(c,[[19,-7,roofZ+1.7],[81,-7,roofZ+1.7],[81,-2.5,roofZ],[19,-2.5,roofZ]].map(v=>project(...v)),'#a05a44');
 for(let x=19;x<=81;x+=1.2)line(c,[x,-7,roofZ+1.72],[x,-2.5,roofZ+.02],'#854635',.8);
 for(let i=0;i<12;i++)meshBox(c,7+i*7.8,1,0,7.65,.24,.7,['#e2d9bf','#b86d3e','#496b83','#72956d','#a9a36b'][i%5]);
 for(const [x,dir] of [[4,-1],[96,1]]){
  const lo=32-m.goalY,hi=32+m.goalY,back=x+dir*2.15,ht=2.1;
  for(let j=0;j<=12;j++){const y=lo+(hi-lo)*j/12;line(c,[back,y,0],[back,y,ht*.84],'#c4cbb8',.8);line(c,[back,y,ht*.84],[x,y,ht],'#d3d7c8',.8);}
  for(let j=0;j<=5;j++){const z=ht*.84*j/5;line(c,[back,lo,z],[back,hi,z],'#c4cbb8',.8);}
  for(const y of [lo,hi]){line(c,[x,y,0],[x,y,ht],'#fff9e7',2.4);line(c,[x,y,ht],[back,y,ht*.84],'#e9e9d8',1.5);line(c,[back,y,0],[back,y,ht*.84],'#e9e9d8',1.4);}
  line(c,[x,lo,ht],[x,hi,ht],'#fff9e7',2.4);line(c,[back,lo,ht*.84],[back,hi,ht*.84],'#e9e9d8',1.3);
 }
 // Technical areas, dugouts and seats.
 for(const x of [29,71]){
  for(let i=0;i<12;i++){
   const a=x-9+i*1.5;p([a,62],[a+.8,62]);
  }
  for(const side of [-1,1])for(let y=62;y<67;y+=1.5)p([x+side*9,y],[x+side*9,y+.8]);
  meshBox(c,x,69,0,15,2.4,.4,'#9b9d91');
  for(let j=0;j<8;j++)meshBox(c,x-6.3+j*1.8,68.3,.4,1.4,.65,.55,'#727f83');
  for(const a of [-7,7])meshBox(c,x+a,69,.4,.22,.22,2.3,'#d1d1c0');
  meshBox(c,x,69,2.7,15.2,2.8,.24,'#d4d0b9');
 }
 // Trees and cars outside the perimeter. Their geometry is baked once.
 for(const [x,y,i] of [[-5,-3,1],[105,-5,2],[-7,26,3],[107,31,4],[-6,61,5],[106,58,6]]){
  meshBox(c,x,y,0,.6,.6,3.1,'#71543b');
  meshBox(c,x,y,2,3.1,3.3,2.8,'#42633b');meshBox(c,x+.35,y-.4,3.7,2.4,2.5,1.6,'#547745');
 }
 for(const [x,y,col] of [[-14,4,'#b34c37'],[115,17,'#557e9c'],[115,48,'#d7d2bd'],[-14,58,'#b9a15f']]){
  meshBox(c,x,y,.3,2.5,4.4,.9,col);meshBox(c,x,y-.3,1.2,2.1,2.3,.65,'#52656b');
  for(const a of [-1.25,1.25])for(const b of [-1.4,1.4])meshBox(c,x+a,y+b,.1,.4,.65,.65,'#292c2c');
 }
}
function create(canvas,m){
 const c=canvas.getContext('2d',{alpha:false});if(!c)return null;
 canvas.width=W;canvas.height=H;
 const background=document.createElement('canvas');background.width=W;background.height=H;
 const bc=background.getContext('2d',{alpha:false});if(!bc)return null;
 scene(bc,m);
 let old=[],lastT=null,lastSegment=null,hit=[];
 if(canvas.addEventListener)canvas.addEventListener('click',ev=>{
  const r=canvas.getBoundingClientRect(),x=(ev.clientX-r.left)*W/r.width,y=(ev.clientY-r.top)*H/r.height;
  const best=hit.map(q=>({...q,d:Math.hypot(x-q.x,y-q.y)})).sort((a,b)=>a.d-b.d)[0];
  if(best&&best.d<24)canvas.dispatchEvent(new CustomEvent('voxel-select',{detail:best.j}));
 });
 function shadow(x,y,h=1){poly(c,[[x-.35,y-.25],[x+.5,y-.25],[x+1.8*h,y+.9*h],[x+1.05*h,y+1.08*h]].map(v=>project(...v)), '#152d2160');}
 function player(p,j,pt,t,segment,eff,dt,owner){
  const [x,y]=pt,h=hash(p.id??p.name??j),skin=skins[h%6],hair=hairs[(h>>>6)%6],kit=p.uniform?.colors||['#376eb2','#25486f','#e9e6d9','#d2d3d1'];
  const was=old[j],dx=eff?.velocity?.[j]?.[0]??(was&&dt>0?(x-was.x)/dt:0),dy=eff?.velocity?.[j]?.[1]??(was&&dt>0?(y-was.y)/dt:0);
  const move=Math.hypot(dx,dy),pose=eff?.poses?.get(j),kind=pose?.kind,age=pose?.age??0;
  let yaw=was?.yaw??(p.side?Math.PI/2:-Math.PI/2);
  if(pose?.dx)yaw=pose.dx>0?-Math.PI/2:Math.PI/2;
  else if(move>.075){const target=Math.atan2(-dx,dy);let delta=Math.atan2(Math.sin(target-yaw),Math.cos(target-yaw));yaw+=delta*.44;}
  let gait=was?.gait??(j*.9);if(dt>0)gait+=Math.min(.9,move*dt*2.8);
  old[j]={x,y,yaw,gait};
  const action=!eff?.reduced&&age>=0&&age<1.6,shoot=action&&['shot','penalty','cross','corner','freeKick','loft','clear','cutback','throw','keeperThrow'].includes(kind),fall=action&&['slide','fall','save','claim'].includes(kind)&&eff?.hands!==j,jump=action&&kind==='header';
  const motion=eff?.reduced?0:Math.min(1,move*.8),stride=Math.sin(gait)*.24*motion;
  const kick=shoot?Math.sin(Math.PI*clamp(age/1.6,0,1))*.6:0;
  const rise=jump?Math.sin(Math.PI*age/1.6)*.6:0;
  const tilt=fall?Math.sin(Math.PI*clamp(age/1.6,0,1))*1.18:0;
  const z=rise+(fall?.18:0),scale=.93+((h>>>12)%5)*.035;
  const box=(a,b,zz,w,d,hh,col)=>actorBox(c,x,y,yaw,tilt,a*scale,b*scale,(zz+z)*scale,w*scale,d*scale,hh*scale,col);
  const selected=Number(canvas.dataset.selected??-1)===j;
  if(selected||j===owner){const q=project(x,y);c.beginPath();c.ellipse(q[0],q[1]+1,8,3.7,0,0,Math.PI*2);c.strokeStyle=selected?'#fff09a':'#d8e6ab';c.lineWidth=1.35;c.stroke();}
  for(const side of [-1,1]){
   const b=side*stride+(side===1?kick:0),lift=Math.max(0,side*Math.sin(gait))*.10*motion;
   box(side*.23,b,.05+lift,.31,.52,.16,'#282c30');
   box(side*.23,b,.21+lift,.28,.31,.28,kit[3]);
   box(side*.23,b*.48,.49,.30,.34,.25,skin);
   box(side*.23,b*.22,.70,.34,.39,.29,kit[2]);
  }
  box(0,0,.96,.80,.52,.74,kit[0]);
  box(0,.27,1.40,.53,.035,.16,kit[1]);
  for(const side of [-1,1]){
   const arm=-side*stride*.7,gloves=p.slot==='GR',holding=eff?.hands===j;
   box(side*.49,arm,.99,.22,.30,.56,kit[0]);
   box(side*.50,holding?.32:arm,holding?1.18:.82,.22,.25,.23,gloves?'#eeeeeb':skin);
  }
  box(0,0,1.70,.69,.66,.68,skin);
  // Hair silhouette varies by stable player identity, never by animation frame.
  const style=(h>>>16)%8;
  if(style!==1){
   box(0,-.02,2.22,.72,.69,style===2?.12:style===5?.27:.22,hair);
   box(0,-.32,1.91,.70,.12,style===6?.47:.36,hair);
   if(style===3)box(-.13,-.04,2.43,.43,.50,.18,hair);
   if(style===4)box(0,-.03,2.42,.22,.67,.26,hair);
   if(style===5)box(0,-.02,2.43,.68,.63,.18,hair);
   if(style===6)box(0,-.37,1.63,.65,.17,.46,hair);
   if(style===7)box(0,-.45,1.85,.22,.28,.55,hair);
  }
  box(-.16,.335,2.03,.095,.026,.095,'#342b26');box(.16,.335,2.03,.095,.026,.095,'#342b26');
  if((h>>>21)%5===0)box(0,.338,1.78,.42,.05,.12,hair);
  const q=project(x,y,1.35);hit.push({x:q[0],y:q[1],j});
 }
 return function(players,spots,ball,ballZ,t,segment,hands=-1,eff=null,owner=-1){
  c.drawImage(background,0,0);hit=[];
  if(lastSegment!==segment){old=[];lastT=null;lastSegment=segment;}
  const dt=lastT===null?0:clamp(t-lastT,0,.25);lastT=t;
  const items=players.map((p,j)=>({p,j,pt:spots[j]})).filter(q=>!q.p.dismissed&&q.pt?.every(Number.isFinite));
  for(const q of items)shadow(...q.pt);
  const held=hands>=0&&spots[hands],point=held?spots[hands]:ball,z=held?1.35:.19+Math.max(0,ballZ-2)*.22;
  const bx=point[0],by=point[1];
  if(!held)shadow(bx,by,.22);
  function football(){const p=project(bx,by,z),r=clamp(1450/p[2]*.21,1.6,4.6);c.beginPath();c.arc(p[0],p[1],r,0,Math.PI*2);c.fillStyle='#f6f1dc';c.fill();c.strokeStyle='#33362f';c.lineWidth=.6;c.stroke();c.fillStyle='#3c4038';c.fillRect(p[0]-r*.45,p[1]-r*.25,r*.65,r*.65);}
  items.sort((a,b)=>a.pt[1]-b.pt[1]);let drawn=false;
  for(const q of items){if(!held&&!drawn&&q.pt[1]>by){football();drawn=true;}player(q.p,q.j,q.pt,t,segment,eff,dt,owner);}
  if(!drawn)football();
 };
}
return {create,project};
});
''')
edit('index.html','<script defer src="match.js"></script>','<script defer src="match-voxel.js"></script><script defer src="match.js"></script>')
edit('match.js','const drawScene=camera(canvas,m);','const drawScene=globalThis.VoxelMatch?.create(canvas,m)||camera(canvas,m);')
edit('match.js',"['wide','Geral','Vista geral em 2,5D']","['wide','Voxel 3D','Campo completo em voxel 3D']")
edit('match.js','let mode=available[0][0];',"let mode=available.some(([v])=>v==='wide')?'wide':available[0][0];")
p=root/'match.js';s=p.read_text().replace('banco-camera-v2','banco-camera-v42').replace("wide:' · 2,5D'","wide:' · VOXEL 3D'")
s=s.replace('frameTime*.19,0,effects.hands);','frameTime*.19,0,effects.hands,effects,ownerId);')
p.write_text(s)
edit('match.js'," const log=element('ol','tv-goals',frame);",''' const roster=element('section','voxel-roster',frame);
 const teamLists=[0,1].map(side=>{
  const section=element('div','voxel-team',roster);element('h3','',section,teams[side].name);
  return element('div','voxel-team-list',section);
 });
 const selectionPanel=element('div','voxel-selected',roster);
 const slotNames={GR:'Guarda-redes',DEF:'Defesa',MED:'Médio',AVA:'Avançado'};
 let selectedPlayer=-1,rosterSignature='';
 function selectVoxel(j){selectedPlayer=j;canvas.dataset.selected=String(j);refreshRoster(true);}
 canvas.addEventListener('voxel-select',e=>selectVoxel(e.detail));
 function refreshRoster(force=false){
  const signature=players.map(p=>p.id+':'+p.name+':'+!!p.dismissed).join('|');
  if(!force&&signature===rosterSignature)return;
  rosterSignature=signature;
  for(const [side,list] of teamLists.entries()){
   list.replaceChildren();
   players.forEach((p,j)=>{if(p.side!==side)return;
    const b=element('button','voxel-player',list);b.type='button';
    b.setAttribute('aria-pressed',String(j===selectedPlayer));b.disabled=!!p.dismissed;
    const n=element('span','voxel-num',b,p.num);n.style.background=p.uniform.color;n.style.color=p.uniform.text;
    element('span','voxel-name',b,p.name);element('small','',b,p.slot);
    b.onclick=()=>selectVoxel(j);
   });
  }
  selectionPanel.replaceChildren();
  const p=players[selectedPlayer];
  element('h3','',selectionPanel,'Jogador selecionado');
  if(p){element('strong','',selectionPanel,p.name);element('span','',selectionPanel,teams[p.side].name+' · '+(slotNames[p.slot]||p.slot));}
  else element('span','',selectionPanel,'Seleciona um jogador no campo ou no plantel.');
 }
 refreshRoster();
 const log=element('ol','tv-goals',frame);''')
edit('match.js','  const effects=liveEffects(tick);','  refreshRoster();\n  const effects=liveEffects(tick);')
p=root/'style.css'
p.write_text(p.read_text()+'''
/* v4.2 — compact full-pitch simulator */
#match-dialog{width:min(1440px,calc(100% - 20px))}
.tv{max-width:1400px}
.tv-stage>.tv-view:not(.tv-pixel){aspect-ratio:16/9;max-height:70vh;background:#53624f;object-fit:contain;cursor:crosshair}
.tv-board{padding:7px 12px}.tv-score{font-size:clamp(1.5rem,4vw,2.1rem)}
.voxel-roster{display:grid;grid-template-columns:1fr minmax(160px,.66fr) 1fr;gap:8px;margin-top:12px}
.voxel-team,.voxel-selected{min-width:0;background:#1b2929;border:1px solid #465653;border-radius:6px;padding:8px}
.voxel-team:first-child{grid-column:1;grid-row:1}.voxel-team:nth-child(2){grid-column:3;grid-row:1}.voxel-selected{grid-column:2;grid-row:1;display:grid;align-content:start;gap:8px;font-size:.8rem}
.voxel-roster h3{margin:0 0 6px;font-size:.8rem;color:#dce7d3}
.voxel-team-list{display:grid;gap:2px;max-height:240px;overflow:auto}
.voxel-player{display:grid;grid-template-columns:24px minmax(0,1fr) 30px;align-items:center;gap:5px;width:100%;text-align:left;background:#253736;color:#e3e9de;border:1px solid #ffffff0b;border-radius:3px;padding:3px;font-size:.75rem}
.voxel-player[aria-pressed=true]{background:#e4d78d;color:#292d24}.voxel-player:disabled{opacity:.5}
.voxel-num{font-size:.72rem;text-align:center;padding:2px;border-radius:3px;font-weight:bold}
.voxel-name{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.voxel-player small{text-align:right;font-size:.65rem}
@media(max-width:640px){.voxel-roster{grid-template-columns:1fr 1fr}.voxel-team:first-child{grid-column:1;grid-row:1}.voxel-team:nth-child(2){grid-column:2;grid-row:1}.voxel-selected{grid-column:1/-1;grid-row:2}.tv-stage>.tv-view:not(.tv-pixel){max-height:55vh}.voxel-team-list{max-height:180px}}
''')
edit('sw.js',"'match.js','reference-sprites.js'","'match.js','match-voxel.js','reference-sprites.js'")
edit('sw.js','banco-jogo-v41','banco-jogo-v42')
for js in root.glob('*.js'):
 subprocess.run(['node','--check',str(js)],check=True)
# Execute renderer with a strict finite-coordinate Canvas mock; exercise moves, poses and selection.
subprocess.run(['node','-e',"""const assert=require('node:assert/strict');
const V=require('./public/match-voxel.js');
let count=0;const check=(...a)=>{assert(a.every(Number.isFinite));count++};
const ctx={beginPath(){},closePath(){},moveTo:check,lineTo:check,fill(){},stroke(){},fillRect:check,arc:check,ellipse:check,drawImage(){}};
const canvas={dataset:{},getContext:()=>ctx,addEventListener(){}};
global.document={createElement:()=>({...canvas,dataset:{}})};
const draw=V.create(canvas,{boxX:14,boxY:13,smallX:5,smallY:7,goalY:4,spot:10,rx:8,ry:8});
const players=Array.from({length:22},(_,j)=>({id:j,name:'P'+j,side:j>=11?1:0,slot:j%11===0?'GR':'MED',uniform:{colors:['#ac3434','#733030','#eeeeee','#aaaaaa']}}));
const pts=players.map((_,j)=>[10+j%11*8,15+Math.floor(j/11)*25]);
for(let i=0;i<4;i++)draw(players,pts.map(([x,y])=>[x+i*.1,y]),[50,32],2+i,i*.1,0,i===3?0:-1,{poses:new Map([[2,{kind:'shot',age:i*.3,dx:1}],[0,{kind:'save',age:i*.3}]]),hands:i===3?0:-1,velocity:players.map(()=>[.5,.1])},2);
assert(count>1000);assert(canvas.width===1280&&canvas.height===720);console.log('Voxel render smoke test: OK',count);"""],check=True)
print('v4.2: voxel renderer and roster, offline assets, syntax and rendering smoke test OK')


# v4.3: voxel-only presentation, versioned decision and contact model
edit('engine.js','const cfg={version:7','const cfg={version:8')
edit('pitch.js','const modern=cfg.version>=7,','const improved=cfg.version>=8,modern=cfg.version>=7,')
# Keep a single visible camera. The hidden SVG nodes are still used by legacy replay bookkeeping.
p=root/'match.js';s=p.read_text()
a=s.index(" const choices=element('div','tv-cameras',bar);")
b=s.index("\n const liveLine=",a)
s=s[:a]+""" const mode='wide';
 pitch.toggleAttribute('hidden',true);canvas.hidden=false;pixels.hidden=true;
 kicker.textContent=(replay?'REPETIÇÃO':live?'EM CAMPO':'DIA DE JOGO')+' · VOXEL';
"""+s[b:]
s=s.replace('const drawPixel=pixelCamera(pixels,m);','const drawPixel=null;')
s=s.replace("const drawScene=globalThis.VoxelMatch?.create(canvas,m)||camera(canvas,m);","const drawScene=globalThis.VoxelMatch?.create(canvas,m);if(!drawScene)throw new Error('Motor voxel indisponível');")
a=s.index("  if((mode==='pixel'||mode==='pixelWide')){",s.index('const effects=liveEffects(tick);')) if "  if((mode==='pixel'||mode==='pixelWide')){" in s[s.index('const effects=liveEffects(tick);'):] else s.index("  if(mode==='pixel'){",s.index('const effects=liveEffects(tick);'))
b=s.index('\n }\n function draw()',a)
s=s[:a]+"""  const prev=Math.max(0,tick-1),len=next-prev||1,prior=prev*stride;
  effects.velocity=players.map((_,j)=>{
   const k=j*3;return [(data[following+k]-data[prior+k])/(2.5*len),(data[following+k+1]-data[prior+k+1])/(4*len)];
  });
  drawScene(players,pts,point,2+height*4,frameTime*.19,inHalf?1:0,effects.hands,effects,ownerId);"""+s[b:]
# Faster open play, preserve readable shot/save animations, ignore hidden keeper countdown.
s=s.replace("const active=moments[tick]?.find(q=>tag[q.kind])||moments[tick+1]?.find(q=>tag[q.kind]?.[2]>=5);","const active=moments[tick]?.find(q=>tag[q.kind]&&q.kind!=='keeperCount')||moments[tick+1]?.find(q=>tag[q.kind]?.[2]>=5&&q.kind!=='keeperCount');")
a=s.index("  const focusTempo=");b=s.index("\n",s.index("const tempo=",a))
s=s[:a]+"""  const tempo=speed===1?(active?Math.min(normal,Math.max(4.5,tag[active.kind][1]*1.35)):Math.min(normal,phase===1?17:13.5)):active?Math.min(normal,tag[active.kind][1]*(speed>=4?.74:1)):normal;"""+s[b:]
p.write_text(s)
# Better off-ball shape: distinct support lanes, width, cover behind ball and realistic offside runs.
edit('pitch.js',"return choices.slice(0,C[i].tactic==='pressao'&&possession!==i?2:1).map(z=>z.p.j);",'''return choices.slice(0,C[i].tactic==='pressao'&&possession!==i?2:1).map(z=>z.p.j);''')
edit('pitch.js','    const rank=pressing[p.i].indexOf(p.j);','''    if(improved&&owner&&p!==owner&&!kick){
     const ox=norm(p.i,owner.x),lane=(p.ay-32),side=lane===0?(p.j%2?1:-1):Math.sign(lane);
     const line=limitOffside(p.i);
     if(own){
      if(p.row===3){
       const depth=mode==='direto'||mode==='contra'?15:9;
       const ahead=Math.min(line-1.6,Math.max(norm(p.i,x),ox+depth+(p.j%3)*1.6));
       x=norm(p.i,clamp(ahead,10,92));
       y=clamp(p.ay*.75+owner.y*.25+side*(Math.abs(lane)>12?3:0),7,57);
      }else if(p.row===2){
       const behind=mode==='posse'?-4:3;
       x=norm(p.i,clamp(ox+behind+(p.j%3-1)*5,12,Math.min(83,line-1.6)));
       y=clamp(owner.y*.35+p.ay*.65+side*3,7,57);
      }else if(p.row===1){
       x=norm(p.i,clamp(Math.min(norm(p.i,x),ox-12),8,70));
      }
      // A nearby support player opens a passing angle rather than running onto the carrier.
      if(D(x-owner.x,y-owner.y)<7){y=clamp(owner.y+side*9,6,58);x=clamp(owner.x-d*(p.row===3?-5:5),5,95);}
     }else{
      // Non-pressing players screen the route to goal rather than chase as a pack.
      if(p.row===1||p.row===2){x=norm(p.i,clamp(Math.min(norm(p.i,x),bx-(p.row===1?5:1)),7,86));}
     }
    }
    const rank=pressing[p.i].indexOf(p.j);''')
edit('pitch.js','    if(receiver===p.j){x=flight.tx;y=flight.ty}','''    if(receiver===p.j){x=flight.tx;y=flight.ty;
     if(improved&&physical&&flight.height<.5){
      const vx=ball.vx,vy=ball.vy,remaining=D(flight.tx-ball.x,flight.ty-ball.y);
      if(remaining>3){const look=clamp(remaining/(D(vx,vy)||1),.3,1.3);x=clamp(flight.tx-vx*look*.25,5,95);y=clamp(flight.ty-vy*look*.25,5,59);}
     }
    }''')
# Forward passing decisions use legal, open alternatives. Hard offside rejection only for new games.
edit('pitch.js','   const v=passScore(p,q,tx,ty,opps,line,mode);','''   if(improved&&!forced&&line<100&&norm(p.i,q.x)>line+1.15)continue;
   const v=passScore(p,q,tx,ty,opps,line,mode);
   if(improved){
    const forward=(tx-p.x)*side,space=v.openness,pressure=nearest(opps,p)[1];
    const creative=personality(p)[3]/99,retain=personality(p)[5]/99;
    v.value+=Math.min(10,space)*.55+Math.min(5,v.path)*.65;
    v.value-=v.path<1.6?(1.6-v.path)*(4+retain*2):0;
    if(pressure<3.5&&v.d<18)v.value+=3.5;
    if(mode==='direto'||mode==='contra')v.value+=forward*.14*creative;
    if(mode==='posse')v.value-=Math.max(0,v.d-22)*.16;
   }''')
edit('pitch.js','   if(modern&&p.row>0&&held>=2&&(held%3===0||held>=15)&&range<30&&angle<21){','   if(modern&&p.row>0&&held>=(improved?1:2)&&(improved||held%3===0||held>=15)&&range<30&&angle<21){')
edit('pitch.js','    if(r()<chance){shoot(p);write();continue;}','''    const openGoal=improved&&range<12&&angle<8&&lane>1.15&&gap>1.4;
    const adjusted=improved?(openGoal?Math.max(.88,chance):chance*(lane<.9?.32:range>19?.48:.76)):chance;
    if(r()<adjusted){shoot(p);write();continue;}''')
edit('pitch.js','   const decision=held>=5&&(held%5===0||held>=22);','   const decision=improved?held>=2&&(held%2===0||held>=9):held>=5&&(held%5===0||held>=22);')
edit('pitch.js','else if(decision&&(gap<7||held>=15||r()<.38))','else if(decision&&(gap<7||held>=(improved?8:15)||r()<.38))')
# Body collisions use a tighter metric radius, three solver passes and damp inward velocity.
edit('pitch.js','   for(let a=0;a<ps.length;a++)for(let b=a+1;b<ps.length;b++){','   for(let iter=0;iter<(improved?3:1);iter++)for(let a=0;a<ps.length;a++)for(let b=a+1;b<ps.length;b++){')
edit('pitch.js','    if(Math.abs(dx)>=1.10||Math.abs(dy)>=1.10)continue;','    const body=improved?.94:1.10;\n    if(Math.abs(dx)>=body||Math.abs(dy)>=body)continue;')
edit('pitch.js','    if(gap>=1.10)continue;','    if(gap>=body)continue;')
edit('pitch.js','move=(1.10-gap)*.51','move=(body-gap)*.51')
edit('pitch.js','const d=-closing*.43','const d=-closing*(improved?.50:.43)')
# Challenge radius measured relative to actual ball, not the carrier alone.
edit('pitch.js','  if(held<3||held%3!==0||p.row===0||gap>(cfg.version>=2?2.36:1.92))return false;','''  if(held<3||held%3!==0||p.row===0||gap>(improved?1.95:cfg.version>=2?2.36:1.92))return false;
  if(improved&&dist(p,ball)>1.65)return false;''')
edit('pitch.js','  if(!slide&&gap>1.92)return false;','  if(!slide&&gap>(improved?1.38:1.92))return false;')
# Swept ball hitbox: first intersection with a physical contact radius, with altitude gating.
# No dependence on end-of-tick proximity alone.
p=root/'pitch.js';s=p.read_text()
a=s.index('   const v=step>.05?clamp(');b=s.index('\n  }\n  if(found)',a)
old=s[a:b]
new="""   if(improved){
    const dot=(p.x-ax)*ball.vx+(p.y-ay)*ball.vy;
    const closest=step>.001?clamp(dot/(step*step),0,edge.k):0;
    const nearX=ax+ball.vx*closest,nearY=ay+ball.vy*closest;
    const keeper=p.row===0&&inside(p.i,nearX,nearY);
    const reach=keeper?(flight?.shot?clamp(1.05+(p.reflex-60)*.015,.82,1.70):clamp(1.02+(p.handling-60)*.012,.78,1.48)):flight?.to===p.j?clamp(.88+(p.touch-60)*.009,.72,1.27):flight?.shot?.67:.78;
    const radius=reach+BALL_R*Math.min(X,Y);
    const maxHeight=keeper?clamp(2.42+(p.reflex-60)*.014,2.1,2.95):flight?.pass?clamp(1.85+(p.aerial-60)*.012,1.50,2.30):1.42;
    const c=(p.x-ax)**2+(p.y-ay)**2-radius*radius;
    const disc=dot*dot-step*step*c;
    if(step>.001&&disc<0||step<=.001&&c>0)continue;
    const enter=step>.001?Math.max(0,(dot-Math.sqrt(Math.max(0,disc)))/(step*step)):0;
    const leave=step>.001?Math.min(edge.k,(dot+Math.sqrt(Math.max(0,disc)))/(step*step)):0;
    if(enter>leave||enter>edge.k)continue;
    let contact=null;
    for(let n=0;n<=8;n++){
     const v=enter+(leave-enter)*n/8,z=zAt(v);
     if(z<=maxHeight&&(!keeper||inside(p.i,ax+ball.vx*v,ay+ball.vy*v))){contact=v;break;}
    }
    if(contact===null)continue;
    const gap=D(p.x-ax-ball.vx*contact,p.y-ay-ball.vy*contact);
    if(contact<first-1e-8||Math.abs(contact-first)<1e-8&&gap<bestGap){found=p;first=contact;bestGap=gap;}
   }else{
"""+old+"""
   }"""
s=s[:a]+new+s[b:];p.write_text(s)
# High-speed imperfect first touches and blocks keep some momentum rather than snapping onto a player.
edit('pitch.js','   const airFinish=flight?.pass&&from.i===p.i','''   if(improved&&!legalArea&&flight&&!flight.shot&&receiveHeight<1.5&&step>6.8){
    const control=clamp(.90+(p.touch-65)*.004-Math.max(0,step-8)*.026,.55,.98);
    if(r()>control){
     touchBy=p;flight=null;skipTouchUntil=tick+1;mustTouch=null;offsideWave=null;previous=null;
     ball.vx=ball.vx*.27+(p.vx||0)*.20;ball.vy=ball.vy*.27+roll(.65);ball.z=Math.min(.35,receiveHeight*.35);ball.vz=.22;
     cue('block',p,{span:2.2});return;
    }
   }
   const airFinish=flight?.pass&&from.i===p.i''')
# Energy loss depends on impact velocity.
edit('pitch.js','     const bounced=Math.abs(ball.vz-G)*.29;','''     const impact=improved?Math.sqrt(Math.max(0,ball.vz*ball.vz+2*G*Math.max(0,airborneStartZ))):Math.abs(ball.vz-G);
     const bounced=impact*(improved?.36:.29);''')
edit('pitch.js','  const airborne=physical&&(ball.z>.001||ball.vz>.001);','  const airborneStartZ=ball.z,airborne=physical&&(ball.z>.001||ball.vz>.001);')
edit('pitch.js','     ball.vx*=.78;ball.vy*=.78;','     ball.vx*=improved?.82:.78;ball.vy*=improved?.82:.78;')
edit('pitch.js','const factor=step<.24?0:flight?.pass&&flight.moved<flight.length+1?.91:.84;','const factor=improved?(step<.13?0:flight?.pass&&flight.moved<flight.length+1?.94:.89):step<.24?0:flight?.pass&&flight.moved<flight.length+1?.91:.84;')
# Continuous roll to a stop on out-of-play trajectories, then a short explicit dead-ball reset.
edit('pitch.js',"    restart('throw',side,clamp(ball.x,5,95),physical?clamp(ball.y,4,60):ball.y,5);",'''    const exit={...ball};
    restart('throw',side,clamp(ball.x,5,95),physical?clamp(ball.y,4,60):ball.y,improved?7:5);
    if(improved){kick.retrieval={...exit,start:tick};ball.x=exit.x;ball.y=exit.y;ball.z=exit.z;}''')
edit('pitch.js',"    restart('goalKick',defend,gx(attack)-dir(attack)*(laws?GOAL_AREA_X:5),ball.y>32?35:29,6);",'''    const exit={...ball};
    restart('goalKick',defend,gx(attack)-dir(attack)*(laws?GOAL_AREA_X:5),ball.y>32?35:29,improved?12:6);
    if(improved){kick.retrieval={...exit,start:tick};ball.x=exit.x;ball.y=exit.y;ball.z=exit.z;}''')
edit('pitch.js','const ox=clamp(a.x+side*Math.min(1.6,Math.abs(a.vx)*.6),1,99);','const ox=clamp(a.x+(improved?Math.sign(a.vx):side)*Math.min(1.6,Math.abs(a.vx)*.6),1,99);')
edit('pitch.js','const t=clamp((age-3)/7,0,1),u=t*t*(3-2*t);','const t=clamp((age-3)/(improved?Math.max(1,run.at-a.start-4):7),0,1),u=t*t*(3-2*t);')
# Renderer reads exact height and velocity from simulation, and corrects half-time facing resets.
edit('match-voxel.js','z=held?1.35:.19+Math.max(0,ballZ-2)*.22;','z=held?1.35:.11+Math.max(0,ballZ-2)*.25;')
edit('sw.js','banco-jogo-v42','banco-jogo-v43')
# Reproducibility and bounds: recorded and non-recorded runs must match for the new version.
for js in root.glob('*.js'):
 subprocess.run(['node','--check',str(js)],check=True)
subprocess.run(['node','-e',"""const assert=require('node:assert/strict');
const P=require('./public/pitch.js'),E=require('./public/engine.js');
const s=E.fresh(312);E.choose(s,'pt1');const f=E.next(s);
const template=[f.home,f.away].map(id=>{const t=E.team(s,id);const xi=E.lineup(t);return {id,name:t.name,tactic:'equilibrada',xi,bench:t.roster.filter(p=>!xi.some(x=>x.id===p.id)).map(p=>({...p,slot:p.pos}))}});
let shots=0,goals=0,passes=0,complete=0;
for(let seed=1;seed<=20;seed++){
 const cfg={version:8,seed:seed*14173,sides:structuredClone(template)};
 if(seed%4===0)cfg.sides[0].tactic='posse';if(seed%4===1)cfg.sides[0].tactic='direto';
 const a=P.simulate(cfg,true),b=P.simulate(cfg);
 assert.deepEqual(a.score,b.score);assert.deepEqual(a.stats,b.stats);
 assert.equal(a.data.length,(a.end+1)*a.stride);
 for(const t of a.stats){assert(t.passes>=t.complete);assert(t.shots>=t.on);assert(t.subs<=5);shots+=t.shots;passes+=t.passes;complete+=t.complete;}
 assert.equal(a.stats[0].poss+a.stats[1].poss,100);
 for(let i=0;i<=a.end;i++){const k=i*a.stride;assert(a.data[k+66]<=250);assert(a.data[k+67]<=252);assert(a.data[k+68]<=240);}
 goals+=a.score[0]+a.score[1];
}
console.log('v4.3 20 deterministic games: goals/match',goals/20,'shots/match',shots/20,'pass completion',complete/Math.max(1,passes));"""],check=True)


# v4.4: action-driven animation, controlled keeper excursions and continuous motion
edit('engine.js','const cfg={version:8','const cfg={version:9')
edit('pitch.js','const improved=cfg.version>=8,','const motion=cfg.version>=9,improved=cfg.version>=8,')
# Keepers occupy the angle, advance when appropriate, and commit only if first to the ball.
edit('pitch.js','   if(p.row===0){\n    const toward=', '''   if(p.row===0&&motion){
    const threat=owner&&owner.i!==p.i;
    const goalDist=bx-4, lateral=Math.abs(ball.y-32);
    const depth=own?clamp(7.5+goalDist*.035,7.5,10.5):clamp(5.5+goalDist*.10,5.8,9.3);
    x=norm(p.i,depth);
    y=clamp(32+(ball.y-32)*clamp((depth-4)/Math.max(3,goalDist),.12,.52),27.3,36.7);
    const shot=flight?.shot&&flight.from.i!==p.i;
    const [closestOpponent,oppDist]=nearest(live(1-p.i),ball);
    const [mate,mateDist]=nearest(live(p.i).filter(q=>q.row>0),ball);
    const reach=dist(p,ball);
    if(shot){
     const dt=(x-ball.x)/(ball.vx||.001);
     if(dt>=0&&dt<3.2&&tick-flight.started>= (p.reflex>=78?0:1)){
      y=clamp(ball.y+ball.vy*dt,27.5,36.5);
     }
    }else if(!kick&&!owner&&inside(p.i,ball.x,ball.y)&&!flight?.shot){
     // Compare predicted intercept times, not random pursuit of the ball.
     const look=clamp(reach/Math.max(2,D(ball.vx,ball.vy)+1.4),.15,1.15);
     const tx=clamp(ball.x+ball.vx*look,4.7,95.3),ty=clamp(ball.y+ball.vy*look,5,59);
     const destination=norm(p.i,tx),gDist=D(tx-p.x,ty-p.y);
     const rival=nearest(live(1-p.i),{x:tx,y:ty})[1],cover=nearest(live(p.i).filter(q=>q.row>0),{x:tx,y:ty})[1];
     const claim=destination<17&&Math.abs(ty-32)<12&&inside(p.i,tx,ty)&&ball.z<2.8&&gDist<8.5&&gDist+1.6<rival&&gDist+.7<cover;
     if(claim){x=tx;y=ty;}
    }else if(threat&&goalDist<11&&lateral<9){
     // One-on-one: close the angle, but do not sprint past the attacker.
     const defender=nearest(live(p.i).filter(q=>q.row>0),owner)[1];
     const approach=clamp(bx-1.6,5.5,13.2);
     if(defender>2.7&&reach<6.8&&lateral<7.5&&bx>7){
      x=norm(p.i,approach);y=clamp(ball.y,25,39);
     }else{
      x=norm(p.i,clamp(Math.min(depth+1.2,bx-1.9),5.2,10.2));
     }
    }
   }else if(p.row===0){
    const toward=''')
edit('pitch.js','  const reach=2.05+((ratings?g.reflex:g.defend)-63)*(ratings?.017:.011);','  const reach=motion?clamp(1.05+(g.reflex-60)*.012,.85,1.48):2.05+((ratings?g.reflex:g.defend)-63)*(ratings?.017:.011);')
edit('pitch.js','  if(k>reach||dist(g,p)>reach+.67)return false;','  if(k>reach||dist(g,p)>reach+(motion?.34:.67))return false;\n  if(motion&&held<2&&k>.8)return false;')
edit('pitch.js','    if(laws&&handling?.p===p){x=norm(p.i,clamp(norm(p.i,p.x)+2,6,15));y=clamp(p.y,18,46)}','    if(laws&&handling?.p===p){x=norm(p.i,clamp(norm(p.i,p.x)+(motion?.65:2),6,motion?11.8:15));y=clamp(p.y,motion?24:18,motion?40:46)}')
# Make acceleration, turning and braking observable, without changing replay semantics for prior games.
edit('pitch.js','   const mv=Math.min(speed,targetDist);','''   if(motion&&p.row===0)speed*=owner===p?.65:flight?.shot&&flight.from.i!==p.i?.90:.72;
   const mv=Math.min(speed,motion?targetDist*.78:targetDist);''')
edit('pitch.js','    p.vx+=(goalVx-p.vx)*alpha;p.vy+=(goalVy-p.vy)*alpha;','''    if(motion){
     const changeX=goalVx-p.vx,changeY=goalVy-p.vy;
     const braking=p.vx*goalVx+p.vy*goalVy<.15||targetDist<1.6;
     const limit=clamp(.32+(p.accel-50)*.009,.24,.78)*(braking?1.38:1);
     const delta=D(changeX,changeY)||1,k=Math.min(1,limit/delta);
     p.vx+=changeX*k;p.vy+=changeY*k;
     if(targetDist<.22){p.vx*=.20;p.vy*=.20;}
     const max=mv+.12,actual=D(p.vx,p.vy);
     if(actual>max&&targetDist<1.8){p.vx*=max/actual;p.vy*=max/actual;}
    }else{p.vx+=(goalVx-p.vx)*alpha;p.vy+=(goalVy-p.vy)*alpha;}''')
edit('pitch.js','    const rush=p.row===0&&owner&&owner.i!==p.i&&bx<15&&Math.abs(ball.y-32)<13;','    const rush=p.row===0&&owner&&owner.i!==p.i&&bx<15&&Math.abs(ball.y-32)<13&&(!motion||norm(p.i,p.tx)>norm(p.i,p.x)+.8);')
# All passes, not only special passes, produce a timed kick animation. The new cue is not a new match notice.
edit('pitch.js','  if(show)cue(show,p,{dx:Math.sign(v.tx-p.x)||dir(p.i),span:Math.round(clamp(v.d/9+1.6,3,7))});','''  if(show||motion)cue(show||(kind==='keeperKick'?'keeperKick':'pass'),p,{dx:Math.sign(v.tx-p.x)||dir(p.i),dy:v.ty-p.y,aimX:v.tx-p.x,span:show?Math.round(clamp(v.d/9+1.6,3,7)):1.8});''')
edit('pitch.js',"cue(pen?'penalty':header?'header':'shot',p,{dx:dir(p.i),span:4});","cue(pen?'penalty':header?'header':'shot',p,{dx:dir(p.i),dy:y-ball.y,aimX:gx(p.i)-ball.x,span:4});")
# Preserve contact coordinate for controlled receptions, except initial placement and restart.
edit('pitch.js',' function acquire(p){',' function acquire(p){\n  const received=motion&&!owner&&!kick&&!!flight,contactX=ball.x,contactY=ball.y;')
edit('pitch.js','ball.x=p.x;ball.y=p.y;\n }\n function controlHands','ball.x=received?contactX:p.x;ball.y=received?contactY:p.y;\n }\n function controlHands')
# The ball is pushed ahead of the feet, alternating contacts, not glued to the centre of the model.
edit('pitch.js','    const speed=D(p.vx,p.vy),carrying=p.row===0?.37:.43+speed*.13;','''    const speed=D(p.vx,p.vy),carrying=p.row===0?.37:motion?.48+speed*.24+.13*Math.sin((tick+p.j)*2.1):.43+speed*.13;''')
edit('pitch.js','    const blend=D(ball.x-bx,ball.y-by)>1.65?1:.87;','    const blend=motion?clamp(.50+D(ball.x-bx,ball.y-by)*.19,.55,.95):D(ball.x-bx,ball.y-by)>1.65?1:.87;')
# Bounce at the actual impact time within the tick, then integrate the remaining time.
edit('pitch.js','  const zAt=k=>physical?(airborne?Math.max(0,ball.z+ball.vz*k-G*k*k*.5):0):flight?Math.sin(Math.PI*clamp((flight.moved+k*step)/Math.max(1,flight.length),0,1))*flight.height:0;', '''  const startVz=ball.vz,startZ=ball.z;
  const impactTime=airborne?(startVz+Math.sqrt(Math.max(0,startVz*startVz+2*G*startZ)))/G:Infinity;
  const rebound=Math.max(0,(G*impactTime-startVz)*.37);
  const bouncedVz=rebound>.52?rebound:0;
  const zAt=k=>physical?(airborne?(motion&&k>impactTime?Math.max(0,bouncedVz*(k-impactTime)-G*(k-impactTime)**2*.5):Math.max(0,startZ+startVz*k-G*k*k*.5)):0):flight?Math.sin(Math.PI*clamp((flight.moved+k*step)/Math.max(1,flight.length),0,1))*flight.height:0;''')
edit('pitch.js','   if(airborne){\n    const hit=ball.z<=0&&ball.vz-G<0;','''   if(airborne&&motion){
    if(impactTime<=1){
     const rem=1-impactTime;
     ball.vz=ball.z>0?bouncedVz-G*rem:0;
     ball.vx*=.80;ball.vy*=.80;
    }else{ball.vz=startVz-G;ball.vx*=.985;ball.vy*=.985;}
   }else if(airborne){
    const hit=ball.z<=0&&ball.vz-G<0;''')
edit('pitch.js','const factor=improved?(step<.13?0:flight?.pass&&flight.moved<flight.length+1?.94:.89):','const factor=motion?(step<.10?0:Math.max(0,1-(.10+.035/Math.max(.15,step)))):improved?(step<.13?0:flight?.pass&&flight.moved<flight.length+1?.94:.89):')
# Give parries/blocks a plausible outgoing direction and residual height; retain existing probability branches.
edit('pitch.js','if(r()<.21*parry){touchBy=p;flight=null;skipTouchUntil=tick+3;mustTouch=null;ball.vx=-dir(from.i)*(1.2+r()*2.2);ball.vy=roll(8);return}', '''if(r()<.21*parry){touchBy=p;flight=null;skipTouchUntil=tick+(motion?1:3);mustTouch=null;ball.vx=-dir(from.i)*(1.2+r()*2.2);ball.vy=roll(motion?3.5:8);if(motion){ball.z=Math.max(.12,receiveHeight*.68);ball.vz=.40+r()*.45;}return}''')
edit('pitch.js','if(r()<.68){touchBy=p;flight=null;skipTouchUntil=tick+3;mustTouch=null;ball.vx=dir(from.i)*(2+r()*6);ball.vy=roll(14);return}', '''if(r()<.68){touchBy=p;flight=null;skipTouchUntil=tick+(motion?1:3);mustTouch=null;
      if(motion){
       const nx=ball.x-p.x,ny=ball.y-p.y,n=D(nx,ny)||1,ux=nx/n,uy=ny/n,dot=ball.vx*ux+ball.vy*uy;
       ball.vx=(ball.vx-2*Math.min(0,dot)*ux)*.36;ball.vy=(ball.vy-2*Math.min(0,dot)*uy)*.36+roll(.65);ball.z=Math.max(.08,receiveHeight*.7);ball.vz=.3;
      }else{ball.vx=dir(from.i)*(2+r()*6);ball.vy=roll(14);}return}''')
# Floating-point samples for the visual layer retain accuracy without changing the existing packed data format.
edit('pitch.js',' const data=record?new Uint8Array(STRIDE*(cap+1)):null;',' const data=record?new Uint8Array(STRIDE*(cap+1)):null;\n const precise=record&&motion?new Float32Array(48*(cap+1)):null;let middleZ=-1;')
edit('pitch.js','  ball.x=ax+ball.vx*edge.k;ball.y=ay+ball.vy*edge.k;ball.z=zAt(edge.k);','  if(precise&&!edge.axis)middleZ=zAt(.5);\n  ball.x=ax+ball.vx*edge.k;ball.y=ay+ball.vy*edge.k;ball.z=zAt(edge.k);')
edit('pitch.js','  let n=tick*STRIDE;','''  if(precise){let k=tick*48;for(const p of ps){precise[k++]=p.x;precise[k++]=p.y;}precise[k++]=ball.x;precise[k++]=ball.y;precise[k++]=ball.z;precise[k]=middleZ;middleZ=-1;}
  let n=tick*STRIDE;''')
edit('pitch.js','data:data.subarray(0,(ending+1)*STRIDE),stride:STRIDE','data:data.subarray(0,(ending+1)*STRIDE),...(precise?{precise:precise.subarray(0,(ending+1)*48)}:{}),stride:STRIDE')
edit('match.js','   const pos=[value(k)/2.5,value(k+1)/4];','   const pos=live.precise?[lerp(live.precise[tick*48+j*2],live.precise[next*48+j*2],t),lerp(live.precise[tick*48+j*2+1],live.precise[next*48+j*2+1],t)]:[value(k)/2.5,value(k+1)/4];')
edit('match.js','  const point=inHands?pts[ownerId]:[ballValue(66)/2.5,ballValue(67)/4],height=ballValue(68)/20;','''  const sample=k=>live.precise?lerp(live.precise[tick*48+k],live.precise[(inHands!==nextHands?tick:next)*48+k],t):null;
  const point=inHands?pts[ownerId]:live.precise?[sample(44),sample(45)]:[ballValue(66)/2.5,ballValue(67)/4];
  let height=live.precise?sample(46):ballValue(68)/20;
  if(live.precise&&!inHands&&!nextHands&&next!==tick){
   const mid=live.precise[next*48+47],a=live.precise[tick*48+46],b=live.precise[next*48+46];
   if(mid>=0)height=t<.5?lerp(a,mid,t*2):lerp(mid,b,t*2-1);
  }''')
edit('match.js',"  if((mode==='pixel'||mode==='pixelWide')&&!reduced&&globalThis.ReferencePlayers?.available()){",'  if(!reduced){')
edit('match.js','    const early=globalThis.ReferencePlayers.upcoming(q.kind),age=frameTime-q.tick;',"    const early=['pass','shot','penalty','cross','loft','corner','freeKick','cutback','clear','keeperKick','keeperThrow','header'].includes(q.kind)?.48:0,age=frameTime-q.tick;")
edit('match.js','  effects.velocity=players.map((_,j)=>{','  effects.attackDir=players.map(p=>(p.side===+(tick>=live.half)?1:-1));\n  effects.ballHeight=height;\n  effects.velocity=players.map((_,j)=>{')
edit('match.js','const k=j*3;return [(data[following+k]-data[prior+k])/(2.5*len),(data[following+k+1]-data[prior+k+1])/(4*len)];','const k=j*3;return live.precise?[(live.precise[next*48+j*2]-live.precise[prev*48+j*2])/len,(live.precise[next*48+j*2+1]-live.precise[prev*48+j*2+1])/len]:[(data[following+k]-data[prior+k])/(2.5*len),(data[following+k+1]-data[prior+k+1])/(4*len)];')
# More animation states, proper foot/arm articulation and ball rotation, all inside the existing voxel style.
edit('match-voxel.js','let yaw=was?.yaw??(p.side?Math.PI/2:-Math.PI/2);','let yaw=was?.yaw??((eff?.attackDir?.[j]??(p.side?-1:1))>0?-Math.PI/2:Math.PI/2);')
edit('match-voxel.js','if(pose?.dx)yaw=pose.dx>0?-Math.PI/2:Math.PI/2;','if(pose?.aimX!==undefined||pose?.dy!==undefined){yaw=Math.atan2(-(pose.aimX??pose.dx??1),pose.dy??0);}else if(pose?.dx)yaw=pose.dx>0?-Math.PI/2:Math.PI/2;')
edit('match-voxel.js','let gait=was?.gait??(j*.9);if(dt>0)gait+=Math.min(.9,move*dt*2.8);','let gait=was?.gait??(j*.9);if(dt>0)gait+=Math.min(1.4,move*dt*12.5);')
p=root/'match-voxel.js';s=p.read_text()
a=s.index('  const action=!eff?.reduced');b=s.index('  const selected=Number',a)
s=s[:a]+"""  const action=!eff?.reduced&&age>=-.48&&age<2.3;
  const shoot=action&&['pass','shot','penalty','cross','corner','freeKick','loft','clear','cutback','indirect','keeperKick'].includes(kind);
  const throwing=action&&['throw','throwReady','keeperThrow'].includes(kind),fall=action&&['slide','fall','save','claim'].includes(kind)&&eff?.hands!==j;
  const jump=action&&kind==='header',goal=action&&kind==='goal',block=action&&['tackle','block','intercept','contact'].includes(kind),holding=eff?.hands===j;
  const motion=eff?.reduced?0:clamp(move*1.1,0,1),stride=Math.sin(gait)*.37*motion;
  const swing=shoot?(age<0?-.44*Math.sin(Math.PI*(age+.48)/.96):.78*Math.max(0,1-age/1.1)):0;
  const rise=jump?Math.max(0,Math.sin(Math.PI*(age+.48)/2.3))*.75:goal?Math.abs(Math.sin(age*3.1))*.26:Math.abs(Math.sin(gait))*.08*motion;
  const tilt=fall?Math.sin(Math.PI*clamp(age/2.3,0,1))*1.40:shoot?-.13:motion*.11;
  const z=rise+(fall?.18:0),scale=.93+((h>>>12)%5)*.035;
  const box=(a,b,zz,w,d,hh,col)=>actorBox(c,x,y,yaw,tilt,a*scale,b*scale,(zz+z)*scale,w*scale,d*scale,hh*scale,col);
"""+s[b:]
a=s.index('  for(const side of [-1,1]){\n   const b=side*stride');b=s.index('  box(0,0,1.70',a)
s=s[:a]+"""  for(const side of [-1,1]){
   const b=side*stride+(side===1?swing:0)+(fall&&kind==='slide'?side*.22:0);
   const lift=Math.max(0,side*Math.sin(gait))*.18*motion+(side===1&&shoot?Math.abs(swing)*.24:0);
   box(side*.23,b,.05+lift,.31,.52,.16,'#282c30');
   box(side*.23,b*.86,.21+lift,.28,.31,.28,kit[3]);
   box(side*.23,b*.48,.49+lift*.5,.30,.34,.25,skin);
   box(side*.23,b*.22,.70,.34,.39,.29,kit[2]);
  }
  box(0,0,.96,.80,.52,.74,kit[0]);
  box(0,.27,1.40,.53,.035,.16,kit[1]);
  for(const side of [-1,1]){
   const arm=-side*stride*.95,gloves=p.slot==='GR';
   const raised=goal||throwing||jump;
   const reach=fall||block?.34:holding?.37:raised?.15:arm;
   box(side*(raised?.54:.49),reach,raised?1.42:.99,.22,.30,raised?.62:.56,kit[0]);
   box(side*(raised?.60:holding?.27:.50),raised?.15:reach,raised?2.02:holding?1.25:fall?1.22:.82,.22,.25,.23,gloves?'#eeeeeb':skin);
  }
"""+s[b:];p.write_text(s)
edit('match-voxel.js','z=held?1.35:.11+Math.max(0,ballZ-2)*.25;','z=held?1.35:.11+(eff?.ballHeight??Math.max(0,ballZ-2)*.25);')
edit('match-voxel.js',' const bx=point[0],by=point[1];',' const aim=held?old[hands]?.yaw??0:0;\n  const bx=point[0]-(held?Math.sin(aim)*.46:0),by=point[1]+(held?Math.cos(aim)*.46:0);')
edit('match-voxel.js',"c.fillStyle='#3c4038';c.fillRect(p[0]-r*.45,p[1]-r*.25,r*.65,r*.65);","c.fillStyle='#3c4038';const phase=t*12;for(let i=0;i<3;i++){const a=phase+i*Math.PI*2/3;c.beginPath();c.arc(p[0]+Math.cos(a)*r*.52,p[1]+Math.sin(a)*r*.52,r*.28,0,Math.PI*2);c.fill();}")
edit('sw.js','banco-jogo-v43','banco-jogo-v44')
for js in root.glob('*.js'):
 subprocess.run(['node','--check',str(js)],check=True)
# Test new-engine recording, keeper excursion bounds and pass cues, with a reproducible 16-match sample.
subprocess.run(['node','-e',"""const A=require('node:assert/strict'),P=require('./public/pitch.js'),E=require('./public/engine.js');
const s=E.fresh(312);E.choose(s,'pt1');const f=E.next(s);
const template=[f.home,f.away].map(id=>{const t=E.team(s,id);const xi=E.lineup(t);return {id,name:t.name,tactic:'equilibrada',xi,bench:t.roster.filter(p=>!xi.some(x=>x.id===p.id)).map(p=>({...p,slot:p.pos}))}});
let samples=0,far=0,passes=0,goals=0,shots=0,ordinary=0,peak=0;
for(let seed=1;seed<=16;seed++){
 const cfg={version:9,seed:seed*14173,sides:structuredClone(template)};
 if(seed%4===0)cfg.sides[0].tactic='posse';if(seed%4===1)cfg.sides[0].tactic='direto';
 const a=P.simulate(cfg,true),b=P.simulate(cfg);
 A.deepEqual(a.score,b.score);A.deepEqual(a.stats,b.stats);A.equal(a.precise.length,(a.end+1)*48);
 A.equal(a.stats[0].poss+a.stats[1].poss,100);
 for(let i=0;i<=a.end;i++){const k=i*48,phase=a.data[i*a.stride+70]&3;
  for(let j=0;j<47;j++)A.ok(Number.isFinite(a.precise[k+j]));
  A.ok(a.precise[k+46]>=0&&a.precise[k+46]<=12);
  if(phase===1)continue;
  for(let side=0;side<2;side++){const j=side*11+cfg.sides[side].xi.findIndex(p=>p.slot==='GR'),x=a.precise[k+j*2],d=side===+(i>=a.half)?x:100-x;
   samples++;if(d>19)far++;peak=Math.max(peak,d);
  }
 }
 for(const t of a.stats){A.ok(t.passes>=t.complete);A.ok(t.shots>=t.on);passes+=t.passes;shots+=t.shots;}
 ordinary+=a.cues.filter(q=>q.kind==='pass').length;goals+=a.score[0]+a.score[1];
}
A.ok(ordinary>0);A.ok(far/samples<.025,'keepers out of area too often: '+far/samples);
console.log('v4.4: 16 matches; keeper excursions %',100*far/samples,'maximum depth',peak,'goals/match',goals/16,'shots/match',shots/16,'ordinary pass animations',ordinary,'passes',passes);"""],check=True)



# v4.6: replace failed v4.5 visual experiment with a standalone, entirely 2D renderer.
# Preserve v4.4's tested simulation version and adopt the intended slower x1 setting.
edit('match.js','Math.max(4.5,tag[active.kind][1]*1.35)','Math.max(3.2,tag[active.kind][1]*1.08)')
edit('match.js','phase===1?17:13.5','phase===1?11:8.7')
(root/'match-2d.js').write_text('''/* Banco de Jogo v4.6 — original hand-drawn 2D match renderer.
   Only affine pitch coordinates and screen-space character illustrations.
   Simulation, replay and match clock remain independent of this renderer. */
(function(root,factory){const api=factory();if(typeof module==='object')module.exports=api;else root.Match2D=api;})(globalThis,()=>{
'use strict';
const clamp=(v,a,b)=>Math.max(a,Math.min(b,v));
const lerp=(a,b,t)=>a+(b-a)*t;
const skins=['#f5c69b','#e2a577','#c28758','#a66d46','#805135','#573a2b'];
const hairs=['#322820','#211d1e','#68442d','#b58a4d','#a45432','#665849','#d1d1c9'];
function hash(v){let h=2166136261;for(const x of String(v))h=Math.imul(h^x.charCodeAt(0),16777619)>>>0;return h;}
function color(c,fallback){return typeof c==='string'&&/^#[a-f\d]{6}$/i.test(c)?c:fallback;}
function shade(c,n){return '#'+[1,3,5].map(i=>Math.round(clamp(parseInt(c.slice(i,i+2),16)*n,0,255)).toString(16).padStart(2,'0')).join('');}
function ellipse(c,x,y,rx,ry,col,stroke=null,w=1){c.beginPath();c.ellipse(x,y,Math.max(.05,rx),Math.max(.05,ry),0,0,Math.PI*2);c.fillStyle=col;c.fill();if(stroke){c.lineWidth=w;c.strokeStyle=stroke;c.stroke();}}
function polygon(c,p,col,stroke=null,w=1){c.beginPath();p.forEach((v,i)=>i?c.lineTo(...v):c.moveTo(...v));c.closePath();c.fillStyle=col;c.fill();if(stroke){c.lineWidth=w;c.strokeStyle=stroke;c.stroke();}}
function line(c,a,b,col,w){c.beginPath();c.moveTo(...a);c.lineTo(...b);c.strokeStyle=col;c.lineWidth=w;c.stroke();}
function limb(c,a,b,col,w,edge=true){if(edge)line(c,a,b,shade(col,.66),w+1.25);line(c,a,b,col,w);}
function cameraConfig(w,h,focus=50){
 const k=Math.min(w/63,h/43),depth=k*.87,span=h/depth;
 const cy=span>=104?50:clamp(focus,-2+span/2,102-span/2);
 return {w,h,k,depth,cy,project:(x,y)=>[w/2+(y-32)*k,h/2+(cy-x)*depth]};
}
function field(c,cam,m,grass){
 const {w,h,k,depth,project:P}=cam;
 c.fillStyle='#618d43';c.fillRect(0,0,w,h);
 function rect(x,y,l,b,col){const a=P(x+l,y);c.fillStyle=col;c.fillRect(a[0],a[1],b*k,l*depth);}
 rect(-3,0,106,64,'#4d8737');
 for(let i=0;i<12;i++)rect(4+i*92/12,4,92/12,56,i%2?'#63a445':'#69ad49');
 // Deterministic field texture; baked small pattern, not a random frame effect.
 if(grass){const a=P(96,4);c.save();c.beginPath();c.rect(a[0],a[1],56*k,92*depth);c.clip();c.translate(a[0],a[1]);c.fillStyle=grass;c.fillRect(0,0,56*k,92*depth);c.restore();}
 const white='#f4f4ce',lw=Math.max(1.7,k*.145);
 function path(points,col=white,width=lw){c.beginPath();points.forEach((q,i)=>i?c.lineTo(...P(...q)):c.moveTo(...P(...q)));c.strokeStyle=col;c.lineWidth=width;c.stroke();}
 path([[4,4],[96,4],[96,60],[4,60],[4,4]]);
 path([[50,4],[50,60]]);
 for(const [x,dir] of [[4,1],[96,-1]]){
  for(const [bx,by] of [[m.boxX,m.boxY],[m.smallX,m.smallY]])path([[x,32-by],[x+dir*bx,32-by],[x+dir*bx,32+by],[x,32+by]]);
  const a=Math.acos(clamp((m.boxX-m.spot)/m.rx,-1,1));
  path(Array.from({length:45},(_,i)=>{const t=-a+2*a*i/44;return [x+dir*(m.spot+m.rx*Math.cos(t)),32+m.ry*Math.sin(t)];}));
  for(const y of [4,60]){
   const sy=y===4?1:-1;
   path(Array.from({length:13},(_,i)=>[x+dir*.85*Math.cos(i*Math.PI/24),y+sy*.85*Math.sin(i*Math.PI/24)]));
  }
 }
 path(Array.from({length:81},(_,i)=>{const a=i*Math.PI/40;return [50+m.rx*Math.cos(a),32+m.ry*Math.sin(a)];}));
 for(const x of [50,4+m.spot,96-m.spot]){const q=P(x,32);ellipse(c,...q,lw*.83,lw*.83,white);}
 // Side lines and small technical areas stay out of the action.
 for(const side of [0,1]){
  const y=side?62:0;
  for(let i=0;i<9;i++)rect(6+i*10.4,y,9.9,1.5,['#c8d4a0','#99b36f','#bdb78a'][i%3]);
 }
}
function goal(c,cam,m,x,dir,front=false){
 const {k,project:P}=cam;
 const lo=32-m.goalY,hi=32+m.goalY,back=x+dir*2.35,a=P(x,lo),b=P(x,hi),d=P(back,lo),e=P(back,hi);
 const ht=k*1.25,dx=k*.48,dy=k*.22;
 const top=q=>[q[0],q[1]-ht];
 if(!front){
  polygon(c,[[a[0]+dx,a[1]+dy],[b[0]+dx,b[1]+dy],[e[0]+dx,e[1]+dy],[d[0]+dx,d[1]+dy]],'#283b2650');
  polygon(c,[a,b,e,d],'#3e7934');
  polygon(c,[top(a),top(b),top(e),top(d)],'#f9f8dd27');
  for(let i=0;i<=12;i++){
   const t=i/12,u=[lerp(a[0],b[0],t),a[1]],v=[lerp(d[0],e[0],t),d[1]];
   line(c,top(u),top(v),'#e5e7cc99',.9);line(c,v,top(v),'#e5e7cc99',.9);
  }
  for(let i=0;i<=6;i++){const t=i/6;line(c,[d[0],d[1]-ht*t],[e[0],e[1]-ht*t],'#e5e7cc99',.9);}
  for(const [u,v] of [[a,d],[b,e]])for(let i=0;i<5;i++){const t=i/5;line(c,[u[0],u[1]-ht*t],[v[0],v[1]-ht*t],'#e5e7cc99',.9);}
  return;
 }
 for(const q of [a,b])line(c,q,top(q),'#fffce7',Math.max(2.2,k*.22));
 line(c,top(a),top(b),'#fffce7',Math.max(2.2,k*.22));
 for(const [u,v] of [[a,d],[b,e]])line(c,top(u),top(v),'#e7e8d0',Math.max(1.3,k*.12));
}
function create(canvas,m){
 const c=canvas.getContext('2d',{alpha:false});if(!c)return null;
 let w=1120,h=760,focus=null,old=[],lastTime=null,segmentId=null,hits=[],grass=null;
 const tex=typeof document!=='undefined'?document.createElement('canvas'):null;
 if(tex&&c.createPattern){
  tex.width=96;tex.height=96;const tx=tex.getContext('2d');
  if(tx){for(let i=0;i<1100;i++){const n=hash(i+701),x=n%96,y=(n>>>13)%96;tx.fillStyle=i%3?'#1e50151c':'#d9f9ae30';tx.fillRect(x,y,1+(i%2),1);}
   grass=c.createPattern(tex,'repeat');}
 }
 function dimensions(){
  const portrait=typeof window!=='undefined'&&window.matchMedia&&window.matchMedia('(max-width: 640px)').matches;
  const nw=portrait?720:1120,nh=portrait?900:760;
  if(canvas.width!==nw||canvas.height!==nh){canvas.width=nw;canvas.height=nh;}
  w=nw;h=nh;
 }
 dimensions();
 canvas.addEventListener?.('click',ev=>{
  const r=canvas.getBoundingClientRect(),scale=Math.min(r.width/w,r.height/h);
  if(!scale)return;const x=(ev.clientX-r.left-(r.width-w*scale)/2)/scale,y=(ev.clientY-r.top-(r.height-h*scale)/2)/scale;
  const best=hits.map(q=>({...q,d:Math.hypot(x-q.x,y-q.y)})).sort((a,b)=>a.d-b.d)[0];
  if(best&&best.d<best.r)canvas.dispatchEvent(new CustomEvent('voxel-select',{detail:best.j}));
 });
 function player(p,j,pt,t,dt,cam,eff,owner){
  const [x,y]=cam.project(...pt),q=hash(p.id??p.name??j),skin=skins[q%skins.length],hair=hairs[(q>>>7)%hairs.length];
  const kit=p.uniform?.colors||[],shirt=color(kit[0],color(p.uniform?.color,p.side?'#a83742':'#316bb8')),trim=color(kit[1],shade(shirt,.73)),shorts=color(kit[2],'#eae6d5'),socks=color(kit[3],shirt);
  const oldP=old[j],v=eff?.velocity?.[j],dx=v?.[0]??(oldP&&dt>0?(pt[0]-oldP.x)/dt:0),dy=v?.[1]??(oldP&&dt>0?(pt[1]-oldP.y)/dt:0);
  const pose=eff?.poses?.get(j),kind=pose?.kind,age=pose?.age??0,move=Math.hypot(dx,dy);
  let angle=oldP?.angle??((eff?.attackDir?.[j]??(p.side?-1:1))>0?Math.PI:0);
  let target=angle;
  if(pose?.aimX!==undefined||pose?.dy!==undefined)target=Math.atan2(pose.dy??0,-(pose.aimX??pose.dx??1));
  else if(pose?.dx)target=Math.atan2(0,-pose.dx);
  else if(move>.06)target=Math.atan2(dy,-dx);
  if(dt>0)angle+=Math.atan2(Math.sin(target-angle),Math.cos(target-angle))*Math.min(1,dt*22);
  else angle=target;
  let gait=oldP?.gait??j*.8;if(dt>0)gait+=Math.min(1.8,Math.max(0,move)*dt*13);
  old[j]={x:pt[0],y:pt[1],angle,gait};
  const action=!eff?.reduced&&age>=-.48&&age<=2.4,shoot=action&&['pass','shot','penalty','cross','corner','freeKick','loft','clear','cutback','indirect','keeperKick'].includes(kind);
  const diving=action&&['slide','fall','save','claim'].includes(kind)&&eff?.hands!==j;
  const jump=action&&kind==='header',celebrate=action&&kind==='goal',throwing=action&&['throw','throwReady','keeperThrow'].includes(kind);
  const holding=eff?.hands===j,block=action&&['block','tackle','intercept'].includes(kind);
  const motion=eff?.reduced?0:clamp(move*1.25,0,1),step=Math.sin(gait)*motion;
  const jumpHeight=jump?Math.max(0,Math.sin(Math.PI*(age+.48)/2.4))*7:celebrate?Math.abs(Math.sin(age*3))*3:Math.abs(step)*1.3;
  const factor=cam.k/13*(.93+((q>>>12)%5)*.032);
  const swing=shoot?(age<0?-.75*Math.sin((age+.48)/.48*Math.PI/2):1.15*Math.max(0,1-age/1.2)):0;
  const fall=diving?Math.sin(Math.PI*clamp(age/2.4,0,1)):0;
  // Flat screen-space joints. Direction changes the silhouette, rather than rotating a 3D model.
  const fx=Math.sin(angle),fy=Math.cos(angle),sideView=Math.abs(fx),back=fy<-.25;
  const lean=clamp(fx*(motion*.16+fall*1.30),-1.4,1.4);
  ellipse(c,x+factor*4,y+factor*3,factor*10,factor*4.5,'#233d2460');
  const selected=Number(canvas.dataset.selected??-1)===j;
  if(selected||j===owner){c.beginPath();c.ellipse(x,y+1,12*factor,5.6*factor,0,0,Math.PI*2);c.lineWidth=2;c.strokeStyle=selected?'#ffe16a':'#eff3bc';c.stroke();}
  c.save();c.translate(x,y-jumpHeight*factor);c.scale(factor,factor);c.rotate(lean);
  c.lineCap='round';c.lineJoin='round';
  const foot=(side)=>{
   const a=side*step+(side===1?swing:0),sx=side*(4.4-sideView*1.2),stride=a*5.0;
   const hip=[sx,-13],knee=[sx+fx*stride*.48,-8+fy*stride*.24],ankle=[sx+fx*stride,-2+fy*stride*.48];
   limb(c,hip,knee,shorts,5.7);limb(c,knee,ankle,socks,4.0);
   ellipse(c,ankle[0]+fx*1.4,ankle[1]+fy*.7,3.8,2.1,'#253133','#152123',.9);
  };
  const hand=(side)=>{
   const raised=celebrate||throwing||jump,spread=diving||block?4:0;
   const a=-side*step*4,shoulder=[side*7,-18],elbow=[side*(9+spread)+fx*a*.45,raised?-25:-13+fy*a*.4],end=[side*(10+spread)+fx*a,raised?-31:holding?-15:-10+fy*a*.7];
   if(holding){end[0]=side*3+fx*5;end[1]=-16+fy*2;}
   limb(c,shoulder,elbow,shirt,5.4);limb(c,elbow,end,skin,3.5);
   ellipse(c,...end,2.6,2.6,p.slot==='GR'?'#f4f4db':skin,'#40352c',.7);
  };
  const far=fx>0?-1:1;
  foot(far);foot(-far);hand(far);
  polygon(c,[[-6,-15],[-7,-23],[-4,-26],[4,-26],[7,-23],[6,-15],[4,-12],[-4,-12]],shirt,shade(shirt,.58),1.2);
  polygon(c,[[0,-25],[4,-25],[7,-23],[6,-15],[3,-13],[0,-13]],shade(shirt,.82));
  line(c,[-4,-24],[4,-24],trim,2.1);hand(-far);
  if(back&&p.num!=null){c.font='bold 7px sans-serif';c.textAlign='center';c.textBaseline='middle';c.fillStyle=color(p.uniform?.text,'#fff5de');c.fillText(String(p.num),0,-19);}
  // Drawn head: distinct forehead, cheek, jaw and ears, not spheres or cuboids.
  const hx=fx*2,hy=-31,outline=shade(skin,.62);
  ellipse(c,hx-8,hy,2.5,3.0,skin,outline,.8);ellipse(c,hx+8,hy,2.5,3.0,skin,outline,.8);
  c.beginPath();c.moveTo(hx-8,hy-3);c.quadraticCurveTo(hx-9,hy-13,hx,hy-13);c.quadraticCurveTo(hx+10,hy-13,hx+9,hy-3);c.quadraticCurveTo(hx+8,hy+8,hx+1,hy+9);c.quadraticCurveTo(hx-8,hy+8,hx-8,hy-3);c.closePath();
  c.fillStyle=skin;c.fill();c.strokeStyle=outline;c.lineWidth=1;c.stroke();
  const style=(q>>>16)%10;
  if(style!==1){
   c.beginPath();c.moveTo(hx-9,hy-2);c.quadraticCurveTo(hx-11,hy-15,hx,hy-15);c.quadraticCurveTo(hx+11,hy-15,hx+9,hy-2);
   if(back)c.quadraticCurveTo(hx,hy+5,hx-9,hy-2);else{c.lineTo(hx+6,hy-8);c.quadraticCurveTo(hx,hy-11,hx-7,hy-6);c.closePath();}
   c.fillStyle=hair;c.fill();c.strokeStyle=shade(hair,.63);c.lineWidth=.85;c.stroke();
   if(style===2){ellipse(c,hx,hy-13,7,2.5,hair);}
   if(style===3){polygon(c,[[hx-7,hy-12],[hx-4,hy-18],[hx+2,hy-13],[hx+7,hy-17],[hx+8,hy-10]],hair,shade(hair,.66),.7);}
   if(style===4){for(let k=-1;k<=1;k++)polygon(c,[[hx+k*4-2,hy-13],[hx+k*4,hy-19+Math.abs(k)*2],[hx+k*4+3,hy-12]],hair);}
   if(style===5){for(let k=0;k<6;k++){const a=k*Math.PI/3;ellipse(c,hx+Math.cos(a)*6,hy-12+Math.sin(a)*3,3.9,3.6,hair,shade(hair,.76),.6);}}
   if(style===6){ellipse(c,hx-7,hy+1,3.1,7,hair);ellipse(c,hx+7,hy+1,3.1,7,hair);}
   if(style===7){ellipse(c,hx-fx*8,hy-9,3.4,3.5,hair);limb(c,[hx-fx*8,hy-7],[hx-fx*10,hy+3],hair,3.5);}
   if(style===8){for(let k=-1;k<=1;k++)line(c,[hx+k*4,hy-14],[hx+k*4,hy-7],shade(hair,1.45),1.2);}
   if(style===9){polygon(c,[[hx-2,hy-15],[hx,hy-21],[hx+3,hy-13]],hair);}
  }
  if(!back){
   const face=hx+fx*2;
   for(const side of [-1,1]){
    if(sideView>.87&&side===far)continue;
    ellipse(c,face+side*3.1,hy-1,1.45,2.0,'#fffae9');
    ellipse(c,face+side*3.1+fx*.45,hy-.9,.74,1.3,'#25272a');
   }
   ellipse(c,face+fx,hy+2,1.35,1.05,shade(skin,.86));
   line(c,[face-1.9,hy+5],[face+1.8,hy+5],shade(skin,.57),.75);
   if((q>>>21)%5===0){c.beginPath();c.moveTo(face-5,hy+3);c.quadraticCurveTo(face,hy+10,face+5,hy+3);c.quadraticCurveTo(face,hy+5,face-5,hy+3);c.fillStyle=hair;c.fill();}
  }
  c.restore();
  hits.push({x,y:y-24*factor,r:27*factor,j});
 }
 return function(players,spots,ball,ballZ,t,segment,hands=-1,eff=null,owner=-1){
  dimensions();hits=[];
  if(segmentId!==segment){old=[];lastTime=null;focus=null;segmentId=segment;}
  const dt=lastTime===null?0:clamp(t-lastTime,0,.25);lastTime=t;
  const held=hands>=0&&spots[hands],point=held?spots[hands]:ball;
  if(!point||!point.every(Number.isFinite))return;
  const target=point[0];
  focus=focus===null||Math.abs(focus-target)>40||eff?.reduced?target:lerp(focus,target,1-Math.exp(-dt*5.6));
  const cam=cameraConfig(w,h,focus);
  field(c,cam,m,grass);goal(c,cam,m,96,1);goal(c,cam,m,4,-1);
  const [bx,by]=cam.project(...point),height=held?1.35:Math.max(0,eff?.ballHeight??(ballZ-2)*.25);
  const r=clamp(cam.k*.205,2.1,4.1),ballY=by-height*cam.k*.72;
  if(!held)ellipse(c,bx+2,by+2,r*1.3,r*.58,'#263b2855');
  function football(){const x=held?bx+Math.sin(old[hands]?.angle??0)*cam.k*.43:bx;
   const y=held?by-cam.k*1.28:ballY;
   ellipse(c,x,y,r,r,'#faf6e5','#303732',.75);
   const spin=t*11;for(let i=0;i<3;i++){const a=spin+i*Math.PI*2/3;ellipse(c,x+Math.cos(a)*r*.55,y+Math.sin(a)*r*.55,r*.25,r*.25,'#363d36');}
  }
  const visible=players.map((p,j)=>({p,j,pt:spots[j]})).filter(q=>!q.p.dismissed&&q.pt?.every(Number.isFinite)).sort((a,b)=>b.pt[0]-a.pt[0]);
  goal(c,cam,m,96,1,true);
  let ballDrawn=false;
  for(const q of visible){
   const a=cam.project(...q.pt);if(a[0]<-70||a[0]>w+70||a[1]<-70||a[1]>h+100)continue;
   if(!held&&!ballDrawn&&a[1]>by){football();ballDrawn=true;}
   player(q.p,q.j,q.pt,t,dt,cam,eff,owner);
  }
  if(!ballDrawn)football();goal(c,cam,m,4,-1,true);
 };
}
return {create,cameraConfig};
});
''')
edit('index.html','<script defer src="match-voxel.js"></script>','<script defer src="match-2d.js"></script>')
edit('match.js',"const drawScene=globalThis.VoxelMatch?.create(canvas,m);if(!drawScene)throw new Error('Motor voxel indisponível');","const drawScene=globalThis.Match2D?.create(canvas,m);if(!drawScene)throw new Error('Motor 2D indisponível');")
edit('match.js',"+' · VOXEL';","+' · 2D';")
edit('match.js','Campo em perspetiva com jogadores em movimento','Campo 2D com jogadores ilustrados e câmara de seguimento')
edit('sw.js',"'match.js','match-voxel.js','reference-sprites.js'","'match.js','match-2d.js','reference-sprites.js'")
edit('sw.js','banco-jogo-v44','banco-jogo-v46')
(root/'match-voxel.js').unlink()
p=root/'style.css'
p.write_text(p.read_text()+'''
/* v4.6 — dedicated 2D match view */
.tv-stage>.tv-view:not(.tv-pixel){aspect-ratio:1120/760;max-height:70vh;background:#618d43;cursor:pointer;image-rendering:auto;object-fit:contain}
.tv-board{border-radius:8px}.voxel-selected,.voxel-team{border-radius:9px}
@media(max-width:640px){.tv-stage>.tv-view:not(.tv-pixel){aspect-ratio:720/900;max-height:65vh}}
''')
for js in root.glob('*.js'):
 subprocess.run(['node','--check',str(js)],check=True)
# Test the new renderer on actual v9 simulation data (not just synthetic positions).
subprocess.run(['node','-e',"""const A=require('node:assert/strict'),P=require('./public/pitch.js'),E=require('./public/engine.js'),V=require('./public/match-2d.js');
let count=0;const ck=(...a)=>{A.ok(a.every(Number.isFinite),'nonfinite draw coordinate');count++};
const ctx={beginPath(){},closePath(){},moveTo:ck,lineTo:ck,quadraticCurveTo:ck,fill(){},stroke(){},fillRect:ck,arc:ck,ellipse:ck,save(){},restore(){},translate:ck,scale:ck,rotate:ck,rect:ck,clip(){},fillText(){},createPattern(){return '#618d43';}};
const canvas={dataset:{},getContext:()=>ctx,addEventListener(){}};
global.document={createElement:()=>({...canvas,dataset:{}})};
const draw=V.create(canvas,{boxX:14,boxY:13,smallX:5,smallY:7,goalY:4,spot:10,rx:8,ry:8});
const s=E.fresh(312);E.choose(s,'pt1');const f=E.next(s);
const sides=[f.home,f.away].map(id=>{const t=E.team(s,id);const xi=E.lineup(t);return {id,name:t.name,tactic:'equilibrada',xi,bench:t.roster.filter(p=>!xi.some(x=>x.id===p.id)).map(p=>({...p,slot:p.pos}))}});
const a=P.simulate({version:9,seed:14173,sides},true);
const players=sides.flatMap((side,i)=>side.xi.map((p,j)=>({...p,side:i,num:j+1,uniform:{colors:i?['#a33b3b','#742929','#eeeeee','#aaaaaa']:['#316bb8','#194b84','#eeeedd','#316bb8'],text:'#ffffff'}})));
for(let tick=0;tick<=a.end;tick+=Math.max(1,Math.floor(a.end/100))){
 const k=tick*48,pts=players.map((_,j)=>[a.precise[k+j*2],a.precise[k+j*2+1]]);
 const poses=new Map((a.cues||[]).filter(q=>q.j!=null&&q.tick<=tick&&tick<q.tick+q.span).map(q=>[q.j,{...q,age:tick-q.tick}]));
 const owner=a.data[tick*a.stride+69]-1,hands=a.data[tick*a.stride+70]&4?owner:-1;
 draw(players,pts,[a.precise[k+44],a.precise[k+45]],2+a.precise[k+46]*4,tick*.19,tick<a.half?0:1,hands,{poses,ballHeight:a.precise[k+46]},owner);
}
const pts=players.map((_,j)=>[36+j%11*2,9+Math.floor(j/11)*36]);
for(const [i,kind] of ['pass','shot','header','throw','save','slide','goal','block'].entries())draw(players,pts,[50,32],4,i*.1,2,-1,{poses:new Map([[2,{kind,age:.5,dx:1}]]),ballHeight:.5,velocity:players.map(()=>[.5,.1])},2);
global.window={matchMedia:()=>({matches:true})};draw(players,pts,[50,32],2,1,2,-1,{},2);A.equal(canvas.width,720);A.equal(canvas.height,900);
A.ok(count>1000);
for(const [w,h] of [[1120,760],[720,900]])for(const x of [4,50,96]){
 const cam=V.cameraConfig(w,h,x),q=cam.project(x,32);A.ok(q[0]>0&&q[0]<w&&q[1]>=0&&q[1]<=h);
}
console.log('v4.6: 2D renderer actual v9 match, 8 action poses, mobile viewport and camera bounds: OK',count);"""],check=True)


# v4.7: measured ball travel tuning and 18 original 2D hairstyles.
# Version-gate physics so old recorded matches still reproduce their original results.
edit('engine.js','const cfg={version:9','const cfg={version:10')
edit('pitch.js','G=2.15,radius=.18','G=cfg.version>=10?1.48:2.15,radius=.18')
edit('pitch.js','power=clamp(reach/(time*.94),4.8,19.5);','power=clamp(reach/(time*.94),cfg.version>=10?3.98:4.8,cfg.version>=10?16.18:19.5);')
edit('pitch.js','  ball.vx=(toX-ball.x)*power/reach;','''  if(cfg.version>=10&&!(physical&&height>.5&&!shot&&target))power*=shot?.86:.83;
  ball.vx=(toX-ball.x)*power/reach;''')
# Lower ground resistance in proportion to the reduced initial velocity, retaining passing range.
edit('pitch.js','const factor=motion?(step<.10?0:Math.max(0,1-(.10+.035/Math.max(.15,step)))):','const factor=motion?(step<.10?0:Math.max(0,1-(cfg.version>=10?.083+.024/Math.max(.15,step):.10+.035/Math.max(.15,step)))):')
# Preserve the law-defined ball radius for collisions and goal decisions.
edit('match-2d.js','const r=clamp(cam.k*.205,2.1,4.1),ballY','const r=clamp(cam.k*.25625,2.625,5.125),ballY')
edit('match-2d.js','const style=(q>>>16)%10;','const style=(q>>>16)%18;')
# Separate the new hairstyles from the generic hair cap: their silhouettes really differ.
edit('match-2d.js','  if(style!==1){\n   c.beginPath();c.moveTo(hx-9,hy-2);','  if(style!==1&&style<10){\n   c.beginPath();c.moveTo(hx-9,hy-2);')
edit('match-2d.js','  if(!back){\n   const face=hx+fx*2;', '''  // Eight additional silhouettes: low fade, crew cut, side part, quiff,
  // tight curls, dreadlocks, man bun and shoulder-length waves.
  if(style>=10){
   const edge=shade(hair,.66),light=shade(hair,1.30);
   function shape(points,col=hair){polygon(c,points.map(([a,b])=>[hx+a,hy+b]),col,edge,.75);}
   function cap(top=-14,bottom=-7){
    c.beginPath();c.moveTo(hx-8,hy+bottom);c.quadraticCurveTo(hx-10,hy+top,hx,hy+top);
    c.quadraticCurveTo(hx+10,hy+top,hx+8,hy+bottom);c.quadraticCurveTo(hx,hy+bottom-2,hx-8,hy+bottom);
    c.fillStyle=hair;c.fill();c.strokeStyle=edge;c.lineWidth=.85;c.stroke();
   }
   if(style===10){
    // Fade: narrow crown, visible shaved sides.
    cap(-14,-9);
    for(const side of [-1,1]){line(c,[hx+side*7,hy-8],[hx+side*8,hy-5],shade(skin,.77),2.1);}
   }else if(style===11){
    // Crew cut.
    shape([[-8,-7],[-8,-12],[-5,-15],[5,-15],[8,-12],[8,-7],[4,-9],[-4,-9]]);
    line(c,[hx-5,hy-13],[hx+4,hy-13],light,.9);
   }else if(style===12){
    // Side part: directional hair sweep.
    shape([[-9,-5],[-10,-10],[-5,-15],[3,-17],[9,-12],[8,-5],[4,-9],[-2,-10],[-6,-7]]);
    line(c,[hx-3,hy-14],[hx+5,hy-11],light,1.15);
   }else if(style===13){
    // Quiff.
    shape([[-8,-6],[-9,-12],[-5,-17],[-1,-19],[7,-16],[10,-12],[7,-9],[2,-11],[-3,-10]]);
    line(c,[hx-4,hy-15],[hx+4,hy-15],light,1);
   }else if(style===14){
    // Short, tight curls, multiple small tufts rather than an afro cap.
    for(let i=0;i<9;i++){const a=i*Math.PI/8;ellipse(c,hx+Math.cos(a)*7.5,hy-8-Math.sin(a)*5.5,2.4,2.5,hair,edge,.6);}
    cap(-13,-8);
   }else if(style===15){
    // Dreadlocks: individual hanging strands and highlights.
    cap(-15,-8);
    for(let i=0;i<5;i++){const a=-7+i*3.5,end=back?5:1+Math.abs(i-2)*1.5;
     limb(c,[hx+a,hy-11],[hx+a+fx*1.6,hy+end],hair,2.6);
     line(c,[hx+a-.4,hy-8],[hx+a+fx*1.6-.4,hy+end-1],light,.65);
    }
   }else if(style===16){
    // Man bun on the rear crown.
    cap(-14,-7);ellipse(c,hx-fx*5,hy-16,4.1,3.8,hair,edge,.9);
    line(c,[hx-fx*5-2,hy-17],[hx-fx*5+2,hy-18],light,.8);
   }else if(style===17){
    // Shoulder-length waves; the front stays clear of the eyes.
    cap(-15,-8);
    for(const side of [-1,1]){
     c.beginPath();c.moveTo(hx+side*6,hy-12);c.quadraticCurveTo(hx+side*12,hy-2,hx+side*8,hy+7);
     c.quadraticCurveTo(hx+side*12,hy+12,hx+side*5,hy+11);c.quadraticCurveTo(hx+side*3,hy+2,hx+side*6,hy-12);
     c.fillStyle=hair;c.fill();c.strokeStyle=edge;c.lineWidth=.7;c.stroke();
    }
   }
  }
  if(!back){
   const face=hx+fx*2;''')
edit('sw.js','banco-jogo-v46','banco-jogo-v47')
for js in root.glob('*.js'):
 subprocess.run(['node','--check',str(js)],check=True)
# Check reduced initial travel in a controlled empty passing lane, plus new-version deterministic games.
subprocess.run(['node','-e',"""const A=require('node:assert/strict'),P=require('./public/pitch.js'),E=require('./public/engine.js'),V=require('./public/match-2d.js');
const s=E.fresh(312);E.choose(s,'pt1');const f=E.next(s);
const template=[f.home,f.away].map(id=>{const t=E.team(s,id);const xi=E.lineup(t);return {id,name:t.name,tactic:'equilibrada',xi,bench:t.roster.filter(p=>!xi.some(x=>x.id===p.id)).map(p=>({...p,slot:p.pos}))}});
const positions=Array.from({length:22},(_,j)=>[j,j===5?30:10+j%11*6,j===5?32:j<11?8:56]);
const fixture={owner:5,positions,launch:{x:80,y:32,power:10,height:0}};
const run=v=>P.simulate({version:v,seed:14173,sides:structuredClone(template)},true,fixture);
const old=run(9),now=run(10),travel=a=>Math.hypot(a.precise[44]-30,a.precise[45]-32);
const ratio=travel(now)/travel(old);A.ok(ratio>.78&&ratio<.90,'initial ball travel ratio '+ratio);
let goals=0,shots=0,passes=0,completed=0;
for(let seed=1;seed<=12;seed++){
 const cfg={version:10,seed:seed*14173,sides:structuredClone(template)};
 if(seed%4===0)cfg.sides[0].tactic='posse';if(seed%4===1)cfg.sides[0].tactic='direto';
 const a=P.simulate(cfg,true),b=P.simulate(cfg);A.deepEqual(a.score,b.score);A.deepEqual(a.stats,b.stats);
 A.equal(a.precise.length,(a.end+1)*48);
 A.ok(a.precise.every(Number.isFinite));A.equal(a.stats[0].poss+a.stats[1].poss,100);
 for(const t of a.stats){A.ok(t.passes>=t.complete);A.ok(t.shots>=t.on);passes+=t.passes;completed+=t.complete;shots+=t.shots;}
 goals+=a.score[0]+a.score[1];
}
// Exercise all 18 hair branches using known deterministic identities.
function hash(v){let h=2166136261;for(const x of String(v))h=Math.imul(h^x.charCodeAt(0),16777619)>>>0;return h;}
const ids=new Map();for(let i=0;ids.size<18;i++)ids.set((hash('hair-'+i)>>>16)%18,'hair-'+i);
const check=(...a)=>A.ok(a.every(Number.isFinite));
const c={beginPath(){},closePath(){},moveTo:check,lineTo:check,quadraticCurveTo:check,fill(){},stroke(){},fillRect:check,arc:check,ellipse:check,save(){},restore(){},translate:check,scale:check,rotate:check,rect:check,clip(){},fillText(){}};
const canvas={dataset:{},getContext:()=>c,addEventListener(){}};
const draw=V.create(canvas,{boxX:14,boxY:13,smallX:5,smallY:7,goalY:4,spot:10,rx:8,ry:8});
const players=[...ids.values()].map((id,j)=>({id,name:id,side:j%2,slot:'MED',num:j+1,uniform:{colors:['#316bb8','#194b84','#eeeedd','#316bb8']}}));
const pts=players.map((_,j)=>[37+j%6*5,11+Math.floor(j/6)*20]);
for(let i=0;i<4;i++)draw(players,pts,[50,32],2,i*.1,0,-1,{velocity:players.map(()=>[[1,0],[-1,0],[0,1],[0,-1]][i])},2);
console.log('v4.7: initial ball travel ratio',ratio,'12 matches: goals/match',goals/12,'shots/match',shots/12,'pass completion',completed/Math.max(1,passes),'all 18 hairstyles drawn');"""],check=True)


# v4.8: strongly readable ball and distance-calibrated pass travel.
# Version 11 gates simulation changes; versions 9 and 10 continue to reproduce old results.
edit('engine.js','const cfg={version:10','const cfg={version:11')
edit('pitch.js','  const reach=D(toX-ball.x,toY-ball.y)||1;\n  if(physical&&height>.5&&!shot&&target){','''  const reach=D(toX-ball.x,toY-ball.y)||1;
  const launchG=cfg.version>=11&&!shot&&height>.5?G*.64:G;
  const measured=cfg.version>=11&&!shot&&!!target&&height<=.5;
  if(physical&&height>.5&&!shot&&target){''')
edit('pitch.js','const time=(Math.sqrt(2*G*Math.max(.2,height-origin))+Math.sqrt(2*G*height))/G;','const time=(Math.sqrt(2*launchG*Math.max(.2,height-origin))+Math.sqrt(2*launchG*height))/launchG;')
edit('pitch.js','power=clamp(reach/(time*.94),cfg.version>=10?3.98:4.8,cfg.version>=10?16.18:19.5);','power=clamp(reach/(time*.94),cfg.version>=11?2.75:cfg.version>=10?3.98:4.8,cfg.version>=11?12.94:cfg.version>=10?16.18:19.5);')
edit('pitch.js','if(cfg.version>=10&&!(physical&&height>.5&&!shot&&target))power*=shot?.86:.83;','''if(cfg.version>=10&&!(physical&&height>.5&&!shot&&target))power*=shot?.86:.83;
  if(measured)power=clamp(2.8+reach*.085,3.2,6.8);
  const passDrag=measured?Math.max(.025,(power*power-1.65**2)/(2*Math.max(1,reach))):null;''')
edit('pitch.js','ball.vz=physical&&height>.5?Math.sqrt(2*G*Math.max(.01,height-origin)):0;','ball.vz=physical&&height>.5?Math.sqrt(2*launchG*Math.max(.01,height-origin)):0;')
edit('pitch.js','flight={from,source,to:target?.j??null,tx:toX,ty:toY,length:reach,off,pass:!shot,shot,pen,height,moved:0,started:tick};','flight={from,source,to:target?.j??null,tx:toX,ty:toY,length:reach,off,pass:!shot,shot,pen,height,moved:0,started:tick,passDrag,launchG};')
# Use the gravity selected at launch while a high pass remains in flight.
p=root/'pitch.js';s=p.read_text()
a=s.index(' function loose(){');b=s.index('\n function sub(){',a)
part=s[a:b]
import re
part=re.sub(r'\bG\b','gravity',part)
part=part.replace(' function loose(){',' function loose(){\n  const gravity=cfg.version>=11?(flight?.launchG??G):G;',1)
s=s[:a]+part+s[b:];p.write_text(s)
# Constant rolling deceleration is derived from intended distance and desired arrival speed.
# If a pass misses its receiver, it rolls to a stop instead of being pulled toward the target.
edit('pitch.js','ball.vx*=factor;ball.vy*=factor;ball.vz=0;','''const rolling=cfg.version>=11&&flight?.passDrag!=null?
      (step<.10?0:Math.max(0,1-(flight.moved>=flight.length+1?Math.max(.35,flight.passDrag):flight.passDrag)/step)):factor;
    ball.vx*=rolling;ball.vy*=rolling;ball.vz=0;''')
# Bigger, clearer ball; no change to physical ball radius or player movement/clock.
edit('match-2d.js','const r=clamp(cam.k*.25625,2.625,5.125),ballY','const r=clamp(cam.k*.410,4.2,8.2),ballY')
edit('match-2d.js',"ellipse(c,x,y,r,r,'#faf6e5','#303732',.75);","ellipse(c,x,y,r,r,'#fffdf3','#27322a',1.25);")
edit('match-2d.js','  let ballDrawn=false;\n  for(const q of visible){','  const overlay=held||owner>=0||height>1.3;\n  let ballDrawn=false;\n  for(const q of visible){')
edit('match-2d.js','if(!held&&!ballDrawn&&a[1]>by){football();ballDrawn=true;}','if(!overlay&&!ballDrawn&&a[1]>by){football();ballDrawn=true;}')
edit('sw.js','banco-jogo-v47','banco-jogo-v48')
for js in root.glob('*.js'):
 subprocess.run(['node','--check',str(js)],check=True)
# Compare target-directed passes in empty lanes: initial travel and arrival over multiple distances.
subprocess.run(['node','-e',"""const A=require('node:assert/strict'),P=require('./public/pitch.js'),E=require('./public/engine.js');
const s=E.fresh(312);E.choose(s,'pt1');const f=E.next(s);
const template=[f.home,f.away].map(id=>{const t=E.team(s,id);const xi=E.lineup(t);return {id,name:t.name,tactic:'equilibrada',xi,bench:t.roster.filter(p=>!xi.some(x=>x.id===p.id)).map(p=>({...p,slot:p.pos}))}});
const reports=[];
for(const distance of [12,25,45]){
 const positions=Array.from({length:22},(_,j)=>[j,j===5?25:j===6?25+distance:12+j%11*6,j===5||j===6?32:j<11?7:57]);
 const fixture={owner:5,positions,launch:{x:25+distance,y:32,power:7.9+distance*.15,height:0,target:6}};
 const run=v=>P.simulate({version:v,seed:14173,sides:structuredClone(template)},true,fixture);
 const old=run(10),now=run(11),travel=a=>Math.hypot(a.precise[44]-25,a.precise[45]-32);
 const ratio=travel(now)/travel(old);A.ok(ratio>.28&&ratio<.70,'ground pass ratio '+distance+': '+ratio);
 reports.push({distance,v10:travel(old),v11:travel(now),ratio});
}
const positions=Array.from({length:22},(_,j)=>[j,j===5?25:j===6?60:12+j%11*6,j===5||j===6?32:j<11?7:57]);
const air={owner:5,positions,launch:{x:60,y:32,height:5,power:12,target:6}};
const fly=v=>P.simulate({version:v,seed:14173,sides:structuredClone(template)},true,air);
const a10=fly(10),a11=fly(11),airRatio=(a11.precise[44]-25)/(a10.precise[44]-25);A.ok(airRatio>.65&&airRatio<.95,'air ratio '+airRatio);
let goals=0,shots=0,passes=0,completed=0;
for(let seed=1;seed<=12;seed++){
 const cfg={version:11,seed:seed*14173,sides:structuredClone(template)};
 if(seed%4===0)cfg.sides[0].tactic='posse';if(seed%4===1)cfg.sides[0].tactic='direto';
 const a=P.simulate(cfg,true),b=P.simulate(cfg);
 A.deepEqual(a.score,b.score);A.deepEqual(a.stats,b.stats);A.equal(a.precise.length,(a.end+1)*48);
 A.ok(a.precise.every(Number.isFinite));A.equal(a.stats[0].poss+a.stats[1].poss,100);
 for(const t of a.stats){A.ok(t.passes>=t.complete);A.ok(t.shots>=t.on);passes+=t.passes;completed+=t.complete;shots+=t.shots;}
 goals+=a.score[0]+a.score[1];
}
console.log('v4.8 controlled ground passes:',JSON.stringify(reports),'aerial ratio',airRatio,'12 matches: goals/match',goals/12,'shots/match',shots/12,'completion',completed/Math.max(1,passes));"""],check=True)


# v4.9: 2D character artwork only. Simulation v11, camera, clock and ball stay unchanged.
p=root/'match-2d.js'
before=p.read_text()
# Stable proportions and accessory choices derived from identity; independent of match events.
edit('match-2d.js','  const factor=cam.k/13*(.93+((q>>>12)%5)*.032);','''  const keeper=p.slot==='GR',build=(q>>>12)%6;
  const stature=[.92,.96,1.00,1.04,1.09,1.02][build]*(keeper?1.025:1);
  const width=[1.11,.96,1.00,.91,.94,1.14][build]*(keeper?1.07:1);
  const factor=cam.k/13;
  const boot=['#252b33','#f6f1dc','#c34338','#e3b52d','#326caa','#353d35'][(q>>>3)%6];
  const facial=(q>>>21)%7,eyeColor=['#392b23','#45362a','#345564','#4d5940'][(q>>>5)%4];''')
edit('match-2d.js',"ellipse(c,x+factor*4,y+factor*3,factor*10,factor*4.5,'#233d2460');","""ellipse(c,x+factor*3,y+factor*3,factor*12*width,factor*5,'#24402a32');
  ellipse(c,x+factor*1.6,y+factor*1.8,factor*8.6*width,factor*3.4,'#1c36294c');""")
edit('match-2d.js','c.scale(factor,factor);c.rotate(lean);','c.scale(factor*width,factor*stature);c.rotate(lean);')
# Articulated legs: shorts hem, separate skin, socks with top band, shoe sole and laces.
edit('match-2d.js','''   limb(c,hip,knee,shorts,5.7);limb(c,knee,ankle,socks,4.0);
   ellipse(c,ankle[0]+fx*1.4,ankle[1]+fy*.7,3.8,2.1,'#253133','#152123',.9);''','''   const calf=[lerp(knee[0],ankle[0],.30),lerp(knee[1],ankle[1],.30)];
   limb(c,hip,knee,shorts,5.9);limb(c,knee,calf,skin,3.7);
   limb(c,calf,ankle,socks,4.0);
   const band=[lerp(calf[0],ankle[0],.25),lerp(calf[1],ankle[1],.25)];
   line(c,calf,band,shade(socks,1.35),3.7);
   line(c,[hip[0]+side*1.7,hip[1]+1],[knee[0]+side*1.5,knee[1]-.5],shade(shorts,.77),.8);
   const bx=ankle[0]+fx*1.6,by=ankle[1]+fy*.7;
   ellipse(c,bx,by+.7,4.2,2.0,'#1f2729');
   ellipse(c,bx,by,3.9,2.15,boot,'#152123',.8);
   line(c,[bx-1.6,by-.45],[bx+1.5,by-.65],shade(boot,1.5),.85);
   ellipse(c,bx+fx*2,by-.2,1.0,.62,shade(boot,1.24));''')
# Goalkeeper sleeves, cuffs and gloves; outfield sleeve seams and wrist tape.
edit('match-2d.js',"""   limb(c,shoulder,elbow,shirt,5.4);limb(c,elbow,end,skin,3.5);
   ellipse(c,...end,2.6,2.6,p.slot==='GR'?'#f4f4db':skin,'#40352c',.7);""",'''   limb(c,shoulder,elbow,shirt,keeper?6.0:5.5);
   const cuff=[lerp(shoulder[0],elbow[0],.88),lerp(shoulder[1],elbow[1],.88)];
   line(c,cuff,elbow,trim,keeper?4.7:4.2);
   limb(c,elbow,end,keeper?shade(shirt,.88):skin,keeper?4.2:3.5);
   if(keeper){
    ellipse(c,end[0],end[1],3.4,3.6,'#ebeedc','#36474a',1);
    ellipse(c,end[0]-side*2.35,end[1]-.1,1.5,2.05,'#e5e9d8','#36474a',.6);
    line(c,[end[0]-1.7,end[1]+1.6],[end[0]+1.7,end[1]+1.6],trim,1.35);
    for(let i=-1;i<=1;i++)line(c,[end[0]+i*1.1,end[1]-2.5],[end[0]+i*1.1,end[1]-1.1],'#9da9a0',.6);
   }else{
    if((q>>>10)%5===0){const wrist=[lerp(elbow[0],end[0],.68),lerp(elbow[1],end[1],.68)];line(c,wrist,end,'#f1f0de',3.4);}
    ellipse(c,...end,2.45,2.55,skin,shade(skin,.62),.8);
    ellipse(c,end[0]-.6,end[1]-.7,.8,.65,shade(skin,1.13));
   }''')
# A genuine screen-space jersey silhouette with collar, seams, crest, and number.
# Uniform colors and existing kit identities remain intact; all team members share the same base jersey.
edit('match-2d.js',"""  polygon(c,[[-6,-15],[-7,-23],[-4,-26],[4,-26],[7,-23],[6,-15],[4,-12],[-4,-12]],shirt,shade(shirt,.58),1.2);
  polygon(c,[[0,-25],[4,-25],[7,-23],[6,-15],[3,-13],[0,-13]],shade(shirt,.82));
  line(c,[-4,-24],[4,-24],trim,2.1);hand(-far);
  if(back&&p.num!=null){c.font='bold 7px sans-serif';c.textAlign='center';c.textBaseline='middle';c.fillStyle=color(p.uniform?.text,'#fff5de');c.fillText(String(p.num),0,-19);}""",'''  const shoulder=keeper?7.8:7.15,waist=keeper?6.1:5.6;
  // Collar, shoulder piping, cloth folds and a clean shorts waistband.
  polygon(c,[[-waist,-15],[-shoulder,-23],[-4.5,-26],[4.5,-26],[shoulder,-23],[waist,-15],[4.5,-12],[-4.5,-12]],shirt,shade(shirt,.52),1.25);
  polygon(c,[[1,-25],[4.5,-25],[shoulder-.7,-22.6],[waist-.3,-15],[3.6,-12.8],[1,-13]],shade(shirt,.79));
  polygon(c,[[-shoulder+.7,-22],[-4.5,-25],[-2.2,-25],[-4.4,-20.4],[-5.5,-16.4]],shade(shirt,1.13));
  line(c,[-shoulder+.9,-22.9],[-4.6,-25.1],trim,1.6);
  line(c,[shoulder-.9,-22.9],[4.6,-25.1],trim,1.6);
  polygon(c,[[-3.4,-26],[-1.2,-23.7],[0,-23.1],[1.2,-23.7],[3.4,-26],[1.7,-26],[0,-24.9],[-1.7,-26]],trim,shade(trim,.8),.6);
  line(c,[-4.9,-13.7],[4.9,-13.7],shade(shirt,.68),1.1);
  line(c,[-4.8,-16.1],[-3.7,-14.9],shade(shirt,.72),.8);
  line(c,[4.1,-19.2],[3.1,-15.8],shade(shirt,.71),.75);
  const ink=color(p.uniform?.text,'#fff5de');
  if(!back){
   if(keeper){polygon(c,[[-5.6,-22],[-4,-23],[-2.8,-21.5],[-4,-20.5]],trim);}
   // Original generic sewn badge, not a copied club logo.
   polygon(c,[[-4.1,-21.8],[-1.7,-21.8],[-1.8,-19.7],[-2.9,-18.9],[-4,-19.7]],ink,shade(trim,.62),.65);
   line(c,[1.3,-21],[3.7,-21],ink,.85);
   line(c,[-2.8,-16.7],[2.8,-16.7],shade(shirt,1.2),.75);
  }
  hand(-far);
  if(back&&p.num!=null){
   c.font='bold 8px sans-serif';c.textAlign='center';c.textBaseline='middle';
   c.fillStyle=shade(shirt,.48);c.fillText(String(p.num),.45,-18.2);
   c.fillStyle=ink;c.fillText(String(p.num),0,-18.8);
  }''')
# Head shape and shading. Preserve existing 18 hair styles; improve volume without crossing face.
edit('match-2d.js','''  const hx=fx*2,hy=-31,outline=shade(skin,.62);
  ellipse(c,hx-8,hy,2.5,3.0,skin,outline,.8);ellipse(c,hx+8,hy,2.5,3.0,skin,outline,.8);
  c.beginPath();c.moveTo(hx-8,hy-3);c.quadraticCurveTo(hx-9,hy-13,hx,hy-13);c.quadraticCurveTo(hx+10,hy-13,hx+9,hy-3);c.quadraticCurveTo(hx+8,hy+8,hx+1,hy+9);c.quadraticCurveTo(hx-8,hy+8,hx-8,hy-3);c.closePath();
  c.fillStyle=skin;c.fill();c.strokeStyle=outline;c.lineWidth=1;c.stroke();''','''  const hx=fx*2,hy=-31,outline=shade(skin,.59),jaw=[.86,.93,1.04,1.12][(q>>>18)%4],cheek=shade(skin,.87);
  ellipse(c,hx-8,hy+.2,2.65,3.45,skin,outline,.85);
  ellipse(c,hx+8,hy+.2,2.65,3.45,skin,outline,.85);
  ellipse(c,hx-8.3,hy+.35,1.03,1.85,cheek);
  ellipse(c,hx+8.3,hy+.35,1.03,1.85,cheek);
  c.beginPath();c.moveTo(hx-8.3,hy-3);c.quadraticCurveTo(hx-9.6,hy-13.4,hx,hy-13.4);
  c.quadraticCurveTo(hx+10.2,hy-13.4,hx+9,hy-3.1);
  c.quadraticCurveTo(hx+8.1*jaw,hy+6.6,hx+3.1*jaw,hy+8.5);
  c.quadraticCurveTo(hx,hy+10.1,hx-3.5*jaw,hy+8.2);
  c.quadraticCurveTo(hx-8.6*jaw,hy+5.9,hx-8.3,hy-3);c.closePath();
  c.fillStyle=skin;c.fill();c.strokeStyle=outline;c.lineWidth=1.1;c.stroke();
  // Flat painted side plane and cheek highlight, not a 3D gradient.
  c.beginPath();c.moveTo(hx+4.4,hy-9.3);c.quadraticCurveTo(hx+9,hy-6,hx+7.8,hy+.5);
  c.quadraticCurveTo(hx+7.2*jaw,hy+6.8,hx+2.2,hy+8.4);
  c.quadraticCurveTo(hx+5.3,hy+2.3,hx+4.4,hy-9.3);c.fillStyle=cheek;c.fill();
  ellipse(c,hx-4.1,hy+2.0,2.0,1.25,shade(skin,1.095));''')
# A few short painted crown highlights; each type has a safe highlight region.
edit('match-2d.js','''  if(!back){
   const face=hx+fx*2;''','''  if(style!==1){
   const gloss=shade(hair,1.32);
   if([0,2,6,7,8,10,11,12,16,17].includes(style)){
    for(let i=0;i<3;i++)line(c,[hx-5.0+i*2.8,hy-12.4],[hx-3.7+i*2.8,hy-11.6],gloss,.68);
   }else if([3,4,9,13].includes(style)){
    line(c,[hx-4,hy-13.4],[hx-1,hy-15.1],gloss,.8);
    line(c,[hx+1,hy-13.2],[hx+4.1,hy-12.7],gloss,.7);
   }else if(style===5||style===14){
    for(let i=0;i<4;i++)ellipse(c,hx-4.8+i*3.2,hy-12.1+(i%2)*.8,.85,.67,gloss);
   }
  }
  if(!back){
   const face=hx+fx*2;''')
# Distinct eyebrow, nose, jaw, expressive eye line, and facial hair.
edit('match-2d.js',"""   for(const side of [-1,1]){
    if(sideView>.87&&side===far)continue;
    ellipse(c,face+side*3.1,hy-1,1.45,2.0,'#fffae9');
    ellipse(c,face+side*3.1+fx*.45,hy-.9,.74,1.3,'#25272a');
   }
   ellipse(c,face+fx,hy+2,1.35,1.05,shade(skin,.86));
   line(c,[face-1.9,hy+5],[face+1.8,hy+5],shade(skin,.57),.75);
   if((q>>>21)%5===0){c.beginPath();c.moveTo(face-5,hy+3);c.quadraticCurveTo(face,hy+10,face+5,hy+3);c.quadraticCurveTo(face,hy+5,face-5,hy+3);c.fillStyle=hair;c.fill();}""",'''   const beard=shade(hair,.91),brow=shade(hair,.86),nose=shade(skin,.77);
   if(facial===1||facial===2||facial===3||facial===4){
    // Stubble, short beard, full beard and goatee have distinct outlines.
    const bw=facial===4?2.45:5.7*jaw,low=facial===3?10.3:8.1;
    c.beginPath();c.moveTo(face-bw,hy+2.6);
    c.quadraticCurveTo(face-bw*.82,hy+low,face,hy+low);
    c.quadraticCurveTo(face+bw*.82,hy+low,face+bw,hy+2.6);
    c.quadraticCurveTo(face,hy+6.2,face-bw,hy+2.6);
    c.fillStyle=facial===1?shade(skin,.70):beard;c.fill();
    if(facial===1)for(let k=-2;k<=2;k++)ellipse(c,face+k*1.6,hy+6.2-Math.abs(k)*.42,.35,.48,shade(skin,.52));
   }
   if(facial===2||facial===3||facial===5||facial===6){
    const mw=facial===6?4.2:3.15;
    c.beginPath();c.moveTo(face-mw,hy+3.5);c.quadraticCurveTo(face-1.4,hy+1.7,face,hy+2.7);
    c.quadraticCurveTo(face+1.4,hy+1.7,face+mw,hy+3.5);
    c.quadraticCurveTo(face,hy+4.3,face-mw,hy+3.5);c.fillStyle=beard;c.fill();
   }
   for(const side of [-1,1]){
    if(sideView>.87&&side===far)continue;
    const ex=face+side*3.1,ey=hy-1.05;
    line(c,[ex-1.8,ey-2.85],[ex+1.7,ey-3.10+side*.25],brow,1.05);
    ellipse(c,ex,ey,1.7,2.0,'#fdf6e7',outline,.45);
    ellipse(c,ex+fx*.52,ey+.15,.88,1.3,eyeColor);
    ellipse(c,ex+fx*.52,ey+.22,.50,.92,'#21272a');
    ellipse(c,ex+fx*.52-.23,ey-.48,.26,.31,'#fffdf2');
   }
   c.beginPath();c.moveTo(face+fx*.55,hy-.5);c.quadraticCurveTo(face+fx*1.5+1.2,hy+1.5,face+fx*1.4,hy+2.7);
   c.strokeStyle=nose;c.lineWidth=.85;c.stroke();
   ellipse(c,face+fx,hy+2.3,1.25,.78,shade(skin,.90));
   c.beginPath();c.moveTo(face-2.0,hy+5.2);c.quadraticCurveTo(face,hy+5.95,face+2.0,hy+5.1);
   c.strokeStyle=facial>=2&&facial<=4?shade(skin,1.07):outline;c.lineWidth=.85;c.stroke();''')
# Keep selection geometry aligned with the slightly varied visual bodies.
edit('match-2d.js','hits.push({x,y:y-24*factor,r:27*factor,j});','hits.push({x,y:y-24*factor*stature,r:27*factor*Math.max(stature,width),j});')
# Explicit guard: no game-logic source writes after this version's visual edit.
assert before!=p.read_text(),'Player artwork did not change'
edit('sw.js','banco-jogo-v48','banco-jogo-v49')
subprocess.run(['node','--check',str(p)],check=True)
# Exercise all hair styles, seven facial-hair variants, six builds, keepers,
# action poses and both viewports using the real renderer and strict Canvas coordinates.
subprocess.run(['node','-e',"""const A=require('node:assert/strict'),V=require('./public/match-2d.js');
function hash(v){let h=2166136261;for(const x of String(v))h=Math.imul(h^x.charCodeAt(0),16777619)>>>0;return h;}
const hair=new Set(),faces=new Set(),builds=new Set(),ids=[];
for(let i=0;hair.size<18||faces.size<7||builds.size<6;i++){
 const id='visual49-'+i,q=hash(id),h=(q>>>16)%18,f=(q>>>21)%7,b=(q>>>12)%6;
 if(!hair.has(h)||!faces.has(f)||!builds.has(b)){ids.push(id);hair.add(h);faces.add(f);builds.add(b);}
}
let count=0;const ck=(...a)=>{A.ok(a.every(Number.isFinite),'invalid draw coordinate');count++;};
const c={beginPath(){},closePath(){},moveTo:ck,lineTo:ck,quadraticCurveTo:ck,fill(){},stroke(){},fillRect:ck,arc:ck,ellipse:ck,save(){},restore(){},translate:ck,scale:ck,rotate:ck,rect:ck,clip(){},fillText(){}};
const canvas={dataset:{},getContext:()=>c,addEventListener(){}};
const draw=V.create(canvas,{boxX:14,boxY:13,smallX:5,smallY:7,goalY:4,spot:10,rx:8,ry:8});
const poses=['pass','shot','header','throw','save','slide','goal','block'];
for(let i=0;i<ids.length;i+=6){
 const players=ids.slice(i,i+6).map((id,j)=>({id,name:id,side:j%2,slot:j%3===0?'GR':'MED',num:j+1,uniform:{colors:['#316bb8','#194b84','#eeeedd','#316bb8'],text:'#ffffff'}}));
 const pts=players.map((_,j)=>[38+j*4,15+j*6]);
 for(const mobile of [false,true]){
  global.window={matchMedia:()=>({matches:mobile})};
  for(let n=0;n<8;n++){
   draw(players,pts,[50,32],2,n*.1,i*2+Number(mobile),n===4?0:-1,{velocity:players.map(()=>[[1,0],[-1,0],[0,1],[0,-1]][n%4]),poses:new Map(players.map((_,j)=>[j,{kind:poses[n],age:.5}])),ballHeight:.4},2);
  }
 }
}
A.equal(hair.size,18);A.equal(faces.size,7);A.equal(builds.size,6);A.ok(count>1000);
console.log('v4.9 visual checks: 18 hairstyles, 7 facial hair styles, 6 body builds, 8 action poses, keepers and both viewports; finite draw coordinates:',count);"""],check=True)


# v5.0 — articulated 2D motion. No changes to simulation v11, ball, clock or camera.
# Pose tracks are pure and measured in recorded simulation ticks, not wall-clock frames.
p=root/'match-2d.js'
before=p.read_text()
edit('match-2d.js','function create(canvas,m){','''// Six-key continuous motion tracks, including anticipation and recovery.
const tracks={
 pass:[[-.65,0,0,0,0,0],[-.32,-.75,.12,-.15,.12,0],[0,1.05,.27,.12,.38,0],[.35,.67,.14,.18,.23,0],[.85,.08,.02,0,.03,0],[1.35,0,0,0,0,0]],
 shot:[[-.85,0,0,0,0,0],[-.38,-1.15,.45,-.22,.35,0],[0,1.55,.65,.27,.70,0],[.44,1.1,.48,.30,.45,0],[1.15,.15,.06,.04,.05,0],[1.9,0,0,0,0,0]],
 loft:[[-.8,0,0,0,0,0],[-.36,-.95,.32,-.20,.34,0],[0,1.4,.74,.12,.52,0],[.48,.9,.42,.18,.35,0],[1.3,0,0,0,0,0]],
 receive:[[-.18,0,0,0,0,0],[0,.66,.28,-.10,.18,0],[.35,.28,.16,-.08,.12,0],[.85,0,0,0,0,0]],
 header:[[-.55,0,0,0,0,0],[-.25,0,.22,-.1,.5,2],[0,.12,.35,.18,.85,9],[.35,0,.25,.10,.7,6],[.85,0,.28,-.1,.28,0],[1.6,0,0,0,0,0]],
 throw:[[-.6,0,0,0,0,0],[-.3,0,0,-.12,1,0],[0,0,.1,.20,1,0],[.5,0,.02,.08,.6,0],[1.5,0,0,0,0,0]],
 slide:[[-.25,0,0,0,0,0],[0,.95,.20,.75,.55,0],[.40,1.25,.25,1.32,.8,0],[1.0,1.05,.18,1.2,.6,0],[1.7,.45,.12,.6,.35,0],[2.5,0,0,0,0,0]],
 save:[[-.35,0,0,0,0,0],[0,.42,.28,1.12,1,4],[.42,.80,.42,1.44,1,3],[1.0,.62,.20,1.2,.8,0],[1.7,.25,.13,.55,.4,0],[2.6,0,0,0,0,0]],
 claim:[[-.3,0,0,0,0,0],[0,.15,.24,.14,1,5],[.4,0,.12,.04,.86,3],[.85,0,.18,0,.4,0],[1.5,0,0,0,0,0]],
 block:[[-.25,0,0,0,0,0],[0,.42,.26,.18,.75,0],[.45,.22,.20,.1,.55,0],[1.2,0,0,0,0,0]],
 goal:[[0,0,0,0,.2,0],[.4,0,.20,0,1,6],[.8,0,.1,0,1,1],[1.2,0,.24,0,.95,6],[1.6,0,.05,0,.8,0],[2.5,0,0,0,0,0]],
 fall:[[-.1,0,0,0,0,0],[.25,.5,.18,1.25,.6,0],[.85,.65,.1,1.4,.5,0],[1.6,.25,.15,.7,.35,0],[2.6,0,0,0,0,0]]
};
function motionTrack(kind,age){
 const aliases={penalty:'shot',keeperKick:'loft',cross:'loft',corner:'loft',freeKick:'shot',clear:'loft',cutback:'pass',indirect:'pass',keeperThrow:'throw',throwReady:'throw',tackle:'block',intercept:'receive'};
 const a=tracks[aliases[kind]||kind];
 if(!a||!Number.isFinite(age)||age<a[0][0]||age>a[a.length-1][0])return [0,0,0,0,0];
 let i=1;while(i<a.length-1&&age>a[i][0])i++;
 const l=a[i-1],r=a[i],u=clamp((age-l[0])/(r[0]-l[0]),0,1),t=u*u*(3-2*u);
 return l.slice(1).map((v,j)=>lerp(v,r[j+1],t));
}
// Two-link knee/elbow solution in screen space; clamp distance to physical limb length.
function joint(a,b,l1,l2,bend){
 const dx=b[0]-a[0],dy=b[1]-a[1],length=Math.hypot(dx,dy),d=length||.001;
 const dd=clamp(d,Math.abs(l1-l2)+.001,l1+l2-.001),ux=length?dx/d:0,uy=length?dy/d:1;
 const along=(l1*l1-l2*l2+dd*dd)/(2*dd),h=Math.sqrt(Math.max(0,l1*l1-along*along));
 const x=a[0]+ux*along-uy*h*bend,y=a[1]+uy*along+ux*h*bend;
 return [[x,y],[a[0]+ux*dd,a[1]+uy*dd]];
}
function create(canvas,m){''')
edit('match-2d.js','let w=1120,h=760,focus=null,old=[],lastTime=null,segmentId=null,hits=[],grass=null;','let w=1120,h=760,focus=null,old=[],lastTime=null,segmentId=null,hits=[],grass=null,lastOwner=-1,lastBall=null,receiveAt=new Map();')
# Infer an ordinary first touch from an actual possession transition, not fabricated match events.
edit('match-2d.js','  const pose=eff?.poses?.get(j),kind=pose?.kind,age=pose?.age??0,move=Math.hypot(dx,dy);','''  const same=oldP?.id===(p.id??p.name??j);
  const local=receiveAt.get(j);
  const pose=eff?.poses?.get(j)??(local!=null&&t-local<.85*.19?{kind:'receive',age:(t-local)/.19}:null);
  const kind=pose?.kind,age=pose?.age??0,move=Math.hypot(dx,dy);''')
edit('match-2d.js','  let angle=oldP?.angle??','  let angle=(same?oldP?.angle:null)??')
edit('match-2d.js','  if(dt>0)angle+=Math.atan2(Math.sin(target-angle),Math.cos(target-angle))*Math.min(1,dt*22);\n  else angle=target;\n  let gait=oldP?.gait??j*.8;if(dt>0)gait+=Math.min(1.8,Math.max(0,move)*dt*13);\n  old[j]={x:pt[0],y:pt[1],angle,gait};','''  if(!same)angle=target;
  else if(dt>0)angle+=Math.atan2(Math.sin(target-angle),Math.cos(target-angle))*(1-Math.exp(-dt*21));
  // Distance-driven cadence locks stride to displacement and naturally slows as a player brakes.
  const distance=same?Math.min(3,Math.hypot(pt[0]-oldP.x,pt[1]-oldP.y)):0;
  let gait=same?oldP.gait:j*.8;
  if(dt>0)gait+=distance*3.65;
  const desired=clamp(move*1.25,0,1),motionBlend=eff?.reduced?0:same?lerp(oldP.blend??0,desired,1-Math.exp(-dt*15)):desired;
  old[j]={x:pt[0],y:pt[1],angle,gait,blend:motionBlend,id:p.id??p.name??j};''')
edit('match-2d.js','const action=!eff?.reduced&&age>=-.48&&age<=2.4','const action=!eff?.reduced&&age>=-.85&&age<=2.6')
edit('match-2d.js','  const motion=eff?.reduced?0:clamp(move*1.25,0,1),step=Math.sin(gait)*motion;\n  const jumpHeight=jump?Math.max(0,Math.sin(Math.PI*(age+.48)/2.4))*7:celebrate?Math.abs(Math.sin(age*3))*3:Math.abs(step)*1.3;','''  const [kick,flex,tilt,arms,lift]=action?motionTrack(kind,age):[0,0,0,0,0];
  const activeWeight=clamp(Math.abs(kick)*.7+Math.abs(tilt)*.9+arms*.4+lift*.07,0,1);
  const motion=motionBlend*(1-activeWeight*.80),step=Math.sin(gait)*motion;
  const jumpHeight=lift+Math.abs(step)*1.25;
  const breathing=eff?.reduced?0:Math.sin(t*7+j*.71)*.30*(1-motion);
  const crouch=(holding?.5:0)+(p.slot==='GR'&&!holding&&!diving?.8:0)+flex*1.3;''')
edit('match-2d.js','  const swing=shoot?(age<0?-.75*Math.sin((age+.48)/.48*Math.PI/2):1.15*Math.max(0,1-age/1.2)):0;\n  const fall=diving?Math.sin(Math.PI*clamp(age/2.4,0,1)):0;','''  const swing=kick;
  const fall=diving?clamp(Math.abs(tilt)/1.44,0,1):0;''')
edit('match-2d.js','  const lean=clamp(fx*(motion*.16+fall*1.30),-1.4,1.4);','''  const lateral=Math.abs(fx)>.12?Math.sign(fx):((q>>>4)%2?1:-1);
  const lean=clamp(fx*(motion*.17)+(diving?lateral:fx)*tilt,-1.46,1.46);
  const sway=step*.48;''')
edit('match-2d.js','c.translate(x,y-jumpHeight*factor);c.scale(factor*width,factor*stature);c.rotate(lean);','c.translate(x+sway*factor,y-jumpHeight*factor+(crouch+breathing)*factor);c.scale(factor*width,factor*stature);c.rotate(lean);')
edit('match-2d.js','''   const a=side*step+(side===1?swing:0),sx=side*(4.4-sideView*1.2),stride=a*5.0;
   const hip=[sx,-13],knee=[sx+fx*stride*.48,-8+fy*stride*.24],ankle=[sx+fx*stride,-2+fy*stride*.48];''','''   const phase=gait+(side===1?0:Math.PI),cycle=Math.sin(phase),toeLift=Math.max(0,Math.cos(phase))*motion*2.7;
   const planted=side===-1&&Math.abs(swing)>.12;
   const stride=(cycle*motion*(planted?.22:1)+(side===1?swing:0))*5.2;
   const spread=diving?side*fall*2.8:0,sx=side*(4.4-sideView*1.2)+spread;
   const hip=[sx+sway*.5,-13-crouch*.18];
   const end=[sx+fx*stride+spread*.3,-1.1+fy*stride*.45-toeLift-(side===1?Math.abs(swing)*2.1:0)-crouch*.8];
   const [knee,ankle]=joint(hip,end,6.6,7.0,(fx<-.10?-1:fx>.10?1:side));''')
edit('match-2d.js','''   const raised=celebrate||throwing||jump,spread=diving||block?4:0;
   const a=-side*step*4,shoulder=[side*7,-18],elbow=[side*(9+spread)+fx*a*.45,raised?-25:-13+fy*a*.4],end=[side*(10+spread)+fx*a,raised?-31:holding?-15:-10+fy*a*.7];
   if(holding){end[0]=side*3+fx*5;end[1]=-16+fy*2;}''','''   const spread=diving?6*arms:block?4*arms:arms*2;
   const a=-side*step*4,shoulder=[side*7,-20];
   let wrist=[side*(9.6+spread)+fx*a,-10.0+fy*a*.65];
   if(celebrate||throwing||jump||kind==='claim')wrist=[side*(9+arms*2),lerp(-10,-32,arms)];
   if(diving)wrist=[side*(10+arms*5)+lateral*4*arms,-12-arms*7];
   if(holding)wrist=[side*3+fx*5,-16+fy*2];
   if(keeper&&!holding&&!diving&&kind!=='claim'&&!throwing)wrist=[side*(10.3+arms*2),-12.4-arms*2+fy*a*.5];
   const [elbow,end]=joint(shoulder,wrist,6.8,6.2,side);''')
# Keep motion state independent of player substitutions and halftime.
edit('match-2d.js','if(segmentId!==segment){old=[];lastTime=null;focus=null;segmentId=segment;}','if(segmentId!==segment||lastTime!==null&&(t<lastTime||t-lastTime>.75)){old=[];lastTime=null;focus=null;segmentId=segment;lastOwner=-1;lastBall=null;receiveAt.clear();}')
edit('match-2d.js','  if(!point||!point.every(Number.isFinite))return;\n  const target=point[0];','''  if(!point||!point.every(Number.isFinite))return;
  if(lastBall&&owner>=0&&owner!==lastOwner&&!held&&Math.hypot(point[0]-lastBall[0],point[1]-lastBall[1])<10&&spots[owner]&&Math.hypot(point[0]-spots[owner][0],point[1]-spots[owner][1])<2.8)receiveAt.set(owner,t);
  lastOwner=owner;lastBall=point.slice();
  for(const [j,at] of receiveAt)if(t-at>.2)receiveAt.delete(j);
  const target=point[0];''')
edit('match-2d.js','return {create,cameraConfig};','return {create,cameraConfig,motionTrack,joint};')
# Feed the full upcoming cue window to the 2D renderer instead of the old pixel-sprite anticipation interval.
edit('match.js',"const early=['pass','shot','penalty','cross','loft','corner','freeKick','cutback','clear','keeperKick','keeperThrow','header'].includes(q.kind)?.48:0,age=frameTime-q.tick;","const early=['shot','penalty','cross','loft','corner','freeKick','clear','keeperKick'].includes(q.kind)?.85:['pass','cutback','keeperThrow','throw','header'].includes(q.kind)?.65:0,age=frameTime-q.tick;")
edit('sw.js','banco-jogo-v49','banco-jogo-v50')
assert before!=p.read_text()
for js in root.glob('*.js'):
 subprocess.run(['node','--check',str(js)],check=True)
# Numeric motion checks, actual playback draw paths, and no new simulation events.
subprocess.run(['node','-e',"""const A=require('node:assert/strict'),V=require('./public/match-2d.js');
for(const kind of ['pass','shot','loft','receive','header','throw','slide','save','claim','block','goal','fall','keeperKick','keeperThrow']){
 for(let t=-1;t<=3;t+=.025){const a=V.motionTrack(kind,t);A.equal(a.length,5);A.ok(a.every(Number.isFinite));}
 A.ok(V.motionTrack(kind,0).some(x=>Math.abs(x)>.01));
 A.deepEqual(V.motionTrack(kind,4),[0,0,0,0,0]);
}
for(let x=-15;x<=15;x+=.5)for(let y=-15;y<=15;y+=.5){
 const [k,e]=V.joint([0,0],[x,y],6.6,7,x<0?-1:1);
 A.ok([...k,...e].every(Number.isFinite));
 if(x||y){A.ok(Math.abs(Math.hypot(...k)-6.6)<1e-6);A.ok(Math.abs(Math.hypot(e[0]-k[0],e[1]-k[1])-7)<1e-6);}
}
let count=0;const ck=(...a)=>{A.ok(a.every(Number.isFinite));count++};
const c={beginPath(){},closePath(){},moveTo:ck,lineTo:ck,quadraticCurveTo:ck,fill(){},stroke(){},fillRect:ck,arc:ck,ellipse:ck,save(){},restore(){},translate:ck,scale:ck,rotate:ck,rect:ck,clip(){},fillText(){}};
const canvas={dataset:{},getContext:()=>c,addEventListener(){}};
const draw=V.create(canvas,{boxX:14,boxY:13,smallX:5,smallY:7,goalY:4,spot:10,rx:8,ry:8});
const players=Array.from({length:22},(_,j)=>({id:'motion-'+j,name:'P'+j,side:j>=11?1:0,slot:j%11===0?'GR':'MED',num:j+1,uniform:{colors:['#316bb8','#194b84','#eeeedd','#316bb8']}}));
for(const [i,kind] of ['pass','shot','header','throw','save','slide','goal','block','receive','claim','fall'].entries()){
 for(let n=0;n<28;n++){
  const t=(n*.125-.85),pts=players.map((_,j)=>[40+j%11*.8+n*.035,10+Math.floor(j/11)*25]);
  draw(players,pts,[45+n*.08,32],2,(t+.85)*.19,i,kind==='claim'&&n>8?0:-1,{poses:new Map([[0,{kind,age:t,dx:1}],[2,{kind,age:t,dy:1}]]),velocity:players.map(()=>[.6,.1]),ballHeight:.4},n<14?2:3);
 }
}
A.ok(count>1000);console.log('v5.0: 14 motion tracks, two-link limb constraints, 308 animated frames; draw coordinates OK:',count);"""],check=True)


# v5.1 — football intelligence and skill expression, version-gated for old replays.
edit('engine.js','const cfg={version:11','const cfg={version:12')
edit('pitch.js','const motion=cfg.version>=9,','const football=cfg.version>=12,motion=cfg.version>=9,')
# Temporary skill states are held per simulation, not persisted in club data.
edit('pitch.js',' const ball={x:50,y:32,z:0,vx:0,vy:0,vz:0};',''' const ball={x:50,y:32,z:0,vx:0,vy:0,vz:0};
 const moves=new Map();let freshTouch=null;
 function skillMove(p,kind,side=1,duration=3){
  moves.set(p.j,{id:p.id,kind,side,until:tick+duration});
  cue(kind,p,{span:duration,dx:dir(p.i),aimX:dir(p.i),dy:side*.8});
 }
 function currentMove(p){
  const m=moves.get(p.j);return football&&m?.id===p.id&&m.until>=tick?m:null;
 }''')
# First-touch context: retain direction and actual contact point. Cleared on every acquire.
edit('pitch.js','  const received=motion&&!owner&&!kick&&!!flight,contactX=ball.x,contactY=ball.y;','''  const received=motion&&!owner&&!kick&&!!flight,contactX=ball.x,contactY=ball.y;
  const friendly=football&&received&&flight?.pass&&flight.from.i===p.i&&flight.from.j!==p.j;
  freshTouch=null;''')
edit('pitch.js','ball.x=received?contactX:p.x;ball.y=received?contactY:p.y;\n }\n function controlHands','''ball.x=received?contactX:p.x;ball.y=received?contactY:p.y;
  if(friendly&&p.row>0){
   freshTouch={p:p.j,id:p.id,tick};
   const [marker,space]=nearest(live(1-p.i).filter(o=>o.row>0),p);
   const side=marker?(marker.y>p.y?-1:1):(p.y<32?1:-1);
   const oriented=space>1.3&&p.touch>=61;
   if(oriented){skillMove(p,'oriented',side,2);p.vx=p.vx*.72+dir(p.i)*.23;p.vy=p.vy*.8+side*.18;}
   else cue('receive',p,{span:1.2,dx:dir(p.i)});
  }
 }
 function controlHands''')
# Improve carrier choices using real space, pressure and personal preferences.
edit('pitch.js','    if(p.row>0&&norm(p.i,p.x)>82)y=clamp(p.y+(32-p.y)*.35,7,57);','''    if(p.row>0&&norm(p.i,p.x)>82)y=clamp(p.y+(32-p.y)*.35,7,57);
    if(football&&p.row>0){
     const m=currentMove(p);
     if(m?.kind==='dribble'){
      x=clamp(p.x+d*5.2,5,94.5);y=clamp(p.y+m.side*5.7,5,59);
     }else if(m?.kind==='shield'){
      x=clamp(p.x+d*1.1,5,95);y=clamp(p.y+m.side*2.4,5,59);
     }else if(m?.kind==='oriented'){
      x=clamp(p.x+d*5.8,5,95);y=clamp(p.y+m.side*2.5,5,59);
     }else if(gap>4.5&&norm(p.i,p.x)>62){
      // A clear lane into the area is more valuable than a run toward the corner flag.
      y=clamp(p.y+(32-p.y)*.27,5,59);
     }
    }''')
# Shielding only changes access to the ball; never grant tackle immunity.
edit('pitch.js','  const edge=(p.defend-v.touch)*(ratings?.005:.004)+(condition(p)-condition(v))*.002;','''  const protection=football?currentMove(v):null;
  const ballGap=dist(p,ball);
  const protect=football&&protection?.kind==='shield'?clamp(.035+(v.touch-55)*.0015,.015,.11):0;
  const edge=(p.defend-v.touch)*(ratings?.005:.004)+(condition(p)-condition(v))*.002
    -(football?clamp((ballGap-gap)*.055,-.035,.10)+protect:0);''')
# Ball remains on the far foot when shielding; a defender can still reach it.
edit('pitch.js','    const bx=clamp(p.x+dx*carrying,4.25,95.75),by=clamp(p.y+dy*carrying,4.27,59.73);','''    const skill=football?currentMove(p):null;
    const shield=skill?.kind==='shield',feint=skill?.kind==='dribble';
    const offset=shield?.64:feint?.38:0;
    const bx=clamp(p.x+dx*carrying-dy*offset*(skill?.side??1),4.25,95.75),
          by=clamp(p.y+dy*carrying+dx*offset*(skill?.side??1),4.27,59.73);''')
edit('pitch.js','   if(rival&&tackle(rival,p)){write();continue;}','''   if(football&&rival&&p.row>0&&held>=2&&held%3===2&&gap<4.2&&gap>1.15&&!currentMove(p)){
    const [fin,opp,long,creative,dribble,retain]=personality(p);
    const spaceSide=rival.y>p.y?-1:1;
    const canDribble=norm(p.i,p.x)<88&&p.y+spaceSide*4>5&&p.y+spaceSide*4<59;
    const flair=clamp(.10+(dribble-45)*.006+(p.touch-60)*.004,.035,.43);
    if(canDribble&&gap>1.8&&condition(p)>45&&r()<flair)skillMove(p,'dribble',spaceSide,3);
    else if(gap<2.8&&r()<clamp(.12+retain*.003+(p.touch-60)*.002,.08,.51))skillMove(p,'shield',spaceSide,2);
   }
   if(rival&&tackle(rival,p)){write();continue;}''')
# Better shot choice: preserve strong chances, discourage distant blocked attempts.
edit('pitch.js','    const adjusted=improved?(openGoal?Math.max(.88,chance):chance*(lane<.9?.32:range>19?.48:.76)):chance;','''    const adjusted=football?(openGoal?Math.max(.92,chance):lane<1.0?chance*.15:range<15&&angle<11?clamp(chance*1.42+.065,0,.81):chance*(range>20?.27:.65)):improved?(openGoal?Math.max(.88,chance):chance*(lane<.9?.32:range>19?.48:.76)):chance;''')
# A genuine first-time pass or finish requires a just-completed teammate pass.
edit('pitch.js','   const decision=improved?held>=2&&(held%2===0||held>=9):held>=5&&(held%5===0||held>=22);','''   if(football&&freshTouch?.p===p.j&&freshTouch.id===p.id&&tick-freshTouch.tick===1&&p.row>0){
    const danger=range<13&&angle<8&&gap>1.8;
    if(danger&&p.finish>=62&&r()<clamp(.18+(p.finish-60)*.008,.12,.55)){
     shoot(p,false,false,'firstShot');freshTouch=null;write();continue;
    }
    if(gap<4.8&&p.passing>=60&&r()<clamp(.15+(p.vision-60)*.006,.08,.43)){
     const v=pickPass(p);
     if(v&&v.d<23&&v.path>2.1&&v.value>10){pass(p,v,'firstPass');freshTouch=null;write();continue;}
    }
   }
   const decision=improved?held>=2&&(held%2===0||held>=9):held>=5&&(held%5===0||held>=22);''')
# Technique selection, placement and height. Do not change the user's slow passes.
edit('pitch.js','  if(laws)y=32+(y-32)*(.76);','''  if(laws)y=32+(y-32)*(.76);
  const style=!football||pen||header?'standard':source==='firstShot'?'firstShot':distance<16&&pressure>1.8?'placed':distance>19?'power':'low';
  if(football&&!pen&&!header){
   // Target an open side of the actual goal mouth, with bounded technical error.
   const corner=GOAL_Y-BALL_R*Y-.27,side=keeper&&keeper.y>32?-1:1;
   const accuracy=clamp((execution-45)/50,.12,.98);
   const aim=style==='placed'?corner*.94:style==='firstShot'?corner*.83:corner*.79;
   y=32+side*aim+roll(.48+(1-accuracy)*.50);
   y=clamp(y,32-corner,32+corner);
  }''')
edit('pitch.js','  if(r()>on)y=32+(r()<.5?-1:1)*(4.15+r()*(3.25+distance*.21));','''  const targetChance=football&&!pen&&!header?clamp(on+(distance<16&&pressure>2?.16:distance<23?.075:0),.09,.94):on;
  if(r()>targetChance)y=32+(r()<.5?-1:1)*(4.15+r()*(3.25+distance*.21));''')
edit('pitch.js','  const elevation=y>27&&y<37&&r()<.11?4.3:(distance>=23?2.45:1.55);','''  const elevation=y>27&&y<37&&r()<.11?4.3:(distance>=23?2.45:1.55);
  const shotHeight=football&&!pen&&!header?(style==='placed'?.55:style==='low'?.35:style==='firstShot'?.9:1.7):physical&&close?1.0:elevation;''')
edit('pitch.js',"cue(pen?'penalty':header?'header':'shot',p,{dx:dir(p.i),dy:y-ball.y,aimX:gx(p.i)-ball.x,span:4});","cue(pen?'penalty':header?'header':style==='standard'?'shot':style+'Shot'.replace('ShotShot','Shot'),p,{dx:dir(p.i),dy:y-ball.y,aimX:gx(p.i)-ball.x,span:4});")
# Explicit cue names, preserve original shot label for older versions.
edit('pitch.js',"style+'Shot'.replace('ShotShot','Shot')","(style==='firstShot'?'firstShot':style+'Shot')")
edit('pitch.js','height:physical&&close?1.0:elevation,power:pen?13:9.3+execution*.050','height:shotHeight,power:pen?13:9.3+execution*.050')
# Extra short-pass selection and cue without changing calibrated launch formula.
edit('pitch.js',"const show=kind==='keeperThrow'?", "const show=football&&kind==='firstPass'?'firstPass':kind==='keeperThrow'?")
# Use animation metadata only, no clock or speed adjustments.
edit('match-2d.js','const tracks={','''const tracks={
 dribble:[[0,0,.14,-.12,.35,0],[.45,-.4,.32,.28,.55,0],[1,.6,.22,-.28,.45,0],[1.65,.35,.12,.15,.25,0],[2.5,0,0,0,0,0]],
 shield:[[0,0,.3,.2,.6,0],[.65,.12,.5,.28,.82,0],[1.3,.05,.35,.12,.6,0],[2,0,0,0,0,0]],
 oriented:[[0,.55,.18,-.16,.22,0],[.4,.4,.12,.23,.35,0],[1.15,.12,.05,.12,.15,0],[1.8,0,0,0,0,0]],
 firstPass:[[-.2,0,0,0,0,0],[0,.92,.16,.12,.35,0],[.4,.42,.1,.08,.2,0],[.85,0,0,0,0,0]],
 firstShot:[[-.2,0,0,0,0,0],[0,1.35,.4,.25,.6,0],[.45,.82,.22,.15,.3,0],[1.2,0,0,0,0,0]],
 placedShot:[[-.65,0,0,0,0,0],[-.25,-.6,.15,-.12,.25,0],[0,1.1,.3,.18,.4,0],[.5,.55,.12,.1,.2,0],[1.3,0,0,0,0,0]],
 lowShot:[[-.55,0,0,0,0,0],[-.25,-.8,.22,-.12,.3,0],[0,1.4,.28,.25,.5,0],[.5,.7,.15,.14,.25,0],[1.5,0,0,0,0,0]],''')
edit('match-2d.js',"const aliases={penalty:'shot'","const aliases={powerShot:'shot',penalty:'shot'")
# Add new cue anticipation without changing playback rate.
edit('match.js',"const early=['shot','penalty','cross','loft','corner','freeKick','clear','keeperKick'].includes(q.kind)?.85:['pass','cutback','keeperThrow','throw','header'].includes(q.kind)?.65:0","const early=['shot','penalty','cross','loft','corner','freeKick','clear','keeperKick','powerShot'].includes(q.kind)?.85:['pass','cutback','keeperThrow','throw','header','placedShot','lowShot'].includes(q.kind)?.65:['firstPass','firstShot'].includes(q.kind)?.20:0")
edit('sw.js','banco-jogo-v50','banco-jogo-v51')
for js in root.glob('*.js'):
 subprocess.run(['node','--check',str(js)],check=True)
# Benchmark matching teams and seeds across version 11 and 12; ensure real cues are generated.
subprocess.run(['node','-e',"""const A=require('node:assert/strict'),P=require('./public/pitch.js'),E=require('./public/engine.js'),V=require('./public/match-2d.js');
const s=E.fresh(312);E.choose(s,'pt1');const f=E.next(s);
const template=[f.home,f.away].map(id=>{const t=E.team(s,id);const xi=E.lineup(t);return {id,name:t.name,tactic:'equilibrada',xi,bench:t.roster.filter(p=>!xi.some(x=>x.id===p.id)).map(p=>({...p,slot:p.pos}))}});
const reports={},counts={};const N=16;
for(const version of [11,12]){
 let goals=0,shots=0,on=0,passes=0,completed=0;
 for(let seed=1;seed<=N;seed++){
  const cfg={version,seed:seed*14173,sides:structuredClone(template)};
  if(seed%4===0)cfg.sides[0].tactic='posse';if(seed%4===1)cfg.sides[0].tactic='direto';
  const a=P.simulate(cfg,true),b=P.simulate(cfg);
  A.deepEqual(a.score,b.score);A.deepEqual(a.stats,b.stats);A.ok(a.precise.every(Number.isFinite));
  A.equal(a.stats[0].poss+a.stats[1].poss,100);
  for(const t of a.stats){A.ok(t.passes>=t.complete);A.ok(t.shots>=t.on);passes+=t.passes;completed+=t.complete;shots+=t.shots;on+=t.on;}
  goals+=a.score[0]+a.score[1];
  if(version===12)for(const q of a.cues)counts[q.kind]=(counts[q.kind]||0)+1;
 }
 reports[version]={goals:goals/N,shots:shots/N,on:on/N,completion:completed/Math.max(1,passes)};
}
for(const kind of ['dribble','shield','oriented','firstPass','firstShot','placedShot','lowShot','powerShot']){
 A.ok(V.motionTrack(kind,0).some(x=>Math.abs(x)>.01));
 A.ok((counts[kind]||0)>0,'missing simulated cue '+kind);
}
A.ok(reports[12].goals>=reports[11].goals,'goals regression');
const positions=Array.from({length:22},(_,j)=>[j,j===5?25:j===6?50:12+j%11*6,j===5||j===6?32:j<11?7:57]);
const scenario={owner:5,positions,launch:{x:50,y:32,power:11,height:0,target:6}};
const run=version=>P.simulate({version,seed:14173,sides:structuredClone(template)},true,scenario);
const a=run(11),b=run(12);A.equal(a.precise[44],b.precise[44]);A.equal(a.precise[45],b.precise[45]);
console.log('v5.1 benchmark (16 matches per version)',JSON.stringify(reports),'real cues',JSON.stringify(Object.fromEntries(['dribble','shield','oriented','firstPass','firstShot','placedShot','lowShot','powerShot'].map(k=>[k,counts[k]||0]))),'pass launch unchanged');"""],check=True)


# v5.2 — coordinated team tactics, deterministic and versioned for previous replays.
edit('engine.js','const cfg={version:12','const cfg={version:13')
edit('pitch.js','const football=cfg.version>=12,','const collective=cfg.version>=13,football=cfg.version>=12,')
edit('pitch.js',' const moves=new Map();let freshTouch=null;',''' const moves=new Map();let freshTouch=null;
 let combination=null,teamPlan=null,transition={side:-1,until:-1,x:50,y:32},lastControl=-1;
 const collectiveStats={triangles:0,depthRuns:0,overlaps:0,pressPairs:0,counters:0,returnAttempts:0,returnCompleted:0,switches:0};
 function channelClear(i,a,b){
  const dx=b.x-a.x,dy=b.y-a.y,den=dx*dx+dy*dy||1;
  let gap=12;
  for(const o of live(1-i)){
   const t=((o.x-a.x)*dx+(o.y-a.y)*dy)/den;
   if(t>.12&&t<.96)gap=Math.min(gap,D(o.x-a.x-t*dx,o.y-a.y-t*dy));
  }
  return gap;
 }
 function activeCombination(i){
  if(!collective||!combination||combination.i!==i||combination.until<tick)return null;
  const a=ps[combination.from],b=ps[combination.to];
  if(a.out||b.out||a.id!==combination.fromId||b.id!==combination.toId||kick)return null;
  return combination;
 }
 // Select distinct players and legal destination lanes, once per planning interval.
 function makeTeamPlan(i,carrier){
  const side=dir(i),cx=norm(i,carrier.x),line=limitOffside(i),mode=C[i].tactic;
  const list=live(i).filter(q=>q!==carrier&&q.row>0),opps=live(1-i);
  const desired=new Map(),used=new Set();
  const near=nearest(opps,carrier)[0],freeSide=near&&near.y>carrier.y?-1:1;
  function assign(role,tx,ty,eligible,weight){
   const legalX=norm(i,clamp(Math.min(tx,line-.85),7,93)),legalY=clamp(ty,6,58);
   const target={x:legalX,y:legalY};
   const options=list.filter(q=>!used.has(q.j)&&eligible(q)).map(q=>{
    const distance=dist(q,target),space=nearest(opps,target)[1];
    return {q,score:-distance+weight(q)+Math.min(space,6)*.3};
   }).sort((a,b)=>b.score-a.score||a.q.j-b.q.j);
   if(!options.length)return false;
   const q=options[0].q;used.add(q.j);desired.set(q.j,{id:q.id,role,x:legalX,y:legalY});return true;
  }
  const quick=transition.side===i&&transition.until>=tick&&mode==='contra';
  const base=mode==='posse'?6:8;
  // Two support angles plus a third player ahead; choose by formation and distance.
  const a=assign('support',cx-base*.65,carrier.y+freeSide*8,q=>q.row>=2,q=>q.row===2?5:0);
  const b=assign('triangle',cx+3,carrier.y-freeSide*10,q=>q.row>=2,q=>q.row===2?4:0);
  if(a&&b)collectiveStats.triangles++;
  if(assign('depth',cx+(quick?17:mode==='direto'?14:10),carrier.y+freeSide*5,q=>q.row===3,q=>(q.pace-60)*.08))collectiveStats.depthRuns++;
  // Only one wide defender overlaps, with at least two other defenders in cover.
  const defenders=list.filter(q=>q.row===1),wide=carrier.y<19?-1:carrier.y>45?1:0;
  if(wide&&cx>43&&cx<79&&defenders.length>=3&&mode!=='contra'){
   if(assign('overlap',cx+9,wide<0?6.5:57.5,q=>q.row===1&&(q.ay-32)*wide>9,q=>(q.pace-60)*.10))collectiveStats.overlaps++;
  }
  if(quick)collectiveStats.counters++;
  return {i,carrier:carrier.j,id:carrier.id,until:tick+5,half,desired};
 }''')
# Clear combination/transition state at dead balls, including half-time and offside.
edit('pitch.js',' function restart(kind,i,x,y,delay,override=null){',''' function restart(kind,i,x,y,delay,override=null){
  if(collective){combination=null;teamPlan=null;transition={side:-1,until:-1,x,y};lastControl=-1;}''')
# Confirm return passes only on actual completed reception (not merely attempted actions).
edit('pitch.js','  if(friendly&&p.row>0){\n   freshTouch={p:p.j,id:p.id,tick};','''  if(collective){
   if(lastControl>=0&&lastControl!==p.i){
    transition={side:p.i,until:tick+7,x:p.x,y:p.y};combination=null;teamPlan=null;
   }
   lastControl=p.i;
   const c=activeCombination(p.i);
   if(c&&c.returning&&p.j===c.from&&friendly){
    collectiveStats.returnCompleted++;cue('oneTwo',p,{span:1.6,dx:dir(p.i)});combination=null;
   }else if(c&&friendly&&p.j!==c.to){combination=null;}
  }
  if(friendly&&p.row>0){
   freshTouch={p:p.j,id:p.id,tick};''')
# Shape plan updates only when needed; maintain formation while ball is travelling.
edit('pitch.js','  const possession=owner?.i??kick?.i??flight?.from.i??turnSide;\n  const pressing=', '''  const possession=owner?.i??kick?.i??flight?.from.i??turnSide;
  if(collective){
   if(kick||handling){teamPlan=null;}
   else if(owner&&owner.row>0&&(!teamPlan||teamPlan.i!==owner.i||teamPlan.carrier!==owner.j||teamPlan.id!==owner.id||teamPlan.half!==half||teamPlan.until<tick))teamPlan=makeTeamPlan(owner.i,owner);
   else if(teamPlan&&(teamPlan.i!==possession||teamPlan.until<tick))teamPlan=null;
  }
  const pressing=''')
edit('pitch.js',"return choices.slice(0,C[i].tactic==='pressao'&&possession!==i?2:1).map(z=>z.p.j);",'''if(collective&&possession!==i&&owner&&!kick&&choices.length>1){
    const mode=C[i].tactic,first=choices[0].p,zone=norm(i,owner.x);
    // Primary presser approaches ball. A second player screens the nearest outlet.
    const options=choices.slice(1).filter(z=>z.p.row>1&&z.d<19&&condition(z.p)>48&&dist(z.p,first)>3);
    const second=options.sort((a,b)=>a.d-b.d||a.p.j-b.p.j)[0];
    const trigger=mode==='pressao'&&zone>22||mode!=='contra'&&zone>28&&zone<72&&Math.abs(owner.y-32)>13&&choices[0].d<5;
    if(trigger&&second){collectiveStats.pressPairs++;return [first.j,second.p.j];}
    return [first.j];
   }
   return choices.slice(0,C[i].tactic==='pressao'&&possession!==i?2:1).map(z=>z.p.j);''')
# Apply assigned runs and defensive recovery before existing receiver/set-piece overrides.
edit('pitch.js','    const rank=pressing[p.i].indexOf(p.j);','''    if(collective&&!kick){
     const assignment=teamPlan?.i===p.i&&own?teamPlan.desired.get(p.j):null;
     if(assignment&&assignment.id===p.id&&owner!==p){
      const blend=assignment.role==='overlap'?.83:assignment.role==='depth'?.74:.64;
      x=x*(1-blend)+assignment.x*blend;y=y*(1-blend)+assignment.y*blend;
     }
     const combo=activeCombination(p.i);
     if(combo&&own&&p.j===combo.from&&!combo.returning&&owner!==p){
      const line=limitOffside(p.i),advance=Math.min(line-.85,combo.x+9);
      x=norm(p.i,clamp(advance,7,93));y=clamp(combo.y+combo.side*3.5,6,58);
     }
     if(!own&&owner){
      // Keep cover behind the ball and recover centrally on losing possession.
      const lost=transition.side===owner.i&&transition.until>=tick;
      if(p.row===1||p.row===2){
       const cover=bx-(p.row===1?8:3);
       x=norm(p.i,Math.min(norm(p.i,x),clamp(cover,7,85)));
       y=clamp(32+(y-32)*(lost?.86:.95),6,58);
      }
     }
    }
    const rank=pressing[p.i].indexOf(p.j);''')
edit('pitch.js','     y=ball.y+(rank?(p.ay<ball.y?-3.5:3.5):0);','''     y=ball.y+(rank?(p.ay<ball.y?-3.5:3.5):0);
     if(collective&&rank===1&&owner&&owner.i!==p.i){
      const outlets=live(owner.i).filter(q=>q!==owner&&q.row>0&&dist(q,owner)<21)
       .map(q=>({q,value:dist(q,owner)+dist(q,p)*.45})).sort((a,b)=>a.value-b.value||a.q.j-b.q.j);
      const outlet=outlets[0]?.q;
      if(outlet){x=owner.x+(outlet.x-owner.x)*.44;y=owner.y+(outlet.y-owner.y)*.44;}
      else{x=ball.x-d*3.8;y=clamp(ball.y+(p.ay<ball.y?-4.5:4.5),6,58);}
     }''')
# Return-pass scoring, switch of play, and preferred triangle support options.
edit('pitch.js',"const d=dist(q,p);if(d<(kind==='kickoff'?1.5:5)","const d=dist(q,p);if(d<(kind==='kickoff'?1.5:collective&&!kind?3.4:5)")
edit('pitch.js','   const tx=clamp(q.x+clamp(q.tx-q.x,-3,3)*.65,5,95);\n   const ty=clamp(q.y+clamp(q.ty-q.y,-3,3)*.55,5,59);','''   const plan=collective&&!kind&&teamPlan?.i===p.i?teamPlan.desired.get(q.j):null;
   const lead=plan?.role==='depth'||plan?.role==='overlap'?3.8:3;
   const tx=clamp(q.x+clamp(q.tx-q.x,-lead,lead)*.65,5,95);
   const ty=clamp(q.y+clamp(q.ty-q.y,-3,3)*.55,5,59);''')
edit('pitch.js',"   v.value+=(kind==='corner'","""   if(collective&&!kind&&!forced){
    const combo=activeCombination(p.i),forward=(tx-p.x)*side;
    if(combo&&!combo.returning&&p.j===combo.to&&q.j===combo.from&&v.d<25&&v.path>2.0&&v.openness>1.8)v.value+=12+Math.max(0,forward)*.35;
    if(plan&&v.path>2.4&&v.openness>2.0){
     if(plan.role==='support'||plan.role==='triangle')v.value+=mode==='posse'?4:2;
     if(plan.role==='depth'||plan.role==='overlap')v.value+=forward>2?(mode==='contra'||mode==='direto'?5:3):0;
    }
    // Switch to the opposite flank only when the ball side is crowded.
    const crowded=opps.filter(o=>Math.abs(o.y-p.y)<12&&Math.abs(o.x-p.x)<16).length;
    if(crowded>=3&&Math.abs(p.y-32)>9&&(p.y-32)*(ty-32)<0&&v.openness>4&&v.path>2.7)v.value+=4.5;
   }
   v.value+=(kind==='corner'""")
# Plan a one-two only when a normal forward outlet can return it into genuine space.
edit('pitch.js'," function pass(p,v,kind=''){\n",''' function pass(p,v,kind=''){
  if(collective&&(!kind||kind==='firstPass')&&p.row>0&&v.q.row>0){
   const combo=activeCombination(p.i),forward=(v.q.x-p.x)*dir(p.i),distance=dist(p,v.q);
   if(combo&&!combo.returning&&p.j===combo.to&&v.q.j===combo.from){
    combo.returning=true;collectiveStats.returnAttempts++;cue('returnPass',p,{span:1.8,aimX:v.tx-p.x,dy:v.ty-p.y});
   }else{
    const open=nearest(live(1-p.i),p)[1],line=limitOffside(p.i);
    if(!combo&&distance>=4&&distance<=19&&v.path>2.2&&forward>-4&&norm(p.i,p.x)<line-5&&open>1.6&&p.vision>=55){
     const side=v.q.y>p.y?-1:1,depth=Math.min(line-.8,norm(p.i,p.x)+9);
     const target={x:norm(p.i,depth),y:clamp(p.y+side*3.5,6,58)};
     if(channelClear(p.i,v.q,target)>2.0)combination={i:p.i,from:p.j,to:v.q.j,fromId:p.id,toId:v.q.id,x:norm(p.i,p.x),y:p.y,side,until:tick+13,returning:false};
    }
   }
   if(Math.abs(p.y-32)>9&&(p.y-32)*(v.ty-32)<0&&Math.abs(v.ty-p.y)>23)collectiveStats.switches++;
  }
''')
# Tactical metadata is additive, available on recorded games for analysis and tests.
edit('pitch.js','notices,cues,subEvents,step:STEP','notices,cues,subEvents,...(collective?{collectiveStats}:{}),step:STEP')
# New cues are only animations; no change to simulation clock or speed.
edit('match-2d.js',"const aliases={powerShot:'shot'","const aliases={returnPass:'pass',oneTwo:'oriented',powerShot:'shot'")
edit('sw.js','banco-jogo-v51','banco-jogo-v52')
for js in root.glob('*.js'):
 subprocess.run(['node','--check',str(js)],check=True)
# Paired deterministic comparisons, multiple tactics, completed combinations, pass speed.
subprocess.run(['node','-e',"""const A=require('node:assert/strict'),P=require('./public/pitch.js'),E=require('./public/engine.js'),V=require('./public/match-2d.js');
const s=E.fresh(312);E.choose(s,'pt1');const f=E.next(s);
const template=[f.home,f.away].map(id=>{const t=E.team(s,id);const xi=E.lineup(t);return {id,name:t.name,tactic:'equilibrada',xi,bench:t.roster.filter(p=>!xi.some(x=>x.id===p.id)).map(p=>({...p,slot:p.pos}))}});
const reports={},tot={};const N=20;
for(const version of [12,13]){
 let goals=0,shots=0,passes=0,complete=0,offsides=0;
 for(let seed=1;seed<=N;seed++){
  const cfg={version,seed:seed*14173,sides:structuredClone(template)};
  cfg.sides[0].tactic=['equilibrada','posse','direto','pressao','contra'][seed%5];
  cfg.sides[1].tactic=['equilibrada','contra','pressao','posse','direto'][(seed+2)%5];
  const a=P.simulate(cfg,true),b=P.simulate(cfg);
  A.deepEqual(a.score,b.score);A.deepEqual(a.stats,b.stats);A.ok(a.precise.every(Number.isFinite));
  A.equal(a.stats[0].poss+a.stats[1].poss,100);
  for(const t of a.stats){A.ok(t.passes>=t.complete);A.ok(t.shots>=t.on);passes+=t.passes;complete+=t.complete;shots+=t.shots;offsides+=t.offsides;}
  goals+=a.score[0]+a.score[1];
  if(version===13){A.ok(a.collectiveStats);for(const [k,v] of Object.entries(a.collectiveStats))tot[k]=(tot[k]||0)+v;}
 }
 reports[version]={goals:goals/N,shots:shots/N,completion:complete/Math.max(1,passes),offsides:offsides/N};
}
for(const k of ['triangles','depthRuns','overlaps','pressPairs','counters','returnAttempts','returnCompleted','switches'])A.ok(tot[k]>0,'missing collective action '+k);
A.ok(tot.returnCompleted<=tot.returnAttempts);
A.ok(reports[13].completion>.55,'pass completion regression');
A.ok(V.motionTrack('returnPass',0).some(x=>Math.abs(x)>.01));
A.ok(V.motionTrack('oneTwo',0).some(x=>Math.abs(x)>.01));
const positions=Array.from({length:22},(_,j)=>[j,j===5?25:j===6?50:12+j%11*6,j===5||j===6?32:j<11?7:57]);
const scenario={owner:5,positions,launch:{x:50,y:32,power:11,height:0,target:6}};
const run=version=>P.simulate({version,seed:14173,sides:structuredClone(template)},true,scenario);
const a=run(12),b=run(13);A.equal(a.precise[44],b.precise[44]);A.equal(a.precise[45],b.precise[45]);
console.log('v5.2 benchmark (20 matches per version)',JSON.stringify(reports),'collective actions',JSON.stringify(tot),'pass launch unchanged');"""],check=True)


# v5.3 — coach instructions, individual roles and deterministic live tactical changes.
# Old saved matches (versions <=13) retain their original simulation.
edit('engine.js','const cfg={version:13','const cfg={version:14')
edit('pitch.js',' function simulate(cfg,record=false,scenario=null){',' function simulate(cfg,record=false,scenario=null){') if False else None
edit('pitch.js','function simulate(cfg,record=false,scenario=null){','''const TACTICAL_FIELDS={
 mentality:{label:'Mentalidade',options:['Defensiva','Equilibrada','Ofensiva']},
 line:{label:'Linha defensiva',options:['Baixa','Normal','Alta']},
 pressure:{label:'Pressão',options:['Contida','Normal','Intensa']},
 width:{label:'Largura',options:['Estreita','Normal','Larga']},
 tempo:{label:'Ritmo de circulação',options:['Paciente','Normal','Rápido']}
};
const INDIVIDUAL_ROLES={auto:'Automático',stay:'Ficar atrás',advance:'Subir e desmarcar',wide:'Abrir nas alas',inside:'Jogar por dentro',support:'Apoiar o portador',press:'Pressionar mais'};
function normalizeTactics(raw){
 const out={players:{}};
 for(const k of Object.keys(TACTICAL_FIELDS)){const v=Number(raw?.[k]);out[k]=[-1,0,1].includes(v)?v:0;}
 for(const [id,role] of Object.entries(raw?.players||{}).slice(0,40)){
  if(typeof id==='string'&&id.length<=80&&!['__proto__','constructor','prototype'].includes(id)&&Object.hasOwn(INDIVIDUAL_ROLES,role)&&role!=='auto')out.players[id]=role;
 }
 return out;
}
function simulate(cfg,record=false,scenario=null){''')
edit('pitch.js','const collective=cfg.version>=13,','const customTactics=cfg.version>=14,collective=cfg.version>=13,')
edit('pitch.js',' const moves=new Map();let freshTouch=null;',''' const moves=new Map();let freshTouch=null;
 const tactics=cfg.sides.map(t=>normalizeTactics(customTactics?t.instructions:null));
 const orders=customTactics&&Array.isArray(cfg.tacticalChanges)?cfg.tacticalChanges.slice(0,40)
  .filter(q=>q&&Number.isInteger(q.tick)&&q.tick>0&&q.tick<3200&&(q.side===0||q.side===1))
  .map(q=>({tick:q.tick,side:q.side,instructions:normalizeTactics(q.instructions)}))
  .sort((a,b)=>a.tick-b.tick):[];
 let orderIndex=0;
 const instruction=p=>customTactics?(tactics[p.i].players[p.id]||'auto'):'auto';''')
# Team-plan width and depth choices are controlled by the trainer; neutral settings preserve v5.2.
edit('pitch.js',"  const base=mode==='posse'?6:8;","  const base=(mode==='posse'?6:8)*(customTactics?1+tactics[i].width*.20:1);")
edit('pitch.js',"cx+(quick?17:mode==='direto'?14:10)","cx+(quick?17:mode==='direto'?14:10)+(customTactics?tactics[i].mentality*3:0)")
edit('pitch.js',"if(wide&&cx>43&&cx<79&&defenders.length>=3&&mode!=='contra'){","if(wide&&cx>43&&cx<79&&defenders.length>=3&&mode!=='contra'&&(!customTactics||tactics[i].mentality>=0)){")
# Pressing selection: explicit settings tune the collective trigger and individual pressure priority.
edit('pitch.js','const choices=live(i).filter(q=>q.row>0).map(p=>({p,d:dist(p,ref)+(p.row===1&&norm(i,ref.x)>56?5:0)})).sort((a,b)=>a.d-b.d);','''const choices=live(i).filter(q=>q.row>0).map(p=>({p,d:dist(p,ref)+(p.row===1&&norm(i,ref.x)>56?5:0)+(instruction(p)==='press'?-3:instruction(p)==='stay'?3:0)})).sort((a,b)=>a.d-b.d);''')
edit('pitch.js',"const trigger=mode==='pressao'&&zone>22||mode!=='contra'&&zone>28&&zone<72&&Math.abs(owner.y-32)>13&&choices[0].d<5;","""const normalTrigger=mode==='pressao'&&zone>22||mode!=='contra'&&zone>28&&zone<72&&Math.abs(owner.y-32)>13&&choices[0].d<5;
    const intensity=customTactics?tactics[i].pressure:0;
    const trigger=intensity<0?false:intensity>0?zone>16&&choices[0].d<16:normalTrigger;""")
# Tactical shape applies after collective roles, but before existing pressing/receiver/dead-ball overrides.
edit('pitch.js','    const rank=pressing[p.i].indexOf(p.j);','''    if(customTactics&&!kick&&owner!==p){
     const t=tactics[p.i],role=instruction(p),line=limitOffside(p.i);
     let depth=norm(p.i,x),lateral=y;
     if(own){
      depth+=t.mentality*(p.row===1?2.1:4.2);
      if(role==='stay')depth=Math.min(depth,bx-11,p.ax+10);
      if(role==='advance')depth+=p.row===1?7:4.8;
      if(role==='support'&&owner){
       const ox=norm(p.i,owner.x),sy=p.ay<owner.y?-1:1;
       depth=depth*.35+(ox-4)*.65;lateral=lateral*.35+clamp(owner.y+sy*8,6,58)*.65;
      }
     }else{
      depth+=t.mentality*(p.row===3?2.5:1.6);
      if(p.row===1)depth+=t.line*6.4;
      else if(p.row===2)depth+=t.line*3.1;
      if(role==='stay')depth-=3;
     }
     if(t.width!==0)lateral=32+(lateral-32)*(1+t.width*.22);
     if(role==='wide')lateral=p.ay<32?Math.min(lateral,11):p.ay>32?Math.max(lateral,53):p.j%2?10:54;
     if(role==='inside')lateral=32+(lateral-32)*.55;
     // Only actively adjusted positions are re-clamped; neutral configuration is unchanged.
     if(depth!==norm(p.i,x))x=norm(p.i,clamp(own&&line<100?Math.min(depth,line-.8):depth,6,93));
     if(lateral!==y)y=clamp(lateral,5.5,58.5);
    }
    const rank=pressing[p.i].indexOf(p.j);''')
edit('pitch.js','     x=ball.x+(rank?d*2:0);','''     x=ball.x+(rank?d*2:0);
     if(customTactics&&rank===0&&owner&&owner.i!==p.i&&tactics[p.i].pressure<0&&dist(p,owner)>2.2)x=ball.x-d*1.9;''')
# Passing rhythm is a decision preference, not the physical flight speed or TV playback clock.
edit('pitch.js',"    if(crowded>=3&&Math.abs(p.y-32)>9&&(p.y-32)*(ty-32)<0&&v.openness>4&&v.path>2.7)v.value+=4.5;","""    if(crowded>=3&&Math.abs(p.y-32)>9&&(p.y-32)*(ty-32)<0&&v.openness>4&&v.path>2.7)v.value+=4.5;
    if(customTactics){
     const t=tactics[p.i],role=instruction(q);
     v.value+=t.mentality*forward*.15+t.tempo*forward*.11+t.tempo*(v.d-15)*.12;
     if(t.tempo<0&&v.d<19&&v.path>2)v.value+=2.6;
     if(role==='support'&&v.d<16&&v.path>2)v.value+=3.0;
     if(role==='advance'&&forward>3&&v.path>2.1)v.value+=2.5;
     if(role==='wide'&&Math.abs(ty-32)>17&&v.path>2.3)v.value+=1.8;
    }""")
edit('pitch.js','   const decision=improved?held>=2&&(held%2===0||held>=9):held>=5&&(held%5===0||held>=22);','''   const tempo=customTactics?tactics[p.i].tempo:0;
   const decision=customTactics&&tempo!==0?(tempo>0?held>=1:held>=3&&(held%3===0||held>=10)):improved?held>=2&&(held%2===0||held>=9):held>=5&&(held%5===0||held>=22);''')
edit('pitch.js','if(r()<adjusted){shoot(p);write();continue;}','if(r()<(customTactics?clamp(adjusted*(1+tactics[p.i].mentality*.12),0,.98):adjusted)){shoot(p);write();continue;}')
# Important: neutral mentality does not clamp the old probability differently.
edit('pitch.js','customTactics?clamp(adjusted*(1+tactics[p.i].mentality*.12),0,.98):adjusted','customTactics&&tactics[p.i].mentality!==0?clamp(adjusted*(1+tactics[p.i].mentality*.12),0,.98):adjusted')
# The order affects only the next unplayed simulation tick. No RNG is consumed by the order itself.
edit('pitch.js','  keepShape();\n  if(kick){','''  while(orderIndex<orders.length&&orders[orderIndex].tick===tick){
   const order=orders[orderIndex++];tactics[order.side]=order.instructions;teamPlan=null;
   if(combination?.i===order.side)combination=null;
   if(record)notices.push({tick,type:'AJUSTE TÁTICO',msg:'Novas instruções de '+C[order.side].name+'.',i:order.side});
  }
  keepShape();
  if(kick){''')
edit('pitch.js','return {simulate,traits,personality,BEHAVIOURS,FIELD','return {simulate,traits,personality,BEHAVIOURS,TACTICAL_FIELDS,INDIVIDUAL_ROLES,normalizeTactics,FIELD')
# Pass both initial orders and scheduled in-match changes through the career engine.
# The same saved match configuration is used by simulation, recording and replay.
edit('engine.js','function sim(s,f){','function sim(s,f,tacticalChanges=[]){')
edit('engine.js','const cfg={version:14,seed:1+Math.floor(rnd(s)*4294967294),sides:','const cfg={version:14,seed:1+Math.floor(rnd(s)*4294967294),...((hm||am)&&tacticalChanges.length?{tacticalChanges:tacticalChanges.map(q=>({tick:q.tick,side:hm?0:1,instructions:PitchAI.normalizeTactics(q.instructions)}))}:{}),sides:')
edit('engine.js','return {id:t.id,name:t.name,tactic:user?s.tactic:t.base>=73?','return {id:t.id,name:t.name,...(user?{instructions:PitchAI.normalizeTactics(s.instructions)}:{}),tactic:user?s.tactic:t.base>=73?')
edit('engine.js','function play(s){if(!s.me||ended(s))return null;','function play(s,tacticalChanges=[]){if(!s.me||ended(s))return null;')
edit('engine.js','games.push({...sim(s,f),lg:l.id})','games.push({...sim(s,f,tacticalChanges),lg:l.id})')
edit('engine.js','return {LEAGUES,POS,FORM,TACTICS,TRAIN,personality','return {LEAGUES,POS,FORM,TACTICS,TRAIN,TACTICAL_FIELDS:PitchAI.TACTICAL_FIELDS,INDIVIDUAL_ROLES:PitchAI.INDIVIDUAL_ROLES,normalizeTactics:PitchAI.normalizeTactics,personality')
# Management UI: all fields save directly into the existing career.
edit('app.js','function squad(){','''function tacticalPanel(t){
 const v=E.normalizeTactics(s.instructions),fields=Object.entries(E.TACTICAL_FIELDS).map(([k,f])=>
  '<label>'+H(f.label)+'<select data-tactical-field="'+k+'">'+f.options.map((name,i)=>'<option value="'+(i-1)+'" '+(v[k]===i-1?'selected':'')+'>'+H(name)+'</option>').join('')+'</select></label>').join('');
 const rows=E.lineup(t,s.formation).map(p=>'<label class="tactical-player"><span>'+H(p.name)+' <small>'+H(p.slot)+'</small></span><select data-tactical-player="'+H(p.id)+'">'+opt(E.INDIVIDUAL_ROLES,v.players[p.id]||'auto')+'</select></label>').join('');
 return panel('Instruções táticas','<p class="note">Personaliza o estilo base. O ritmo altera as decisões de passe, não a velocidade de visualização nem a força da bola.</p><div class="tactical-grid">'+fields+'</div><details class="tactical-individual"><summary>Instruções individuais do onze inicial</summary><div class="tactical-players">'+rows+'</div></details><button class="btn secondary" type="button" data-act="reset-tactics">Repor instruções</button>','<span class="pill">5.3</span>');
}
function squad(){''')
edit('app.js'," panel('Jogadores',choicePos('squad-filter'"," tacticalPanel(t)+panel('Jogadores',choicePos('squad-filter'")
edit('app.js',"if(a==='tab'){tab=k;render(true)}","if(a==='reset-tactics'){s.instructions=E.normalizeTactics(null);save();render();notify('Instruções repostas.')}else if(a==='tab'){tab=k;render(true)}")
edit('app.js',"if(el.id==='behaviour-filter'){","if(el.dataset.tacticalField&&Object.hasOwn(E.TACTICAL_FIELDS,el.dataset.tacticalField)){s.instructions=E.normalizeTactics({...E.normalizeTactics(s.instructions),[el.dataset.tacticalField]:Number(el.value)});save();}else if(el.dataset.tacticalPlayer&&Object.hasOwn(E.INDIVIDUAL_ROLES,el.value)){const q=E.normalizeTactics(s.instructions);q.players[el.dataset.tacticalPlayer]=el.value;s.instructions=E.normalizeTactics(q);save();}else if(el.id==='behaviour-filter'){")
# Pre-round snapshot supports transactional re-simulation. Never apply a revised career unless the
# match viewer has verified that its complete already-played prefix is identical.
edit('app.js','function watch(g,replay){','function watch(g,replay,preRound=null){')
edit('app.js'," window.MatchViewer.open(target,g,[E.team(s,g.mine.home),E.team(s,g.mine.away)],replay,()=>{if(!replay){render(true);document.querySelector('[data-act=replay]')?.focus();}});",''' const side=g.mine.home===s.me?0:1;
 const controls=!replay&&preRound&&g.mine.match?.pitch?.version>=14?{
  side,initial:E.normalizeTactics(preRound.instructions),
  roster:[...g.mine.match.pitch.sides[side].xi,...g.mine.match.pitch.sides[side].bench],
  prepare(changes){
   const trial=JSON.parse(JSON.stringify(preRound)),next=E.play(trial,changes);
   if(!next?.mine?.match?.pitch)return null;
   const live=PitchAI.simulate(next.mine.match.pitch,true);
   const instructions=changes[changes.length-1]?.instructions;
   trial.instructions=E.normalizeTactics(instructions);
   return {live,commit(){s=trial;historyIndex=0;save();}};
  }
 }:null;
 window.MatchViewer.open(target,g,[E.team(s,g.mine.home),E.team(s,g.mine.away)],replay,()=>{if(!replay){render(true);document.querySelector('[data-act=replay]')?.focus();}},controls);''')
edit('app.js',"else if(a==='play'||a==='quick'){const g=E.play(s);if(g){historyIndex=0;save();if(a==='play'&&g.mine.match)watch(g,false);","else if(a==='play'||a==='quick'){const preRound=a==='play'?JSON.parse(JSON.stringify(s)):null,g=E.play(s);if(g){historyIndex=0;save();if(a==='play'&&g.mine.match)watch(g,false,preRound);")
# Match viewer: keep the actual playback state; replace only the validated future recording.
edit('match.js','function open(dialog,g,teams,replay,onClose){','function open(dialog,g,teams,replay,onClose,tacticalControls=null){')
edit('match.js',' const f=g.mine,{players,events,live}=build(f),laws=(f.match.pitch?.version||0)>=4,m=dimensions(laws);',' const f=g.mine,{players,events,live:initialLive}=build(f),laws=(f.match.pitch?.version||0)>=4,m=dimensions(laws);\n let live=initialLive;')
edit('match.js',' const moments=live?Array.from({length:live.end+1},()=>[]):null;\n if(moments){',''' let moments=null;
 function rebuildMoments(){
  moments=live?Array.from({length:live.end+1},()=>[]):null;
  if(!moments)return;''')
edit('match.js','  for(const list of moments)list.sort((a,b)=>(tag[b.kind]?.[2]||0)-(tag[a.kind]?.[2]||0)||b.tick-a.tick);\n }','  for(const list of moments)list.sort((a,b)=>(tag[b.kind]?.[2]||0)-(tag[a.kind]?.[2]||0)||b.tick-a.tick);\n }\n rebuildMoments();')
# Testable prefix comparison; compare binary positions and exact recorded events.
edit('match.js','function open(dialog,g,teams,replay,onClose,tacticalControls=null){','''function samePlayedPrefix(a,b,tick){
 if(!a||!b||a.stride!==b.stride||tick>=a.end||tick>=b.end)return false;
 const n=(tick+1)*a.stride;
 for(let i=0;i<n;i++)if(a.data[i]!==b.data[i])return false;
 if(a.precise&&b.precise)for(let i=0;i<(tick+1)*48;i++)if(a.precise[i]!==b.precise[i])return false;
 for(const key of ['goals','notices','subEvents','cues']){
  const filter=x=>(x[key]||[]).filter(q=>q.tick<=tick);
  if(JSON.stringify(filter(a))!==JSON.stringify(filter(b)))return false;
 }
 return true;
}
function open(dialog,g,teams,replay,onClose,tacticalControls=null){''')
# Existing match controls remain usable. Tactic panel pauses the match while the manager edits.
edit('match.js',' dialog.onclose=()=>{done=true;cancelAnimationFrame(req);dialog.replaceChildren();onClose()};',''' if(tacticalControls&&live&&!replay&&PitchAI.normalizeTactics){
  const button=element('button','btn secondary',controls,'Tática em direto');
  button.type='button';
  const panel=element('section','tv-tactical',frame);panel.hidden=true;
  const title=element('h3','',panel,'Instruções durante o jogo');
  const help=element('p','note',panel,'A partida fica em pausa enquanto ajustas a equipa. As ordens entram no próximo instante por jogar.');
  const fields=element('div','tactical-grid',panel);
  let current=PitchAI.normalizeTactics(tacticalControls.initial),draft=PitchAI.normalizeTactics(current),schedule=[];
  let wasPaused=false;
  const selects={};
  function field(parent,label,options,value){
   const l=element('label','',parent,label),sel=element('select','',l);
   for(const [key,name] of options){const o=element('option','',sel,name);o.value=String(key);}
   sel.value=String(value);return sel;
  }
  for(const [k,f] of Object.entries(PitchAI.TACTICAL_FIELDS)){
   const select=field(fields,f.label,f.options.map((name,i)=>[i-1,name]),draft[k]);selects[k]=select;
   select.onchange=()=>{draft[k]=Number(select.value);};
  }
  const player=field(panel,'Jogador',tacticalControls.roster.map(p=>[p.id,p.name+' · '+p.slot]),tacticalControls.roster[0]?.id||'');
  const role=field(panel,'Instrução individual',Object.entries(PitchAI.INDIVIDUAL_ROLES),draft.players[player.value]||'auto');
  player.onchange=()=>{role.value=draft.players[player.value]||'auto';};
  role.onchange=()=>{draft.players[player.value]=role.value;};
  const status=element('p','note',panel,'');status.setAttribute('role','status');
  const actions=element('div','tv-controls',panel);
  const apply=element('button','btn primary',actions,'Aplicar instruções'),cancel=element('button','btn secondary',actions,'Cancelar');
  function closePanel(){
   panel.hidden=true;button.disabled=done;
   if(!wasPaused&&!done){paused=false;toggle.textContent='Pausar';prev=null;req=requestAnimationFrame(advance);}
   toggle.disabled=done;
  }
  button.onclick=()=>{
   if(done||!panel.hidden)return;
   wasPaused=paused;paused=true;cancelAnimationFrame(req);toggle.textContent='Continuar';toggle.disabled=true;
   draft=PitchAI.normalizeTactics(current);for(const [k,sel] of Object.entries(selects))sel.value=String(draft[k]);
   role.value=draft.players[player.value]||'auto';status.textContent='';panel.hidden=false;
   button.disabled=true;panel.scrollIntoView?.({block:'nearest'});
  };
  cancel.onclick=closePanel;
  apply.onclick=()=>{
   const prefix=Math.min(live.end,Math.floor(frameTime)+1),at=prefix+1;
   if(at>=live.end||schedule.length>=40){status.textContent='Já não há margem para aplicar mais instruções neste jogo.';return;}
   const next=PitchAI.normalizeTactics(draft);
   if(JSON.stringify(next)===JSON.stringify(current)){closePanel();return;}
   const proposal=schedule.filter(q=>q.tick<at).concat({tick:at,instructions:next});
   apply.disabled=true;
   try{
    const revised=tacticalControls.prepare(proposal);
    if(!revised||!samePlayedPrefix(live,revised.live,prefix))throw new Error('O passado da partida não foi preservado.');
    revised.commit();live=revised.live;schedule=proposal;current=next;
    progress.max=live.end;rebuildMoments();lastCue=null;visibleOwner=-2;
    button.textContent='Tática · ajustada';closePanel();draw();
   }catch(error){status.textContent='Não foi possível aplicar a alteração. As instruções anteriores continuam ativas.';console.error(error);}
   finally{apply.disabled=false;}
  };
 }
 dialog.onclose=()=>{done=true;cancelAnimationFrame(req);dialog.replaceChildren();onClose()};''')
edit('match.js','return {build,open,chooseKits,kitDistance,playbackRate};','return {build,open,chooseKits,kitDistance,playbackRate,samePlayedPrefix};')
p=root/'style.css'
p.write_text(p.read_text()+'''
/* v5.3 — tactical coach controls, mobile friendly */
.tactical-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;margin:12px 0}
.tactical-grid label,.tactical-player,.tv-tactical>label{display:flex;flex-direction:column;gap:5px;font-size:.83rem}
.tactical-grid select,.tactical-player select,.tv-tactical select{width:100%;min-width:0}
.tactical-individual{margin:12px 0}.tactical-individual summary{cursor:pointer;font-weight:600;padding:8px 0}
.tactical-players{display:grid;gap:8px;padding:8px 0}.tactical-player{display:grid;grid-template-columns:1fr minmax(110px,1fr);align-items:center}
.tv-tactical{padding:14px;border:1px solid #6c837055;border-radius:12px;margin:10px 0;background:var(--panel,#182720)}
.tv-tactical[hidden]{display:none!important}.tv-tactical h3{margin:0 0 6px}
.tv-tactical .tv-controls{margin-top:12px}.tv-tactical>label{margin-top:8px}
@media(min-width:850px){.tactical-grid{grid-template-columns:repeat(3,minmax(0,1fr))}}
''')
edit('sw.js','banco-jogo-v52','banco-jogo-v53')
for js in root.glob('*.js'):
 subprocess.run(['node','--check',str(js)],check=True)
# End-to-end tests: neutral equivalence, custom tactics, immutable replay config,
# live prefix safety, career results/standings and saved replay equality.
subprocess.run(['node','-e',"""const A=require('node:assert/strict'),P=require('./public/pitch.js'),E=require('./public/engine.js'),M=require('./public/match.js');
const s=E.fresh(312);E.choose(s,'pt1');const f=E.next(s);
const template=[f.home,f.away].map(id=>{const t=E.team(s,id);const xi=E.lineup(t);return {id,name:t.name,tactic:'equilibrada',xi,bench:t.roster.filter(p=>!xi.some(x=>x.id===p.id)).map(p=>({...p,slot:p.pos}))}});
const base={version:14,seed:14173,sides:structuredClone(template)},initial=P.simulate(base,true);
const previous=P.simulate({...base,version:13},true);
A.deepEqual(initial.data,previous.data);A.deepEqual(initial.score,previous.score);
const attacking={mentality:1,line:1,pressure:1,width:1,tempo:1,players:{[template[0].xi[1].id]:'advance',[template[0].xi[5].id]:'support'}};
const defensive={mentality:-1,line:-1,pressure:-1,width:-1,tempo:-1,players:{[template[0].xi[1].id]:'stay'}};
const b=structuredClone(base);b.sides[0].instructions=attacking;
const c=structuredClone(base);c.sides[0].instructions=defensive;
const attack=P.simulate(b,true),defend=P.simulate(c,true);
A.notDeepEqual(attack.data,defend.data);
for(const cfg of [b,c]){const copy=JSON.stringify(cfg);const a=P.simulate(cfg,true),quick=P.simulate(cfg);A.equal(JSON.stringify(cfg),copy);A.deepEqual(a.score,quick.score);A.deepEqual(a.stats,quick.stats);}
const orders=[{tick:600,side:0,instructions:attacking},{tick:1800,side:0,instructions:defensive}];
const first=P.simulate({...base,tacticalChanges:orders.slice(0,1)},true),next=P.simulate({...base,tacticalChanges:orders},true);
A.ok(M.samePlayedPrefix(initial,first,599));A.ok(M.samePlayedPrefix(first,next,1799));
A.notDeepEqual(first.data,next.data);
A.equal(next.notices.filter(q=>q.type==='AJUSTE TÁTICO').length,2);
A.equal(P.normalizeTactics({width:8,tempo:-1,players:{x:'made-up',y:'press'}}).width,0);
A.deepEqual(P.normalizeTactics({players:{x:'made-up',y:'press'}}).players,{y:'press'});
const career=structuredClone(s),original=E.play(career),modified=structuredClone(s),updated=E.play(modified,[{tick:600,instructions:attacking}]);
A.equal(modified.round,career.round);A.equal(updated.mine.match.pitch.tacticalChanges[0].side,updated.mine.home===s.me?0:1);
const oldReplay=P.simulate(original.mine.match.pitch,true),newReplay=P.simulate(updated.mine.match.pitch,true);
A.ok(M.samePlayedPrefix(oldReplay,newReplay,599));
A.deepEqual(newReplay.score,[updated.mine.hg,updated.mine.ag]);
A.deepEqual(newReplay.stats,updated.mine.stats);
A.deepEqual(P.simulate(JSON.parse(JSON.stringify(updated.mine.match.pitch))).score,newReplay.score);
console.log('v5.3: neutral v13 identical; attacking/defensive instructions distinct; two live orders preserve exact played prefix; persisted career and replay consistent. Scores:',initial.score,attack.score,defend.score,next.score);"""],check=True)
