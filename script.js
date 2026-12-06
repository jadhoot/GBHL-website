
document.querySelectorAll('[data-year]').forEach(el=>el.textContent=new Date().getFullYear());
const form=document.querySelector('#inquiry-form');
if(form){form.addEventListener('submit',e=>{e.preventDefault();const d=new FormData(form);const subject=encodeURIComponent('GBHL Website Inquiry');const body=encodeURIComponent([...d.entries()].map(([k,v])=>`${k}: ${v}`).join('\n'));const mail='';if(!mail){document.querySelector('#form-status').textContent='Thanks! Your details are ready. The facility email address has not been connected yet. Please use the Instagram link to send this inquiry for now.';return;}window.location.href=`mailto:${mail}?subject=${subject}&body=${body}`;});}
