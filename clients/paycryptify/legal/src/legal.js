(function(){
var R=document.getElementById('pz-legal');if(!R)return;
function bleed(){R.style.width='';R.style.marginLeft='';var W=document.documentElement.clientWidth,x=R.getBoundingClientRect().left;R.style.width=W+'px';R.style.marginLeft=(-x)+'px'}
bleed();window.addEventListener('resize',bleed);
/* show the current legal page tab on small screens */
var tb=R.querySelector('.lg-tabs'),ct=tb&&tb.querySelector('[aria-current=page]');if(ct)tb.scrollLeft=ct.offsetLeft-tb.offsetLeft-6;
var toc=R.querySelector('.lg-toc'),mq=matchMedia('(max-width:1020px)');
/* on mobile the contents list starts closed; on desktop it always stays open */
function fitToc(){toc.open=!mq.matches}fitToc();(mq.addEventListener?mq.addEventListener('change',fitToc):mq.addListener(fitToc));
toc.querySelector('summary').addEventListener('click',function(e){if(!mq.matches)e.preventDefault()});
var links=[].slice.call(R.querySelectorAll('.lg-toc a')),secs=links.map(function(a){return document.getElementById(a.getAttribute('href').slice(1))});
var sm=matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth';
links.forEach(function(a,i){a.addEventListener('click',function(e){e.preventDefault();if(mq.matches)toc.open=false;secs[i].scrollIntoView({behavior:sm,block:'start'});history.replaceState(null,'',a.getAttribute('href'))})});
/* highlight the section on screen */
function mark(){var y=window.innerHeight*0.3,cur=0;secs.forEach(function(s,i){if(s.getBoundingClientRect().top<=y)cur=i});
if(window.innerHeight+window.scrollY>=document.documentElement.scrollHeight-4)cur=secs.length-1;
links.forEach(function(a,i){a.setAttribute('aria-current',i===cur)})}
window.addEventListener('scroll',mark,{passive:true});window.addEventListener('resize',mark);mark();
})();
