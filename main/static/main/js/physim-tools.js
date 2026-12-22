(function(){
  window.PhySimTools = {
    measurements: [],
    addMeasurement(label, value, unit){
      this.measurements.push({label, value, unit, t: new Date().toISOString()});
      this.renderMeasurements();
    },
    clearMeasurements(){this.measurements=[];this.renderMeasurements();},
    renderMeasurements(){
      const body=document.querySelector('#measurementBody'); if(!body) return;
      body.innerHTML=this.measurements.map((m,i)=>`<tr><td>${i+1}</td><td>${escapeHtml(m.label)}</td><td>${escapeHtml(String(m.value))}</td><td>${escapeHtml(m.unit||'')}</td></tr>`).join('') || '<tr><td colspan="4" class="muted">No measurements yet.</td></tr>';
    },
    save(simulation, parameters, notes){
      const title=(document.querySelector('#experimentTitle')?.value||simulation+' experiment').trim();
      return fetch('/lab/save/',{method:'POST',headers:{'Content-Type':'application/json','X-CSRFToken':getCookie('csrftoken')},body:JSON.stringify({simulation,title,parameters,measurements:this.measurements,notes})}).then(async r=>{if(r.status===403){throw new Error('Please log in to save experiments.')}const d=await r.json();if(!d.ok)throw new Error('Save failed');return d;});
    },
    toast(message){const el=document.createElement('div');el.className='toast';el.textContent=message;document.body.appendChild(el);setTimeout(()=>el.remove(),2600);}
  };
  function getCookie(name){return document.cookie.split('; ').find(r=>r.startsWith(name+'='))?.split('=')[1]||''}
  function escapeHtml(s){return s.replace(/[&<>'"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;',"'":'&#39;','"':'&quot;'}[c]));}
})();
