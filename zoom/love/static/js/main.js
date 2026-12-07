const $=id=>document.getElementById(id);
let pages=[],index=0,busy=false;
async function load(){const r=await fetch("/api/story");pages=(await r.json()).pages;render(0)}
function render(n){
 index=n;const p=pages[n];
 $("counter").innerHTML=`${String(n+1).padStart(2,"0")} <b>/</b> 06`;
 $("progress").style.width=((n+1)/6*100)+"%";
 $("eyebrow").textContent=p.eyebrow;
 $("title").innerHTML=p.title;
 $("storyText").textContent=p.text;
 $("next").querySelector("span").textContent=p.button;
 $("flower").style.transform=`scale(${1+n*.045})`;
 $("flower").querySelector("span").textContent=n===5?"🌷":"🌹";
 $("scene").style.animation="none";void $("scene").offsetWidth;$("scene").style.animation="sceneIn 1.1s cubic-bezier(.2,.7,.2,1)";
 if(n===5){$("next").querySelector("span").textContent="Hikoyani yana his qil";flowerBurst(100)}
}
$("next").addEventListener("click",()=>{
 if(busy)return;busy=true;
 $("transition").classList.add("active");flowerBurst(35);
 setTimeout(()=>{render(index===5?0:index+1);$("transition").classList.remove("active");busy=false;},420);
});
const canvas=$("petals"),ctx=canvas.getContext("2d");let petals=[];
function resize(){canvas.width=innerWidth*devicePixelRatio;canvas.height=innerHeight*devicePixelRatio;canvas.style.width=innerWidth+"px";canvas.style.height=innerHeight+"px";ctx.setTransform(devicePixelRatio,0,0,devicePixelRatio,0,0)}
function petal(burst=false){return{x:Math.random()*innerWidth,y:burst?innerHeight*.45:-15,size:2+Math.random()*6,speed:.4+Math.random()*1.4,drift:(Math.random()-.5)*(burst?4:1.2),angle:Math.random()*6,spin:(Math.random()-.5)*.03,alpha:.15+Math.random()*.5,color:["#efabc4","#d67fa6","#f5d0dc","#b66e93"][Math.floor(Math.random()*4)]}}
function flowerBurst(count=60){for(let i=0;i<count;i++)petals.push(petal(true));if(petals.length>200)petals=petals.slice(-200)}
function draw(){ctx.clearRect(0,0,innerWidth,innerHeight);petals.forEach(p=>{p.y+=p.speed;p.x+=p.drift+Math.sin(p.y*.01)*.3;p.angle+=p.spin;ctx.save();ctx.translate(p.x,p.y);ctx.rotate(p.angle);ctx.globalAlpha=p.alpha;ctx.fillStyle=p.color;ctx.beginPath();ctx.ellipse(0,0,p.size,p.size*.55,0,0,Math.PI*2);ctx.fill();ctx.restore()});petals=petals.filter(p=>p.y<innerHeight+20);if(petals.length<45)petals.push(petal());requestAnimationFrame(draw)}
addEventListener("resize",resize);resize();for(let i=0;i<55;i++){let p=petal();p.y=Math.random()*innerHeight;petals.push(p)}draw();load();
