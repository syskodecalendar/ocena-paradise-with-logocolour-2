/* Ocean Paradise — immersive concept · behaviour */
(function(){
  const $=(s,c=document)=>c.querySelector(s), $$=(s,c=document)=>[...c.querySelectorAll(s)];
  const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
  const hasG=typeof gsap!=='undefined'&&typeof ScrollTrigger!=='undefined';
  const curtain=$('#curtain');

  /* ---------------- booking engine link ---------------- */
  const BOOK='https://oceanparadiseresort.securedreservations.com/reservation';
  const DEST='b1db78f5-aef0-4466-85e4-6e8c0e88501f', PROP='UI-0480660';
  const iso=d=>{const z=n=>String(n).padStart(2,'0');return d.getFullYear()+'-'+z(d.getMonth()+1)+'-'+z(d.getDate())};
  const addDays=(d,n)=>{const x=new Date(d);x.setDate(x.getDate()+n);return x};
  function defaults(){const ci=addDays(new Date(),14);return {ci:iso(ci),co:iso(addDays(ci,4)),ad:2,ages:[]}}
  function state(){try{const s=JSON.parse(sessionStorage.getItem('opr_book')||'null');if(s&&s.ci>=iso(new Date()))return s}catch(e){}return defaults()}
  function bookURL(s){
    const guest='[ac1='+s.ad+',cc1='+s.ages.length+',ca1=['+s.ages.join(',')+']]';
    return BOOK+'?desttype=2&checkInDate='+s.ci+'&checkOutDate='+s.co+'&guest='+encodeURIComponent(guest)+'&destid='+DEST+'&propCode='+PROP;
  }
  window.oprBookURL=()=>bookURL(state());
  document.addEventListener('click',e=>{
    const b=e.target.closest('[data-book]');if(!b)return;
    e.preventDefault();location.href=bookURL(state());
  });
  $$('form.bookform').forEach(f=>{
    const ci=$('[name=ci]',f),co=$('[name=co]',f),ad=$('[name=ad]',f),ch=$('[name=ch]',f),ages=$('.ages',f),agesIn=$('.ages-in',f);
    const s=state();ci.value=s.ci;co.value=s.co;ad.value=s.ad;ch.value=s.ages.length;
    ci.min=iso(new Date());co.min=iso(addDays(new Date(),1));
    function drawAges(){
      const n=+ch.value,cur=$$('select',agesIn).map(x=>x.value);
      agesIn.innerHTML='';for(let i=0;i<n;i++){const sel=document.createElement('select');sel.setAttribute('aria-label','Age of child '+(i+1));for(let a=0;a<=17;a++){const o=document.createElement('option');o.value=a;o.textContent=a===0?'Under 1':a+' yrs';sel.appendChild(o)}sel.value=cur[i]||(s.ages[i]??5);agesIn.appendChild(sel)}
      ages.classList.toggle('show',n>0);
    }
    drawAges();ch.addEventListener('change',drawAges);
    ci.addEventListener('change',()=>{if(co.value<=ci.value)co.value=iso(addDays(new Date(ci.value),3));co.min=iso(addDays(new Date(ci.value),1))});
    f.addEventListener('submit',e=>{
      e.preventDefault();
      const st={ci:ci.value,co:co.value>ci.value?co.value:iso(addDays(new Date(ci.value),1)),ad:+ad.value,ages:$$('select',agesIn).map(x=>+x.value)};
      try{sessionStorage.setItem('opr_book',JSON.stringify(st))}catch(err){}
      location.href=bookURL(st);
    });
  });

  /* ---------------- chrome colour (light vs dark under the header) ---------------- */
  const DARK='.hero,.bleed,.tile,.dark,.deep,.sky,.next,footer,.aerial,.offer .oi';
  function chrome(){
    const y=46,x=innerWidth/2;
    const el=document.elementFromPoint(x,y);
    const isDark=el&&el.closest(DARK)&&!el.closest('#menu');
    document.body.classList.toggle('light-chrome',!isDark&&!$('#menu.open'));
  }
  addEventListener('scroll',chrome,{passive:true});addEventListener('resize',chrome);

  /* ---------------- pager dots (home) ---------------- */
  const pgSecs=$$('[data-pg]'),pager=$('.pager');
  if(pager&&pgSecs.length){
    pager.innerHTML=pgSecs.map((s,i)=>`<a href="#${s.id}" aria-label="${s.dataset.pg}"></a>`).join('');
    const dots=$$('a',pager);
    addEventListener('scroll',()=>{let k=0;pgSecs.forEach((s,i)=>{if(s.getBoundingClientRect().top<innerHeight*.5)k=i});dots.forEach((d,i)=>d.classList.toggle('on',i===k))},{passive:true});
  }

  /* ---------------- menu ---------------- */
  const menu=$('#menu');let lenis=null;
  $$('[data-menu]').forEach(b=>b.addEventListener('click',()=>{menu.classList.add('open');document.body.classList.add('light-chrome');lenis&&lenis.stop()}));
  $$('#menu .close').forEach(b=>b.addEventListener('click',()=>{menu.classList.remove('open');lenis&&lenis.start();chrome()}));
  addEventListener('keydown',e=>{if(e.key==='Escape'&&menu.classList.contains('open')){menu.classList.remove('open');lenis&&lenis.start();chrome()}});

  /* ---------------- page transitions ---------------- */
  const internal=a=>{const h=a.getAttribute('href')||'';return !(a.target==='_blank'||!h||h[0]==='#'||/^(mailto|tel|https?|javascript):/i.test(h))&&/\.html(#.*)?$/.test(h)};
  document.addEventListener('click',e=>{
    const a=e.target.closest('a');if(!a||e.defaultPrevented||e.metaKey||e.ctrlKey||!internal(a)||reduce||!curtain)return;
    e.preventDefault();curtain.classList.remove('up');curtain.classList.add('down');void curtain.offsetWidth;curtain.classList.remove('down');curtain.classList.add('cover');
    setTimeout(()=>location.href=a.getAttribute('href'),850);
  });
  const openCurtain=()=>{if(curtain){curtain.classList.remove('cover','down');curtain.classList.add('up')}};
  addEventListener('pageshow',e=>{if(e.persisted)openCurtain()});

  /* ---------- hero film: drone intro (0:00-0:14) then the resort clip, cross-faded, looping ---------- */
  (function(){
    const box=document.querySelector('[data-seq]');if(!box)return;
    const vids=[...box.querySelectorAll('video')];if(!vids.length)return;
    if(matchMedia('(prefers-reduced-motion: reduce)').matches){vids.forEach(v=>{v.removeAttribute('autoplay');v.pause()});return}
    let cur=0,switching=false;
    vids.forEach(v=>{v.muted=true;v.defaultMuted=true;v.controls=false;v.loop=false});
    const play=v=>{const p=v.play();p&&p.catch(()=>{})};
    const showBox=()=>box.classList.add('on');
    vids[0].addEventListener('playing',showBox,{once:true});
    function advance(){
      if(switching||vids.length<2)return;switching=true;
      const a=vids[cur],n=(cur+1)%vids.length,b=vids[n];
      try{b.currentTime=0}catch(e){}play(b);b.classList.add('on');
      setTimeout(()=>{a.classList.remove('on');setTimeout(()=>{a.pause();try{a.currentTime=0}catch(e){}switching=false},900)},50);
      cur=n;
    }
    vids.forEach((v,i)=>{
      v.addEventListener('timeupdate',()=>{if(i===cur&&v.duration&&v.currentTime>=v.duration-0.9)advance()});
      v.addEventListener('ended',()=>{if(i===cur){if(vids.length<2){v.currentTime=0;play(v)}else advance()}});
    });
    const kick=()=>{const v=vids[cur];if(v.paused)play(v)};
    kick();
    ['pointermove','mousemove','wheel','scroll','touchstart','keydown','click'].forEach(ev=>addEventListener(ev,kick,{passive:true}));
    new IntersectionObserver(es=>es.forEach(en=>{en.isIntersecting?kick():vids[cur].pause()}),{threshold:0}).observe(box);
    document.addEventListener('visibilitychange',()=>{document.hidden?vids[cur].pause():kick()});
  })();

  /* ---------------- carousels ---------------- */
  $$('.car').forEach(c=>{
    const tr=$('.track',c),slides=$$('.slide',c),n=slides.length;if(!n)return;
    const cnt=$('.cnt',c),bar=$('.bar i',c);let i=0,timer;
    function go(k){
      i=(k+n)%n;const sw=slides[0].getBoundingClientRect().width,mg=parseFloat(getComputedStyle(slides[0]).marginLeft)*2;
      const vpW=$('.vp',c).getBoundingClientRect().width;
      tr.style.transform=`translateX(${(vpW-sw)/2-i*(sw+mg)-mg/2}px)`;
      slides.forEach((s,j)=>s.classList.toggle('on',j===i));
      if(cnt)cnt.textContent=String(i+1).padStart(2,'0')+' / '+String(n).padStart(2,'0');
      if(bar)bar.style.width=((i+1)/n*100)+'%';
    }
    $('.prev',c).onclick=()=>{go(i-1);restart()};$('.nxt',c).onclick=()=>{go(i+1);restart()};
    slides.forEach((s,j)=>s.addEventListener('click',e=>{if(j!==i){e.stopPropagation();go(j);restart()}},true));
    let sx=null;c.addEventListener('touchstart',e=>sx=e.touches[0].clientX,{passive:true});
    c.addEventListener('touchend',e=>{if(sx===null)return;const dx=e.changedTouches[0].clientX-sx;if(Math.abs(dx)>40){go(i+(dx<0?1:-1));restart()}sx=null});
    function restart(){clearInterval(timer);timer=setInterval(()=>go(i+1),6000)}
    addEventListener('resize',()=>go(i));go(0);restart();
  });

  /* ---------------- lightbox ---------------- */
  const lb=$('#lb');let L=[],li=0;
  const show=()=>{$('img',lb).src=L[li].src;$('.c',lb).textContent=(li+1)+' / '+L.length};
  document.addEventListener('click',e=>{
    const t=e.target.closest('[data-lb]');if(!t||!lb)return;
    if(t.classList.contains('slide')&&!t.classList.contains('on'))return;
    const g=t.closest('[data-lb-group]')||document;L=$$('[data-lb]',g).filter(x=>!x.classList.contains('hide')).map(x=>$('img',x)||x);
    li=Math.max(0,L.indexOf($('img',t)||t));show();lb.classList.add('open');lenis&&lenis.stop();
  });
  if(lb){const close=()=>{lb.classList.remove('open');lenis&&lenis.start()};
    $('.x',lb).onclick=close;$('.p',lb).onclick=()=>{li=(li-1+L.length)%L.length;show()};$('.n',lb).onclick=()=>{li=(li+1)%L.length;show()};
    lb.addEventListener('click',e=>{if(e.target===lb)close()});
    addEventListener('keydown',e=>{if(!lb.classList.contains('open'))return;if(e.key==='Escape')close();if(e.key==='ArrowLeft')$('.p',lb).click();if(e.key==='ArrowRight')$('.n',lb).click()});}

  /* ---------------- gallery filter / forms ---------------- */
  $$('.filters button').forEach(b=>b.addEventListener('click',()=>{$$('.filters button').forEach(x=>x.classList.toggle('on',x===b));const f=b.dataset.f;$$('.masonry figure').forEach(fg=>fg.classList.toggle('hide',f!=='all'&&fg.dataset.cat!==f));hasG&&ScrollTrigger.refresh()}));
  $$('form.form').forEach(f=>f.addEventListener('submit',e=>{e.preventDefault();f.classList.add('sent')}));

  /* ---------------- counters ---------------- */
  const fmt=(el,v)=>{const d=+el.dataset.dec||0;el.firstChild.nodeValue=Number(v.toFixed(d)).toLocaleString('en-US',{minimumFractionDigits:d,maximumFractionDigits:d})};
  const cio=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;cio.unobserve(e.target);const el=e.target,t=+el.dataset.count;
    if(!hasG||reduce){fmt(el,t);return}const o={v:0};gsap.to(o,{v:t,duration:2.2,ease:'power3.out',onUpdate:()=>fmt(el,o.v)})}),{threshold:.5});
  $$('[data-count]').forEach(c=>cio.observe(c));

  /* ---------------- entry ---------------- */
  let started=false;
  function start(){if(started)return;started=true;openCurtain();chrome();
    if(!hasG||reduce)return;
    gsap.from('.hero .media',{scale:1.18,duration:2.8,ease:'expo.out',delay:.3});
    gsap.from('.hero .ln>span',{yPercent:115,duration:1.5,stagger:.12,ease:'expo.out',delay:.55});
    gsap.from('.hero .fade, .top-logo',{opacity:0,y:20,duration:1.4,stagger:.1,ease:'power3.out',delay:.9});
  }
  if(!hasG){addEventListener('load',start);setTimeout(start,1500);return}
  gsap.registerPlugin(ScrollTrigger);
  if(typeof Lenis!=='undefined'&&!reduce){
    lenis=new Lenis({lerp:.075,smoothWheel:true});lenis.on('scroll',ScrollTrigger.update);lenis.on('scroll',chrome);
    gsap.ticker.add(t=>lenis.raf(t*1000));gsap.ticker.lagSmoothing(0);
    $$('a[href^="#"]').forEach(a=>a.addEventListener('click',e=>{const h=a.getAttribute('href');if(h.length<2)return;const t=$(h);if(!t)return;e.preventDefault();lenis.scrollTo(t,{duration:1.8})}));
  }
  if(reduce){start();return}

  // hero: media drifts and title lifts away
  if($('.hero')){
    gsap.to('.hero .media',{yPercent:18,ease:'none',scrollTrigger:{trigger:'.hero',start:'top top',end:'bottom top',scrub:true}});
    gsap.to('.hero .ttl',{yPercent:-30,opacity:0,ease:'none',scrollTrigger:{trigger:'.hero',start:'top top',end:'70% top',scrub:true}});
  }
  // section reveals
  $$('.rv').forEach(el=>gsap.from(el,{y:60,opacity:0,duration:1.4,ease:'power3.out',scrollTrigger:{trigger:el,start:'top 88%'}}));
  $$('.rv-lines').forEach(el=>gsap.from($$('.ln>span',el),{yPercent:110,duration:1.4,stagger:.1,ease:'expo.out',scrollTrigger:{trigger:el,start:'top 85%'}}));
  $$('.intro .copy p, .collage .txt p').forEach(p=>gsap.from(p,{opacity:0,y:30,duration:1.4,ease:'power3.out',scrollTrigger:{trigger:p,start:'top 90%'}}));
  $$('.numgrid').forEach(g=>gsap.from($$('a',g),{opacity:0,y:40,duration:1.2,stagger:.1,ease:'power3.out',scrollTrigger:{trigger:g,start:'top 85%'}}));
  $$('.cards').forEach(g=>gsap.from($$('.card',g),{opacity:0,y:60,duration:1.3,stagger:.12,ease:'power3.out',scrollTrigger:{trigger:g,start:'top 85%'}}));
  $$('.rows, .spec2, .amen, .notes, .stats, .contacts, .tbl-wrap, .chips, .climate, details.acc').forEach(el=>gsap.from(el,{opacity:0,y:40,duration:1.2,ease:'power3.out',scrollTrigger:{trigger:el,start:'top 90%'}}));
  // full-bleed chapters: image settles, title rises
  $$('.bleed').forEach(b=>{
    gsap.fromTo($('.im',b),{scale:1.3,yPercent:-6},{scale:1,yPercent:6,ease:'none',scrollTrigger:{trigger:b,start:'top bottom',end:'bottom top',scrub:true}});
    gsap.from($('.t',b),{opacity:0,y:60,duration:1.6,ease:'power3.out',scrollTrigger:{trigger:b,start:'top 55%'}});
  });
  // aerial zoom
  $$('.aerial img').forEach(img=>gsap.fromTo(img,{scale:1.35},{scale:1,ease:'none',scrollTrigger:{trigger:img.parentElement,start:'top bottom',end:'bottom bottom',scrub:true}}));
  // parallax media
  $$('[data-speed]').forEach(el=>gsap.fromTo(el,{yPercent:0},{yPercent:+el.dataset.speed,ease:'none',scrollTrigger:{trigger:el.parentElement,start:'top bottom',end:'bottom top',scrub:true}}));
  $$('.collage figure').forEach((f,i)=>gsap.fromTo(f,{y:(i%2?120:60)},{y:(i%2?-120:-60),ease:'none',scrollTrigger:{trigger:'.collage',start:'top bottom',end:'bottom top',scrub:true}}));
  $$('.tile').forEach(t=>gsap.fromTo($('img',t),{yPercent:-5,scale:1.12},{yPercent:5,scale:1.12,ease:'none',scrollTrigger:{trigger:t,start:'top bottom',end:'bottom top',scrub:true}}));
  $$('.split .media, .offer .oi').forEach(m=>gsap.from(m,{clipPath:'inset(18% 18% 18% 18%)',duration:1.8,ease:'expo.out',scrollTrigger:{trigger:m,start:'top 80%'}}));
  $$('.climate .bar i').forEach((b,i)=>gsap.from(b,{scaleY:0,duration:1.3,delay:i*.04,ease:'expo.out',scrollTrigger:{trigger:'.climate',start:'top 80%'}}));
  $$('.next img').forEach(img=>gsap.fromTo(img,{yPercent:-8,scale:1.15},{yPercent:8,scale:1.15,ease:'none',scrollTrigger:{trigger:img.parentElement,start:'top bottom',end:'bottom top',scrub:true}}));
  addEventListener('load',()=>ScrollTrigger.refresh());
  document.readyState==='complete'?start():addEventListener('load',start);
  setTimeout(start,2500);
})();
