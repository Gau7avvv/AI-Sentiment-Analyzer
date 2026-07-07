document.addEventListener("DOMContentLoaded",()=>{

const progress=document.querySelector(".progress-fill");

if(progress){

const value=progress.dataset.width;

setTimeout(()=>{

progress.style.width=value+"%";

},300);

}

const card=document.querySelector(".glass-card");

document.addEventListener("mousemove",(e)=>{

const x=(window.innerWidth/2-e.pageX)/30;

const y=(window.innerHeight/2-e.pageY)/30;

card.style.transform=`rotateY(${x}deg) rotateX(${-y}deg)`;

});

document.addEventListener("mouseleave",()=>{

card.style.transform="rotateX(0) rotateY(0)";

});

});