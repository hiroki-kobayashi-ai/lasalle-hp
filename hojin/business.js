'use strict';
(()=>{
const q=s=>document.querySelector(s),all=s=>Array.from(document.querySelectorAll(s));
const checks=all('#papers input'),topics=all('#topics input'),form=q('form');
const count=()=>{const c=checks.filter(x=>x.checked).length;q('output').textContent='確認済み '+c+' / '+checks.length;q('.meter span').style.width=(100*c/checks.length)+'%'};
q('#papers').onchange=count;
const v=id=>q('#'+id).value.trim(),box=q('#readback'),letter=q('#mailbody'),dst=q('#receiver').textContent.trim();
function checkTopic(){topics[0].setCustomValidity(topics.some(x=>x.checked)?'':'相談したいことを一つ以上選んでください。')}
function clean(){q('#send').removeAttribute('href');letter.value='';box.querySelector('dl').replaceChildren();q('#sentStep').hidden=true;q('#copyHint').textContent='';q('#longHint').hidden=true}
function focus(e){e.focus({preventScroll:true});e.scrollIntoView({block:'start',behavior:'instant'})}
function view(id){for(const n of ['entry','readback','finished'])q('#'+n).hidden=n!==id}
function edit(){clean();view('entry');checkTopic()}
function reset(){form.reset();checks.forEach(x=>x.checked=false);count();all('input,textarea').forEach(x=>x.setCustomValidity(''));edit()}
all('[data-topic]').forEach(a=>a.addEventListener('click',()=>{edit();topics.find(t=>t.value===a.dataset.topic).checked=true;checkTopic()}));
function validate(){
 for(const id of ['company','person','industry'])q('#'+id).setCustomValidity(v(id)?'':'空白以外を入力してください。');
 q('#staff').setCustomValidity(/^\d{1,8}$/.test(v('staff'))?'':'0以上の人数を半角数字で入力してください。');
 checkTopic()
}
form.addEventListener('input',validate);
form.addEventListener('submit',e=>{
 e.preventDefault();if(q('#entry').hidden)return;validate();if(!form.reportValidity())return;
 clean();
 const lines=[];
 for(const [key,value] of [['会社名',v('company')],['ご担当者',v('person')],['返信先',v('email')],['業種',v('industry')],['従業員数',v('staff')+'人'],['ご相談',topics.filter(t=>t.checked).map(t=>t.value).join('、')],['補足',v('more')]]){
  if(!value)continue;
  const dt=document.createElement('dt'),dd=document.createElement('dd');dt.textContent=key;dd.textContent=value;box.querySelector('dl').append(dt,dd);
  lines.push(key+'：'+value)
 }
 const subject='【HPお問い合わせ】法人保険のご相談'+(v('company').startsWith('【テスト送信】')?'（テスト送信・対応不要）':'');
 const msg=lines.join('\r\n')+'\r\n\r\n法人保険のご相談ページから';
 const url='mailto:'+dst+'?subject='+encodeURIComponent(subject)+'&body='+encodeURIComponent(msg);
 q('#mailtitle').textContent=subject;letter.value=msg;q('#send').href=url;
 q('#longHint').hidden=url.length<1900;
 view('readback');focus(box)
});
q('#edit').onclick=()=>{edit();focus(q('#company'))};
q('#erase').onclick=()=>{reset();focus(q('#company'))};
q('#send').addEventListener('click',()=>{q('#sentStep').hidden=false});
q('#copy').onclick=async()=>{
 letter.select();
 try{await navigator.clipboard.writeText(letter.value);q('#copyHint').textContent='本文をコピーしました。メールに貼り付けてください。'}
 catch(e){q('#copyHint').textContent='本文を選択しました。端末のコピー操作をお使いください。'}
};
q('#done').onclick=()=>{reset();view('finished');focus(q('#finished'))};
q('#again').onclick=()=>{reset();focus(q('#company'))};
window.addEventListener('pagehide',reset);reset();
})();
