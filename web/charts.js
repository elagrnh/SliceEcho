'use strict';
const cyan='#5ae9f1', purple='#ae89ff', pink='#ff5289', mint='#60edc0', gold='#ffb76c';
function line(c,x,y,u,v,color,width=1) {
  c.beginPath();c.moveTo(x,y);c.lineTo(u,v);c.strokeStyle=color;c.lineWidth=width;c.stroke();
}
function dot(c,x,y,r,color) {
  c.fillStyle=color;c.beginPath();c.arc(x,y,r,0,2*Math.PI);c.fill();
}
function text(c,msg,x,y,color='#aca5c4',align='center') {
  c.fillStyle=color;c.font='11px monospace';c.textAlign=align;c.fillText(msg,x,y);
}
function raster({c,w,h},matrix,colors,ceiling=1,stretch=false) {
  const a=matrix[0].length,b=matrix.length,buf=document.createElement('canvas');
  buf.width=a;buf.height=b;
  const g=buf.getContext('2d'),im=g.createImageData(a,b);
  for(let j=0;j<b;j++)for(let i=0;i<a;i++){
    const f=Math.max(0,Math.min(1,matrix[j][i]/ceiling))*(colors.length-1);
    const k=Math.min(colors.length-2,Math.floor(f)),t=f-k;
    for(let n=0;n<3;n++) im.data[4*(j*a+i)+n]=colors[k][n]*(1-t)+colors[k+1][n]*t;
    im.data[4*(j*a+i)+3]=255;
  }
  g.putImageData(im,0,0);
  const scale=Math.min(w/a,h/b),width=stretch?w:a*scale,height=stretch?h:b*scale;
  const left=(w-width)/2,top=(h-height)/2;
  c.imageSmoothingEnabled=false;c.drawImage(buf,left,top,width,height);
  return {left,top,scale};
}
function plot(d) {
  $('plots').replaceChildren();$('plots').className='images';
  const colors=[[7,6,18],[62,38,95],[183,90,120],[255,183,108],[255,249,208]];
  raster(panel(0,'96 × 96'),d.source,colors);
  raster(panel(1,'FBP  /  96 × 96'),d.recon,colors);
  raster(panel(2,'0° ≤ θ < 180°',true),d.sino,
    [[7,6,18],[53,29,81],[160,94,199],[255,153,109],[255,244,198]],42,true);
}
