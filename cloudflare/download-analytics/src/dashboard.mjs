import {RESOURCE_METADATA} from "./resource-metadata.mjs";

const CONTROLLED_TEST_RESOURCE_ID = "analytics-deployment-check";
const RANGE_DAYS = Object.freeze({today: 0, "7": 7, "30": 30});
export const SITE_TIME_ZONE = "America/Detroit";
export const DEFAULT_CATALOG_METADATA_URL = "https://simplelearningresources.com/download-analytics-catalog.json";
export const DEFAULT_CATALOG_METADATA_FALLBACK_URL = "https://raw.githubusercontent.com/rukhsana1409-netizen/simplelearningresources/main/download-analytics-catalog.json";

const isMetadataEntry = (value) => (
  value && typeof value === "object" && !Array.isArray(value)
  && typeof value.title === "string" && value.title.length > 0
  && value.taxonomy && typeof value.taxonomy === "object" && !Array.isArray(value.taxonomy)
  && ["grade", "subject", "topic"].every(key => typeof value.taxonomy[key] === "string" && value.taxonomy[key].length > 0)
  && Array.isArray(value.pages) && value.pages.every(label => typeof label === "string")
);

const catalogError = (message, retryable = false) => Object.assign(new Error(message), {
  catalogRetryable: retryable,
});

const isTransientCatalogError = (error) => (
  error?.catalogRetryable === true || error instanceof TypeError
);

export const loadCatalogMetadata = async (urls, fetcher = fetch, now = Date.now()) => {
  const candidates = (Array.isArray(urls) ? urls : [urls]).filter(Boolean);
  if (!candidates.length) return {resources: RESOURCE_METADATA, version: "bundled", source: "bundled"};
  const failures = [];
  for (const [index, url] of candidates.entries()) {
    const requestUrl = new URL(url);
    requestUrl.searchParams.set("catalog-version-check", String(now));
    for (let attempt = 0; attempt < 2; attempt += 1) {
      try {
        const response = await fetcher(requestUrl, {
          headers: {Accept: "application/json", "Cache-Control": "no-cache"},
          cache: "no-store",
          cf: {cacheTtl: 0, cacheEverything: false},
        });
        if (!response.ok) {
          const retryable = response.status === 408 || response.status === 429 || response.status >= 500;
          throw catalogError(`catalog metadata returned HTTP ${response.status}`, retryable);
        }
        let payload;
        try {
          payload = await response.json();
        } catch (_) {
          throw catalogError("catalog metadata is not valid JSON");
        }
        const resources = payload?.resources;
        if (!resources || typeof resources !== "object" || Array.isArray(resources)) {
          throw catalogError("catalog metadata is missing resources");
        }
        const entries = Object.entries(resources);
        if (!entries.length || entries.some(([id, metadata]) => !id || !isMetadataEntry(metadata))) {
          throw catalogError("catalog metadata contains an invalid resource");
        }
        if (payload.resourceCount !== entries.length) {
          throw catalogError("catalog metadata count does not match resources");
        }
        return {
          resources,
          version: String(payload.version || "unversioned"),
          source: index === 0 ? "website" : "repository",
        };
      } catch (error) {
        if (attempt === 0 && isTransientCatalogError(error)) continue;
        failures.push(`${requestUrl.origin}: ${error?.message || "unknown error"}`);
        break;
      }
    }
  }
  console.warn("catalog metadata unavailable; using bundled fallback", failures.join("; "));
  return {resources: RESOURCE_METADATA, version: "bundled", source: "bundled"};
};

const zonedParts = (date, timeZone) => Object.fromEntries(
  new Intl.DateTimeFormat("en-US", {
    timeZone,
    year: "numeric",
    month: "2-digit",
    day: "2-digit",
    hour: "2-digit",
    minute: "2-digit",
    second: "2-digit",
    hourCycle: "h23",
  }).formatToParts(date)
    .filter(part => part.type !== "literal")
    .map(part => [part.type, Number(part.value)]),
);

export const startOfLocalDay = (year, month, day, timeZone = SITE_TIME_ZONE) => {
  const target = Date.UTC(year, month - 1, day);
  let instant = target;
  for (let attempt = 0; attempt < 3; attempt += 1) {
    const parts = zonedParts(new Date(instant), timeZone);
    const represented = Date.UTC(parts.year, parts.month - 1, parts.day, parts.hour, parts.minute, parts.second);
    instant -= represented - target;
  }
  return new Date(instant);
};

