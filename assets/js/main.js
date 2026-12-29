/* Ivan Junior — interações mínimas: menu, tema, busca, revelação ao rolar e impressão. */
(function(){
 var root=document.documentElement.dataset.root||'';

 // Menu mobile
 var menuBtn=document.querySelector('.menu-btn'), mnav=document.getElementById('mnav');
 if(menuBtn&&mnav){
   menuBtn.addEventListener('click',function(){
     var open=mnav.classList.toggle('open');
     menuBtn.setAttribute('aria-expanded',String(open));
   });
 }

 // Ano dinâmico
 document.querySelectorAll('[data-year]').forEach(function(el){el.textContent=new Date().getFullYear();});

 // Tema claro/escuro (padrão: dark; o botão alterna o atributo data-theme)
 var themeBtn=document.querySelector('[data-theme]');
 if(themeBtn){
   themeBtn.addEventListener('click',function(){
     var html=document.documentElement;
     var isLight=html.getAttribute('data-theme')==='light'||(!html.getAttribute('data-theme')&&window.matchMedia('(prefers-color-scheme: light)').matches);
     html.setAttribute('data-theme',isLight?'dark':'light');
   });
 }

 // Revelação ao rolar (uma vez)
 var rv=document.querySelectorAll('.rv');
 if('IntersectionObserver' in window){
   var io=new IntersectionObserver(function(entries){
     entries.forEach(function(en){if(en.isIntersecting){en.target.classList.add('in');io.unobserve(en.target);}});
   },{threshold:.12});
   rv.forEach(function(el){io.observe(el);});
 } else {rv.forEach(function(el){el.classList.add('in');});}

 // Impressão (currículo)
 document.querySelectorAll('[data-print]').forEach(function(b){b.addEventListener('click',function(){window.print();});});

 // Busca
 var dialog=document.querySelector('dialog.search');
 if(!dialog||!window.SEARCH) return;
 var input=dialog.querySelector('.search-input'), list=dialog.querySelector('.search-results');
 var lang=document.documentElement.lang.indexOf('en')===0;
 var empty=lang?'No results found.':'Nenhum resultado encontrado.';
 function render(q){
   list.replaceChildren();
   q=(q||'').trim().toLowerCase();
   var hits=window.SEARCH.filter(function(e){return (e.t+' '+e.d).toLowerCase().indexOf(q)!==-1;}).slice(0,12);
   if(!hits.length){var li=document.createElement('li');li.className='search-empty';li.textContent=empty;list.append(li);return;}
   hits.forEach(function(e,i){
     var li=document.createElement('li'), a=document.createElement('a');
     a.href=root+e.u; a.setAttribute('role','option');
     if(i===0) a.setAttribute('aria-selected','true');
     var s=document.createElement('strong'); s.textContent=e.t;
     var sm=document.createElement('small'); sm.textContent=e.d;
     a.append(s,sm); li.append(a); list.append(li);
   });
 }
 function open(){ if(!dialog.open){dialog.showModal();} input.value=''; render(''); input.focus(); }
 document.querySelectorAll('[data-search]').forEach(function(b){b.addEventListener('click',open);});
 dialog.querySelector('[data-close]').addEventListener('click',function(){dialog.close();});
 input.addEventListener('input',function(){render(input.value);});
 input.addEventListener('keydown',function(ev){
   if(ev.key==='Enter'){var first=list.querySelector('a');if(first){ev.preventDefault();location.href=first.href;}}
 });
 dialog.addEventListener('click',function(ev){if(ev.target===dialog)dialog.close();});
 document.addEventListener('keydown',function(ev){
   if((ev.ctrlKey||ev.metaKey)&&ev.key.toLowerCase()==='k'){ev.preventDefault();open();}
 });
})();
