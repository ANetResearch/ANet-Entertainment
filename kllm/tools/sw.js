/* kLLM sample page: service worker.
 *
 * The page downloads the sample videos into the Cache Storage of this browser (cache "kllm-samples-media-v1").
 * This worker answers video requests from that cache, so a video that has been cached once plays from the local
 * copy on every later visit; a video that is not cached yet is passed to the network unchanged.
 *
 * The release downloads carry no CORS headers, so the cached copies are opaque responses: the worker serves them
 * as they are and never reads them.
 *
 * The key-frame strips (kf/<name>.webp?v=<version>, beside the page) are kept in the cache "kllm-samples-kf-v1"
 * the first time they are shown; the version in the URL changes whenever a strip changes, and the page deletes the
 * strips of earlier versions. Nothing else is cached or intercepted.
 */
"use strict";
var CACHE = "kllm-samples-media-v1";
var KFCACHE = "kllm-samples-kf-v1";
var MEDIA = /^https:\/\/github\.com\/[^/]+\/[^/]+\/releases\/download\//;
var STRIP = /\/kf\/[a-z0-9][a-z0-9.-]*\.webp$/;

self.addEventListener("install", function () { self.skipWaiting(); });
self.addEventListener("activate", function (ev) { ev.waitUntil(self.clients.claim()); });
self.addEventListener("fetch", function (ev) {
  var req = ev.request;
  if (req.method !== "GET") return;
  if (MEDIA.test(req.url)) {
    ev.respondWith(caches.open(CACHE).then(function (c) { return c.match(req.url); }).then(function (hit) {
      return hit || fetch(req);
    }, function () { return fetch(req); }));
    return;
  }
  var u = new URL(req.url);
  if (u.origin !== self.location.origin || !STRIP.test(u.pathname) || u.search.indexOf("?v=") !== 0) return;
  ev.respondWith(caches.open(KFCACHE).then(function (c) {
    return c.match(req.url).then(function (hit) {
      return hit || fetch(req).then(function (r) {
        if (r.ok && r.type === "basic") c.put(req.url, r.clone()).catch(function () { });
        return r;
      });
    });
  }, function () { return fetch(req); }));
});