export const rangeStart = (requestedRange, now = new Date()) => {
  const range = Object.hasOwn(RANGE_DAYS, requestedRange) ? requestedRange : "7";
  const local = zonedParts(now, SITE_TIME_ZONE);
  const daysBack = range === "today" ? 0 : RANGE_DAYS[range] - 1;
  const targetDate = new Date(Date.UTC(local.year, local.month - 1, local.day - daysBack));
  return startOfLocalDay(
    targetDate.getUTCFullYear(),
    targetDate.getUTCMonth() + 1,
    targetDate.getUTCDate(),
  );
};

export const queryDashboardData = async (analytics, requestedRange, now = new Date(), catalog = {}) => {
  const range = Object.hasOwn(RANGE_DAYS, requestedRange) ? requestedRange : "7";
  const start = rangeStart(range, now);
  const params = {start: start.toISOString(), controlledId: CONTROLLED_TEST_RESOURCE_ID};
  const samplingAwareQuery = `
      SELECT index1, blob1, double1, SUM(_sample_interval) AS clicks
      FROM events.analyticsEngine."lms_download_clicks"
      WHERE timestamp >= $start AND index1 != $controlledId AND blob1 IN ('pack', 'supporting', 'page', 'pack-download', 'supporting-download', 'page-download', 'preview-open', 'print-intent')
      GROUP BY index1, blob1, double1
    `;
  let result;
  try {
    result = await analytics.query({query: samplingAwareQuery, params});
  } catch (error) {
    const isSampleIntervalCompatibilityError = (
      error?.retryable === false
      && /_sample_interval/i.test(error?.message || "")
    );
    if (!isSampleIntervalCompatibilityError) throw error;
    console.warn("sampling-aware analytics query was rejected; using binding-compatible count", error?.message || "unknown error");
    result = await analytics.query({
      query: `
        SELECT index1, blob1, double1, COUNT(*) AS clicks
        FROM events.analyticsEngine."lms_download_clicks"
        WHERE timestamp >= $start AND index1 != $controlledId AND blob1 IN ('pack', 'supporting', 'page', 'pack-download', 'supporting-download', 'page-download', 'preview-open', 'print-intent')
        GROUP BY index1, blob1, double1
      `,
      params,
    });
  }
  return buildDashboardData(result.data || [], range, now, catalog);
};

export const queryPopularWorksheetIds = async (
  analytics,
  now = new Date(),
  catalog = {},
  limit = 5,
) => {
  const data = await queryDashboardData(analytics, "30", now, catalog);
  const knownIds = new Set(Object.keys(catalog.resources || RESOURCE_METADATA));
  const resources = data.resources
    .filter(resource => knownIds.has(resource.id))
    .map(resource => ({
      id: resource.id,
      packClicks: resource.fullPackClicks,
      worksheetClicks: resource.fullPackClicks + resource.individualPageClicks,
    }))
    .filter(resource => resource.worksheetClicks > 0)
    .sort((left, right) => (
      right.worksheetClicks - left.worksheetClicks
      || right.packClicks - left.packClicks
      || left.id.localeCompare(right.id)
    ));
  return {
    resourceIds: resources.slice(0, limit).map(resource => resource.id),
    range: data.range,
    generatedAt: data.generatedAt,
    timeZone: data.timeZone,
  };
};

