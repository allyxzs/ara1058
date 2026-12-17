"""Trilingual page: EN default, PT, ES. Dictionaries share identical keys."""
import json

I18N = {
 "en": {"title": "Recycling Guardian", "slogan": "Contamination and risk, batch by batch — before someone gets hurt.",
  "matrix": "Contamination / risk matrix", "batch": "Batch", "material": "Material", "risk": "Risk",
  "level": "Level", "actions": "Corrective actions", "weighted": "Weighted risk", "total": "Total kg",
  "worst": "Worst batch", "queue": "Corrective queue", "check": "Check a batch", "name": "Name",
  "kg": "Weight (kg)", "contamination": "Contamination %", "moisture": "Moisture %",
  "sharps": "Sharps present", "hazardous": "Hazardous waste", "days": "Storage days",
  "temperature": "Temperature °C", "analyze": "Analyze batch", "result": "Result",
  "disclaimer": "Safety aid only: it does not replace a qualified professional or the official agency. Hazardous waste requires a specialized channel.",
  "low": "low", "moderate": "moderate", "high": "high", "critical": "critical",
  "plastic": "plastic", "glass": "glass", "metal": "metal", "paper": "paper", "organic": "organic",
  "electronics": "electronics", "textile": "textile", "mixed": "mixed",
  "specialized_channel": "route to specialized hazardous channel", "isolate_sharps": "isolate sharps, rigid container + PPE",
  "resort": "re-sort before processing", "inspect_contamination": "inspect contamination spots",
  "dry_before_baling": "dry before baling", "expedite_dispatch": "expedite dispatch (long storage)",
  "ventilate_shade": "ventilate and shade the bay", "release": "release for normal processing",
  "loading": "Loading demo batches…", "error": "Could not analyze. Check the values."},
 "pt": {"title": "Guardião de Reciclagem", "slogan": "Contaminação e risco, lote a lote — antes que alguém se machuque.",
  "matrix": "Matriz de contaminação / risco", "batch": "Lote", "material": "Material", "risk": "Risco",
  "level": "Nível", "actions": "Ações corretivas", "weighted": "Risco ponderado", "total": "Total em kg",
  "worst": "Pior lote", "queue": "Fila corretiva", "check": "Verificar um lote", "name": "Nome",
  "kg": "Peso (kg)", "contamination": "Contaminação %", "moisture": "Umidade %",
  "sharps": "Há cortantes", "hazardous": "Resíduo perigoso", "days": "Dias de armazenamento",
  "temperature": "Temperatura °C", "analyze": "Analisar lote", "result": "Resultado",
  "disclaimer": "Apoio de segurança apenas: não substitui profissional qualificado nem o órgão oficial. Resíduo perigoso exige canal especializado.",
  "low": "baixo", "moderate": "moderado", "high": "alto", "critical": "crítico",
  "plastic": "plástico", "glass": "vidro", "metal": "metal", "paper": "papel", "organic": "orgânico",
  "electronics": "eletrônicos", "textile": "têxtil", "mixed": "misto",
  "specialized_channel": "encaminhar ao canal especializado de perigosos", "isolate_sharps": "isolar cortantes, recipiente rígido + EPI",
  "resort": "retriar antes de processar", "inspect_contamination": "inspecionar pontos de contaminação",
  "dry_before_baling": "secar antes de enfardar", "expedite_dispatch": "despachar com urgência (armazenamento longo)",
  "ventilate_shade": "ventilar e sombrear a baia", "release": "liberar para processamento normal",
  "loading": "Carregando lotes da demo…", "error": "Não foi possível analisar. Confira os valores."},
 "es": {"title": "Guardián del Reciclaje", "slogan": "Contaminación y riesgo, lote a lote — antes de que alguien se lastime.",
  "matrix": "Matriz de contaminación / riesgo", "batch": "Lote", "material": "Material", "risk": "Riesgo",
  "level": "Nivel", "actions": "Acciones correctivas", "weighted": "Riesgo ponderado", "total": "Total en kg",
  "worst": "Peor lote", "queue": "Cola correctiva", "check": "Revisar un lote", "name": "Nombre",
  "kg": "Peso (kg)", "contamination": "Contaminación %", "moisture": "Humedad %",
  "sharps": "Hay cortantes", "hazardous": "Residuo peligroso", "days": "Días de almacenamiento",
  "temperature": "Temperatura °C", "analyze": "Analizar lote", "result": "Resultado",
  "disclaimer": "Solo apoyo de seguridad: no sustituye a un profesional cualificado ni al organismo oficial. El residuo peligroso exige un canal especializado.",
  "low": "bajo", "moderate": "moderado", "high": "alto", "critical": "crítico",
  "plastic": "plástico", "glass": "vidrio", "metal": "metal", "paper": "papel", "organic": "orgánico",
  "electronics": "electrónicos", "textile": "textil", "mixed": "mixto",
  "specialized_channel": "derivar al canal especializado de peligrosos", "isolate_sharps": "aislar cortantes, contenedor rígido + EPP",
  "resort": "reclasificar antes de procesar", "inspect_contamination": "inspeccionar puntos de contaminación",
  "dry_before_baling": "secar antes de enfardar", "expedite_dispatch": "despachar con urgencia (almacenamiento largo)",
  "ventilate_shade": "ventilar y sombrear el área", "release": "liberar para procesamiento normal",
  "loading": "Cargando lotes de la demo…", "error": "No se pudo analizar. Revisa los valores."},
}

