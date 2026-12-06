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
