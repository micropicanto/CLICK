'use strict';
const cases = [
 {id:'instagram',name:'Instagram',kind:'DIRECT MESSAGE',icon:'camera',desc:'A verification request lands in your inbox. How would you check who sent it?',sender:'Lens Lane · Help Desk',message:'Verify your profile immediately to keep your photo account active.',domain:'lens-review.example',reason:'An unexpected direct message asks for immediate verification.',advice:'Open Instagram directly and check account status in the app.'},
 {id:'facebook',name:'Facebook',kind:'SECURITY NOTICE',icon:'chat',desc:'A suspension notice puts your account on a deadline. Can you spot the pressure tactic?',sender:'Circle Square · Safety Desk',message:'Your community profile will be suspended today unless you verify it now.',domain:'circle-appeal.example',reason:'The sender threatens suspension to rush your decision.',advice:'Open Facebook directly and check its support inbox or account status.'},
 {id:'email',name:'Email',kind:'MAILBOX ALERT',icon:'mail',desc:'A mailbox expiry alert asks you to sign in. Inspect the address before you act.',sender:'Postroom · Mail Desk',message:'Your mailbox expires tonight. Verify your email account to keep receiving mail.',domain:'postroom-renew.example',reason:'A surprise expiry deadline creates pressure to sign in.',advice:'Open your usual mail app and confirm the notice with your IT team through a known channel.'}
];
function simulation(c){
 const mark=n=>'<b class="marker" hidden>'+n+'</b>';
 const service=c.sender.split(' · ')[0];
 const subject={instagram:'A message about your profile',facebook:'A notice about your account',email:'A notice about your mailbox'}[c.id];
 return `<h1 class="title">${c.name} phishing awareness</h1><nav class="tabs" aria-label="Switch scenario">${cases.map(x=>`<a href="#${x.id}" ${x===c?'aria-current="page"':''}>${x.name}</a>`).join('')}</nav>
 <div class="exercise ${c.id}"><section class="brief"><div class="kicker">THE MESSAGE</div><h2>${subject}</h2><div class="message"><span class="avatar">${icon(c.icon)}</span><div><strong>${c.sender}</strong><p>${mark(1)}${c.message}</p><code>${c.domain}/verify</code></div></div><h3>Would you sign in here?</h3><p>The page looks familiar. Check the address, then decide how you’d verify the request.</p></section>
 <section class="window"><div class="address">${mark(2)}<span aria-hidden="true">▣</span> https://${c.domain}/verify</div><div class="sheet"><div class="service">${icon(c.icon)} ${service}</div><small>Fictional service · Training only</small><h2>${mark(3)}Sign in</h2><p id="typing-help">Use only <b>demo</b> and <b>password</b>. Type them with a keyboard or choose Fill demo details.</p><label for="username">Username</label><input id="username" type="text" readonly autocomplete="off" aria-describedby="typing-help" placeholder="demo"><label for="password">Password</label><input id="password" type="text" readonly autocomplete="off" aria-describedby="typing-help" placeholder="password"><button class="signin" id="simulate">Sign in · simulation</button><button class="fill" id="load">Fill demo details</button><span class="sr" role="status" id="loaded"></span></div></section></div>
 <div class="actions controls"><button id="reveal" aria-expanded="false" aria-controls="signs">Reveal warning signs</button><button id="reset">↺ Reset demonstration</button></div>
 <section id="blocked" class="result" tabindex="-1" hidden><div class="kicker">LOCAL SIMULATION / ACTION STOPPED</div><h2>PHISHING ATTEMPT BLOCKED</h2><p>A familiar sign-in screen is easy to copy. The clue here was the address. On a real phishing site, entering a username and password could give someone access to your account. No information was collected here.</p></section>
 <section id="signs" class="panel" hidden><h2>Three warning signs</h2><ol><li>${c.reason}</li><li>The address belongs to an unfamiliar domain.</li><li>A page reached from a message asks for a password.</li></ol><p class="good"><strong>Safer next step</strong> · ${c.advice}</p></section>`;
}
function setupSimulation(c){
 const el=id=>document.getElementById(id);
 function signs(on){el('signs').hidden=!on;document.querySelectorAll('.marker').forEach(m=>m.hidden=!on);el('reveal').setAttribute('aria-expanded',String(on));el('reveal').textContent=on?'Hide warning signs':'Reveal warning signs'}
 const exercises=[['username','demo'],['password','password']].map(([id,word])=>{
   const field=el(id);let count=0;
   function draw(n){count=n;field.value=id==='username'?word.slice(0,n):'•'.repeat(n)}
   field.addEventListener('keydown',event=>{
     if(event.ctrlKey||event.metaKey||event.altKey||event.isComposing)return;
     if(event.key==='Backspace'){event.preventDefault();draw(Math.max(0,count-1))}
     else if(event.key===word[count]){event.preventDefault();draw(count+1)}
     else if(event.key==='Enter'){event.preventDefault();el(id==='username'?'password':'simulate').focus()}
   });
   return ()=>draw(word.length);
 });
 el('load').onclick=()=>{exercises.forEach(fill=>fill());el('loaded').textContent='Demo details filled.'};
 el('reveal').onclick=()=>signs(el('signs').hidden);
 el('simulate').onclick=()=>{signs(true);el('blocked').hidden=false;el('blocked').focus()};
 el('reset').onclick=()=>{render(false);el('load').focus();el('loaded').textContent='Demonstration reset.'};
}

