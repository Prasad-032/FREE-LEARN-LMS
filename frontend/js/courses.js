const userId = localStorage.getItem("user_id");

document.getElementById("welcome").innerText =
  "Welcome! Your User ID is " + userId;

function loadCourses() {
  fetch(`http://127.0.0.1:5000/courses/list/${userId}`)
    .then(res => {
        if (!res.ok) {
            throw new Error(`HTTP error! status: ${res.status}`);
        }
        return res.json();
    })
    .then(data => {
      const list = document.getElementById("courseList");
      list.innerHTML = "";

      data.forEach(course => {
        const li = document.createElement("li");
        li.innerText =
          `${course.title} (${course.platform}) - ${course.status}`;
        list.appendChild(li);
      });
    })
    .catch(error => {
        console.error("Load courses error:", error);
        alert("Error loading courses. Check console for details.");
    });
}
