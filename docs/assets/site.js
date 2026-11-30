(function(){
var d=document,root=d.documentElement;root.classList.add('js');
var RM=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
var HOURS=[[7,17],[7,17],[7,17],[7,17],[7,17],[7,17],null]; // Mon..Sun
var DAYS=['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday'];
function fmt(h){return (h%12||12)+' '+(h<12?'AM':'PM')}
// live status in America/New_York
try{
 var parts=new Intl.DateTimeFormat('en-US',{timeZone:'America/New_York',weekday:'short',hour:'numeric',minute:'numeric',hour12:false}).formatToParts(new Date());
 var wd=parts.find(function(p){return p.type==='weekday'}).value, hr=+parts.find(function(p){return p.type==='hour'}).value%24, mn=+parts.find(function(p){return p.type==='minute'}).value;
 var idx=['Mon','Tue','Wed','Thu','Fri','Sat','Sun'].indexOf(wd), t=hr+mn/60, h=HOURS[idx], open=h&&t>=h[0]&&t<h[1], msg;
 if(open){msg='Open now · until '+fmt(h[1])}
 else{var k=1,n=(idx+1)%7;if(h&&t<h[0]){k=0;n=idx}else{while(!HOURS[n]){n=(n+1)%7;k++}}
  msg='Closed · opens '+(k===0?'today':k===1?'tomorrow':DAYS[n])+' at '+fmt(HOURS[n][0])}
 d.querySelectorAll('[data-status]').forEach(function(el){el.textContent=msg;el.classList.toggle('open',!!open)});
 d.querySelectorAll('.hours').forEach(function(ul){var li=ul.children[idx];if(li)li.classList.add('today')});
}catch(e){}
// header + mobile bar
var hd=d.querySelector('.hd'),mbar=d.getElementById('mbar'),hero=d.querySelector('.hero,.phero');
function onS(){var y=window.scrollY;if(hd)hd.classList.toggle('solid',y>40);
 if(mbar){var lim=hero?hero.offsetHeight*.6:200;mbar.classList.toggle('show',y>lim)}}
window.addEventListener('scroll',onS,{passive:true});onS();
// demo pill
var demo=d.getElementById('demo');if(demo){if(sessionStorage.getItem('npDemo'))demo.hidden=true;demo.querySelector('button').addEventListener('click',function(){demo.hidden=true;sessionStorage.setItem('npDemo',1)})}
// reveals
var rv=d.querySelectorAll('.rv-up');
if(RM||!('IntersectionObserver' in window)){rv.forEach(function(e){e.classList.add('in')})}
else{var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px'});rv.forEach(function(e){io.observe(e)})}
// estimate form -> mailto
var f=d.getElementById('eform');
if(f){f.addEventListener('submit',function(ev){ev.preventDefault();var ok=true;
 ['name','phone'].forEach(function(n){var el=f.elements[n];var bad=!el.value.trim();el.classList.toggle('err',bad);if(bad&&ok){el.focus();ok=false}});
 if(!ok)return;
 var b='Name: '+f.elements.name.value+'\nPhone: '+f.elements.phone.value+'\nProject: '+f.elements.project.value+'\nTown: '+f.elements.town.value+'\n\n'+f.elements.msg.value;
 location.href='mailto:info@northpavers.com?subject='+encodeURIComponent('Free estimate request: '+f.elements.project.value)+'&body='+encodeURIComponent(b)})}
// signature: paver assembly
var lay=d.querySelector('.lay'),stage=d.getElementById('stage'),wrap=d.getElementById('tiles');
if(!lay||!stage||!wrap||RM)return;
var steps=[].slice.call(d.querySelectorAll('.ps')),cap=d.getElementById('stage-pct');
var mob=window.innerWidth<700,COLS=mob?4:5,ROWS=mob?8:10,tiles=[],seed=7;
function rnd(){seed=(seed*16807)%2147483647;return (seed-1)/2147483646}
var fh=1/ROWS,fw=1/COLS;
for(var r=0;r<ROWS;r++){
 var off=(r%2)?fw/2:0,x=-off;
 while(x<1-1e-6){
  var l=Math.max(0,x),rr=Math.min(1,x+fw),w=rr-l;if(w<1e-4){x+=fw;continue}
  var el=d.createElement('div');el.className='tl';
  el.style.left=(l*100)+'%';el.style.top=(r*fh*100)+'%';el.style.width=(w*100+.02)+'%';el.style.height=(fh*100+.02)+'%';
  el.style.backgroundSize=(100/w)+'% '+(100/fh)+'%';
  el.style.backgroundPosition=(w<1?l/(1-w)*100:0)+'% '+(r*fh/(1-fh)*100)+'%';
  var fromB=(ROWS-1-r)/(ROWS-1),cx=(l+w/2);
  var t=(fromB*.62+cx*.38)*.66+rnd()*.05;
  tiles.push({el:el,t:t,s:-1});wrap.appendChild(el);x+=fw}
}
var last=-1,ticking=false;
function ease(s){return 1-Math.pow(1-s,3)}
function frame(){ticking=false;
 var rect=lay.getBoundingClientRect(),span=lay.offsetHeight-window.innerHeight;
 var p=Math.min(1,Math.max(0,-rect.top/span));
 if(Math.abs(p-last)<.0005)return;last=p;
 for(var i=0;i<tiles.length;i++){var T=tiles[i],s=Math.min(1,Math.max(0,(p*.92-T.t)/.1));
  if(s!==T.s){T.s=s;var e=ease(s);T.el.style.opacity=s>0?Math.min(1,s*2.2):0;
   T.el.style.transform=s>=1?'none':'translate3d(0,'+((1-e)*-34)+'px,0) scale('+(1.1-.1*e)+')'}}
 var j=p<.74?5:Math.max(1,5-(p-.74)/.14*4);stage.style.setProperty('--j',j.toFixed(2)+'px');
 var k=Math.min(4,Math.floor(p*5));
 steps.forEach(function(s,i){s.classList.toggle('on',i===k);s.classList.toggle('done',i<k)});
 if(cap)cap.textContent=p<.05?'Compacted base, ready':p<.88?'Laying pavers · '+Math.round(Math.min(1,p/.85)*100)+'%':'Sanded & finished';
 stage.classList.toggle('sealed',p>.93);
}
function req(){if(!ticking){ticking=true;requestAnimationFrame(frame)}}
window.addEventListener('scroll',req,{passive:true});window.addEventListener('resize',function(){last=-1;req()});frame();
})();
