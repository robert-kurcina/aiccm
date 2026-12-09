'use strict';
// Bounded data interpreter, not an exact historical port.
function createGame(data,rng){
 const {nodes:{nodes},edges:{edges,vocabulary},items:{items},initial_state,engine_schema:cfg}=data;
 const s=JSON.parse(JSON.stringify(initial_state)),N=new Map(nodes.map(n=>[n.id,n])),I=new Map(items.map(i=>[i.id,i]));let events=[],randomDraws=[];
 const msg=k=>{if(cfg.ambient_messages[k])events.push(cfg.ambient_messages[k]);},draw=()=>{const x=rng ? rng() : (s.rng_state=(21*s.rng_state+137)%10000)/10000;if(!Number.isFinite(x)||x<0||x>=1)throw Error("Invalid RNG");randomDraws.push(x);return x;};
 const here=id=>s.placements[id]===s.location||s.placements[id]===-1, lit=()=>N.get(s.location).natural_light||(here(2)&&s.properties[2]===1);
 function render(force=false){const n=N.get(s.location);if(!lit()){msg(16);return;}events.push(force||((s.visits[s.location]??1)-1)%5===0||!n.short_description?n.long_description:n.short_description);
 for(const i of items){if(s.placements[i.id]!==s.location||([6,9].includes(i.id)&&s.placements[10]===-1)||(i.id===11&&s.properties[11]))continue;const d=s.properties[i.id]?i.description_on:i.description_off;if(d)events.push(d);}if(s.location===11&&!s.known_words.includes("xyzzy"))s.known_words.push("xyzzy");}
 function dwarf(){let phase=s.dwarf_phase;if(!phase){if(s.location===15)s.dwarf_phase=1;return;}if(phase===1){if(draw()<.05){s.dwarf_phase=2;s.placements[21]=s.location;msg(3);}return;}phase=++s.dwarf_phase;let count=0,attacks=0,hits=0;
 for(let j=0;j<3;j++){const d=s.dwarves[j],v=2*(j+1)+phase;if(v<8||(v>23&&!d.seen))continue;d.previous=d.location;if(!(d.seen&&s.location>14))d.location=cfg.dwarf_route[v-9]??0;else d.location=s.location;d.seen=d.location===s.location||d.previous===s.location;if(d.seen){d.location=s.location;count++;if(d.previous===d.location){attacks++;if(draw()<.1)hits++;}}}
 if(count===1)msg(4);else if(count)events.push(count+" dwarves threaten you.");if(attacks===1)msg(5);else if(attacks)events.push(attacks+" dwarves throw knives.");if(attacks){if(hits){msg(6);s.status="dead";}else msg(7);}}
 function motion(k){const old=s.location;if(k===57){render(true);return true;}if(k===67){msg(old<8?57:58);return true;}
 s.moves++;if(!lit()&&draw()<.25){msg(23);s.status="dead";return true;}
 let to;if(k===8){to=s.previous_location;if(to===null){msg(10);return false;}if(((old===8&&to===9)||(old===9&&to===8))&&!s.properties[3]){msg(28);return false;}if(old===15&&to===14&&s.placements[10]===-1){events.push("You cannot climb the dome carrying the gold.");return false;}}else{const row=edges.find(e=>e.from===old&&(e.motions.includes(k)||e.motions.includes(1)));if(!row){msg(9);return false;}to=row.to;}
 if(to>=300){const c=cfg.special_travel[to];if(!c)throw Error("Missing dispatch "+to);if(c.kind==="source_restart"){s.status="dead";events.push("Game over.");return true;}if(c.kind==="property")to=s.properties[c.item]===c.equals?c.yes:c.no;else if(c.kind==="carried")to=s.placements[c.item]===-1?c.yes:c.no;else{const x=draw();let sum=0;const q=c.branches.find(b=>(sum+=b.p)>x)??c.branches.at(-1);to=q.to;if(q.message)msg(q.message);}}
 if(s.dwarves.some(d=>d.seen&&d.previous===to)){msg(2);return false;}let n=N.get(to);if(!n)throw Error("Missing location "+to);
 if(n.kind==="fatal"){s.location=to;s.status="dead";events.push(n.long_description??"Game over.");return true;}if(n.kind==="automatic_response"){events.push(n.long_description);to=n.automatic_return;n=N.get(to);if(to===old){render();return true;}}
 s.previous_location=old;s.location=to;s.visits[to]=(s.visits[to]??0)+1;dwarf();if(s.status==="active"){if(to===33&&draw()<.25){msg(8);if(!s.known_words.includes("plugh"))s.known_words.push("plugh");}render();}return true;}
 function action(v,id){const item=I.get(id);if(v===5){msg(54);return true;}if(v===4||v===6){if(id===undefined&&[8,9].includes(s.location))id=3;if(id!==3||![8,9].includes(s.location)){msg(28);return false;}if(!here(1)){msg(31);return false;}const p=v===4?1:0;msg(p===s.properties[3]?(p?36:34):(p?37:35));s.properties[3]=s.properties[8]=p;return true;}
 if(v===12&&s.dwarves.some(d=>d.seen)){const d=s.dwarves.find(d=>d.seen);if(draw()<.4){d.location=d.previous=0;d.seen=false;msg(47);}else msg(48);motion(21);return true;}
 if(v===7||v===8){if(id!==undefined&&id!==2||!here(2)){msg(38);return false;}s.properties[2]=v===7?1:0;msg(v===7?39:40);return true;}
 if(!item||!here(id)){if(id===3){if([1,4,7].includes(s.location))return motion(49);if(s.location>=10&&s.location<=14)return motion(50);}events.push("That object is not here.");return false;}
 switch(v){case 1:if(s.placements[id]===-1){msg(24);return false;}if(item.fixed||item.kind==="parser_only"){msg(25);return false;}if(id===7){if(s.placements[5]===-1){msg(26);return false;}if(!here(4)){msg(27);return false;}}s.placements[id]=-1;msg(54);return true;
 case 2:if(s.placements[id]!==-1){msg(29);return false;}s.placements[id]=s.location;if(id===7&&s.location===19&&!s.properties[11]){s.properties[11]=1;msg(30);}else msg(54);return true;
 case 9:if(id===12){s.properties[12]=1;render();return true;}msg(42);return false;
 case 12:if(id===7){s.placements[id]=300;msg(45);return true;}msg(id===11?46:44);return false;
 case 14:case 15:if(id===(v===14?19:20)&&!s.properties[id]){s.properties[id]=1;msg(v===14?72:74);return true;}msg(v===14?71:73);return false;
 case 13:if(id===20){s.properties[20]=1;msg(77);return true;}msg(78);return false;
 case 16:msg(id===2?75:76);return true;
 default:msg(42);return false;}}
 function command(input){events=[];randomDraws=[];const raw=input.toLowerCase().trim().replace(/[.!?]+$/,"").replace(/\s+/g," ");
 const deposited=()=>cfg.goal.required_treasures.filter(id=>s.placements[id]===cfg.goal.deposit_location).length;
 if(raw==="score"||raw==="status"){events.push("Score: "+s.score+" / "+cfg.goal.scoring.maximum+"; treasures deposited: "+deposited()+" / "+cfg.goal.required_treasures.length+"; "+s.status+".");return result(true);}
 if(raw==="inventory"||raw==="i"){const held=items.filter(i=>s.placements[i.id]===-1).map(i=>i.name+(i.id===2?(s.properties[2]?" (on)":" (off)"):""));events.push(held.length?"You carry: "+held.join(", ")+".":"You are carrying nothing.");return result(true);}
 if(s.status!=="active"){events.push("Session ended. Start a new game to play again.");return result(false);}
 if(raw==="help"||input.trim()==="?"||raw===""){events.push("Use compass directions or nearby locations; take, drop, open, close, light, and other supported actions. You may also use inventory, score, status, look, or hint. One action at a time. Return treasures to the building to earn points.");return result(true);}
 if(raw==="hint"){if(!lit())msg(16);else if(s.location===8&&!s.properties[3])msg(63);else if(s.location===13&&s.placements[7]===13&&s.placements[5]===-1)msg(19);else if(s.location===13&&s.placements[7]===13&&!here(4))msg(27);else if(s.location===19&&!s.properties[11]&&s.placements[7]!==-1)msg(21);else if(s.location===17&&!s.properties[12]&&here(5))msg(22);else events.push("Examine your surroundings and consider the objects you have encountered.");return result(true);}
 if(/\b(and then|then|and|after that)\b|[;,]/.test(raw)){events.push("Please give one action at a time.");return result(false);}
 let normalized=raw.replace(/^pick up /,"take ").replace(/^turn on /,"light ").replace(/^turn off /,"off ").replace(/^go (?:into|inside) /,"enter ").replace(/^go to /,"go ").replace(/\bthe\b /g,"").replace(/\bgold nugget\b/g,"gold").replace(/\bcrystal bridge\b/g,"fissure").replace(/\bbrass (?:lantern|lamp)\b/g,"lamp").replace(/\blantern\b/g,"lamp").replace(/\b(?:wicker cage|bird cage)\b/g,"cage").replace(/\blook around\b/g,"look");
 let tokens=normalized.split(/\s+/).filter(Boolean);if(tokens.length>1&&["go","walk","run","travel"].includes(tokens[0]))tokens=tokens.slice(1);if(tokens.length>1&&tokens[0]==="enter"){if(["stream","water"].includes(tokens[1])){msg(70);return result(true);}tokens=tokens.slice(1);}
 const codes=tokens.map(t=>vocabulary.find(w=>w.token===t.slice(0,5))?.code);let ok=false;if(codes.some(x=>x===undefined)||!codes.length||codes.length>2){msg(60);}else{const m=codes.find(c=>c<1000),a=codes.find(c=>c>=2000&&c<3000),o=codes.find(c=>c>=1000&&c<2000),q=codes.find(c=>c>=3000);if(q!==undefined){msg(q-3000);ok=true;}else if(a!==undefined){let id=o===undefined?undefined:o-1000;if(id===undefined&&a===2001){const local=items.filter(i=>s.placements[i.id]===s.location);if(local.length===1&&!s.dwarves.some(d=>d.seen))id=local[0].id;}ok=action(a-2000,id);}else if(m!==undefined)ok=motion(m);else if(o===1003&& ![8,9].includes(s.location)){if([1,4,7].includes(s.location))ok=motion(49);else if(s.location>=10&&s.location<=14)ok=motion(50);else msg(43);}else events.push("What do you want to do with that object?");}
 s.score=deposited()*cfg.goal.scoring.points_per_deposited_treasure;if(s.status==="active"&&s.score===cfg.goal.scoring.maximum){s.status="completed";events.push("All five treasures have been returned to the well house. Maximum score: "+s.score+" / "+cfg.goal.scoring.maximum+". Collection objective completed.");}return result(ok);}
 function result(ok){return{ok,events:events.filter(Boolean),randomDraws:[...randomDraws],state:JSON.parse(JSON.stringify(s))};}
 function opening(){events=[];randomDraws=[];render(true);return result(true);}
 return{command,opening,getState:()=>JSON.parse(JSON.stringify(s))};
}
module.exports={createGame};
