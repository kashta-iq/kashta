# DONE in 9.4.13 (all 7). Kazim's saved requests — do them with the next round of edits (he said: save now, don't edit yet)
Saved 2026-11-30 (after 9.4.12)

1. GO jail: ANY double gets you out (1-1, 2-2 … 6-6), not only 6-6. (goRoll jailed check; also the rules text and the jail hint "لازم 6 و 6".)
2. Crash: while playing مونوبولي GO the Android app stopped and closed by itself. No JS error was logged for it, so likely the WebView itself (memory). Look at: GO canvas size/redraws, images kept in memory, long auto-roll sessions; test a long auto-roll run with memory watch.
   Kazim's details: auto-roll was OFF, he had been playing about 5 minutes (tapping دوس by hand), then it closed. So check memory growth over ~5 min of manual rolls (hops, toasts, floats, modals left in the DOM, canvas, event listeners piling up).
3. Found in the error log (rooms/0000/err): playerSheet line ~10599 `pool[(hs >> (i*3)) % pool.length].t` — hs can be negative → undefined → error when opening a real player from أفضل اللاعبين (seen from مصطفى on iPhone and وليد on Android). Fix: use Math.abs / >>> 0.
4. أفضل اللاعبين → opening a player who is ALREADY my friend still shows «إضافة صديق». The leaderboard calls playerSheet({n, av, lvl}) without the uid, so it can't tell he's a friend: pass x.u and make playerSheet check RS.fr[uid] (show «صديقك ✓» / chat instead of add; add-friend should send a real request to that uid).
5. Card-set rewards also give GO cash: the first set 500,000 💵 and rising set by set (set reward dice stay 500 + 100 per set). Completing ALL the sets (the whole album) gives a 10,000,000 💵 bonus (once per album; show it in the album header).
6. GO hammer/heist targets: friends first, but online non-friend players must show up too (not only friends). Now goRealFoe picks from friends 70% of the time when any friend qualifies; lower it (~50%), and make sure every real GO player is in the pool (check the 14-day activity filter and the "has buildings" filter for hammer). Note (30 Nov): the only GO players in the database were Kazim, ابو تغريد, وليد — all friends — so a non-friend can only appear after he opens مونوبولي GO once.
7. (corrected by Kazim 30 Nov 18:10) A player in a NEW city who hasn't built anything there yet shows to the others (hammer) as ONE building at 3★. Each successful hit takes a star (3→2→1→0); after the 3rd hit (0★) he goes BACK to the previous city. Shields still block as usual. Hits are stored on his side as a counter for that phantom building (e.g. G.ph = hits taken while the city is empty); building anything in the new city clears it. Proposed (tell him): when he drops back, the previous city comes back complete except its last floor (last landmark 3★ instead of 4★), so he builds one floor to move on again.

# Saved 2026-12-02 (from ChatGPT's review of part 1) — do with the next round
8. Turn timer vs. phone clocks: check that online games (طاولي, ورق, دومنة, لودو…) count the turn from a shared time (Firebase server offset), not each phone's own clock. Fix if not.
9. Pause the always-running animations when not on screen (spinning avatar frames, animated stickers, glows) — battery/heat, may help the sudden closes.
10. Load sticker/video media only when it shows (lazy), not all at once in the lists.
11. Vibrate when it's your turn (online games), with an on/off in settings.
12. A short round summary after each round/match (who won, fastest turn…) with a quick sticker button before the next round.
13. (ChatGPT part 4) Online: test a player dropping → his seat becomes a bot → he comes back in the middle of a move (draw/throw). Make sure the turn isn't played twice and every phone shows the same.
14. (ChatGPT part 4) Open/close games one after another 20+ times (ludo → tawla → GO → زلابية…) and watch for timers/listeners left running (memory/CPU).
15. (ChatGPT part 4) Invites to a room/match that already ended must disappear (no stale invites); walkie-talkie: mic refused / upload failed → clear message, queue cleared when leaving the room.
16. REAL BUG (found by Gemini, confirmed): line ~12207 — `PROFILE.stats.played++; if (won) PROFILE.stats.won++;` sits after a `//` comment on the same line, so it never runs: games ended this way don't count in played/won stats. Move it to its own line. (Gemini's 2nd note, khTick line ~9787 TypeError, is wrong: when the clock line runs for seat 0, KG.clock is always set, and it's inside try anyway.)
(Kazim is sending parts 2–3 to ChatGPT too — wait for those notes and add them.)