export const buildDashboardData = (rows, range, now = new Date(), catalog = {}) => {
  const resourceMetadata = catalog.resources || RESOURCE_METADATA;
  const counts = new Map();
  for (const row of rows) {
    const resourceId = String(row.index1 ?? row.resource_id);
    if (resourceId === CONTROLLED_TEST_RESOURCE_ID) continue;
    const item = counts.get(resourceId) || {pack: 0, supporting: 0, previews: 0, prints: 0, pages: new Map(), legacyPages: new Map()};
    const clicks = Math.max(0, Number(row.clicks) || 0);
    const pageNumber = Number(row.double1 ?? row.page_number);
    const downloadType = row.blob1 ?? row.download_type;
    if ((downloadType === "pack" || downloadType === "pack-download") && pageNumber === 0) item.pack += clicks;
    if ((downloadType === "supporting" || downloadType === "supporting-download") && pageNumber === 0) item.supporting += clicks;
    if (downloadType === "page-download" && Number.isInteger(pageNumber) && pageNumber >= 1) {
      item.pages.set(pageNumber, (item.pages.get(pageNumber) || 0) + clicks);
    }
    if (downloadType === "page" && Number.isInteger(pageNumber) && pageNumber >= 1) {
      item.legacyPages.set(pageNumber, (item.legacyPages.get(pageNumber) || 0) + clicks);
    }
    if (downloadType === "preview-open" && Number.isInteger(pageNumber) && pageNumber >= 1) item.previews += clicks;
    if (downloadType === "print-intent" && Number.isInteger(pageNumber) && pageNumber >= 1) item.prints += clicks;
    counts.set(resourceId, item);
  }

  const knownResources = Object.entries(resourceMetadata).map(([id, metadata]) => {
    const item = counts.get(id) || {pack: 0, supporting: 0, previews: 0, prints: 0, pages: new Map(), legacyPages: new Map()};
    const pages = metadata.pages.map((label, index) => ({
      number: index + 1,
      label,
      clicks: item.pages.get(index + 1) || 0,
      legacyClicks: item.legacyPages.get(index + 1) || 0,
    }));
    const individualPageClicks = [...item.pages.values()].reduce((total, clicks) => total + clicks, 0);
    const legacyPdfLinkClicks = [...item.legacyPages.values()].reduce((total, clicks) => total + clicks, 0);
    const downloadClicks = item.pack + individualPageClicks + item.supporting;
    return {
      id,
      title: metadata.title,
      taxonomy: metadata.taxonomy,
      fullPackClicks: item.pack,
      individualPageClicks,
      supportingPdfClicks: item.supporting,
      legacyPdfLinkClicks,
      previewOpens: item.previews,
      printClicks: item.prints,
      activityClicks: downloadClicks + legacyPdfLinkClicks + item.previews + item.prints,
      downloadClicks,
      totalClicks: downloadClicks + legacyPdfLinkClicks,
      pages,
    };
  });
  const unknownResources = [...counts.entries()]
    .filter(([id]) => !Object.hasOwn(resourceMetadata, id))
    .map(([id, item]) => {
      const pages = [...item.pages.keys()]
        .concat([...item.legacyPages.keys()])
        .filter((number, index, numbers) => numbers.indexOf(number) === index)
        .sort((left, right) => left - right)
        .map(number => ({
          number,
          label: `Page ${number}`,
          clicks: item.pages.get(number) || 0,
          legacyClicks: item.legacyPages.get(number) || 0,
        }));
      const individualPageClicks = pages.reduce((total, page) => total + page.clicks, 0);
      const legacyPdfLinkClicks = pages.reduce((total, page) => total + page.legacyClicks, 0);
      const downloadClicks = item.pack + individualPageClicks + item.supporting;
      return {
        id,
        title: `Uncataloged resource: ${id}`,
        taxonomy: null,
        fullPackClicks: item.pack,
        individualPageClicks,
        supportingPdfClicks: item.supporting,
        legacyPdfLinkClicks,
      previewOpens: item.previews,
      printClicks: item.prints,
      activityClicks: downloadClicks + legacyPdfLinkClicks + item.previews + item.prints,
        downloadClicks,
        totalClicks: downloadClicks + legacyPdfLinkClicks,
        pages,
      };
    });
  const resources = [...knownResources, ...unknownResources]
    .sort((left, right) => right.activityClicks - left.activityClicks || left.title.localeCompare(right.title));

  return {
    range,
    generatedAt: now.toISOString(),
    timeZone: SITE_TIME_ZONE,
    metadataResourceCount: Object.keys(resourceMetadata).length,
    metadataVersion: catalog.version || "bundled",
    metadataSource: catalog.source || "bundled",
    totals: resources.reduce((totals, resource) => ({
      totalClicks: totals.totalClicks + resource.totalClicks,
      downloadClicks: totals.downloadClicks + resource.downloadClicks,
      fullPackClicks: totals.fullPackClicks + resource.fullPackClicks,
      individualPageClicks: totals.individualPageClicks + resource.individualPageClicks,
      supportingPdfClicks: totals.supportingPdfClicks + resource.supportingPdfClicks,
      legacyPdfLinkClicks: totals.legacyPdfLinkClicks + resource.legacyPdfLinkClicks,
      previewOpens: totals.previewOpens + resource.previewOpens,
      printClicks: totals.printClicks + resource.printClicks,
    }), {totalClicks: 0, downloadClicks: 0, fullPackClicks: 0, individualPageClicks: 0, supportingPdfClicks: 0, legacyPdfLinkClicks: 0, previewOpens: 0, printClicks: 0}),
    resources,
  };
};

