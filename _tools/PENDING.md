# Kazim's saved requests — do them with the next round of edits (he said: save now, don't edit yet)
Saved 2026-11-30 (after 9.4.12)

1. GO jail: ANY double gets you out (1-1, 2-2 … 6-6), not only 6-6. (goRoll jailed check; also the rules text and the jail hint "لازم 6 و 6".)
2. Crash: while playing مونوبولي GO the Android app stopped and closed by itself. No JS error was logged for it, so likely the WebView itself (memory). Look at: GO canvas size/redraws, images kept in memory, long auto-roll sessions; test a long auto-roll run with memory watch.
   Kazim's details: auto-roll was OFF, he had been playing about 5 minutes (tapping دوس by hand), then it closed. So check memory growth over ~5 min of manual rolls (hops, toasts, floats, modals left in the DOM, canvas, event listeners piling up).
3. Found in the error log (rooms/0000/err): playerSheet line ~10599 `pool[(hs >> (i*3)) % pool.length].t` — hs can be negative → undefined → error when opening a real player from أفضل اللاعبين (seen from مصطفى on iPhone and وليد on Android). Fix: use Math.abs / >>> 0.
