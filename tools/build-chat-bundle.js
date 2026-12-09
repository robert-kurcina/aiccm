#!/usr/bin/env node
"use strict";
const fs=require("node:fs"),path=require("node:path");
const root=path.resolve(__dirname,"..");
const paths=["src/llm_execution_guide.md","src/engine_schema.json","src/nodes.json","src/edges.json","src/items.json","src/initial_state.json"];
function build(read){
 const head="# AICCM 2.1 — complete chat game\n\nGenerated from the six canonical files. Load the entire file; follow the GM execution protocol, initialize once, and wait for player input. Do not disclose hidden data during gameplay.\n";
 return head+paths.map(p=>"\n---\n\n## Embedded file: "+p+"\n\n"+(p.endsWith(".json")?"```json\n"+JSON.stringify(JSON.parse(read(p)))+"\n```\n":read(p).trimEnd()+"\n")).join("");
}
if(require.main===module){
 const output=build(p=>fs.readFileSync(path.join(root,p),"utf8")),target=path.join(root,"AICCM-CHAT.md");
 if(process.argv.includes("--check")){
  if(!fs.existsSync(target)||fs.readFileSync(target,"utf8")!==output){console.error("Chat bundle is stale");process.exitCode=1;}
  else console.log("Chat bundle matches canonical files");
 }else{fs.writeFileSync(target,output);console.log("Chat bundle generated");}
}
module.exports={build};
