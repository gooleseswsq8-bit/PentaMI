// background.js
console.log("[BACKGROUND] Service Worker Loaded");

const MAX_RETRIES = 3;
const RETRY_DELAY = 1000; // ms

async function fetchWithRetry(url, options, retries = MAX_RETRIES) {
    try {
        const response = await fetch(url, options);
        return response;
    } catch (error) {
        if (retries > 0) {
            console.log(`[BACKGROUND] Retry ${MAX_RETRIES - retries + 1}/${MAX_RETRIES}`);
            await new Promise(resolve => setTimeout(resolve, RETRY_DELAY));
            return fetchWithRetry(url, options, retries - 1);
        }
        throw error;
    }
}

chrome.runtime.onMessage.addListener((message, sender, sendResponse) => {
    if (message.type === "SEND_TRACKING") {
        const data = message.payload;
        
        console.log("[BACKGROUND] Sending to server:", data.url);

        fetchWithRetry("http://127.0.0.1:8000/track", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        })
        .then(response => response.json())
        .then(result => {
            console.log("[BACKGROUND] Server response:", result);
            sendResponse({status: "success", data: result});
        })
        .catch(error => {
            console.error("[BACKGROUND] Fetch error:", error);
            sendResponse({status: "error", message: error.toString()});
        });

        return true;
    }
    
    if (message.type === "CHECK_SERVER") {
        fetchWithRetry("http://127.0.0.1:8000/test")
            .then(res => sendResponse({status: "ok"}))
            .catch(err => sendResponse({status: "error"}));
        return true;
    }
});