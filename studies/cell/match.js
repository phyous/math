// Area-preserving 2D shape match with arbitrary rotations.
// A state consists of two edge coefficients in the basis (1,z).
function bestCell(ratio,angle,allowed){
 const c=Math.cos(angle*Math.PI/180)*ratio, h=Math.sin(angle*Math.PI/180)*ratio;
 let best={score:Infinity};
 for(let n=400;n<=450;n++) {
  if(allowed&&!allowed.includes(n))continue;
  for(let a=1;a<=n;a++){
   if(n%a)continue;
   const width=n/a,v=h*a;
   for(let b=0;b<width;b++){
    let i=width,j=0,k=b,l=a;
    let A=width*width,B=width*(b+a*c),C=(b+a*c)**2+v*v;
    for(let m=0;m<48;m++){
     if(A>C){let tmp=A;A=C;C=tmp;tmp=i;i=k;k=tmp;tmp=j;j=l;l=tmp}
     if(2*Math.abs(B)<=A+1e-10)break;
     const q=Math.round(B/A);
     C+=q*(q*A-2*B);B-=q*A;k-=q*i;l-=q*j;
    }
    // Recover the reduced shape from the integer columns for numerical stability.
    const sq=(i+j*c)**2+(j*h)**2,x=((i+j*c)*(k+l*c)+j*l*h*h)/sq,y=n*h/sq;
    const score=((Math.abs(x)-.5)**2+(y-Math.sqrt(3)/2)**2)/y;
    if(score<best.score-1e-15)best={n,score,i,j,k,l};
   }
  }
 }
 best.strain=100*Math.expm1(Math.asinh(Math.sqrt(best.score/(2*Math.sqrt(3)))));
 return best;
}
if(typeof document!=='undefined'){
 const byId=id=>document.getElementById('cell-'+id);
 const renderCell=()=>{
  const r=+byId('ratio').value,a=+byId('angle').value;
  byId('ratio-label').textContent=r.toFixed(2)+' ×';
  byId('angle-label').textContent=a+'°';
  const menu=bestCell(r,a,[420,424,432,440,450]),all=bestCell(r,a,null);
  for(const [name,x] of [['menu',menu],['all',all]]){
   byId(name).textContent=x.n+' units · '+(x.strain<1e-8?'0':x.strain.toFixed(3))+'%';
  }
  const pass=menu.strain<=1+1e-9;
  byId('status').textContent=pass?'The five sizes include a fit.':(all.strain<=1+1e-9?'Only a size outside the list fits.':'None of the 51 sizes fit.');
  byId('vectors').textContent='Best of five uses edges ('+menu.i+', '+menu.j+') and ('+menu.k+', '+menu.l+') in the original lattice basis.';
 };
 let frame;
 for(const s of ['ratio','angle'])byId(s).addEventListener('input',()=>{cancelAnimationFrame(frame);frame=requestAnimationFrame(renderCell)});
 renderCell();
}
