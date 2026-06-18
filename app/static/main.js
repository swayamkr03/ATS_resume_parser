const form = document.getElementById("scoreForm");
const button = document.getElementById("analyzeButton");
const statusPill = document.getElementById("statusPill");
const errorBox = document.getElementById("errorBox");

const atsScore = document.getElementById("atsScore");
const skillScore = document.getElementById("skillScore");
const keywordScore = document.getElementById("keywordScore");
const matchedSkills = document.getElementById("matchedSkills");
const missingSkills = document.getElementById("missingSkills");
const feedbackList = document.getElementById("feedbackList");

function setStatus(text) {
    statusPill.textContent = text;
    statusPill.className = `status-pill status-${text.toLowerCase()}`;
}

function renderTags(container, items) {
    container.innerHTML = "";

    if (!items || items.length === 0) {
        const empty = document.createElement("p");
        empty.className = "empty";
        empty.textContent = "No skills detected";
        container.appendChild(empty);
        return;
    }

    items.forEach((item) => {
        const tag = document.createElement("span");
        tag.className = "tag";
        tag.textContent = item;
        container.appendChild(tag);
    });
}

function renderFeedback(items) {
    feedbackList.innerHTML = "";

    if (!items || items.length === 0) {
        const item = document.createElement("li");
        item.textContent = "No feedback available yet.";
        feedbackList.appendChild(item);
        return;
    }

    items.forEach((message) => {
        const item = document.createElement("li");
        item.textContent = message;
        feedbackList.appendChild(item);
    });
}

form.addEventListener("submit", async (event) => {
    event.preventDefault();

    errorBox.textContent = "";
    button.disabled = true;
    button.textContent = "Analyzing...";
    setStatus("Working");

    const formData = new FormData(form);

    try {
        const response = await fetch("/score", {
            method: "POST",
            body: formData,
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Could not analyze files");
        }

        atsScore.textContent = `${data.ats_score}%`;
        skillScore.textContent = `${data.skill_score}%`;
        keywordScore.textContent = `${data.keyword_similarity_score}%`;
        renderTags(matchedSkills, data.matched_skills);
        renderTags(missingSkills, data.missing_skills);
        renderFeedback(data.feedback);
        setStatus("Done");
    } catch (error) {
        errorBox.textContent = error.message;
        setStatus("Error");
    } finally {
        button.disabled = false;
        button.textContent = "Analyze Match";
    }
});
