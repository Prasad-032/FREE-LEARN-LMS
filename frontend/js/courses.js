const userId = getUserIdFromToken() || localStorage.getItem('user_id');

function loadCourses() {
  if (!userId) return;
  fetch(`${API_BASE_URL}/courses/list/${userId}`, {
    headers: { 'Content-Type': 'application/json', ...getAuthHeaders() }
  })
    .then(res => {
        if (!res.ok) throw new Error(`HTTP error! status: ${res.status}`);
        return res.json();
    })
    .then(data => {
      const list = document.getElementById('courseList');
      if (!list) return;
      list.innerHTML = '';
      data.forEach(course => {
        const li = document.createElement('li');
        li.innerText = `${course.title} (${course.platform}) - ${course.status}`;
        list.appendChild(li);
      });
    })
    .catch(error => console.error('Load courses error:', error));
}
