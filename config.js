function defaultConfig(){
 return{
 version:6,
 pokemon:{name:'',types:['',''],level:1,potency:1,quality:1,shiny:false,legendary:false,
  base:{hp:0,atk:0,def:0,spa:0,spd:0,spe:0},iv:{hp:0,atk:0,def:0,spa:0,spd:0,spe:0},refine:{},z:{type:'',cat:'S'},aoe:false,
  moves:[]},
 trainer:{level:1718},
 hunt:{species:'',level:1,types:['',''],base:{hp:0,atk:0,def:0,spa:0,spd:0,spe:0},quality:1,
  xpBase:0,goldCurve:0,lootBonus:0,
  waveSize:12,extraSpawns:2,stage:'mid',packs:3,minSpawnDist:8,aggro:999,wander:0,mobStepMs:520,mapSeed:7,mapW:60,mapH:36,map:null,
  moves:[]},
 // cartelas do Prey (até 2, nunca com a mesma espécie) e abates da Pokédex para o Bestiário
 prey:[{species:'',bonus:'',stars:1},{species:'',bonus:'',stars:1}],
 bestiary:{on:true,mode:'kills',species:{},types:{}},
 bonus:{captureBoost:false,xpTrainerPct:0,xpPokemonPct:0,loot:1.25,bike:0,deathLoss:0.1},
 items:{ballPrice:130,autoPotion:true,threshold:0.4,unlimited:true,autoRevive:true,reviveType:'max',reviveQty:100,autoReturn:true,
  potions:{small:{on:false,qty:0},great:{on:false,qty:0},ultra:{on:false,qty:0},hyper:{on:false,qty:0},ultimate:{on:false,qty:0},golden:{on:true,qty:500}}},
 seasonal:'',
 sim:{tickMs:50,serverMs:250,heroStepMs:260,attackGapMs:900,basicCdMs:2000,wildGapMs:1400,wildFirstMs:250,wildHpMult:5,wildDmgMult:1.8,waveDelayMs:2750,potionCdMs:1000,returnMs:8000}
 };}
if(typeof module!=='undefined')module.exports=defaultConfig;
