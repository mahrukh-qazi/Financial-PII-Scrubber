const API = "http://127.0.0.1:8000";

let currentDocumentId = "";

async function scrubFolder() {

    const folderPath = document.getElementById("folderPath").value;

    const response = await fetch(`${API}/scrub`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            folder_path: folderPath
        })
    });

    const data = await response.json();

    currentDocumentId = data.document_id;

    document.getElementById("documentId").value = currentDocumentId;

    document.getElementById("output").textContent =
        JSON.stringify(data, null, 2);
}



async function analyzeDocument() {

    const id = document.getElementById("documentId").value;

    const response = await fetch(`${API}/analyze/${id}`, {
        method: "POST"
    });

    const data = await response.json();

    document.getElementById("output").textContent =
        JSON.stringify(data, null, 2);
}



async function chatDocument() {

    const id = document.getElementById("documentId").value;

    const question = document.getElementById("question").value;

    const response = await fetch(`${API}/chat/${id}`, {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            message: question
        })

    });

    const data = await response.json();

    document.getElementById("output").textContent =
        data.answer;
}