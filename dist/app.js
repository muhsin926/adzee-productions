const q = (s) => document.querySelector(s);
const arabic = document.documentElement.lang === 'ar';
const reduced = matchMedia('(prefers-reduced-motion: reduce)');
const ambient = q('#ambient');
const pause = q('#pause');
let backgroundEnabled = !reduced.matches && !navigator.connection?.saveData;
let visible = true;
function updateFilm() {
  if (backgroundEnabled && visible && !document.hidden && !q('dialog').open) {
    if (!ambient.getAttribute('src')) ambient.src = 'media/studio-reel.mp4';
    ambient.play().catch(labelPause);
  } else ambient.pause();
}
function labelPause() {
  pause.textContent = ambient.paused ? '▷' : 'Ⅱ';
  pause.setAttribute('aria-label', ambient.paused ? (arabic?'تشغيل الخلفية':'Play background film') : (arabic?'إيقاف الخلفية':'Pause background film'));
}
ambient.onplay = ambient.onpause = labelPause;
pause.onclick = () => { backgroundEnabled = ambient.paused; updateFilm(); };
new IntersectionObserver(([e]) => { visible=e.isIntersecting; updateFilm(); }).observe(q('.hero'));
document.addEventListener('visibilitychange',updateFilm);
reduced.addEventListener('change',()=>{backgroundEnabled=!reduced.matches;updateFilm();});
labelPause();
function present(title, description, assets, film) {
  const viewer=q('#viewer'); viewer.replaceChildren(); viewer.className=film?'':'gallery';
  for (const asset of assets.split(',')) {
    const el=document.createElement(film?'video':'img');
    if (film) { el.controls=true; el.playsInline=true; if (asset !== 'studio-reel') el.poster='media/'+asset+'.webp'; }
    else el.alt=title;
    el.src='media/'+asset+(film?'.mp4':'.webp'); viewer.append(el);
  }
  q('#title').textContent=title; q('#description').textContent=description;
  q('dialog').setAttribute('aria-labelledby','title'); q('dialog').showModal(); ambient.pause();
  viewer.querySelector('video')?.play().catch(()=>{});
}
q('#playReel').onclick=()=>present(arabic?'فيلم الاستوديو':'Studio reel',arabic?'مختارات من أفلام أدزي.':'A selection of Adzee films.','studio-reel',true);
for(const card of document.querySelectorAll('.project')) card.onclick=()=>present(card.dataset.title,card.dataset.desc,card.dataset.assets,card.dataset.kind==='film');
q('#close').onclick=()=>q('dialog').close();
q('dialog').onclose=()=>{q('#viewer').replaceChildren();updateFilm();};
for(const button of document.querySelectorAll('[data-filter]')) button.onclick=()=>{
  for(const item of document.querySelectorAll('[data-filter]')) item.setAttribute('aria-pressed',String(item===button));
  for(const card of document.querySelectorAll('.project')) card.hidden=button.dataset.filter!=='all' && card.dataset.kind!==button.dataset.filter;
};
q('form').onsubmit=(event)=>{
  event.preventDefault();
  const text=Array.from(new FormData(event.currentTarget)).filter(([,v])=>v.trim()).map(([k,v])=>k+' — '+v.trim()).join('\n');
  location.href='https://wa.me/97474463345?text='+encodeURIComponent(text);
};

const header = q('header');
const syncHeader = () => header.classList.toggle('solid', window.scrollY > 30);
window.addEventListener('scroll', syncHeader, {passive:true});
syncHeader();

for (const link of document.querySelectorAll('[data-service]')) {
  link.addEventListener('click', () => { q('select[name=Service]').value = link.dataset.service; });
}

if (window.gsap && window.ScrollTrigger) {
  gsap.registerPlugin(ScrollTrigger);
  gsap.matchMedia().add('(prefers-reduced-motion: no-preference)', () => {
    gsap.from('.heroText > *',{y:14,opacity:.55,duration:.52,stagger:.065,ease:'power3.out'});
    for (const item of document.querySelectorAll('.about > *, .project, .servicecard, .interlude-copy, .contact > *')) {
      gsap.from(item,{y:22,opacity:.25,duration:.55,ease:'power2.out',scrollTrigger:{trigger:item,start:'top 94%',once:true}});
    }
    gsap.fromTo('.interlude-image',{yPercent:-8},{yPercent:8,ease:'none',scrollTrigger:{trigger:'.interlude',start:'top bottom',end:'bottom top',scrub:true}});
  });
}
