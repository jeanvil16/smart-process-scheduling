const apiBase = 'http://localhost:5000/api'

async function fetchProcesses(){
  const r = await fetch(apiBase + '/processes')
  const data = await r.json()
  const ul = document.getElementById('plist')
  ul.innerHTML = ''
  for(const p of data){
    const li = document.createElement('li')
    li.textContent = `${p.name} (arrival: ${p.arrival}, burst: ${p.burst})`
    const del = document.createElement('button')
    del.textContent = 'Delete'
    del.style.marginLeft = '10px'
    del.onclick = async ()=>{
      await fetch(apiBase + '/processes/' + p.id, {method:'DELETE'})
      fetchProcesses()
    }
    li.appendChild(del)
    ul.appendChild(li)
  }
}

async function addProcess(){
  const name = document.getElementById('pname').value || ('P' + Date.now()%1000)
  const arrival = parseFloat(document.getElementById('parr').value || 0)
  const burst = parseFloat(document.getElementById('pburst').value || 1)
  await fetch(apiBase + '/processes', {method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify({name,arrival,burst})})
  document.getElementById('pname').value = ''
  fetchProcesses()
}

async function clearAll(){
  await fetch(apiBase + '/clear', {method:'POST'})
  fetchProcesses()
  document.getElementById('schedule').innerHTML = ''
}

async function runScheduler(){
  const alg = document.getElementById('algo').value
  const quantum = parseFloat(document.getElementById('quantum').value || 2)
  const r = await fetch(apiBase + '/schedule', {method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify({algorithm: alg, quantum})})
  const data = await r.json()
  renderSchedule(data.schedule)
}

function renderSchedule(schedule){
  const timeline = document.getElementById('timeline')
  const scale = document.getElementById('scale')
  const legend = document.getElementById('legend')
  timeline.innerHTML = ''
  scale.innerHTML = ''
  legend.innerHTML = ''
  if(!schedule || schedule.length===0){ timeline.textContent = 'No schedule' ; return }
  // compute timeline min/max
  const start = Math.min(...schedule.map(s=>s.start))
  const end = Math.max(...schedule.map(s=>s.end))
  const span = Math.max(1, end - start)
  const pxPerUnit = 80 // pixels per time unit
  const totalWidth = Math.ceil(span * pxPerUnit) + 200
  timeline.style.width = totalWidth + 'px'

  // create ticks (every 1 unit)
  for(let t=Math.floor(start); t<=Math.ceil(end); t++){
    const tick = document.createElement('div')
    tick.style.minWidth = pxPerUnit + 'px'
    tick.style.flex = '0 0 ' + pxPerUnit + 'px'
    tick.textContent = t
    scale.appendChild(tick)
  }

  // map name -> row index for visual stacking (simple round-robin)
  const rows = {}
  let nextRow = 0
  const rowHeight = 34

  function colorFor(name){
    // deterministic HSL color by hashing name
    let h = 0
    for(let i=0;i<name.length;i++) h = (h*31 + name.charCodeAt(i)) % 360
    return `hsl(${h} 70% 45%)`
  }

  for(const s of schedule){
    if(rows[s.name] === undefined){ rows[s.name] = nextRow; nextRow++ }
    const row = rows[s.name]
    const left = Math.round((s.start - start) * pxPerUnit)
    const w = Math.max(8, Math.round((s.end - s.start) * pxPerUnit))
    const div = document.createElement('div')
    div.className = 'slice'
    div.style.left = left + 'px'
    div.style.top = (row * rowHeight) + 'px'
    div.style.width = w + 'px'
    div.style.background = colorFor(s.name)
    const label = document.createElement('span')
    label.className = 'label'
    label.textContent = `${s.name} ${s.start.toFixed(1)}-${s.end.toFixed(1)}`
    div.appendChild(label)
    timeline.appendChild(div)
  }

  // build legend
  for(const [name, idx] of Object.entries(rows)){
    const item = document.createElement('span')
    item.className = 'item'
    const sw = document.createElement('span')
    sw.className = 'swatch'
    sw.style.background = colorFor(name)
    item.appendChild(sw)
    const t = document.createElement('span')
    t.textContent = name
    item.appendChild(t)
    legend.appendChild(item)
  }
}

window.onload = ()=>{
  document.getElementById('add').onclick = addProcess
  document.getElementById('clear').onclick = clearAll
  document.getElementById('run').onclick = runScheduler
  document.getElementById('export').onclick = exportSchedule
  fetchProcesses()
}

async function exportSchedule(){
  const alg = document.getElementById('algo').value
  const quantum = parseFloat(document.getElementById('quantum').value || 2)
  const r = await fetch(apiBase + '/schedule/export', {method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify({algorithm: alg, quantum})})
  if(!r.ok){ alert('Export failed'); return }
  const blob = await r.blob()
  const url = URL.createObjectURL(blob)
  const a = document.createElement('a')
  a.href = url
  a.download = 'schedule.csv'
  document.body.appendChild(a)
  a.click()
  a.remove()
  URL.revokeObjectURL(url)
}
