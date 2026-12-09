'use strict';
const {createGame}=require('../src/reference.js');
const data=Object.fromEntries(['nodes','edges','items','initial_state','engine_schema'].map(n=>[n,require('../src/'+n+'.json')]));
function qualify(data,createGame){
 const assert=(cond,msg)=>{if(!cond)throw Error(msg);},nodes=new Set(data.nodes.nodes.map(n=>n.id)),items=new Set(data.items.items.map(i=>i.id)),cfg=data.engine_schema;
 for(const e of data.edges.edges)assert(nodes.has(e.from)&&(nodes.has(e.to)||cfg.special_travel[e.to]),"dangling edge "+e.id);
 for(const n of data.nodes.nodes)if(n.automatic_return!==null)assert(nodes.has(n.automatic_return),"automatic target");
 for(const c of Object.values(cfg.special_travel)){if(c.kind==="property"||c.kind==="carried"){assert(items.has(c.item),"condition object");assert(nodes.has(c.yes)&&nodes.has(c.no),"condition target");}if(c.kind==="random"){assert(Math.abs(c.branches.reduce((a,b)=>a+b.p,0)-1)<1e-9,"probabilities");for(const b of c.branches)assert(nodes.has(b.to),"random target");}}
 for(const i of data.items.items)assert(i.initial_location===0||nodes.has(i.initial_location),"object location");
 for(const id of cfg.goal.required_treasures)assert(items.has(id),"goal item");
 const g=createGame(data,()=>.1),trace=[];const c=(cmd,loc,ok=true)=>{const z=g.command(cmd);trace.push({cmd,location:z.state.location,ok:z.ok,events:z.events});assert(z.state.location===loc,cmd+" expected "+loc+" got "+z.state.location);assert(z.ok===ok,cmd+" expected "+ok+" got "+z.ok);return z.state;};
 c("east",3);c("take keys",3);c("take lamp",3);c("take lamp",3,false);c("light lamp",3);c("out",1);c("grate",8);let s=c("down",8);assert(s.properties[3]===0,"locked");s=c("unlock grate",8);assert(s.properties[3]===1&&s.properties[8]===1,"grate mirror");c("down",9);c("west",10);c("take cage",10);c("west",11);c("take rod",11);c("west",12);c("west",13);c("take bird",13,false);c("drop rod",13);c("take bird",13);c("take rod",13);c("west",14);c("down",15);c("west",17);c("west",17);s=c("strike fissure",17);assert(s.properties[12]===1,"bridge");c("west",27);c("take diamonds",27);c("hall",17);c("east",15);c("south",18);c("take gold",18);c("north",15);c("up",15);c("north",19);c("north",19);s=c("drop bird",19);assert(s.properties[11]===1,"snake");c("north",28);c("take silver",28);c("south",19);c("south",29);c("take jewelry",29);c("north",19);c("west",30);c("take coins",30);c("east",19);c("north",28);s=c("north",33);assert(s.known_words.includes("plugh"),"PLUGH revealed before use");c("plugh",3);let expected=0;for(const name of ["diamonds","gold","silver","jewelry","coins"]){s=c("drop "+name,3);expected+=20;assert(s.score===expected,"incremental deposit score "+name);}assert(s.status==="completed"&&s.score===100,"maximum score completion");assert(cfg.goal.required_treasures.every(id=>s.placements[id]===3),"deposit");assert(g.command("score").state.score===100,"terminal score query");assert(!g.command("take gold").ok&&g.getState().score===100,"terminal no mutation");
 const h=createGame(data,()=>.99);h.command("east");h.command("out");h.command("grate");assert(!h.command("unlock grate").ok,"no key rejection");assert(h.getState().properties[3]===0,"no key state");
 const t=createGame(data,()=>.99);t.command("east");t.command("take keys");t.command("take lamp");t.command("light lamp");t.command("out");t.command("grate");t.command("unlock grate");t.command("down");t.command("west");t.command("west");t.command("west");t.command("west");t.command("west");t.command("down");t.command("south");t.command("take gold");t.command("north");t.command("up");assert(t.getState().location===15,"gold blocked ascent");
 const dark=createGame(data,()=>0);for(const cmd of ["east","take keys","out","grate","unlock grate","down","west","west"])dark.command(cmd);const death=dark.command("west");assert(death.state.status==="dead"&&death.randomDraws[0]===0,"darkness fatal draw");
 const dwarf=createGame(data,()=>.01);for(const cmd of ["east","take keys","take lamp","light lamp","out","grate","unlock grate","down","west","west","west","west","west","down"])dwarf.command(cmd);assert(dwarf.getState().dwarf_phase===1,"dwarf trigger");const encounter=dwarf.command("west");assert(encounter.state.dwarf_phase===2&&encounter.state.placements[21]===17,"dwarf axe spawn");assert(encounter.randomDraws[0]===.01,"dwarf RNG receipt");
 // Use a fresh game with the documented default seed, without an external RNG.
 const core=trace.slice(0,trace.findIndex(t=>t.cmd==="plugh"));
 const fallback=[["east",34],["up",15],["forward",17],["magic",27],["west",41],["south",42],["south",44],["south",50],["south",52],["east",55],["east",57],["down",13],["debris",11],["xyzzy",3]];
 const replays=[];
 for(const [mode,rng] of [["chat_default",undefined],["no_plugh",()=>.9]]){
   const game=createGame(data,rng);let count=0;const step=(cmd,loc)=>{const z=game.command(cmd);count++;assert(z.state.status!=="dead"&&z.state.location===loc,mode+" "+cmd+" expected "+loc+" got "+z.state.location+" "+z.state.status);return z;};
   for(const t of core)step(t.cmd,t.location);
   assert(!game.getState().known_words.includes("plugh"),mode+" no PLUGH clue");assert(game.getState().known_words.includes("xyzzy"),mode+" earned XYZZY clue");assert(game.getState().score===0,mode+" no points for carrying");
   for(const [cmd,loc] of fallback)step(cmd,loc);
   step("drop diamonds",3);assert(game.getState().score===20,"first deposit");
   const saved=JSON.stringify(game.getState());for(const cmd of ["inventory","score","status","help","hint","look"]) {const z=game.command(cmd);assert(z.ok&&JSON.stringify(z.state)===saved&&z.randomDraws.length===0,"read only "+cmd);}
   assert(!game.command("drop diamonds").ok&&game.getState().score===20,"no duplicate scoring");
   step("take diamonds",3);assert(game.getState().score===0,"score reverses on retrieval");
   for(const item of ["diamonds","gold","silver","jewelry","coins"])step("drop "+item,3);
   assert(game.getState().status==="completed"&&game.getState().score===100,mode+" maximum");replays.push({mode,commands:count,score:game.getState().score,locations:Object.keys(game.getState().visits).length});
 }
 const chat=createGame(data);for(const cmd of ["enter the building","pick up the brass lantern","turn on the lantern"])assert(chat.command(cmd).ok,"chat alias "+cmd);
 const before=JSON.stringify(chat.getState());assert(!chat.command("take keys and go west").ok&&JSON.stringify(chat.getState())===before,"compound input atomic refusal");
 assert(cfg.special_travel[313].branches[1].to===71&&cfg.special_travel[313].branches[1].p===.1,"source branch 313");
 return{replays,checks:"references, lock, no key, duplicate, lamp, bird/rod, bridge, snake, gold restriction, earned PLUGH, five deposits, darkness death, dwarf axe spawn",commands:trace.length,final:s,trace};}
const result=qualify(data,createGame);console.log(JSON.stringify(result,null,2));
