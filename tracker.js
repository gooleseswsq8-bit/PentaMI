// tracker.js
console.log("[TRACKER] Content Script Loaded");

// --- Logic lấy Sector ID giữ nguyên ---
function getSectorId() {
    const urlParams = new URLSearchParams(window.location.search);
    let sectorId = urlParams.get('sector');
    
    if (!sectorId) {
        const hash = window.location.hash;
        if (hash && hash.includes('sector=')) {
            const match = hash.match(/sector=(\d+)/);
            if (match) sectorId = match[1];
        }
    }
    
    if (!sectorId) {
        sectorId = localStorage.getItem('last_sector_id');
    }
    
    return sectorId ? parseInt(sectorId) : null;
}

// --- Hàm gửi dữ liệu ĐÃ SỬA ---
function sendTrackingData() {
    const sectorId = getSectorId();
    
    // Nếu có sectorId, lưu lại
    if (sectorId) {
        localStorage.setItem('last_sector_id', sectorId);
    }
    
    const data = {
        url: window.location.href,
        title: document.title,
        sector_id: sectorId // Có thể null, server Python của bạn đã xử lý được null
    };

    console.log("[TRACKER] Requesting Background send:", data.url);

    // Gửi message cho Background script
    try {
        chrome.runtime.sendMessage({
            type: "SEND_TRACKING",
            payload: data
        }, (response) => {
            if (chrome.runtime.lastError) {
                // Bỏ qua lỗi kết nối nếu extension vừa reload
                return;
            }
            if (response) {
                console.log("[TRACKER] Result:", response.status);
            }
        });
    } catch (e) {
        console.log("Extension context invalidated (Reload extension)");
    }
}

// --- Setup Tracking ---
function setupUrlTracking() {
    let lastUrl = window.location.href;
    
    const observer = new MutationObserver(() => {
        if (window.location.href !== lastUrl) {
            lastUrl = window.location.href;
            console.log("[TRACKER] URL changed via navigation");
            setTimeout(sendTrackingData, 1500); // Đợi title load
        }
    });
    
    observer.observe(document, {subtree: true, childList: true});
    
    // Vẫn giữ sự kiện popstate cho chắc
    window.addEventListener('popstate', () => setTimeout(sendTrackingData, 1000));
}

// Khởi chạy - đợi lâu hơn để server khởi động
setTimeout(() => {
    sendTrackingData();
    setupUrlTracking();
}, 4000);