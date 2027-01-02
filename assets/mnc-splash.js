/* Load once per page visit; no dependencies. */
(() => {
  'use strict';
  const root=document.documentElement;
  if(window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  root.classList.add('mnc-splash-active');
  const start=performance.now(); let ended=false;
  const finish=()=>{
    if(ended)return; ended=true;
    root.classList.remove('mnc-splash-active');root.classList.add('mnc-splash-exit');
    setTimeout(()=>{root.classList.remove('mnc-splash-exit');document.getElementById('mnc-splash')?.remove()},800);
  };
  const ready=()=>setTimeout(finish,Math.max(0,1500-(performance.now()-start)));
  const init=()=>{const img=document.querySelector('#mnc-splash img');if(!img||img.complete)ready();else{img.addEventListener('load',ready,{once:true});img.addEventListener('error',ready,{once:true})}};
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init,{once:true});else init();
  setTimeout(finish,3500); // fail open even if an asset stalls
  window.addEventListener('pageshow',e=>{if(e.persisted)finish()});
})();