const escapeHtml = (value) => String(value).replace(/[&<>"']/g, character => ({
  "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;",
})[character]);

export const renderDashboard = (data, errorMessage = null) => {
  const nonce = crypto.randomUUID().replaceAll("-", "");
  const resources = data?.resources || [];
  const activeResources = resources.filter(resource => resource.activityClicks > 0);
  const displayedResources = activeResources.length ? activeResources : resources;
  const range = data?.range || "7";
  const worksheetRows = displayedResources.map(resource => `
      <details class="worksheet">
        <summary><span><strong>${escapeHtml(resource.title)}</strong><small>${resource.fullPackClicks.toLocaleString()} packs · ${resource.individualPageClicks.toLocaleString()} pages · ${resource.supportingPdfClicks.toLocaleString()} supporting PDFs · ${resource.previewOpens.toLocaleString()} previews · ${resource.printClicks.toLocaleString()} print clicks · ${resource.legacyPdfLinkClicks.toLocaleString()} legacy PDF-link clicks</small></span><b>${resource.activityClicks.toLocaleString()}</b></summary>
        <div class="pages"><div><span>Complete pack downloads</span><strong>${resource.fullPackClicks.toLocaleString()}</strong></div><div><span>Supporting PDF downloads</span><strong>${resource.supportingPdfClicks.toLocaleString()}</strong></div><div><span>Ambiguous legacy PDF-link clicks</span><strong>${resource.legacyPdfLinkClicks.toLocaleString()}</strong></div>${resource.pages.map(page => `<div><span>Page ${page.number}: ${escapeHtml(page.label)}</span><strong>${page.clicks.toLocaleString()} downloads${page.legacyClicks ? ` · ${page.legacyClicks.toLocaleString()} legacy clicks` : ""}</strong></div>`).join("")}</div>
      </details>`).join("");
  const statusMessage = errorMessage
    ? escapeHtml(errorMessage)
    : activeResources.length
      ? `Updated ${new Date(data.generatedAt).toLocaleString("en-US")}`
      : "No genuine worksheet downloads in this period.";
  const metadataLabel = data
    ? data.metadataSource === "bundled"
      ? "bundled fallback"
      : `${data.metadataSource} ${data.metadataVersion}`
    : "unavailable";
  return new Response(`<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="robots" content="noindex,nofollow,noarchive">
  <title>Download Analytics | Learning Made Simple</title>
  <style nonce="${nonce}">${DASHBOARD_CSS}</style>
</head>
<body>
  <main>
    <header><p class="eyebrow">Learning Made Simple</p><h1>PDF link analytics</h1><p>Private, aggregate clicks on worksheet PDF links from the Learning Made Simple website.</p></header>
    <nav aria-label="Date range">
      <a href="/dashboard?range=today"${range === "today" ? ' class="active" aria-current="page"' : ""}>Today</a><a href="/dashboard?range=7"${range === "7" ? ' class="active" aria-current="page"' : ""}>Last 7 days</a><a href="/dashboard?range=30"${range === "30" ? ' class="active" aria-current="page"' : ""}>Last 30 days</a>
    </nav>
    <section class="totals" aria-label="Download totals">
      <article><span>Intentional download clicks</span><strong>${data ? data.totals.downloadClicks.toLocaleString() : "—"}</strong></article>
      <article><span>Full-pack clicks</span><strong>${data ? data.totals.fullPackClicks.toLocaleString() : "—"}</strong></article>
      <article><span>Individual-page clicks</span><strong>${data ? data.totals.individualPageClicks.toLocaleString() : "—"}</strong></article>
      <article><span>Supporting-PDF clicks</span><strong>${data ? data.totals.supportingPdfClicks.toLocaleString() : "—"}</strong></article>
      <article><span>Preview Opens</span><strong>${data ? data.totals.previewOpens.toLocaleString() : "—"}</strong></article>
      <article><span>Print Clicks</span><strong>${data ? data.totals.printClicks.toLocaleString() : "—"}</strong></article>
      <article><span>Ambiguous legacy PDF-link clicks</span><strong>${data ? data.totals.legacyPdfLinkClicks.toLocaleString() : "—"}</strong></article>
    </section>
    <p id="status" role="status"${errorMessage ? ' class="error"' : ""}>${statusMessage}</p>
    <p class="metadata-status">Catalog metadata: ${data ? data.metadataResourceCount.toLocaleString() : "—"} resources · ${escapeHtml(metadataLabel)} · Dates use ${data ? escapeHtml(data.timeZone) : SITE_TIME_ZONE}</p>
    <section aria-labelledby="worksheet-heading"><h2 id="worksheet-heading">Worksheets</h2><div id="worksheets">${worksheetRows}</div></section>
  </main>
</body>
</html>`, {headers: dashboardHeadersForDocument(nonce)});
};

