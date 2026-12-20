const list = document.getElementById('task-list');
const input = document.getElementById('task-input');
const statusEl = document.getElementById('status');

async function loadTasks() {
  const res = await fetch('/api/tasks');
  const tasks = await res.json();
  list.innerHTML = '';
  tasks.forEach(t => {
    const li = document.createElement('li');
    li.className = 'task-item';
    li.dataset.id = t.id;
    const span = document.createElement('span');
    span.textContent = t.title;
    const del = document.createElement('button');
    del.textContent = 'Delete';
    del.className = 'delete-btn';
    del.onclick = async () => { await fetch('/api/tasks/' + t.id, { method: 'DELETE' }); loadTasks(); };
    li.append(span, del);
    list.appendChild(li);
  });
}

document.getElementById('task-form').addEventListener('submit', async e => {
  e.preventDefault();
  const title = input.value.trim();
  if (!title) return;
  await fetch('/api/tasks', { method: 'POST', headers: { 'Content-Type': 'application/json' },
                              body: JSON.stringify({ title }) });
  input.value = '';
  loadTasks();
});

fetch('/api/health').then(r => r.json())
  .then(d => statusEl.textContent = 'Backend: ' + d.status + ' | Database: ' + d.database)
  .catch(() => statusEl.textContent = 'Backend not reachable');
loadTasks();
