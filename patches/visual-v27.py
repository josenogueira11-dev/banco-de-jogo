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
