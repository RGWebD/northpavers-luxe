(function(){
var d=document,grid=d.getElementById('ggrid');if(!grid)return;
var RM=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
var items=[].slice.call(grid.querySelectorAll('.gi')),btns=[].slice.call(d.querySelectorAll('.gf')),cnt=d.getElementById('gcount');
var lb=d.getElementById('lb'),img=d.getElementById('lb-img'),cap=d.getElementById('lb-cap'),num=d.getElementById('lb-n'),
    bx=d.getElementById('lb-x'),bp=d.getElementById('lb-prev'),bn=d.getElementById('lb-next'),stage=d.getElementById('lb-stage');
var cur='all',list=items,idx=0,opener=null;
function visible(){return items.filter(function(li){return !li.hidden})}
function setF(f,push){
 if(!btns.some(function(b){return b.dataset.f===f}))f='all';cur=f;
 btns.forEach(function(b){b.setAttribute('aria-pressed',b.dataset.f===f?'true':'false')});
 items.forEach(function(li){li.hidden=!(f==='all'||li.dataset.c===f)});
 list=visible();
 var name=f==='all'?'':(' of '+btns.filter(function(b){return b.dataset.f===f})[0].firstChild.textContent.trim().toLowerCase());
 cnt.textContent='Showing '+(f==='all'?'all ':'')+list.length+' photos'+name;
 if(!RM){list.forEach(function(li,i){li.classList.remove('fade');void li.offsetWidth;li.style.animationDelay=Math.min(i,12)*30+'ms';li.classList.add('fade')})}
 if(push)history.replaceState(null,'',f==='all'?location.pathname:'#'+f);
}
btns.forEach(function(b){b.addEventListener('click',function(){setF(b.dataset.f,true)})});
setF((location.hash||'').slice(1)||'all',false);
window.addEventListener('hashchange',function(){setF(location.hash.slice(1)||'all',false)});
// lightbox
function show(i){
 idx=(i+list.length)%list.length;var a=list[idx].querySelector('a'),t=a.querySelector('img');
 img.classList.remove('ready');img.alt=t.alt;
 img.src=t.currentSrc||t.src; // thumb first
 var full=new Image();full.onload=function(){if(list[idx].querySelector('a')===a){img.src=full.src;img.classList.add('ready')}};full.src=a.getAttribute('href');
 cap.textContent=t.alt;num.textContent=a.dataset.cat+'  ·  '+(idx+1)+' / '+list.length;
 [1,-1].forEach(function(k){var n=list[(idx+k+list.length)%list.length];if(n){var p=new Image();p.src=n.querySelector('a').getAttribute('href')}});
}
function open(i,from){opener=from;lb.hidden=false;d.body.classList.add('lb-open');show(i);bx.focus()}
function close(){lb.hidden=true;d.body.classList.remove('lb-open');img.removeAttribute('src');if(opener)opener.focus()}
items.forEach(function(li){li.querySelector('a').addEventListener('click',function(e){
 if(e.metaKey||e.ctrlKey||e.shiftKey)return;e.preventDefault();open(list.indexOf(li),this)})});
bx.addEventListener('click',close);bp.addEventListener('click',function(){show(idx-1)});bn.addEventListener('click',function(){show(idx+1)});
lb.addEventListener('click',function(e){if(e.target===lb||e.target===stage)close()});
d.addEventListener('keydown',function(e){if(lb.hidden)return;
 if(e.key==='Escape'){e.preventDefault();close()}
 else if(e.key==='ArrowRight'){e.preventDefault();show(idx+1)}
 else if(e.key==='ArrowLeft'){e.preventDefault();show(idx-1)}
 else if(e.key==='Tab'){var f=[bx,bp,bn],k=f.indexOf(d.activeElement);e.preventDefault();f[(k+(e.shiftKey?-1:1)+f.length)%f.length].focus()}});
// swipe
var x0=null,y0=null;
stage.addEventListener('touchstart',function(e){x0=e.touches[0].clientX;y0=e.touches[0].clientY},{passive:true});
stage.addEventListener('touchend',function(e){if(x0===null)return;var dx=e.changedTouches[0].clientX-x0,dy=e.changedTouches[0].clientY-y0;
 if(Math.abs(dx)>45&&Math.abs(dx)>Math.abs(dy)*1.3)show(idx+(dx<0?1:-1));else if(dy>90&&Math.abs(dy)>Math.abs(dx)*1.5)close();x0=null},{passive:true});
})();
