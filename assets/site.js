(function(){
var b=document.querySelector('.menu-btn'),n=document.getElementById('nav');
if(b&&n){b.addEventListener('click',function(){var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o)})}
var f=document.getElementById('request-form');
if(f){f.addEventListener('submit',function(e){
 e.preventDefault();var d=new FormData(f);
 var body='Name: '+d.get('name')+'\nPhone: '+d.get('phone')+'\nBest time to reach me: '+d.get('time')+'\nI am: '+d.get('who')+'\nPreferred contact: '+d.get('how')+'\n\nBrief note (no clinical details please):\n'+d.get('msg');
 location.href='mailto:'+f.dataset.to+'?subject='+encodeURIComponent('Consultation request')+'&body='+encodeURIComponent(body);
 document.getElementById('form-ok').hidden=false;
})}
})();
