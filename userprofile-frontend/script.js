const API_BASE = "/api";

// URL format: /user/1 — grab the last segment
const pathParts = window.location.pathname.split("/");
const USER_ID = parseInt(pathParts[pathParts.length - 1]) || 1;

async function loadUserPosts() {
    const response = await fetch(`${API_BASE}/posts/${USER_ID}`);
    const posts = await response.json();

    const postsList = document.querySelector(".posts-list");
    posts.forEach(post => {
        const postElement = document.createElement("div");
        postElement.className = "post";
        postElement.innerHTML = `
            <h3>${post.title}</h3>
            <p>${post.body}</p>
            <hr>
        `;
        postsList.appendChild(postElement);
    });
}

document.addEventListener("DOMContentLoaded", async () => {
    const profile = document.querySelector(".profile");
    const errorMessage = document.getElementById("error-message");
    profile.style.display = "none";

    const response = await fetch(`${API_BASE}/user/${USER_ID}`);
    if (!response.ok) {
        errorMessage.style.display = "block";
        return;
    }

    const user = await response.json();
    document.querySelector(".full-name").textContent = user.name;
    document.getElementById("username-content").textContent = user.username;
    document.getElementById("email-content").textContent = user.email;
    document.getElementById("bio-content").textContent = user.bio;
    document.getElementById("profile-image").src = user.avatar;

    await loadUserPosts();
    profile.style.display = "";
});
