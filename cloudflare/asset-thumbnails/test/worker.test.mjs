import assert from "node:assert/strict";
import test from "node:test";
import {THUMBNAIL_CACHE_CONTROL, handleRequest} from "../src/worker.mjs";

const bytes = new TextEncoder().encode("preview");
const metadata = {
  size: bytes.byteLength,
  httpEtag: '"preview-etag"',
  writeHttpMetadata(headers) { headers.set("Content-Type", "image/webp"); },
};

const invoke = async (options = {}) => {
  const puts = [];
  const cache = {
    match: async key => {
      if (options.onCacheMatch) options.onCacheMatch(key);
      return options.cached || null;
    },
    put: async (key, response) => puts.push({key, response}),
  };
  const calls = [];
  const env = {ASSETS: {
    head: async key => { calls.push(["head", key]); return options.missing ? null : metadata; },
    get: async (key, getOptions) => {
      calls.push(["get", key, getOptions]);
      return {...metadata, body: bytes, range: options.range};
    },
  }};
  const waits = [];
  const ctx = {waitUntil(promise) { waits.push(promise); }};
  const request = new Request(
    options.url || "https://assets.simplelearningresources.com/thumbnails/example/page-01.webp",
    {method: options.method || "GET", headers: options.headers},
  );
  const response = await handleRequest(request, env, ctx, cache);
  await Promise.all(waits);
  return {response, calls, puts};
};

test("serves thumbnails with immutable browser and edge caching", async () => {
  const {response, calls, puts} = await invoke();
  assert.equal(response.status, 200);
  assert.equal(response.headers.get("Cache-Control"), THUMBNAIL_CACHE_CONTROL);
  assert.equal(response.headers.get("ETag"), '"preview-etag"');
  assert.equal(response.headers.get("Content-Type"), "image/webp");
  assert.deepEqual(calls.map(call => call[0]), ["head", "get"]);
  assert.equal(puts.length, 1);
});

test("answers matching conditional requests with 304 and no object body read", async () => {
  const {response, calls, puts} = await invoke({headers: {"If-None-Match": 'W/"preview-etag"'}});
  assert.equal(response.status, 304);
  assert.equal(response.headers.get("Cache-Control"), THUMBNAIL_CACHE_CONTROL);
  assert.deepEqual(calls.map(call => call[0]), ["head"]);
  assert.equal(puts.length, 0);
});

test("matches quoted request validators to raw R2 entity tags", async () => {
  const originalEtag = metadata.httpEtag;
  metadata.httpEtag = "preview-etag";
  try {
    const {response, calls} = await invoke({headers: {"If-None-Match": '"preview-etag"'}});
    assert.equal(response.status, 304);
    assert.deepEqual(calls.map(call => call[0]), ["head"]);
  } finally {
    metadata.httpEtag = originalEtag;
  }
});

test("preserves conditional headers in cache lookups", async () => {
  let lookup;
  await invoke({
    headers: {"If-None-Match": '"different-etag"'},
    onCacheMatch: request => { lookup = request; },
  });
  assert.equal(lookup.headers.get("If-None-Match"), '"different-etag"');
});

test("preserves single-range thumbnail delivery", async () => {
  const range = {offset: 2, length: 3};
  const {response, puts} = await invoke({headers: {Range: "bytes=2-4"}, range});
  assert.equal(response.status, 206);
  assert.equal(response.headers.get("Content-Range"), "bytes 2-4/7");
  assert.equal(response.headers.get("Content-Length"), "3");
  assert.equal(puts.length, 0);
});

test("does not serve PDFs or paths outside the thumbnail route", async () => {
  const {response, calls} = await invoke({
    url: "https://assets.simplelearningresources.com/worksheets/example.pdf",
  });
  assert.equal(response.status, 404);
  assert.deepEqual(calls, []);
});

test("returns cached full thumbnail responses without another R2 body read", async () => {
  const cached = new Response(bytes, {headers: {"Cache-Control": THUMBNAIL_CACHE_CONTROL}});
  const {response, calls} = await invoke({cached});
  assert.equal(response.status, 200);
  assert.deepEqual(calls.map(call => call[0]), ["head"]);
});
