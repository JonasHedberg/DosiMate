/* DosiMate documentation. Local search only: no trackers, cookies or remote APIs. */
(function(){'use strict';
var input=document.querySelector('[data-help-search]');if(!input)return;
var cards=[].slice.call(document.querySelectorAll('[data-help-card]'));
var groups=[].slice.call(document.querySelectorAll('[data-help-group]'));
var status=document.querySelector('[data-help-status]');var empty=document.querySelector('[data-help-empty]');
function norm(v){return (v||'').toLocaleLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'');}
function update(){var terms=norm(input.value).trim().split(/\s+/).filter(Boolean);var count=0;
cards.forEach(function(c){var hay=norm(c.getAttribute('data-search'));var match=terms.every(function(t){return hay.indexOf(t)>=0;});c.hidden=!match;if(match)count++;});
groups.forEach(function(g){g.hidden=!g.querySelector('[data-help-card]:not([hidden])');});
if(status)status.textContent=terms.length?(document.documentElement.lang==='sv'?count+' artiklar matchar din sökning':count+' matching articles'):'';
if(empty)empty.classList.toggle('is-visible',count===0);
}
input.addEventListener('input',update);var url=new URL(window.location.href);var q=url.searchParams.get('q');if(q){input.value=q;update();}
})();