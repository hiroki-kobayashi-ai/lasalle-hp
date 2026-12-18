(() => {
 const box=document.querySelector('.letterRoom')
 if(box){
  const choices=[...box.querySelectorAll('[data-letter]')]
  const list=box.querySelector('#letterPick')
  const display=(key)=>{
   if(!choices.some(btn=>btn.dataset.letter===key))return
   list.value=key
   choices.forEach(btn=>btn.setAttribute('aria-pressed',String(btn.dataset.letter===key)))
   box.querySelectorAll('[data-topic]').forEach(el=>el.hidden=el.dataset.topic!==key)
  }
  choices.forEach(btn=>{
   btn.addEventListener('click',()=>display(btn.dataset.letter))
   btn.addEventListener('keydown',e=>{
    if(!['ArrowUp','ArrowDown','Home','End'].includes(e.key))return
    e.preventDefault()
    const index=choices.indexOf(btn)
    const target=choices[e.key==='Home'?0:e.key==='End'?choices.length-1:(index+(e.key==='ArrowUp'?-1:1)+choices.length)%choices.length]
    target.focus();display(target.dataset.letter)
   })
  })
  list.addEventListener('change',()=>display(list.value))
  display(list.value)
  window.addEventListener('pageshow',()=>display(list.value))
 }
 const form=document.querySelector('#fm'),src=document.querySelector('#letterData')
 if(!form||!src)return
 const key=new URLSearchParams(location.search).get('example')
 const saved=JSON.parse(src.textContent)
 if(!Object.hasOwn(saved,key))return
 const draft=saved[key],msg=form.elements.namedItem('msg'),kind=form.elements.namedItem('type')
 if(!msg||!kind||msg.value.trim())return
 const h=form.querySelector('h3')
 const note=document.createElement('div');note.className='draftHelp'
 const message=document.createElement('span');message.textContent='文例を入力しました。ご自身の状況に合わせて書き換えてください。'
 const clear=document.createElement('button');clear.type='button';clear.textContent='文例を消す'
 note.append(message,clear)
 h.after(note,kind.closest('label'),msg.closest('label'))
 form.classList.add('withExample')
 kind.value=draft.category;msg.value=draft.message
 const changed=()=>{note.hidden=msg.value!==draft.message}
 msg.addEventListener('input',changed)
 clear.addEventListener('click',()=>{if(msg.value===draft.message)msg.value='';changed();msg.focus()})
})()