PAGE = """<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1058 — Recycling Guardian</title><style>
*{box-sizing:border-box}body{margin:0;background:#101014;color:#f5f2ec;font-family:system-ui,sans-serif}
.wrap{max-width:1080px;margin:auto;padding:22px}header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
h1{margin:0;font-size:clamp(28px,5vw,46px)}h1 b{color:#ff8a3d}.slogan{color:#c9c2b8;max-width:620px}
.langs{display:flex;gap:6px}.langs button{background:#1c1c22;color:#f5f2ec;border:1px solid #3a3a44;border-radius:999px;padding:8px 16px;cursor:pointer}
.langs button.on{background:#ff8a3d;color:#1a1005;font-weight:700;border-color:#ff8a3d}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:14px;margin:20px 0}
.kpi,.card{background:rgba(255,255,255,.05);border:1px solid rgba(255,138,61,.25);border-radius:20px;padding:18px;backdrop-filter:blur(8px)}
.kpi b{font-size:38px;color:#ff8a3d;display:block}.kpi span{color:#c9c2b8}
table{width:100%;border-collapse:collapse}th,td{padding:10px 8px;text-align:left;border-bottom:1px solid #2b2b33;vertical-align:top}
.bar{height:12px;background:#26262e;border-radius:99px;min-width:90px}.bar i{display:block;height:100%;border-radius:99px}
.pill{display:inline-block;border-radius:999px;padding:3px 10px;font-size:12px;font-weight:700}
form{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px}label{color:#c9c2b8;font-size:13px;display:grid;gap:5px}
input,select{background:#17171d;color:#f5f2ec;border:1px solid #3a3a44;border-radius:12px;padding:10px;width:100%}
button.go{background:#ff8a3d;color:#1a1005;border:0;border-radius:999px;padding:12px 22px;font-weight:800;cursor:pointer}
.warn{border-left:4px solid #ff8a3d;background:rgba(255,138,61,.1);padding:14px 18px;border-radius:0 16px 16px 0;color:#f3e2d3}
@media(max-width:640px){th:nth-child(2),td:nth-child(2){display:none}}
</style></head><body><div class="wrap">
<header><div><h1>ARA 1058 · <b data-i="title"></b></h1><p class="slogan" data-i="slogan"></p></div>
<nav class="langs"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<section class="kpis"><div class="kpi"><b id="kw">–</b><span data-i="weighted"></span></div>
<div class="kpi"><b id="kt">–</b><span data-i="total"></span></div>
<div class="kpi"><b id="kq" style="font-size:24px;padding-top:10px">–</b><span data-i="worst"></span></div></section>
<section class="card"><h2 data-i="matrix"></h2><div style="overflow-x:auto"><table><thead><tr>
<th data-i="batch"></th><th data-i="material"></th><th data-i="risk"></th><th data-i="level"></th><th data-i="actions"></th>
</tr></thead><tbody id="rows"><tr><td data-i="loading"></td></tr></tbody></table></div></section>
<section class="card" style="margin-top:16px"><h2 data-i="check"></h2><form id="f">
<label><span data-i="name"></span><input name="name" value="New batch"></label>
<label><span data-i="material"></span><select name="material" id="mat"></select></label>
<label><span data-i="kg"></span><input name="kg" type="number" value="200" min="1"></label>
<label><span data-i="contamination"></span><input name="contamination_pct" type="number" value="16" min="0" max="100"></label>
<label><span data-i="moisture"></span><input name="moisture_pct" type="number" value="28" min="0" max="100"></label>
<label><span data-i="days"></span><input name="storage_days" type="number" value="24" min="0"></label>
<label><span data-i="temperature"></span><input name="temperature_c" type="number" value="34"></label>
<label><span data-i="sharps"></span><input name="sharps" type="checkbox" checked></label>
<label><span data-i="hazardous"></span><input name="hazardous" type="checkbox"></label>
<button class="go" type="submit" data-i="analyze"></button></form>
<p id="out"></p></section>
<p class="warn" data-i="disclaimer"></p></div>
<script>
const I18N=__I18N__, MATS=["plastic","glass","metal","paper","organic","electronics","textile","mixed"];
let lang=localStorage.getItem("ara1058-lang")||"en"; if(!I18N[lang])lang="en";
let demo=null; const C={low:"#3ddc97",moderate:"#ffd166",high:"#ff8a3d",critical:"#ff4d6d"};
const t=k=>I18N[lang][k]||k;
function apply(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;
 document.querySelectorAll("[data-i]").forEach(e=>e.textContent=t(e.dataset.i));
 document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));
 document.getElementById("mat").innerHTML=MATS.map(m=>`<option value="${m}">${t(m)}</option>`).join("");
 if(demo)render();}
function render(){document.getElementById("kw").textContent=demo.weighted_risk;
 document.getElementById("kt").textContent=demo.total_kg;
 document.getElementById("kq").textContent=demo.worst;
 document.getElementById("rows").innerHTML=demo.batches.map(b=>`<tr><td><b>${b.name}</b><br><small>${b.kg} kg · ${b.contamination_pct}% · ${b.moisture_pct}%</small></td>
 <td>${t(b.material)}</td><td><div class="bar"><i style="width:${b.score}%;background:${C[b.level]}"></i></div>${b.score}</td>
 <td><span class="pill" style="background:${C[b.level]};color:#141414">${t(b.level)}</span></td>
 <td>${b.actions.map(a=>t(a)).join("; ")}</td></tr>`).join("");}
document.querySelectorAll("[data-lang]").forEach(b=>b.onclick=()=>{lang=b.dataset.lang;
 localStorage.setItem("ara1058-lang",lang);apply();});
fetch("/api/demo").then(r=>r.json()).then(d=>{demo=d;apply();});
document.getElementById("f").onsubmit=async e=>{e.preventDefault();const fd=new FormData(e.target),o={};
 for(const[k,v]of fd)o[k]=isNaN(+v)||k==="name"||k==="material"?v:+v;
 o.sharps=!!fd.get("sharps");o.hazardous=!!fd.get("hazardous");
 const r=await fetch("/api/analyze",{method:"POST",headers:{"Content-Type":"application/json"},
 body:JSON.stringify({batches:[o]})});const d=await r.json();
 document.getElementById("out").textContent=r.ok?`${t("result")}: ${d.batches[0].score} — ${t(d.batches[0].level)} · ${d.batches[0].actions.map(a=>t(a)).join("; ")}`:t("error");};
apply();
</script></body></html>
"""


def page_html():
    return PAGE.replace("__I18N__", json.dumps(I18N, ensure_ascii=False))
