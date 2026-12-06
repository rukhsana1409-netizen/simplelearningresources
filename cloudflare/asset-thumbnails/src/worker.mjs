const THUMBNAIL_PREFIX = "thumbnails/";
export const THUMBNAIL_CACHE_CONTROL = "public, max-age=31536000, immutable";

const responseHeaders = object => {
  const headers = new Headers();
  object.writeHttpMetadata(headers);
  headers.set("ETag", object.httpEtag);
  headers.set("Cache-Control", THUMBNAIL_CACHE_CONTROL);
  headers.set("Accept-Ranges", "bytes");
  return headers;
};

const normalizeEtag = value => value.trim().replace(/^W\//i, "").replace(/^"|"$/g, "");

export const etagMatches = (headerValue, objectEtag) => {
  if (!headerValue) return false;
  const expected = normalizeEtag(objectEtag);
  return headerValue.split(",").some(value => {
    const candidate = value.trim();
    return candidate === "*" || normalizeEtag(candidate) === expected;
  });
};

const objectKey = request => {
  const pathname = new URL(request.url).pathname;
  let decoded;
  try {
    decoded = decodeURIComponent(pathname).replace(/^\/+/, "");
  } catch {
    return null;
  }
  if (!decoded.startsWith(THUMBNAIL_PREFIX) || decoded.includes("\\") || decoded.split("/").includes("..")) {
    return null;
  }
  return decoded;
};

const rangeNotSatisfiable = object => new Response("Range Not Satisfiable", {
  status: 416,
  headers: {"Content-Range": `bytes */${object.size}`},
});

export const handleRequest = async (request, env, ctx, cache) => {
  if (request.method !== "GET" && request.method !== "HEAD") {
    return new Response("Method Not Allowed", {status: 405, headers: {Allow: "GET, HEAD"}});
  }
  const key = objectKey(request);
  if (!key) return new Response("Not Found", {status: 404});

  const metadata = await env.ASSETS.head(key);
  if (metadata === null) return new Response("Not Found", {status: 404});
  const headers = responseHeaders(metadata);

  if (etagMatches(request.headers.get("If-None-Match"), metadata.httpEtag)) {
    return new Response(null, {status: 304, headers});
  }
  if (request.method === "HEAD") {
    headers.set("Content-Length", String(metadata.size));
    return new Response(null, {status: 200, headers});
  }

  const hasRange = request.headers.has("Range");
  const cacheKey = new Request(`${new URL(request.url).origin}/${key}`);
  if (!hasRange) {
    const cacheLookup = new Request(cacheKey, {headers: request.headers});
    const cached = await cache.match(cacheLookup);
    if (cached) return cached;
  }

  let object;
  try {
    object = await env.ASSETS.get(key, hasRange ? {range: request.headers} : undefined);
  } catch (error) {
    if (error instanceof Error && error.message.endsWith("(10039)")) {
      return rangeNotSatisfiable(metadata);
    }
    throw error;
  }
  if (object === null) return new Response("Not Found", {status: 404});

  const bodyHeaders = responseHeaders(object);
  let status = 200;
  if (hasRange && object.range && "offset" in object.range && "length" in object.range) {
    status = 206;
    bodyHeaders.set(
      "Content-Range",
      `bytes ${object.range.offset}-${object.range.offset + object.range.length - 1}/${object.size}`,
    );
    bodyHeaders.set("Content-Length", String(object.range.length));
  } else {
    bodyHeaders.set("Content-Length", String(object.size));
  }
  const response = new Response(object.body, {status, headers: bodyHeaders});
  if (!hasRange) ctx.waitUntil(cache.put(cacheKey, response.clone()));
  return response;
};

export default {
  fetch(request, env, ctx) {
    return handleRequest(request, env, ctx, caches.default);
  },
};
