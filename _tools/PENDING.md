# Kazim's saved requests — do them with the next round of edits (he said: save now, don't edit yet)
Saved 2026-11-30 (after 9.4.12)

1. GO jail: ANY double gets you out (1-1, 2-2 … 6-6), not only 6-6. (goRoll jailed check; also the rules text and the jail hint "لازم 6 و 6".)
2. Crash: while playing مونوبولي GO the Android app stopped and closed by itself. No JS error was logged for it, so likely the WebView itself (memory). Look at: GO canvas size/redraws, images kept in memory, long auto-roll sessions; test a long auto-roll run with memory watch.
3. Found in the error log (rooms/0000/err): playerSheet line ~10599 `pool[(hs >> (i*3)) % pool.length].t` — hs can be negative → undefined → error when opening a real player from أفضل اللاعبين (seen from مصطفى on iPhone and وليد on Android). Fix: use Math.abs / >>> 0.
