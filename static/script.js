document.addEventListener('DOMContentLoaded', () => {
    loadTasks();
});

async function loadTasks() {
    try {
        const response = await fetch('/api/tasks');
        const data = await response.json();
        renderTasks(data.tasks);
    } catch (error) {
        console.error('Error loading tasks:', error);
    }
}

function renderTasks(tasks) {
    // Clear lists
    document.querySelector('#col-todo .task-list').innerHTML = '';
    document.querySelector('#col-in_progress .task-list').innerHTML = '';
    document.querySelector('#col-done .task-list').innerHTML = '';

    tasks.forEach(task => {
        const taskEl = document.createElement('div');
        taskEl.className = 'task';
        
        let seoBlock = '';
        if (task.seo_score !== null) {
            seoBlock = `<div class="seo">SEO Score: ${task.seo_score} - ${task.seo_notes}</div>`;
        }

        taskEl.innerHTML = `
            <h3>${task.task_type}</h3>
            <div class="product">Product: ${task.product_title}</div>
            ${seoBlock}
            <div class="actions">
                <select onchange="updateTaskStatus(${task.id}, this.value)">
                    <option value="todo" ${task.status === 'todo' ? 'selected' : ''}>To Do</option>
                    <option value="in_progress" ${task.status === 'in_progress' ? 'selected' : ''}>In Progress</option>
                    <option value="done" ${task.status === 'done' ? 'selected' : ''}>Done</option>
                </select>
            </div>
        `;
        
        const column = document.querySelector(`#col-${task.status} .task-list`);
        if (column) {
            column.appendChild(taskEl);
        }
    });
}

async function updateTaskStatus(taskId, newStatus) {
    try {
        await fetch(`/api/tasks/${taskId}/status`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ status: newStatus })
        });
        loadTasks(); // Reload to reflect changes
    } catch (error) {
        console.error('Error updating task:', error);
    }
}
