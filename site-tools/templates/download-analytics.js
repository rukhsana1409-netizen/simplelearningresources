const DOWNLOAD_ANALYTICS_ENDPOINT = "https://lms-download-analytics.rukhsana1409.workers.dev/download";
const WORKSHEET_USAGE_ENDPOINT = "https://lms-download-analytics.rukhsana1409.workers.dev/worksheet-event";
const recentWorksheetUsageEvents = new Map();

const downloadAnalyticsResourceId = () => {
    const cleanResourceMatch = window.location.pathname.match(/^\/resources\/([a-z0-9]+(?:-[a-z0-9]+)*)\/?$/);
    if (cleanResourceMatch) return cleanResourceMatch[1];
    if (window.location.pathname.endsWith("/resource-preview.html") || window.location.pathname === "/resource-preview.html") {
        return new URLSearchParams(window.location.search).get("resource") || "";
    }
    return "";
};

const downloadAnalyticsEvent = (link) => {
    const resourceId = downloadAnalyticsResourceId();
    if (!resourceId) return null;
    if (!link.hasAttribute("download")) return null;
    const url = new URL(link.href, window.location.href);
    if (!url.pathname.toLowerCase().endsWith(".pdf")) return null;
    if (![window.location.origin, "https://assets.simplelearningresources.com"].includes(url.origin)) return null;
    const pageMatch = url.pathname.match(/\/page-(\d{2})\.pdf$/i);
    if (!pageMatch) {
        const resource = window.worksheetResourcesById?.[resourceId];
        if (
            (resource && url.pathname === new URL(resource.pdfUrl, window.location.href).pathname)
            || link.matches(".resource-primary-action, #download-complete, #download")
        ) {
            return {version: 2, resourceId, downloadType: "pack-download", pageNumber: null};
        }
        return {version: 2, resourceId, downloadType: "supporting-download", pageNumber: null};
    }
    return {version: 2, resourceId, downloadType: "page-download", pageNumber: Number(pageMatch[1])};
};

const sendDownloadAnalytics = (analyticsEvent) => {
    sendWorksheetAnalytics(DOWNLOAD_ANALYTICS_ENDPOINT, analyticsEvent);
};

const sendWorksheetAnalytics = (endpoint, analyticsEvent) => {
    if (!endpoint) return;
    const body = JSON.stringify(analyticsEvent);
    try {
        if (navigator.sendBeacon?.(endpoint, new Blob([body], {type: "text/plain;charset=UTF-8"}))) return;
        fetch(endpoint, {
            method: "POST",
            body,
            headers: {"Content-Type": "text/plain;charset=UTF-8"},
            keepalive: true,
            mode: "cors",
            credentials: "omit"
        }).catch(() => {});
    } catch (_) {
        // Download analytics is best-effort and must never interrupt the download.
    }
};

const worksheetUsageEvent = (link) => {
    const resourceId = downloadAnalyticsResourceId();
    if (!resourceId) return null;
    const eventType = link.matches(".resource-preview-link")
        ? "preview-open"
        : link.matches(".page-print")
            ? "print-intent"
            : null;
    if (!eventType) return null;
    const url = new URL(link.href, window.location.href);
    if (url.origin !== "https://assets.simplelearningresources.com") return null;
    const pageMatch = url.pathname.match(/\/page-(\d{2})\.pdf$/i);
    if (!pageMatch) return null;
    return {version: 1, resourceId, eventType, pageNumber: Number(pageMatch[1])};
};

const sendWorksheetUsage = (analyticsEvent) => {
    const key = `${analyticsEvent.resourceId}:${analyticsEvent.eventType}:${analyticsEvent.pageNumber}`;
    const now = Date.now();
    if (now - (recentWorksheetUsageEvents.get(key) || 0) < 1000) return;
    recentWorksheetUsageEvents.set(key, now);
    sendWorksheetAnalytics(WORKSHEET_USAGE_ENDPOINT, analyticsEvent);
};

document.addEventListener("click", (event) => {
    const link = event.target.closest?.("a");
    if (!link) return;
    const analyticsEvent = downloadAnalyticsEvent(link);
    if (analyticsEvent) sendDownloadAnalytics(analyticsEvent);
    const usageEvent = worksheetUsageEvent(link);
    if (usageEvent) sendWorksheetUsage(usageEvent);
});
