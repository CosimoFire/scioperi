# Scioperi in Italia – dataviz Radar QN

Tre dataviz sugli scioperi dal calendario della Commissione di Garanzia Scioperi (CGSSE), con i dati liberati da [onData](https://github.com/ondata/liberiamoli-tutti/tree/main/scioperi/data/cgsse).

| Dataviz | URL |
|---|---|
| Treni e aerei, il calendario degli scioperi | https://cosimofire.github.io/scioperi/calendario/ |
| Giorni di sciopero di treni e aerei per anno | https://cosimofire.github.io/scioperi/andamento/ |
| La timeline degli scioperi generali | https://cosimofire.github.io/scioperi/generali/ |

Indice con anteprime e snippet: https://cosimofire.github.io/scioperi/

## Dati

- `data/fonte/`: i file originali di onData (`cgsse_data.csv`, `cgsse_data_2022-01-01_2025-07-28.csv`).
- `data/giorni_sciopero_treni_aerei.csv`: un giorno per riga, scioperi di treni e aerei (nazionali e locali) e scioperi generali.
- `data/scioperi_generali.csv`: una giornata di sciopero generale per riga.
- Per rigenerarli: `python -I scripts/costruisci_dati.py`.

## Regole di calcolo

- **Revoche**: una scheda CGSSE (`dettagli_link`) è revocata se risulta revocata in almeno una delle copie presenti nei file di onData.
- **Giorni**: uno sciopero di 24 ore a cavallo di due giorni conta un solo giorno, quello in cui cade la maggior parte delle ore; uno sciopero di tre o più giorni conta tutti i suoi giorni.
- **Treni**: settore "Trasporto ferroviario" (escluse merci su rotaia e appalti ferroviari). **Aerei**: settore "Trasporto aereo".
- **Nazionali**: ambito geografico "NAZIONALE" (anche scioperi di una sola azienda). **Locali**: tutti gli altri.
- **Scioperi generali**: settore "Generale nazionale"; un settore è coinvolto se almeno una proclamazione di quel giorno non lo esclude.
- Il 2026 è contato fino al 3 dicembre; gli scioperi successivi sono annunciati e non entrano nei totali.

## Snippet per il CMS

### Treni e aerei, il calendario degli scioperi

```html
<iframe src="https://cosimofire.github.io/scioperi/calendario/" width="100%" height="980" frameborder="0" scrolling="no" title="Calendario degli scioperi di treni e aerei, 2022-2026"></iframe>
<script>
(function(){if(window.__radarQNv2)return;window.__radarQNv2=1;var O="https://cosimofire.github.io";var MQ=window.matchMedia("(prefers-color-scheme:dark)");function frames(){return Array.prototype.filter.call(document.getElementsByTagName("iframe"),function(f){return(f.getAttribute("src")||"").indexOf(O+"/")===0;});}function theme(){var t=document.documentElement.getAttribute("data-theme");return t==="dark"||t==="light"?t:(MQ.matches?"dark":"light");}function bgOf(el){for(;el&&el.nodeType===1;el=el.parentElement){var c=getComputedStyle(el).backgroundColor;if(c&&c !=="transparent"&&!/rgba\([^)]*,\s*0\)$/.test(c))return c;}return null;}function send(f){try{f.contentWindow.postMessage({sentinel:"radar-qn",type:"theme",theme:theme(),bg:bgOf(f.parentElement)},O);}catch(e){}}function sendAll(){frames().forEach(send);}window.addEventListener("message",function(e){if(e.origin !==O)return;var d=e.data;if(!d||d.sentinel !=="radar-qn"||d.type !=="height")return;frames().forEach(function(f){if(f.contentWindow !==e.source)return;var h=Math.ceil(+d.height);if(h > 0&&20000 > h)f.style.height=h+"px";send(f);});});new MutationObserver(function(){sendAll();setTimeout(sendAll,400);}).observe(document.documentElement,{attributes:true,attributeFilter:["data-theme"]});if(MQ.addEventListener)MQ.addEventListener("change",sendAll);})();
</script>
```

### Giorni di sciopero di treni e aerei per anno

```html
<iframe src="https://cosimofire.github.io/scioperi/andamento/" width="100%" height="680" frameborder="0" scrolling="no" title="Giorni di sciopero di treni e aerei per anno"></iframe>
<script>
(function(){if(window.__radarQNv2)return;window.__radarQNv2=1;var O="https://cosimofire.github.io";var MQ=window.matchMedia("(prefers-color-scheme:dark)");function frames(){return Array.prototype.filter.call(document.getElementsByTagName("iframe"),function(f){return(f.getAttribute("src")||"").indexOf(O+"/")===0;});}function theme(){var t=document.documentElement.getAttribute("data-theme");return t==="dark"||t==="light"?t:(MQ.matches?"dark":"light");}function bgOf(el){for(;el&&el.nodeType===1;el=el.parentElement){var c=getComputedStyle(el).backgroundColor;if(c&&c !=="transparent"&&!/rgba\([^)]*,\s*0\)$/.test(c))return c;}return null;}function send(f){try{f.contentWindow.postMessage({sentinel:"radar-qn",type:"theme",theme:theme(),bg:bgOf(f.parentElement)},O);}catch(e){}}function sendAll(){frames().forEach(send);}window.addEventListener("message",function(e){if(e.origin !==O)return;var d=e.data;if(!d||d.sentinel !=="radar-qn"||d.type !=="height")return;frames().forEach(function(f){if(f.contentWindow !==e.source)return;var h=Math.ceil(+d.height);if(h > 0&&20000 > h)f.style.height=h+"px";send(f);});});new MutationObserver(function(){sendAll();setTimeout(sendAll,400);}).observe(document.documentElement,{attributes:true,attributeFilter:["data-theme"]});if(MQ.addEventListener)MQ.addEventListener("change",sendAll);})();
</script>
```

### La timeline degli scioperi generali

```html
<iframe src="https://cosimofire.github.io/scioperi/generali/" width="100%" height="730" frameborder="0" scrolling="no" title="Timeline degli scioperi generali, 2022-2026"></iframe>
<script>
(function(){if(window.__radarQNv2)return;window.__radarQNv2=1;var O="https://cosimofire.github.io";var MQ=window.matchMedia("(prefers-color-scheme:dark)");function frames(){return Array.prototype.filter.call(document.getElementsByTagName("iframe"),function(f){return(f.getAttribute("src")||"").indexOf(O+"/")===0;});}function theme(){var t=document.documentElement.getAttribute("data-theme");return t==="dark"||t==="light"?t:(MQ.matches?"dark":"light");}function bgOf(el){for(;el&&el.nodeType===1;el=el.parentElement){var c=getComputedStyle(el).backgroundColor;if(c&&c !=="transparent"&&!/rgba\([^)]*,\s*0\)$/.test(c))return c;}return null;}function send(f){try{f.contentWindow.postMessage({sentinel:"radar-qn",type:"theme",theme:theme(),bg:bgOf(f.parentElement)},O);}catch(e){}}function sendAll(){frames().forEach(send);}window.addEventListener("message",function(e){if(e.origin !==O)return;var d=e.data;if(!d||d.sentinel !=="radar-qn"||d.type !=="height")return;frames().forEach(function(f){if(f.contentWindow !==e.source)return;var h=Math.ceil(+d.height);if(h > 0&&20000 > h)f.style.height=h+"px";send(f);});});new MutationObserver(function(){sendAll();setTimeout(sendAll,400);}).observe(document.documentElement,{attributes:true,attributeFilter:["data-theme"]});if(MQ.addEventListener)MQ.addEventListener("change",sendAll);})();
</script>
```
