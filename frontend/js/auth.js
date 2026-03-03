function login() {
    const email = document.getElementById("email").value;
    const password = document.getElementById("password").value;

    fetch("http://127.0.0.1:5000/auth/login",{
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({email, password})
    })
    .then(res => {
        if (!res.ok) {
            throw new Error(`HTTP error! status: ${res.status}`);
        }
        return res.json();
    })
    .then(data => {
        if (data.user_id) {
            localStorage.setItem("user_id", data.user_id);
            window.location.href = "dashboard.html";
        } else {
            document.getElementById("msg").innerText = data.message;
        }
    })
    .catch(error => {
        console.error("Login error:", error);
        document.getElementById("msg").innerText = "Error connecting to server. Make sure backend is running.";
    });
}
