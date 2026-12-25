(function(){
  var d=document,root=d.documentElement,still=matchMedia('(prefers-reduced-motion:reduce)').matches;
  root.classList.replace('no-js','js');

  /* Bar: hides on the way down, returns on the first move up. On the homepage it stays, in black, until the film is covered */
  var bar=d.querySelector('.bar'),drop=bar.querySelector('.drop'),veil=d.querySelector('.veil'),fine=matchMedia('(hover:hover) and (pointer:fine)').matches,last=scrollY,now=null,timer=0,film=root.dataset.bar==='clear'&&d.querySelector('.hero');
  function onScroll(){
    var y=Math.max(0,scrollY);
    bar.classList.toggle('moved',y>2);
    if(y<8){bar.classList.remove('off-top','away')}
    else if(Math.abs(y-last)>5){
      if(y>last&&y>(film?film.offsetHeight-bar.offsetHeight:60)&&!now)bar.classList.add('away');
      if(y<last){bar.classList.remove('away');bar.classList.add('off-top')}
      last=y;
    }
    if(y<8)last=y;
  }
  addEventListener('scroll',onScroll,{passive:true});onScroll();

  /* The tiles under the film lag behind the scroll by up to 100 px and settle softly, on the way down and on the way up. Tiles that share a row move together */
  var field=d.querySelector('.cover>.tiles');
  if(field&&!still){
    var tiles=[].slice.call(field.querySelectorAll('.tile')),rows=[],then=0,busy=false;
    field.classList.add('drift');
    function gather(){
      var top=field.getBoundingClientRect().top+scrollY,end=-1;rows=[];
      tiles.forEach(function(t){
        var y=t.offsetTop,b=y+t.offsetHeight;
        if(y>=end-1){rows.push({at:top+y,put:null,all:[]});end=b}else end=Math.max(end,b);
        rows[rows.length-1].all.push(t);
      });
      rows.forEach(function(r,i){r.far=i===rows.length-1&&r.all.length===1?66:100}); /* a single last tile stays inside the section */
    }
    function drift(t){
      var h=innerHeight,k=then?1-Math.exp((then-t)/300):1,more=false;then=t;
      rows.forEach(function(r){
        var to=r.far*Math.min(1,Math.max(0,((r.at-scrollY)/h-.05)/.83));
        if(r.put===null)r.put=to;else r.put+=(to-r.put)*k;
        if(Math.abs(to-r.put)<.05)r.put=to;else more=true;
        if(r.shown!==r.put){r.shown=r.put;r.all.forEach(function(e){e.style.translate='0 '+r.put.toFixed(2)+'px';e.style.opacity=(1-r.put*.003).toFixed(3)})}
      });
      if(more)requestAnimationFrame(drift);else{busy=false;then=0}
    }
    function wake(){if(!busy){busy=true;then=performance.now()-16;requestAnimationFrame(drift)}}
    gather();wake();addEventListener('scroll',wake,{passive:true});
    new ResizeObserver(function(){gather();wake()}).observe(field);
  }

  /* Panels inside the bar */
  var opens=[].slice.call(bar.querySelectorAll('[data-pane]'));
  function pane(id){
    if(id===now)return;now=id;
    opens.forEach(function(o){var me=o.dataset.pane===id;o.classList.toggle('lit',me);if(o.hasAttribute('aria-expanded'))o.setAttribute('aria-expanded',me)});
    bar.querySelectorAll('.pane').forEach(function(p){p.classList.toggle('on',p.id==='pane-'+id)});
    bar.classList.toggle('open',!!id);veil.classList.toggle('on',!!id);
    var p=id&&d.getElementById('pane-'+id);drop.style.height=p?p.offsetHeight+'px':'0';
  }
  opens.forEach(function(o){
    var id=o.dataset.pane;
    if(o.dataset.on==='hover'){
      if(fine)o.addEventListener('mouseenter',function(){clearTimeout(timer);timer=setTimeout(function(){pane(id)},now?0:90)});
    }else{
      o.setAttribute('role','button');o.setAttribute('aria-expanded','false');o.setAttribute('aria-controls','pane-'+id);
      var go=function(e){e.preventDefault();clearTimeout(timer);var open=now!==id;pane(open?id:null);if(open&&id==='search')ready(function(){d.getElementById('find').focus()})};
      o.addEventListener('click',go);o.addEventListener('keydown',function(e){if(e.key===' ')go(e)});
    }
  });
  if(fine)bar.addEventListener('mouseleave',function(){clearTimeout(timer);if(now&&now!=='search'&&now!=='company')timer=setTimeout(function(){pane(null)},140)});
  veil.addEventListener('click',function(){pane(null)});
  addEventListener('keydown',function(e){if(e.key==='Escape'&&now){var o=opens.filter(function(x){return x.dataset.pane===now&&x.offsetParent})[0];pane(null);if(o)o.focus()}});
  bar.addEventListener('focusout',function(e){if(now&&e.relatedTarget&&!bar.contains(e.relatedTarget))pane(null)});

  /* Search: the index loads on first use and also works from disk */
  var state=0,wait=[];
  function ready(f){if(state===2)return f();wait.push(f);if(state)return;state=1;var t=d.createElement('script');t.src=bar.dataset.index;t.onload=function(){state=2;wait.forEach(function(x){x()})};d.head.append(t)}
  function find(t){
    t=t.trim().toLowerCase().split(/\s+/).filter(Boolean);if(!t.length)return [];
    return window.SEARCH.map(function(p){var s=0,f=[p[1],p[2],p[3]].map(function(x){return x.toLowerCase()});for(var i=0;i<t.length;i++){var v=(f[0].indexOf(t[i])>-1?8:0)+(f[1].indexOf(t[i])>-1?3:0)+(f[2].indexOf(t[i])>-1?1:0);if(!v)return null;s+=v}return [s,p]}).filter(Boolean).sort(function(a,b){return b[0]-a[0]}).map(function(x){return x[1]});
  }
  function results(box,out,note,max){
    var run=function(){ready(function(){
      var hits=find(box.value);out.textContent='';note.textContent=box.value.trim()?(hits.length?hits.length+(hits.length===1?' page':' pages'):'No page matches. Try a broader word.'):'';
      hits.slice(0,max).forEach(function(p){var li=d.createElement('li'),l=d.createElement('a'),b=d.createElement('b'),t=d.createElement('span');l.href=bar.dataset.root+p[0];b.textContent=p[1];t.textContent=p[2];l.append(b,t);if(max>8)l.append(d.createElement('span'));li.append(l);out.append(li)});
      if(now==='search')drop.style.height=d.getElementById('pane-search').offsetHeight+'px';
    })};
    box.addEventListener('input',run);return run;
  }
  results(d.getElementById('find'),d.getElementById('found'),d.getElementById('found-n'),8);
  var q=d.getElementById('q');
  if(q){var run=results(q,d.getElementById('results'),d.getElementById('count'),60),pre=new URLSearchParams(location.search).get('q');if(pre){q.value=pre;run()}}

  /* Newsroom: filter the list that is already on the page */
  var sift=d.getElementById('sift');
  if(sift){var items=[].slice.call(d.getElementById('sift-list').children),said=d.getElementById('sift-n');sift.addEventListener('input',function(){var t=sift.value.trim().toLowerCase().split(/\s+/).filter(Boolean),n=0;items.forEach(function(x){var s=x.textContent.toLowerCase(),ok=t.every(function(w){return s.indexOf(w)>-1});x.hidden=!ok;n+=ok});said.textContent=n?n+(n===1?' article':' articles'):'No article matches. Try a broader word.'})}

  /* Hero: hard cuts between shots, headline settles letter by letter */
  var reel=d.querySelector('.hero-media');
  if(reel&&!still){
    var shots=[].slice.call(reel.querySelectorAll(':scope>picture,:scope>video')),at=0;
    addEventListener('load',function(){
      /* fetch a shot only when it is the next one */
      var want=function(k){var p=shots[k%shots.length];if(p.had||k%shots.length===0)return;p.had=1;if(p.play){p.poster=p.dataset.poster;p.preload='auto';p.load();return}p.querySelectorAll('[data-srcset]').forEach(function(x){x.srcset=x.dataset.srcset});var im=p.querySelector('img');im.src=im.dataset.src};
      setTimeout(want,1200,1);
      var hold=reel.querySelector('.hold'),held=false;hold.hidden=false;hold.addEventListener('click',function(){held=!held;if(shots[at].play)held?shots[at].pause():shots[at].play();hold.setAttribute('aria-pressed',held);hold.textContent=held?'Play':'Pause'});
      var since=performance.now(),ready=function(s){if(s.play)return s.readyState>2;var im=s.querySelector('img');return im.currentSrc.indexOf('data:')&&im.complete&&im.naturalWidth};
      /* a moving shot is cut when it ends, a photograph after 2.6 seconds */
      var under=false; /* once the next section covers the films they stop, and nothing more is fetched */
      setInterval(function(){
        var u=scrollY>=reel.offsetHeight;if(u!==under){under=u;if(shots[at].play&&!held){if(u)shots[at].pause();else shots[at].play().catch(function(){})}}
        if(d.hidden||held||under){since+=100;return}
        var now=shots[at],t=performance.now()-since;
        if(now.play?!now.ended&&t<9000:t<2600)return;
        var n=(at+1)%shots.length;
        if(!ready(shots[n])){if(t<12000)return;n=0;if(at===0||!ready(shots[0]))return}
        if(shots[n].play){shots[n].currentTime=0;shots[n].play().catch(function(){})}
        now.classList.remove('on');shots[n].classList.add('on');at=n;since=performance.now();want(at+1);
      },100);
      if(shots[0].play)shots[0].play().catch(function(){});
    });
    var glyph='ABCDEFGHKLMNOPRSTUVXYZ',parts=[].slice.call(reel.querySelectorAll('[data-settle]')).map(function(e){return [e,e.textContent]}),t0=performance.now();
    (function step(t){var k=(t-t0)/900,done=k>=1;parts.forEach(function(p,r){p[0].textContent=done?p[1]:p[1].split('').map(function(c,i){return c===' '||c==='\u00a0'||i/p[1].length<k*1.25-r*.04?c:glyph[(i*7+Math.floor(t/55)*5+r*3)%glyph.length]}).join('')});if(!done)requestAnimationFrame(step)})(t0);
  }

  /* No motion wanted: rest on a frame where the molecule is already in view */
  if(reel&&still&&reel.querySelector('video.on')){var rest=reel.querySelector('video.on');rest.poster=rest.poster.replace('.jpg','-still.jpg')}

  /* Side panels */
  d.querySelectorAll('[data-dialog]').forEach(function(b){
    var g=d.getElementById(b.dataset.dialog);
    b.addEventListener('click',function(){g.showModal();root.style.overflow='hidden'});
    g.addEventListener('close',function(){root.style.overflow=''});
    g.addEventListener('click',function(e){if(e.target===g||e.target.closest('.close'))g.close()});
  });

  /* Reveal once */
  var rise=d.querySelectorAll('.rise');
  if(still||!('IntersectionObserver' in window))rise.forEach(function(e){e.classList.add('in')});
  else{var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px'});rise.forEach(function(e){io.observe(e)})}

  /* Tabs */
  d.querySelectorAll('.tabs').forEach(function(t){
    var tabs=[].slice.call(t.querySelectorAll('[role=tab]')),panes=[].slice.call(t.querySelectorAll('[role=tabpanel]'));
    function show(i,focus){tabs.forEach(function(b,k){b.setAttribute('aria-selected',k===i);b.tabIndex=k===i?0:-1;panes[k].hidden=k!==i});if(focus)tabs[i].focus()}
    tabs.forEach(function(b,i){
      b.addEventListener('click',function(){show(i)});
      b.addEventListener('keydown',function(e){var n={ArrowRight:i+1,ArrowLeft:i-1,Home:0,End:tabs.length-1}[e.key];if(n===undefined)return;e.preventDefault();show((n+tabs.length)%tabs.length,true)});
    });
    show(0);
  });

  /* Contents list follows the reader */
  var toc=d.querySelectorAll('.toc a[href^="#"]');
  if(toc.length&&'IntersectionObserver' in window){
    var spy=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting)toc.forEach(function(a){if(a.hash==='#'+e.target.id)a.setAttribute('aria-current','true');else a.removeAttribute('aria-current')})})},{rootMargin:'-15% 0px -75% 0px'});
    toc.forEach(function(a){var t=d.getElementById(a.hash.slice(1));if(t)spy.observe(t)});
  }

  /* Plasmid: one point per base pair of a real sequence */
  d.querySelectorAll('canvas[data-seq]').forEach(function(c){
    var s=c.dataset.seq,n=s.length,marks=JSON.parse(c.dataset.marks||'[]'),x=c.getContext('2d'),w,h,r,on=false,a=0,then=0,lum={A:1,T:.84,G:.68,C:.54};
    function size(){var b=c.getBoundingClientRect();r=Math.min(devicePixelRatio||1,2);w=b.width;h=b.height;c.width=w*r;c.height=h*r;draw()}
    function draw(){
      x.setTransform(r,0,0,r,0,0);x.clearRect(0,0,w,h);
      var R=Math.min(w*(w<600?.4:.36),h*.8),cx=w/2,cy=h/2,T=n/10.5,tilt=.46,k1=Math.max(.8,R/520);
      for(var k=0;k<2;k++)for(var i=0;i<n;i++){
        var u=i/n*6.28318+a,tw=i/n*T*6.28318+k*3.14159,q=R*.085,z0=Math.sin(tw)*q,rr=R+Math.cos(tw)*q,X=Math.cos(u)*rr,Y=Math.sin(u)*rr;
        var sy=Y*tilt-z0*.86,dep=(Y/R+1)/2,b=lum[s[i]]||.3;
        x.fillStyle='rgba(255,255,255,'+(b*(.34+.66*dep)).toFixed(3)+')';var g=(1+1.35*dep)*k1;x.fillRect(cx+X,cy+sy,g,g);
      }
      /* Labels keep a fixed distance from each other; a thin line leads back to the true position */
      x.font='500 '+(w<600?12:15)+'px "Geist Mono",monospace';x.textBaseline='middle';x.lineWidth=1.25;
      var gap=w<600?18:26,side={left:[],right:[]};
      marks.forEach(function(m){var u=m[1]/n*6.28318+a,cX=Math.cos(u),sY=Math.sin(u);(cX>0?side.left:side.right).push({t:m[0]+' '+m[1],s:cX>0?1:-1,x:cx+cX*R*1.1,y:cy+sY*R*1.1*tilt,o:.45+.55*(sY+1)/2,ly:cy+sY*R*1.3*tilt+(w<600?R*.24:0)})});
      ['left','right'].forEach(function(al){
        var g=side[al].sort(function(p,q){return p.ly-q.ly}),mid=0;if(!g.length)return;
        g.forEach(function(p){mid+=p.ly/g.length});for(var i=1;i<g.length;i++)g[i].ly=Math.max(g[i].ly,g[i-1].ly+gap);
        var off=mid;g.forEach(function(p){off-=p.ly/g.length});x.textAlign=al;
        g.forEach(function(p){var wd=x.measureText(p.t).width,X=cx+p.s*Math.min(R*1.2,w/2-wd-14),Y=Math.min(h-14,Math.max(14,p.ly+off));
          x.strokeStyle=x.fillStyle='rgba(220,174,78,'+p.o.toFixed(2)+')';x.beginPath();x.arc(p.x,p.y,3,0,6.3);x.fill();x.beginPath();x.moveTo(p.x,p.y);x.lineTo(X-p.s*2,Y);x.lineTo(X+p.s*6,Y);x.stroke();x.fillText(p.t,X+p.s*11,Y)})
      });
    }
    function loop(t){if(!on)return;if(t-then>30){a+=.0016*Math.min(3,(t-then)/16);then=t;draw()}requestAnimationFrame(loop)}
    new ResizeObserver(size).observe(c);
    if(!still)new IntersectionObserver(function(e){var v=e[0].isIntersecting;if(v&&!on){on=true;then=performance.now();requestAnimationFrame(loop)}else on=v}).observe(c);
  });


  /* Plasmid map: the ring draws itself, then answers questions about any part of it */
  d.querySelectorAll('.pmap').forEach(function(fig){
    var stage=fig.querySelector('.pmap-stage'),card=fig.querySelector('.pcard'),
        wide=fig.querySelector('.pmap-svg.wide'),seq=fig.dataset.seq||'',read=1,n=+fig.dataset.n,pin=null,over=false;
    /* The drawing follows the scroll while the section is held in place */
    var track=fig.querySelector('.pmap-track')||fig.closest('.pmap-track'),slow=matchMedia('(prefers-reduced-motion: reduce)').matches,wait=false;
    function prog(){
      if(!track||slow){fig.style.setProperty('--p',1);return}
      var r=track.getBoundingClientRect(),lead=Math.min(innerHeight*.75,Math.max(0,r.height-innerHeight)*.55),h=r.height-innerHeight+lead;
      fig.style.setProperty('--p',(h>40?Math.min(1,Math.max(0,(lead-r.top)/h)):(r.top<innerHeight*.8?1:0)).toFixed(3));
    }
    addEventListener('scroll',function(){if(!wait){wait=true;requestAnimationFrame(function(){wait=false;prog()})}},{passive:true});
    addEventListener('resize',prog);prog();

    function esc(t){return (t||'').replace(/[&<>]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;'}[c]})}
    function rows(s){
      var k=s.k==='site',o='<b>'+esc(s.name)+'</b><dl>';
      o+='<dt>'+(k?'Position':'Range')+'</dt><dd>'+esc(s.pos)+'</dd>';
      if(k){o+='<dt>Recognises</dt><dd>'+esc(s.gc)+'</dd><dt>In this molecule</dt><dd>'+esc(s.strand)+'</dd>'}
      else{o+='<dt>Length</dt><dd>'+esc(s.len)+'</dd><dt>Strand</dt><dd>'+esc(s.strand)+'</dd><dt>GC</dt><dd>'+esc(s.gc)+'</dd>'}
      o+='</dl>';
      if(s.ctx){var f=+s.flank,l=+s.lit;o+='<p class="seq">'+esc(s.ctx.slice(0,f))+'<b>'+esc(s.ctx.slice(f,f+l))+'</b>'+esc(s.ctx.slice(f+l))+'</p>'}
      if(s.note)o+='<p class="note">'+esc(s.note)+'</p>';
      return o;
    }
    function place(el){
      var r=el.getBoundingClientRect(),s=stage.getBoundingClientRect(),w=card.offsetWidth,h=card.offsetHeight;
      if(getComputedStyle(card).position!=='absolute')return;
      var mid=r.left+r.width/2-s.left,left=mid>s.width/2?r.right-s.left+14:r.left-s.left-w-14;
      if(left+w>s.width-8)left=r.left-s.left-w-14;
      if(left<8)left=r.right-s.left+14;
      card.style.left=Math.max(8,Math.min(s.width-w-8,left))+'px';
      card.style.top=Math.max(8,Math.min(s.height-h-8,r.top+r.height/2-s.top-h/2))+'px';
    }
    function show(el){
      var s=el.dataset;if(!s.name)return;
      fig.querySelectorAll('.lab.on,[aria-pressed=true]').forEach(function(x){x.classList.remove('on');if(x.tagName==='BUTTON')x.setAttribute('aria-pressed','false')});
      var g=el.tagName==='BUTTON'?fig.querySelector('.pmap-svg.wide [data-name="'+s.name+'"][data-pos="'+s.pos+'"]'):el;
      if(g)g.classList.add('on');
      if(el.tagName==='BUTTON')el.setAttribute('aria-pressed','true');
      stage.classList.add('sel');card.hidden=false;card.innerHTML=rows(s);
      [].forEach.call(card.children,function(c,i){c.style.setProperty('--i',i)});
      card.style.animation='none';card.offsetHeight;card.style.animation='';
      if(card.getAnimations)setTimeout(function(){card.getAnimations({subtree:true}).forEach(function(x){if(!x.currentTime)x.finish()})},320);
      place(g&&g.getBoundingClientRect().width?g:el);
    }
    function clear(){
      if(pin)return;
      fig.querySelectorAll('.lab.on').forEach(function(x){x.classList.remove('on')});
      fig.querySelectorAll('[aria-pressed=true]').forEach(function(x){x.setAttribute('aria-pressed','false')});
      stage.classList.remove('sel');card.hidden=true;
    }
    fig.querySelectorAll('[data-k]').forEach(function(el){
      el.addEventListener('pointerenter',function(){over=true;if(!pin)show(el)});
      el.addEventListener('pointerleave',function(){over=false;clear()});
      el.addEventListener('focus',function(){show(el)});
      el.addEventListener('blur',function(){if(pin!==el)clear()});
      var toggle=function(){if(pin===el){pin=null;clear()}else{pin=null;show(el);pin=el}};
      el.addEventListener('click',toggle);
      el.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();toggle()}});
    });
    d.addEventListener('keydown',function(e){if(e.key==='Escape'&&pin){pin=null;clear()}});
    d.addEventListener('pointerdown',function(e){if(pin&&!fig.contains(e.target)){pin=null;clear()}},true);

    /* Reading the molecule under the pointer */
    if(wide&&read&&seq){
      var probe=wide.querySelector('.probe'),ray=wide.querySelector('.probe-ray'),dot=wide.querySelector('.probe-dot'),
          num=wide.querySelector('.probe-num'),sq=wide.querySelector('.probe-seq'),cx=+wide.dataset.cx,cy=+wide.dataset.cy,R=+wide.dataset.r,vb=wide.viewBox.baseVal;
      wide.addEventListener('pointermove',function(e){
        if(e.pointerType!=='mouse')return;
        var b=wide.getBoundingClientRect(),k=Math.min(b.width/vb.width,b.height/vb.height),
            x=(e.clientX-b.left-(b.width-vb.width*k)/2)/k+vb.x-cx,y=(e.clientY-b.top-(b.height-vb.height*k)/2)/k+vb.y-cy,
            dist=Math.sqrt(x*x+y*y);
        if(over||dist<R-160||dist>R+30){probe.classList.remove('on');return}
        var bp=Math.round(((Math.atan2(x,-y)/6.283185+1)%1)*n)||n,a=(bp/n)*6.283185,si=Math.sin(a),co=Math.cos(a);
        ray.setAttribute('d','M'+(cx+si*(R-150)).toFixed(1)+' '+(cy-co*(R-150)).toFixed(1)+'L'+(cx+si*(R+14)).toFixed(1)+' '+(cy-co*(R+14)).toFixed(1));
        dot.setAttribute('cx',(cx+si*R).toFixed(1));dot.setAttribute('cy',(cy-co*R).toFixed(1));
        num.textContent='position '+bp.toLocaleString('en-US');probe.classList.add('on');
        var i=bp-1,o='';for(var j=-10;j<=10;j++)o+=seq[((i+j)%n+n)%n];
        sq.textContent=o;
      });
      wide.addEventListener('pointerleave',function(){probe.classList.remove('on')});
    }
  });

})();
