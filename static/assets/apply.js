(function(){ /* 온라인 입소상담 신청 */
  var f=document.getElementById('applyform');if(!f)return;
  var msg=document.getElementById('applymsg'),btn=f.querySelector('.ap-send');
  var FAIL='접수 여부를 확인하지 못했습니다. 다시 누르기 전에 전화(044-864-3015)로 확인해 주세요.';
  btn.disabled=false;
  // 새 접수 알림: 접수번호만 보냄. 실패해도 접수와 화면 표시에는 영향 없음
  function notify(no){
    if(!no||!f.dataset.notify)return;
    fetch(f.dataset.notify,{method:'POST',keepalive:true,headers:{'Content-Type':'application/json','Accept':'application/json'},
      body:JSON.stringify({'_subject':'[세종빌] 새 입소상담 신청이 접수되었습니다','접수번호':no,'안내':'담당자 계정으로 접수대장을 확인해 주세요. 이 메일에는 개인정보를 담지 않았습니다.'})}).catch(function(){});
  }
  // '없음'을 고르면 나머지를 풀고, 다른 것을 고르면 '없음'을 풂
  f.addEventListener('change',function(e){
    var t=e.target;if(t.type!=='checkbox'||!t.checked)return;
    var g=t.closest('[data-group]');if(!g)return;
    g.querySelectorAll('input').forEach(function(x){if(x!==t&&(t.hasAttribute('data-none')||x.hasAttribute('data-none')))x.checked=false});
  });
  // PC에서 영문 상태로 눌러도 한글(두벌식)로 입력. Caps Lock 을 켜면 영문 그대로
  (function(){
    if(!window.matchMedia||!matchMedia('(pointer:fine)').matches)return;
    var K={q:'ㅂ',w:'ㅈ',e:'ㄷ',r:'ㄱ',t:'ㅅ',y:'ㅛ',u:'ㅕ',i:'ㅑ',o:'ㅐ',p:'ㅔ',a:'ㅁ',s:'ㄴ',d:'ㅇ',f:'ㄹ',g:'ㅎ',h:'ㅗ',j:'ㅓ',k:'ㅏ',l:'ㅣ',z:'ㅋ',x:'ㅌ',c:'ㅊ',v:'ㅍ',b:'ㅠ',n:'ㅜ',m:'ㅡ',Q:'ㅃ',W:'ㅉ',E:'ㄸ',R:'ㄲ',T:'ㅆ',O:'ㅒ',P:'ㅖ'};
    var L='ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ',V='ㅏㅐㅑㅒㅓㅔㅕㅖㅗㅘㅙㅚㅛㅜㅝㅞㅟㅠㅡㅢㅣ',
        T=['','ㄱ','ㄲ','ㄳ','ㄴ','ㄵ','ㄶ','ㄷ','ㄹ','ㄺ','ㄻ','ㄼ','ㄽ','ㄾ','ㄿ','ㅀ','ㅁ','ㅂ','ㅄ','ㅅ','ㅆ','ㅇ','ㅈ','ㅊ','ㅋ','ㅌ','ㅍ','ㅎ'];
    var VV={'ㅗㅏ':'ㅘ','ㅗㅐ':'ㅙ','ㅗㅣ':'ㅚ','ㅜㅓ':'ㅝ','ㅜㅔ':'ㅞ','ㅜㅣ':'ㅟ','ㅡㅣ':'ㅢ'},
        TT={'ㄱㅅ':'ㄳ','ㄴㅈ':'ㄵ','ㄴㅎ':'ㄶ','ㄹㄱ':'ㄺ','ㄹㅁ':'ㄻ','ㄹㅂ':'ㄼ','ㄹㅅ':'ㄽ','ㄹㅌ':'ㄾ','ㄹㅍ':'ㄿ','ㄹㅎ':'ㅀ','ㅂㅅ':'ㅄ'};
    function syl(l,v,t){return String.fromCharCode(0xAC00+(L.indexOf(l)*21+V.indexOf(v))*28+T.indexOf(t))}
    function split(c){var n=c.charCodeAt(0)-0xAC00;if(n<0||n>11171)return null;return [L[Math.floor(n/588)],V[Math.floor(n%588/28)],T[n%28]]}
    // 앞 글자(prev)에 낱자(j)를 더한 결과
    function add(prev,j){
      var vowel=V.indexOf(j)>=0,p=prev&&split(prev);
      if(!p){
        if(prev&&vowel){if(L.indexOf(prev)>=0)return syl(prev,j,'');if(VV[prev+j])return VV[prev+j]}
        return prev+j;
      }
      var l=p[0],v=p[1],t=p[2];
      if(vowel){
        if(!t)return VV[v+j]?syl(l,VV[v+j],''):prev+j;
        var two=Object.keys(TT).filter(function(k){return TT[k]===t})[0];
        return two?syl(l,v,two[0])+syl(two[1],j,''):syl(l,v,'')+syl(t,j,'');
      }
      if(!t)return T.indexOf(j)>0?syl(l,v,j):prev+j;
      return TT[t+j]?syl(l,v,TT[t+j]):prev+j;
    }
    var last=null; // 방금 이 기능으로 넣은 위치
    f.addEventListener('mousedown',function(){last=null});
    f.addEventListener('focusout',function(){last=null});
    f.addEventListener('keydown',function(e){
      var el=e.target;
      if(!(el.tagName==='TEXTAREA'||(el.tagName==='INPUT'&&el.type==='text'&&!el.inputMode)))return;
      if(e.key==='Shift')return;
      if(e.isComposing||e.ctrlKey||e.metaKey||e.altKey||!/^[a-zA-Z]$/.test(e.key)||e.getModifierState('CapsLock')){last=null;return}
      e.preventDefault();
      var j=K[e.key]||K[e.key.toLowerCase()],a=el.selectionStart,b=el.selectionEnd;
      var join=last&&last.el===el&&last.pos===a&&a===b&&a>0,from=join?a-1:a;
      var out=add(join?el.value.charAt(a-1):'',j);
      if(el.maxLength>0&&el.value.length-(b-from)+out.length>el.maxLength)return;
      el.setRangeText(out,from,b,'end');
      last={el:el,pos:from+out.length};
    });
  })();
  f.addEventListener('submit',function(e){
    e.preventDefault();msg.textContent='';
    var miss=[].filter.call(f.querySelectorAll('[data-group]'),function(g){return !g.querySelector('input:checked')})[0];
    if(miss){msg.textContent='선택해 주세요: '+miss.dataset.group;miss.scrollIntoView({block:'center'});miss.querySelector('input').focus({preventScroll:true});return}
    var data={},fd=new FormData(f);
    fd.forEach(function(v,k){if(f.querySelector('[data-group="'+k+'"]')){(data[k]=data[k]||[]).push(v)}else data[k]=v.trim()});
    ['개인정보 동의','민감정보 동의','당사자 동의 확인'].forEach(function(k){data[k]=f.elements[k].checked});
    btn.disabled=true;btn.textContent='보내는 중…';
    function back(t){msg.textContent=t;btn.disabled=false;btn.textContent='상담 신청하기'}
    var stop=window.AbortController?new AbortController():null,timer=setTimeout(function(){if(stop)stop.abort()},40000);
    // 방문자의 구글 로그인 정보는 보내지 않음 (여러 계정 로그인 때 접수가 막히는 것을 피함)
    fetch(f.dataset.url,{method:'POST',credentials:'omit',headers:{'Content-Type':'text/plain;charset=utf-8'},body:JSON.stringify(data),signal:stop?stop.signal:undefined})
      .then(function(r){return r.json()}).then(function(r){
        clearTimeout(timer);
        if(!r.ok)return back(r.message||FAIL);
        notify(r.message);
        document.getElementById('applyno').textContent=r.message;
        f.reset();f.hidden=true;var d=document.getElementById('applydone');d.hidden=false;d.scrollIntoView({block:'center'});d.focus({preventScroll:true});
      }).catch(function(){clearTimeout(timer);back(FAIL)});
  });
})();
