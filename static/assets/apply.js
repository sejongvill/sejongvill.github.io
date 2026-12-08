(function(){ /* 온라인 입주상담 신청 */
  var f=document.getElementById('applyform');if(!f)return;
  var msg=document.getElementById('applymsg'),btn=f.querySelector('.ap-send');
  var FAIL='접수 여부를 확인하지 못했습니다. 다시 누르기 전에 전화(044-864-3015)로 확인해 주세요.';
  btn.disabled=false;
  // 새 접수 알림: 접수번호만 보냄. 실패해도 접수와 화면 표시에는 영향 없음
  function notify(no){
    if(!no||!f.dataset.notify)return;
    fetch(f.dataset.notify,{method:'POST',keepalive:true,headers:{'Content-Type':'application/json','Accept':'application/json'},
      body:JSON.stringify({'_subject':'[세종빌] 새 입주상담 신청이 접수되었습니다','접수번호':no,'안내':'담당자 계정으로 접수대장을 확인해 주세요. 이 메일에는 개인정보를 담지 않았습니다.'})}).catch(function(){});
  }
  // '없음'을 고르면 나머지를 풀고, 다른 것을 고르면 '없음'을 풂
  f.addEventListener('change',function(e){
    var t=e.target;if(t.type!=='checkbox'||!t.checked)return;
    var g=t.closest('[data-group]');if(!g)return;
    g.querySelectorAll('input').forEach(function(x){if(x!==t&&(t.hasAttribute('data-none')||x.hasAttribute('data-none')))x.checked=false});
  });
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
