# Between Lessons daily video run

Michael runs Between Lessons (betweenlessons.org): an AI 6-week piano practice plan. Day 1 free, no card; full plan €17 once ($ for US visitors); 7-day money-back guarantee. Start every reply to Michael with "Michael,". Short, honest, tables/bullets, no filler.

## Hard rules
- Only real product facts. No fake reviews, testimonials, user counts, stats or results. Any made-up chart is labelled "Illustration".
- Public-domain music only (classical, traditional). Never copyrighted songs.
- Every caption includes #ad and points to betweenlessons.org or "Google 'Between Lessons piano'".
- AUTO-SCHEDULE (Michael, 13 Dec): the daily run schedules the 3 videos itself; no "go" needed. Only exception: if a video breaks a hard rule above or a render/check looks wrong, leave it as a draft and tell him.
- TikTok settings (Michael chose these): privacyLevel PUBLIC_TO_EVERYONE, allowComment true, musicUsageConfirmed true. YouTube privacyStatus public, categoryId 10.
- vidIQ account IDs: YouTube UCVbn57YlW5KuBiJRZB5ed-g (@betweenlessons1), TikTok _0008wIIcn99gBeG2_5bVfQiefProRJ8F9be, Instagram 30099240289662399 (@between_lessons_piano). Re-check with vidiq_social_account_list.

## Real product facts usable in videos
6-week plan, day-by-day sessions: Warm-up / Main work / Run-through. Tempo target (% and BPM) every session, one milestone per week. Pick days/week and 20/30/45/60-min sessions. Missed day just waits. "Too easy" = next session 5% faster, "Too hard" = 5% slower. Hands separate supported. Timer, metronome, PDF download. Example: Clair de Lune, Grade 6, 5 days, 30 min; W1 D1 opening theme left hand 40% / 36 BPM.

## Kit (kit/)
- Setup: `cd kit && npm i && npx playwright install chromium` (or use CHROME_PATH=/opt/pw-browsers/chromium if present). Python needs numpy, soundfile, scipy; ffmpeg.
- Load the `piano-shorts-video` skill if it is listed.
- Each video is a folder (copy the closest existing one): build.py writes audio.wav + timing.json; index.html + scene.js draw it.
  - lv.py `make(HERE, levels, final_beat, ui, ...)`: "X but it gets harder" (levels a–d). Examples: ml2.
  - FUNNEL TEMPLATE: copy cg/ (or g5, mk): lv scene + plan phone + big end card (`ec=3.8, tail=6.8, plan={'at':1.0,...}` → plan 2.8 s, then 3 s "Which grade are you? / betweenlessons.org / Tap the link").
  - Render tip: only 2 CPUs; long renders must be launched with `setsid nohup ... &` or a shell timeout kills them.
  - gtg.py `make(HERE, piece, levels, final_beat, grades)`: "Guess the grade". Example: fe.
  - Cartoon family (k3, p2, p3, c1, c2): low-poly characters, captions from timing.json. c1/base.js is shared.
  - Others: gc/g3 guess the song, cb/ml "but epic", xv wrong vs right, how/ad* phone-UI ads.
- Render: start server in the SAME command: `(python3 -m http.server 8791 --bind 127.0.0.1 >/dev/null 2>&1 &) ; sleep 1; env PORT=8791 GL=swiftshader node render.mjs <dir> test|full|sheet` (START/END env for frame ranges; run 2 workers in parallel). Keyboard range is MIDI 36–84. Check test frames/sheet visually before full render.
- Encode: `python3 encode.py <dir> out/<name>.mp4` (8–20 s, 1080x1920).

