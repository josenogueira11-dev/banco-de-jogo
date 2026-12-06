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
 ('look:hash%16,body:', 'look:hash%16,hair:(hash>>>16)%8,body:'),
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


# v3.6: original procedural modern sprites, animated on the existing action timeline
edit('reference-sprites.js','look:hash%16,hair:', 'direction,look:hash%16,hair:')
p=root/'reference-sprites.js'
s=p.read_text()
a=s.index(' function draw(ctx,selected,x,y,scale){')
b=s.index('\n load();',a)
s=s[:a]+''' function draw(ctx,selected,x,y,scale){
  if(!selected||!available())return null;
  const {action,index,look,hair,direction,kit}=selected;
  const f=selected.frame,p=atlas.pivot;
  const u=selected.uniform||{}, raw=u.color|| (kit.includes('Away')||kit==='away'?'#b93243':'#3267bc');
  const shirt=typeof raw==='string'&&/^#[0-9a-f]{6}$/i.test(raw)?raw:'#3267bc';
  const skin=['#f1bc8b','#c88e59','#99613e','#69422f'][look%4];
  const shade=['#c58a60','#986039','#70452e','#482b20'][look%4];
  const hc=['#39271e','#24252a','#a87937','#713b25'][Math.floor(look/4)%4];
  const q=Math.max(.65,scale*2.35), rear=direction==='N', flip=direction==='W'?-1:1;
  const running=action==='run'||action==='walk', kick=['kick','punt','pass','shoot'].includes(action);
  const phase=running?Math.sin(index*Math.PI/2):0;
  ctx.save();ctx.translate(Math.round(x),Math.round(y));ctx.scale(flip*q,q);
  const rect=(x,y,w,h,c)=>{ctx.fillStyle=c;ctx.fillRect(Math.round(x),Math.round(y),w,h)};
  const ink='#222831', shorts='#263449', sock='#e2e8e9';
  const leg=(x,y,dx,dy)=>{rect(x-1,y,4,5,ink);rect(x,y,2,4,skin);rect(x+dx-1,y+dy+3,4,5,ink);rect(x+dx,y+dy+3,2,3,sock);rect(x+dx-1,y+dy+6,5,2,'#24272d');};
  if(action==='dive'||action==='slide'){ctx.rotate(action==='dive'?-1.15:-.75);ctx.translate(0,-3);}
  const stride=Math.round(phase*3);
  leg(-4,-9,-stride, running? -Math.abs(stride):0);
  leg(1,-9,kick?5:stride,kick?-4:running?-Math.abs(stride):0);
  rect(-5,-13,10,5,ink);rect(-4,-13,8,4,shorts);
  rect(-6,-23,12,11,ink);rect(-5,-22,10,9,shirt);
  rect(-4,-21,2,7,'#ffffff25');rect(3,-21,2,7,'#00000025');
  const arm=running?Math.round(phase*2):0;
  rect(-8,-22+arm,3,7,ink);rect(-7,-21+arm,2,3,shirt);rect(-7,-18+arm,2,3,skin);
  rect(5,-22-arm,3,7,ink);rect(5,-21-arm,2,3,shirt);rect(5,-18-arm,2,3,skin);
  rect(-2,-24,4,3,shade);
  rect(-4,-32,8,9,ink);rect(-3,-31,6,7,skin);rect(2,-29,1,5,shade);
  if(hair!==1){rect(-4,-33,8,4,hc);rect(-4,-30,2,3,hc);
   if(hair===3||hair===5)rect(-2,-35,4,3,hc);
   if(hair===4)for(let i=-4;i<4;i+=2)rect(i,-34,1,2,hc);
   if(hair===6||hair===7)rect(-5,-31,2,6,hc);
  }
  if(rear){rect(-3,-30,6,5,hc);rect(-1,-19,2,4,'#e7e9e9');}
  else {rect(1,-29,1,1,ink);rect(1,-26,2,1,shade);if(look%5===0)rect(-2,-25,5,1,hc);}
  ctx.restore();
  const ball=f.ballOffset;
  return {socket:ball?{x:x+ball.x*scale,y:y+ball.y*scale}:null};
 }'''+s[b:]
p.write_text(s)
edit('pitch.js','const long=v.d>27,','const long=v.d>23,')
edit('pitch.js','power:high?7.2+v.d*.085:7.9+v.d*.13','power:high?7.2+v.d*.10:7.9+v.d*.15')
edit('sw.js','banco-jogo-v35','banco-jogo-v36')
