# 9.4.18 (2026-12-03): did «عدل كلشي» — all saved code fixes + D1–D12 designs + item 14 (switch test: no leak after GC). 9.4.19: 12 done (round time + quick stickers in tawla/domino/khabitha round windows), 13 tested (tw2.js f: 4 drops, same state, no stall; still to try on 2 real phones with a >45 s drop), 15 done (invite window closes itself when the room starts/ends; walkie: clear mic/net messages, finger-up-before-permission fix, queue cleared on leaving).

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
17. (Gemini, minor) khHint: `KH.check(cs).slots` — bestMelds only returns valid melds so check() isn't null, but add a guard `(KH.check(cs) || {slots: cs.map(c => ({c}))})` so the hint button can never throw. (Gemini's khTick claim again: wrong — data-kh 0 can only match when cur is 0, and then KG.clock is the one used.)
18. (Gemini, real but minor) khToast(t) ignores the duration: 4 calls pass 1600/2600 ms but all show 1900. Make it khToast(t, ms = 1900) { toast(t, ms); }. (His other notes in this batch — cleanRun shapes, v33/v34 migration, challenge loss — checked: wrong/intentional.)
19. (Gemini part 2, hardening) twClockStart: when the timer ends also check the turn token is still the same (`TG.turnTok === tok`) before onEnd(), so a late timer can never act on the next turn. Today it only checks the game id (TW_ID).
20. (Gemini part 2, small UX) ديل مون «ضاعف اختار براحتك» (dblpick): the double is already chosen, so extrasFor shouldn't offer a double card again in that flow (it gets overwritten anyway). Also add `if (!ps.length) return null;` in buildAction for house/hotel/mall/guard (canPlayAction already blocks it; just a guard).
(His other notes here — render() FIT loop: bounded, stops at 0.5, max 10 steps — not a bug.)
21. IMPORTANT (from Gemini's sound note, checked): SFX.ensure() fetches AND decodes all 140 sounds (3.4 MB mp3) at the first sound → decoded audio ≈ 40–60 MB of phone memory held all the time. Likely part of the sudden closes. Decode each sound only the first time it's played (and keep the common ones: click, draw, coin…), maybe drop rarely used buffers.
   Also: video stickers use preload="auto" in the lists → set preload="none"/"metadata" (ties to item 10).
(Checked & not real: the 1–4 s background timers are tiny checks; the sticker MutationObservers die with their element.)
22. (ChatGPT security report — low priority, friends-only game) Optional: (a) drop the debug hooks (window.__mgdbg and the __go*/test hooks) from the normal build, keep them only in the owner build; (b) tighten Firebase rules so a player can only write under his own uid paths (today any signed-in copy can write/delete anywhere in rooms/0000 — fine among friends, but a must before ever publishing). Hidden cards/roles sent to all phones, coins in localStorage, host-side move checks: only matter for a public competitive game.
23. (Gemini part 4) mgLaunch online seating ~13514: `N.order.forEach(... while (su[j] != null) j = (j+1) % n ...)` loops forever if N.order has more players than the game has seats (e.g. a league order longer than n) → freeze. Guard: use N.order.slice(0, n) / stop when all seats are full.
24. (Gemini part 4) vcSend ~13924: read VC.code BEFORE the FileReader, and drop the clip if the room changed/ended meanwhile (today it reads VC.code in onload → could push to rooms/null/vc).
25. (Gemini part 4, hardening) club listener ~13996: if the room snapshot looks gone/without me, confirm with one FBX.get before clearing PROFILE.rclub (don't kick on a transient read).
(Checked & wrong: mgPos never returns undefined (default 4-seat branch); NetG log counter — the log is cleared at every game start (~13755). The GO hit read-then-set race on rooms/0000/mgo is real but harmless: the victim's own phone applies the hits from mgoh and then re-syncs.)
(Kazim is sending parts 2–3 to ChatGPT too — wait for those notes and add them.)

# Design review by Gemini (2 Dec, from Kazim's screenshots) — doable items
D1. Mafia: drop the 11 «أشك بـ…» buttons; tap a player's avatar (or one «صوّت/اتهم» button → clean picker, 2 columns). Less stacked purple bars at the bottom.
D2. Daily tasks sheet: replace the wooden clipboard picture with a clean card like the event page (title, «تتجدد كل يوم» under it, each task a row with progress bar + claim button, the 3-task bonus as its own row).
D3. GO island (build/attack): dark translucent pill behind landmark names and «كامل» so they read on the light picture.
D4. دعبلة (marbles): soft dark oval shadow under the Babylon lion and the balls; clearer top HUD («0 · باقي 90 كرة» → labelled). Level map: more space for the stars under each circle; give the dashed path a start/end.
D5. زلابية (match-3): clearer goal bar (labels, not «0 / 13 · 0 · 22 حركة»); top/bottom gold ornaments not squeezing «المرحلة 6».
D6. UNO: bigger card numbers/symbols, less ring ornament inside the card; the grey «أونو» button looks disabled → same style as the red one.
D7. Buttons: a darker 4–6px bottom lip (3D) on main buttons («رجوع», «ابني», «أشك»), enough padding.
D8. Event page: shorter footer line; album intro paragraph shorter; «وجوه وتعابير» set picture too plain.
D9. Numbers: one style of digits everywhere (Latin 0-9 with separators), not mixed.
(Skipped for now: a whole new colour system / one font — big redesign, ask Kazim.)
D10. GO Erbil island (isl5): only 4 pads → the 5th landmark (center path spot) overlaps the front one (seen in Kazim's screenshot: دولاب الهوا over القرية الجبلية). Move spot 4/5 apart (e.g. put the 5th between the left pad and the front pad), or use a new 5-pad Erbil picture if Kazim sends one.
D11. Gemini mockups saved in pending branch _pending/design2/: buttons.jpg (glossy 3D buttons: red/yellow/green/blue/purple — rebuild in CSS for all main buttons), dabbla.jpg (temple floor bg, stone top bar «المرحلة 60», hearts/coins pills, «90 كرة باقي» plate), zalabia.jpg (bakery bg, goal panel: piece icon 0/13 + round «22 حركة» badge + star progress bar, board frame), uno.jpg (clean big numbers, calm table, both «أونو» buttons red), tasks.jpg (dark navy card with marquee-light gold frame, «مهمات اليوم» title, rows with icon + green bar + green «احصل», gold bonus row, big red «رجوع»), mafia.jpg (player grid cards, tap → «اتهام / تصويت» popup, log as purple bars, chat bubbles, one «خلص النقاش» button). Build page done in 9.4.16 (build_baghdad.jpg); waiting for 6 city scene pictures from Gemini (empty pads).
D12. Backgrounds received (ALL in now: mafia_bg.jpg, dabbla_bg.jpg = no track, zalabia_bg.jpg = bakery with gold ornament frame): _pending/design2/mafia_bg.jpg (room with lanterns, rugs — good), dabbla_bg_track.jpg (temple floor BUT with one fixed spiral track drawn in — our levels have many different paths, so asked Kazim for a version with no track). Zalabia background still to come. Daily tasks design = tasks.jpg (don't forget).

## الطاولي: مستوى «خبير» (طلب 2026-12-19)
- يضاف مستوى رابع «خبير» بالطاولي (السهل/العادي/الصعب يبقون مثل ما هم).
- لكل نقلة مسموحة: يجرّب كل الـ21 زار اللي ممكن تطلع للخصم، ولكل زار يختار أحسن رد للخصم (حسب evalFor)، ويحسب المعدل (معدل الزارات الـ36 = تفكير دورين).
- يختار النقلة اللي معدلها أحسن له. يقلّل المرشحين أولاً (أحسن 8 بالتقييم البسيط) حتى ما يطول التفكير، ويصير بحدود ثانية أو ثانيتين.
- يتصلح وزن القطعة الوحيدة والبيوت بالخبير.
- اختبار: خبير ضد صعب لمدة 200 لعبة لازم يفوز بوضوح.

## حمودي: الأماكن العالية ما توصل (2026-12-19)
- السبب: أقصى قفزة ≈ 240px واقف / 272px راكض (3–3.4 مربع، RK_T=80، vy -1180، gravity 2900). أغلب المنصات بالصف 7 = 4 مربعات فوق الأرض (صف 11)، والصف 3 = 8 مربعات.
- فحص (t/rkh.js): كل المراحل عدا 1 بيها منصات ما توصل؛ 21,24,25,30,31,32 أكثر من 130 مكان، وعملات كثيرة ما تنلزم.
- الحل المقترح (ينتظر اختيار كاظم): قفزة أعلى ~4.5 مربع (vy ≈ -1450) + ضغط أطول = أعلى، وفحص كل منصة لازم توصل (درجات/بلوكات بين الأرض والصف 3).
