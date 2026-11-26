(()=>{
  'use strict';
  document.documentElement.classList.add('js-ready');
  const menu=document.querySelector('.nav-toggle');
  const nav=document.getElementById('nav-principale');
  function closeMenu(){if(!menu||!nav)return;menu.setAttribute('aria-expanded','false');menu.setAttribute('aria-label','Ouvrir le menu');nav.classList.remove('open');}
  if(menu&&nav){
    menu.addEventListener('click',()=>{const opening=menu.getAttribute('aria-expanded')!=='true';menu.setAttribute('aria-expanded',String(opening));menu.setAttribute('aria-label',opening?'Fermer le menu':'Ouvrir le menu');nav.classList.toggle('open',opening);});
    nav.querySelectorAll('a').forEach(a=>a.addEventListener('click',closeMenu));
    document.addEventListener('keydown',e=>{if(e.key==='Escape')closeMenu()});
    document.addEventListener('click',e=>{if(!nav.contains(e.target)&&!menu.contains(e.target))closeMenu()});
  }
  const back=document.getElementById('back-to-top');
  function updateBack(){if(back)back.classList.toggle('show',window.scrollY>450)}
  window.addEventListener('scroll',updateBack,{passive:true});updateBack();
  back?.addEventListener('click',()=>window.scrollTo({top:0,behavior:'smooth'}));
  const reveal=[...document.querySelectorAll('[data-reveal]')];
  if('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches){
    const observer=new IntersectionObserver(entries=>{entries.forEach(e=>{if(e.isIntersecting){e.target.classList.add('visible');observer.unobserve(e.target);}})},{threshold:.06,rootMargin:'0px 0px 60px 0px'});
    reveal.forEach(el=>observer.observe(el));
    setTimeout(()=>reveal.forEach(el=>{if(el.getBoundingClientRect().top < innerHeight)el.classList.add('visible')}),250);
  }else reveal.forEach(el=>el.classList.add('visible'));
  const filters=document.querySelectorAll('[data-filter]');
  const cards=document.querySelectorAll('[data-category]');
  const gameGallery=document.querySelector('.game-gallery');
  filters.forEach(button=>button.addEventListener('click',()=>{
    const selected=button.dataset.filter;
    filters.forEach(b=>{const active=b===button;b.classList.toggle('active',active);b.setAttribute('aria-pressed',String(active))});
    cards.forEach(card=>{card.classList.toggle('is-hidden',selected!=='all'&&!card.dataset.category.split(' ').includes(selected));});
    if(gameGallery)gameGallery.classList.toggle('is-hidden',selected!=='all'&&selected!=='game');
  }));
  if('serviceWorker' in navigator&&location.protocol==='https:') window.addEventListener('load',()=>navigator.serviceWorker.register('/sw.js').catch(()=>{}));
})();