const dashboardHeadersForDocument = (nonce) => ({
  "Content-Type": "text/html; charset=utf-8",
  "Cache-Control": "no-store",
  "Content-Security-Policy": `default-src 'none'; style-src 'nonce-${nonce}'; img-src 'none'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'`,
  "Referrer-Policy": "no-referrer",
  "X-Content-Type-Options": "nosniff",
  "X-Frame-Options": "DENY",
  "X-Robots-Tag": "noindex, nofollow, noarchive",
});

export const DASHBOARD_CSS = `
:root{color-scheme:light;font-family:system-ui,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;color:#183044;background:#f5f9f8}*{box-sizing:border-box}body{margin:0}main{width:min(100% - 2rem,72rem);margin:0 auto;padding:2rem 0 4rem}header{margin-bottom:1.5rem}.eyebrow{margin:0;color:#167d78;font-weight:800}h1{font-size:clamp(2rem,5vw,3.25rem);line-height:1.05;margin:.3rem 0}header p:last-child{color:#587080;margin:.5rem 0}nav{display:flex;gap:.5rem;flex-wrap:wrap;margin:1rem 0 1.5rem}nav a{border:1px solid #bed7d4;background:#fff;color:#183044;border-radius:999px;padding:.7rem 1rem;font:inherit;font-weight:700;text-decoration:none}nav a.active{background:#167d78;border-color:#167d78;color:#fff}.totals{display:grid;grid-template-columns:repeat(4,1fr);gap:1rem}.totals article,.worksheet{background:#fff;border:1px solid #dbe8e6;border-radius:1rem;box-shadow:0 4px 18px rgba(21,61,72,.06)}.totals article{padding:1.1rem}.totals span,.worksheet small{display:block;color:#607681}.totals strong{display:block;font-size:2rem;margin-top:.25rem}#status{color:#607681;min-height:1.5rem}#status.error{color:#a52a2a;font-weight:700}h2{margin-top:2rem}.worksheet{margin:.75rem 0;overflow:hidden}.worksheet summary{display:flex;align-items:center;justify-content:space-between;gap:1rem;padding:1rem 1.2rem;cursor:pointer}.worksheet summary b{font-size:1.35rem}.pages{border-top:1px solid #e4eeec;padding:.35rem 1.2rem .8rem}.pages div{display:flex;justify-content:space-between;gap:1rem;padding:.55rem 0;border-bottom:1px solid #edf3f2}.pages div:last-child{border-bottom:0}@media(max-width:640px){main{width:min(100% - 1.2rem,72rem);padding-top:1.2rem}.totals{grid-template-columns:1fr}.totals article{display:flex;align-items:center;justify-content:space-between}.totals strong{font-size:1.6rem;margin:0}.worksheet summary{padding:.9rem}.pages{padding-left:.9rem;padding-right:.9rem}}
.totals{grid-template-columns:repeat(5,1fr)}@media(max-width:640px){.totals{grid-template-columns:1fr}}
`;
