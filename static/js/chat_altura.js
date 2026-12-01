/* Ajusta la altura del chat para que llene la pantalla sin cortarse, aunque cambie lo de arriba (banner del recorrido, etc.) */
(function(){
  function ajustar(){
    var s=document.querySelector('.wa-shell'); if(!s) return;
    if(window.innerWidth<=768){ s.style.height=''; return; }
    var top=s.getBoundingClientRect().top+window.scrollY;
    var h=window.innerHeight-(top-window.scrollY)-16;
    s.style.height=Math.max(460,h)+'px';
  }
  window.addEventListener('load',ajustar);
  window.addEventListener('resize',ajustar);
  document.addEventListener('click',function(){setTimeout(ajustar,380);});
  if(window.ResizeObserver){
    var c=document.querySelector('.app-content'); 
    if(c){ new ResizeObserver(function(){ajustar();}).observe(c.firstElementChild||c); }
  }
  setTimeout(ajustar,400); setTimeout(ajustar,1500);
})();
