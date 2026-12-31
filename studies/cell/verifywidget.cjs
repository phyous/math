// Independent floating-point nearest triangular image via complex modular reduction.
const fs=require('fs'),vm=require('vm'),assert=require('assert');vm.runInThisContext(fs.readFileSync('match.js','utf8'));
function check(r,t,allowed){
 const a=r*Math.cos(t*Math.PI/180),b=r*Math.sin(t*Math.PI/180),h=Math.sqrt(3)/2;
 let best=Infinity;
 for(let n=400;n<=450;n++){
  if(allowed&&!allowed.includes(n))continue;
  for(let p=1;p<=n;p++){
   if(n%p)continue;
   for(let q=0;q<p;q++){
    let x=((n/p)*a+q)/p,y=b*(n/p)/p;
    for(let j=0;j<40;j++){
     x-=Math.round(x);
     const v=x*x+y*y;
     if(v>=1-1e-12)break;
     x=-x/v;y=y/v;
    }
    const d=Math.hypot(Math.abs(x)-.5,y-h)/(2*Math.sqrt(h*y));
    best=Math.min(best,100*(d+Math.hypot(1,d)-1))
   }
  }
 }
 const z=bestCell(r,t,allowed);
 assert.equal(Math.abs(z.i*z.l-z.k*z.j),z.n);
 assert(Math.abs(z.strain-best)<2e-10,[r,t,z.strain,best]);
}
for(let r of [1,1.01,1.03,1.27,1.3,1.6,1.77,2,2.59,2.99,3]){
 for(let t of [60,61,73,75,79,89,90,91,99,109,119,120]){
  check(r,t,null);check(r,t,[420,424,432,440,450])
 }
}
console.log('264 widget comparisons passed')