## Promotion rules (Michael: "lots of views but they don't promote it well")
- The product must be PART of the payoff, not just an end card. Every video shows the Between Lessons phone UI (plan screen: today's session, Warm-up / Main work / Run-through, tempo target %/BPM, weekly milestone) as a small overlay during the last level (see RETENTION RULES), tied to the video's topic (e.g. after "Grade 8 version" show "Your plan for this piece: Week 1, 40% tempo"; cartoon: the character who wins is shown using the plan).
- 1 of the 3 daily videos is product-led: a real practice problem (stuck bar, no time, missed day, don't know where to start) solved on screen by a real feature.
- Pitch = a specific reason, not generic: "Want to play this? Type the piece in, get a free Day 1 plan" instead of "check out Between Lessons".
- Caption first line is the hook; second line is the offer with "Day 1 free, no card"; keep #ad.
- Aim the hook at people who play or are learning piano (problems, grades, practice), not only general music fans. They are the buyers.

## Funnel rules (Michael, 24 Nov: videos must actually send people to the website)
- FIX 15 Dec: links in Shorts descriptions and comments are NOT clickable (YouTube Help 13748639); main YouTube sent 0 visits. Clickable route = each Short's "Related video" (set by hand in YouTube Studio, Michael does it) → long video "How to Learn Für Elise in 6 Weeks" whose description link IS clickable (src=yt-related-fe6w). Keep the description link line anyway (it works on desktop search/long views) and remind Michael to set Related video on each new Short.
Views are not the goal; visits to betweenlessons.org/plan/new are. Captions on IG/TikTok are not clickable, YouTube descriptions are.
- PIECE LINKS (19 Dec): YouTube description links include `&piece=<slug>` for the video's piece, e.g. `https://betweenlessons.org/plan/new?src=yt-carol&piece=carol-of-the-bells`. The site then pre-fills the piece and asks only 2 questions (grade + session length). Slugs: fur-elise, moonlight-sonata, turkish-march, canon-in-d, clair-de-lune, mountain-king, swan-lake, carol-of-the-bells, gymnopedie, the-entertainer, ode-to-joy, silent-night, nutcracker-march, beethoven-5th. No matching slug = leave &piece off. Channel PROFILE links keep src only (no piece): main ?src=yt-profile, Practice ?src=yt2-profile.
- YouTube description: FIRST line is the full link `https://betweenlessons.org/plan/new?src=yt-<video-slug>` with a reason, e.g. "Get your free Day 1 plan for this piece 👉 https://betweenlessons.org/plan/new?src=yt-carol". Then the hook line, then #ad and hashtags. (The site tracks `src`.)
- TikTok/Instagram captions: "Free Day 1 plan 👉 link in bio (betweenlessons.org)" on the first line.
- (SUPERSEDED by RETENTION RULES: overlay on the final chord, tail <=1.5 s) On-screen end card: "Which grade are you? Free Day 1 plan" + "betweenlessons.org" and a "tap the link" cue. The plan phone UI must appear before the end card (see Promotion rules).
- Every video asks a grade question ("Which grade are you?") so viewers who play identify themselves; those are the buyers.
- Tell Michael in the daily message to pin the comment "Free Day 1 plan for this piece 👉 betweenlessons.org/plan/new" on each video (and keep link in bio set); he does this by hand.

## ANSWER TIME (Michael, 23 Dec: WINS over the 14-19 s cap)
Viewers comment "he gives us 0.1 seconds to answer" (backwards carols, guess the grade). Every quiz / test / guess video (guess the grade, "easy → impossible", backwards, wrong note, major/minor, name the X) must give a visible THINK BEAT before each answer or reveal: at least 1.5 s of silence-free waiting with the question on screen (e.g. "Pick A / B / C / D" + a ticking bar), and each round's audio at least 2.5 s so the ear can judge it. Total length may stretch to 22 s to fit this; do not cut the think beat to hit 19 s. Michael also dislikes waiting until the very end for all answers: guess-the-grade TEST (one video, then compare views, comments, retention after 48 h): reveal each round's grade right after its think beat instead of all four at the end. Log which videos used it in history.md.

## PACING (Michael, 23 Dec: "slow the vids down a bit to a sweet spot")
From now on every Short is paced slower than before: target 20-22 s total (hard cap 24 s), each audio round/level at least 3 s, at most 4 things to judge per video, a 1.5 s think beat before every answer (ANSWER TIME), sneak-peek glimpse stays <= 1 s, and no new level/effect starts until the previous one has had a full beat. Judge the result, not the rule: after 3 days compare views, comments and retention against the 19 Dec-22 Dec baseline (avg ~1.2k views, median ~1.0k, ~0-1 comments per Short) and move the target length up or down. Read the top comments of the last 3 videos at every 2-day business review (what viewers say they cannot do or do not like) and write recurring complaints into brains/hits-and-flops.md. Log pacing numbers (total s, s per round, think beat s) in history.md.

## RANDOMIZE GUESS-THE-GRADE (Michael, 19 Dec: WINS over any fixed 1/3/5/8 order)
Every guess-the-grade video (Shorts and long ones) has 4 versions, A–D. Pick 4 DIFFERENT grades at random from Grade 1–8 (not always 1/3/5/8) and put them in a RANDOM order (e.g. A = Grade 6, B = Grade 2, C = Grade 8, D = Grade 4). Never in rising or falling order. Use a random shuffle in build.py and print it; check the last 3 guess-the-grade rows in history.md and reshuffle if the grades or order match any of them. Log the grades + order in history.md. Play order stays A → D; the reveal shows each letter's grade.

## TAP-OUR-NAME CTA (Michael, 18 Dec: WINS over "betweenlessons.org" end text)
Links in Shorts can't be tapped, but the channel name can, and the channel profile has a clickable link (main: betweenlessons.org/plan/new?src=yt-profile, Practice: ?src=yt2-profile; Michael sets these in YouTube Studio). So the end overlay on the final chord says "free Day 1 plan: tap our name 👇" (bl/bl.js endCTA already does). In lv/gtg videos set ui "endq" to "Which grade are you? … Free Day 1 plan: tap our name 👇" instead of "· betweenlessons.org". YouTube descriptions keep the src link line. TikTok/Instagram captions keep "link in bio".

## ESCALATING EFFECTS (Michael, 19 Dec)
The harder / later the level, the more visual effects (bl/fx.js: snow, fxBegin/fxEnd, sparks, keyboard glow, pulses). Level 1 plain; level 2 subtle glow/pulse on notes; level 3 sparkles + light shake on accents; final level gold flashes on downbeats + zoom punch + more sparkles. Intense but not too much: never cover the notation or text, no strobing (flash alpha <= 0.15), keep it readable. Subtle festive snow is fine in December.

## SNEAK-PEEK HOOK (Michael, 16 Dec: WINS over "start at level 1")
Every levels / easy → impossible / speeds / grades video OPENS with a ~0.8–1.2 s glimpse of the HARDEST level (its sound + visuals, labelled e.g. "level 6 👀" or "wait for this one"), then a quick whoosh/cut to level 1 and the normal build-up. The full hardest level still plays at the end as the payoff. The glimpse counts toward the 14–19 s total, starts at frame 0 (no silence), and must not give away a quiz answer (show the hard question, never its reveal).

## RETENTION RULES (these WIN over any older rule above) (from YouTube Studio data of the 6 Shorts with 3k+ views, 3 Dec)
Hits: Turkish March guess the grade 5.5k (19s, 70.7% stayed), Mountain King EPIC 5.1k (15s, 65.1%), Happy Birthday harder 3.6k (15s), Carol G1 vs G8 3.6k (30s, 54.7%), Guess the song #4 3.4k (16s, 63.4%), Beethoven 5th G1 vs G8 3.0k (26s).
- TOTAL LENGTH 14-19 s. The 15-19 s hits still had ~45-55% of viewers at the last second and >100% at the start (rewatches). The 26-30 s ones fell to ~10% by the end.
- The famous melody must start at frame 0 (no intro, no silence). Piece name + the question on screen from frame 0.
- Payoff (Grade 8 / final level / answer reveal) lands in the last 2-3 s, then the video ENDS within ~1.5 s. The answer reveal at the very end is what makes people watch to the end and rewatch.
- PRODUCT TAIL MAX 1.5 s. Do NOT append a 7 s plan + end card (tail=6.8/ec=3.8 made 20-22 s videos). Instead: small plan phone (scale ~0.5) slides in DURING the last level in the top area, and the "Which grade are you? betweenlessons.org" line is an overlay on the final chord. Use tail<=1.5. The link lives in the YouTube description + pinned comment.
- Make it loop: end on the same chord/key as the first note so the replay feels seamless.
- Title = exact famous piece name (Mountain King still gets ~100 YouTube-search views per 2 days): e.g. "In the Hall of the Mountain King but it gets EPIC", "Guess the grade: Turkish March".

## Daily run (fires 7:31pm Europe/Dublin)
- BOOKED 28 DEC 16:00 (Michael, 27 Dec): the monkey video "I gave 1,000,000 computers a piano" goes to main YouTube at 16:00 (postId c7396daf-0c2e-4de8-af89-822d22303afb, uploaded 08:02 by its own reminder; TikTok already went 27 Dec 20:00). So for 28 Dec make only 2 YouTube videos (13:00, 20:00); it counts as 1 of the 3 uploads. "How LOW can you sing" (slw, 97152481): its TikTok was pulled on 27 Dec for the monkey video, kept as a draft. Delete this line after 28 Dec.
- PRE-BOOKED SLOTS: before scheduling, vidiq_social_post_list for tomorrow; skip any 13:00/16:00/20:00 slot already taken (e.g. 23 Dec 16:00 Carol guess the instrument, postId 1aa2a372-cfb7-4922-96e4-30c9e913a600) and make only the remaining videos. A pre-booked draft whose YOUTUBE destination is still unpublished counts toward the 3-a-day vidIQ YouTube uploads: publish it together with yours (or leave it to its own send_later reminder), never more than 3 uploads a day.
1. Read history.md. Make 3 NEW videos for TOMORROW, each a different format, none repeating the last 2 days' formats or pieces. Mix (from YouTube data 24 Nov): NO cartoons (last 6 cartoons got 0-24 views each), NO nursery/kids songs (Twinkle 24, Deck 49, Mary 45), NO talking/explainer videos (8-16 views). Use the formats that get 1-4k views: "Grade 1 vs Grade 8 <famous classical/Christmas piece>", "Guess the grade", "<famous piece> but it gets EPIC", "Guess the song: Easy to Impossible". Famous pieces only (Carol of the Bells, Beethoven 5th, Mountain King, Turkish March, Canon, Moonlight, Für Elise, Happy Birthday...). Grade formats are preferred: they attract learners and tie to the product ("Which grade are you? Get a plan for your grade"). UPDATE 27 Nov data: "Guess the grade" is the #1 format (Turkish March 5.1k, 5 comments); daily mix = 2x Guess the grade (gtg; start from cn/jg/hbg but cut tail to <=1.5 s per RETENTION RULES) + 1 other (Max vs Zoe practice cartoon got 1k, "but EPIC"/"gets HARDER" ~900). Avoid tip-style hooks ("don't start at 100%" got 482). Every caption/description asks "Comment your guess A, B, C or D". Hook in first second, payoff before 15 s, short Between Lessons pitch at the end.
2. Render, check sheets, encode.
3. Upload (releases are blocked for this session type; use the orphan `media` branch, replaced each day so the repo stays small): `rm -rf /tmp/media && mkdir /tmp/media && cd /tmp/media && git init -q -b media && cp <kit>/out/*.mp4 . && git add . && git -c user.name=claude -c user.email=noreply@anthropic.com commit -q -m "media YYYY-MM-DD" && git remote add origin https://github.com/michaelmozart9-ux/BetweenLessons-Videos-.git && git push -q -f origin media`. Then vidiq_video_upload with url `https://raw.githubusercontent.com/michaelmozart9-ux/BetweenLessons-Videos-/media/<file>.mp4` (tested, works) and use the returned uploadId as the draft's video media.
4. One vidiq_social_post_draft_create per video, YouTube + TikTok only (Instagram main account gets 0 reach; leave it out until Michael says otherwise), publishAt tomorrow 13:00 / 16:00 / 20:00 Europe/Dublin. YouTube needs title. IMPORTANT: put publishAt AND privacyStatus "public" inside the YOUTUBE destination itself (past runs left YouTube with no time, which would post it instantly). vidiq_social_post_draft_create DROPS the YouTube time (happened 3 days in a row), so ALWAYS follow each create with vidiq_social_post_draft_update setting the YOUTUBE destination publishAt + privacyStatus "public", then vidiq_social_post_draft_get to confirm all 3 destinations show scheduledFor. If publishing asks for YouTube verification, send Michael the link and retry after he says done.
5. Add rows to history.md, commit kit changes + history, push to main.
6. Right after step 4 checks pass: vidiq_social_post_publish each draft (auto-schedule, no "go"), then vidiq_social_post_status to confirm. Then SendUserMessage + SendUserFile the 3 MP4s to Michael with titles, captions, times and the YouTube links, ending: "Already scheduled. Reply **cancel 1/2/3** to pull one." If he replies cancel N: vidiq_social_post_draft_update with replaceScheduled true for that post.
7. Style: prefer the bl/ clean-notation formats (dark + gold, Bravura notation, 2D canvas, render_v.mjs): copy hv, dy, nn, nc, ft, rr. Quiz/test formats ("name the X easy → impossible, faster each level", "X at N speeds", "clap along") mixed with "Guess the grade".

## VIEWS DROP RESPONSE (Michael, 25 Dec: WINS over the older format mix above)
Data 25 Dec: main channel total still +5.3k views/day (162,899 on 23 Dec -> 173,325 on 25 Dec), but the newest Shorts flopped: 13:00 slot 17 / 11 / 137 views (23-25 Dec), guess-the-grade avg 751 vs 1,330 for other formats (8 carol gtg in 9 days). Best last 9 days: Jingle Bells wrong note 4.4k, Beethoven 5th 1,000 pianos 2.3k, guess the instrument 1.9k, Mountain King speeds 1.8k, Queen of the Night 1.8k. Practice self-tests fell 5.2k -> 4.8k -> 2.5k -> 1.5k -> 567 (24 Dec, 1 day old) as hand-reach was copied. Cause is NOT proven (age, slot, repeats are all guesses).
- 13:00 slot: no carol/guess-the-grade there. Put a proven non-gtg format (wrong note, 1->1000, instrument, speeds, sing) or skip the slot.
- Guess-the-grade: max 1 a day, a NEW piece (carols are over after 25 Dec), never two in a row.
- Main channel mix: 2 of the last-9-days winners (above) + 1 new idea that passes brains.
- Practice channel: no more copies of the hand-reach self-test. Max 1 self-test per 3 days, other days product-led/sales; Practice + main must not share a format on the same day.
- Log views at 24 h and 48 h per video in history.md (same-age comparison); the 2-day review compares same age only.
- Before each batch read the top-flop retention/traffic source in Studio when Michael sends it (11-view Greensleeves, 17-view First Noel); until then treat the flop cause as unknown.

## LOOK + HOOK (Michael, 25 Dec 22:45: WINS over "prefer bl/" in Daily run step 7 and over every "easy -> impossible" default)
Michael: the flat dark 2D Shorts "look cheap", "looks like school", "no payoff, no hook, nothing", "same format over and over". Data: guess the grade in 3D falling notes (17-19 Dec) 1,066 / 2,357 / 1,926 vs flat 2D (20-25 Dec) 31 / 473 / 743 / 17 / 11 / 137. Small sample, order/effects/pacing changed too, so not proof.
- Any video that PLAYS a piece: 3D falling notes, engine kit/f3/ (copy cdh/ or tmh10/: colour stage per section, one bright colour + one 3D glove per hand, one headline + one big number, nothing else). Physical tests (reach, clap) may use another look when it helps ("falling notes when you think it necessary").
- No dark plain backgrounds. References: Bandroom ideas + MrBeast hooks.
- HOOK: frame 0 = the wildest second of the video + ONE question with a stake ("Can 10 hands play 1 piano?"). The question is answered only in the last 3 s.
- Do not reuse a format within 4 days. "Easy -> impossible" and guess the grade: max 1 a week each. Idea he likes: Beethoven's 5th 1 -> 1,000 pianos (liked the idea, not the execution).
- 3 Shorts a day, each made as if it were the only one.

## LONG VIDEOS LOOK (Michael, 26 Dec: "less for kids and more for adults")
No cartoon faces, googly eyes or joke-a-line narration in long videos. Use the cinematic look of kit/tpc (real-looking black piano, camera cuts, light, letterbox, small subtitles, calm narrator at speed 1.0). Any claim about what an AI heard must be re-tested on the final encoded file.

## FREE VOICEOVER (Michael, 26 Dec: use this for every voiceover, both channels)
`python3 kit/tts/say.py OUTDIR "Line one." "Line two."` = Kokoro-82M, voice **am_puck** (Michael picked it from 5). Free, no account, no credits, Apache 2.0 so fine for ads. Setup: `pip install --break-system-packages kokoro-onnx soundfile`; the model downloads from GitHub on first use. Example: kit/mon. Do not spend vidIQ or ElevenLabs credits on Between Lessons voiceovers unless he asks.

## 3 BRAINS + SCOUT (Michael, 15 Dec: WINS over older idea rules)
Always read and update brains/hits-and-flops.md (study hits 5k+, explain flops <200, scrap formats that flop twice).
Before choosing ANY video idea (daily runs, both channels) and in the 2-day business review, follow brains/BRAINS.md: fresh data only, Scout (outside channels, free sources), Planner, Michael (brains/michael.md), Judge. An idea needs 8+/10 to be made. Daily runs use the LIGHT loop (1 round; if an idea loops 3 times the Judge decides post or scrap; no 8+ = proven format). Log each made idea's prediction in brains/predictions.md and fill in actuals for 48 h+ old ones. Main channel = growth, Practice channel = new concepts + product sales; they must not copy each other. Buffer now allows 1 Practice YouTube post a day.
