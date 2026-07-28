---
name: pawtopia-video-produce
description: "Produce 'cartoon for dogs' footage — Pixar-style 3D animated scenes of consistent dog characters (Golden Retriever + German Shepherd leads) for calming/entertainment videos aimed at dogs. Covers character bible, art style, color palettes, scene library, and the exact prompt + Gommo(79AI) image-gen workflow. Trigger when the user asks for pawtopia footage, dog cartoon scenes, or to continue this two-dog series."
version: 2.0.0
license: MIT
metadata:
  hermes:
    tags: [image-gen, video-gen, cartoon, dogs, pixar, gommo, 79ai, veo, mcp, video-production, character-consistency, circuit-breaker]
    origin: "Distilled from a Cremi AI production thread (2 real dogs -> Pixar cartoon series)"
---

# Pawtopia Video Produce

Produce **"cartoon for dogs"** footage: short, looping-friendly Pixar-style 3D animated
scenes starring a consistent cast of dog characters, designed as visual content that dogs
(and their owners) enjoy watching — chases, cozy TV nights, window-watching wildlife, owners
coming/going. This skill captures the character bible, art direction, color language, scene
library, and the concrete image-generation workflow (Gommo / 79AI MCP) needed to keep a series
visually consistent across many shots.

## When to use

- User asks to create/continue **pawtopia**, "cartoon for dogs", or the "2 dogs" series.
- User wants Pixar-style 3D dog scenes with consistent characters across multiple shots.
- User references chase/TV/window/owner-leaving scenes with these dogs.

## 1. Character Bible (KEEP CONSISTENT across every shot)

The series has **two lead dogs** (always present unless the user narrows the cast) plus a
recurring supporting pack. Consistency of breed + collar color is what makes the series read
as the "same dogs" — never drift on these.

### Leads (protagonists)
| Character | Breed | Coat | Collar | Notes |
|-----------|-------|------|--------|-------|
| **Goldie** | Golden Retriever (young) | solid light golden / cream, slightly wavy fluffy | **red collar** | floppy rounded ears, dark friendly eyes, black nose, warm smiley |
| **Shep** | German Shepherd (young) | classic black-and-tan saddle; tan face/legs, black saddle | **blue collar** | large upright pointed ears, long snout, dark expressive eyes |

> When the user says "chỉ 2 chú chó nhân vật chính" / "only the 2 main dogs," use **Goldie
> (Golden) + Shep (German Shepherd) only** and drop the supporting pack.

### Supporting pack (recurring, use when scene calls for more dogs)
- **Corgi** — orange & white, short legs, big pointed ears, "béo cute" (chubby-cute). Excited grin.
- **Pug** — fawn body, black facial mask, **purple collar** (sometimes red). Wide-eyed, "béo cute."
- **Husky puppy** — for outdoor/chase scenes.
- Background sleepers for cozy scenes: **Beagle** (in a dog bed), **Bulldog** (on couch).

### Recurring non-dog elements
- **The Squirrel** ("chú sóc con") — small, fluffy curled tail, **panicked / hốt hoảng** face,
  often clutching its head. The chase target / comic relief. Frequently paired with a
  **green tennis ball** (banh tennis xanh lá) — keep the ball **small**, not oversized.
- **Birds** — red cardinal, blue jay, small blue/red birds (window-world scenes).
- **The Owner(s)** — young adult men & women (**never elderly** per user), seen leaving/closing
  the door while the dogs watch.

## 2. Art Style (non-negotiable)

- **Pixar-style 3D cartoon animation.** NOT photorealistic. If output drifts realistic,
  explicitly correct: *"style pixar cartoon 3d, not realistic."* (This was corrected repeatedly
  in the source thread.)
- Polished 3D CGI (Pixar/DreamWorks feel): smooth stylized fur, exaggerated expressive faces,
  big eyes, cinematic soft lighting, gentle depth of field on the leads.
- Expressions are **exaggerated & comedic** — when asked for more energy, push "mặt ngáo hơn"
  (goofier/derpier faces), "siêu đáng yêu" (super cute), or "siêu hỗn loạn, siêu hài"
  (chaotic & funny).
- **Aspect ratio: 16:9** (landscape, thumbnail-friendly). Resolution 2k default.
- **No text / no watermark on the image** ("không có chữ trên thumbnail").

## 3. Color Language (per scene mood)

- **Outdoor / chase (beach, park):** warm golden sand + cool blue-green ocean/sky; rich
  browns/blacks/creams on animals; pops of red (pug/collar) & blue (shepherd collar). Bright,
  energetic, joyful, sunny golden-hour light.
- **Cozy indoor / TV night:** warm oranges/tans/creams (lamp glow) vs cool blue/purple TV-glow
  and shadows; nighttime, heart-warming, comforting.
- **Window-world (wildlife outside):** warm golden interior vs fresh saturated greens outside;
  cheerful pops of red (cardinal), blue (jay), purple/yellow flowers; soft sun-drenched
  storybook light; mood = curious + wistful longing.
- **Owner-leaving:** softer, slightly melancholic; optional late-afternoon / chiều tà light for
  emotional beats.

## 4. Scene Library (proven shots — reuse & remix)

1. **Beach chase** — Goldie + Shep + Corgi + Pug (+ Husky pup) chase the panicked Squirrel who
   clutches a small green tennis ball; kicked-up sand & water splashes convey speed. Palm trees,
   waves. Faces goofy/derpy. **One single frame — never a collage.**
2. **Ball balance** — chubby-cute Corgi & Pug + Squirrel balancing on a (small) ball, pack
   converging, focal point = the Squirrel.
3. **Cozy TV night** — 4 dogs on a paw-print couch/loveseat watching a wall TV (TV shows dogs
   playing in a park); other dogs sleeping (Beagle in bed, Bulldog on couch); bookshelves, lamps,
   toys, tennis ball. Low front angle "from the TV's POV." Warm+cool cozy palette.
   Variants: dogs sitting **on the floor** (no sofa); **back-of-the-dogs** rear angle; 5 different
   houses (Japanese home, villa, game room, small apartment, Christmas house); night/rain/winter.
4. **Owner leaving** — replace the TV with a scene of the owner walking out the door while the
   dogs watch from behind; variants: owner closing the door (back turned), 3 different owners +
   3 different homes, young men & women only (no elderly).
5. **Window world** — the 2 leads (Goldie + Shep) seen **from behind**, sitting looking out a
   paned window at a world of squirrels & birds; over-the-shoulder framing, window grid as border.
   Variants: city version (squirrels/birds in the city — square, outdoor café, train station);
   pull the camera back a little so it's not too far; keep it Pixar 3D and reasonably close.

## 5. Prompt Template

Build each prompt from: **[cast] + [action] + [setting] + [camera] + [style/quality] + [negatives]**.

```
A Pixar-style 3D cartoon scene: <CAST with exact breeds & collar colors>, <ACTION/EMOTION>,
<SETTING & props>, <CAMERA ANGLE>, cinematic soft lighting, expressive exaggerated faces,
highly detailed stylized fur, warm inviting color palette, 16:9. No text, no watermark,
single frame (not a collage).
```

Worked example (window-world, city):
```
A Pixar-style 3D cartoon scene: a Golden Retriever with a red collar and a German Shepherd
with a blue collar, seen from behind sitting side by side looking out a paned window,
outside is a lively CITY full of playful squirrels and colorful birds (red cardinal, blue jay)
around a plaza and outdoor café, over-the-shoulder rear framing with the window grid as a border,
warm cozy interior light vs fresh saturated city greens, cinematic soft lighting, expressive
faces, highly detailed stylized fur, 16:9. No text, no watermark, single frame not a collage.
```

## 6. Generation Workflow (Gommo / 79AI MCP)

Preferred models for this series (image, status ON): **Seedream 5** (`seedream_5_0`, mode `vip`,
2k/4k, often free), **Nano Banana 2** (`google_image_gen_banana_2`), or **GPT Image 2**
(`imagegen_2_0`) for tight prompt-adherence. Use `ratio` 16:9 (Seedream token is `16_9`).

### If the `gommo.*` tools are loaded in the session
1. `gommo.models_list` (type=image) → confirm model status + valid `ratio`/`resolution`/`mode`.
2. **Confirm ratio/resolution/mode with the user** — the schema forbids auto-picking these unless
   the model has exactly one option (e.g. Seedream mode is always `vip`).
3. `gommo.image_create` with `{model, prompt, ratio, resolution, mode, num_outputs}`.
4. Poll `gommo.task_stream` (type=image, `id_base` from `imageInfo.id_base`) until `status:SUCCESS`.
5. Download `imageInfo.url` and deliver via `MEDIA:<path>`.

### If `gommo.*` tools are NOT loaded (added after session start)
MCP tools only load at session start. Two options:
- **Clean:** user opens a **New Chat** (desktop) so the enabled MCP server loads, then call tools directly.
- **Ad-hoc HTTP (no reload):** talk to the MCP endpoint directly with JSON-RPC over streamable-HTTP.
  Read URL + `Authorization` from `mcp.79ai` in `hermes config path`'s config.yaml. **Cloudflare
  (error 1010 browser_signature_banned) blocks the default urllib User-Agent** — set
  `User-Agent: node` (or a browser UA) on every request. Handshake: `initialize` →
  `notifications/initialized` → `tools/call`. Accept header must include
  `application/json, text/event-stream`; parse SSE `data:` lines for the result. See
  `scripts/gommo_mcp.py` in this skill for a ready client.

## 7. Pitfalls (learned the hard way in the source thread)

- **Collage bug:** models love to return one image containing 5–6 mini-angles. The user wants
  **1 image = 1 single frame**. Always add "single frame, not a collage / one camera angle only."
  If N distinct shots are requested, **generate N separate tasks**, not one grid.
- **Realism drift:** re-assert "Pixar cartoon 3D, not realistic" whenever fur/faces get photoreal.
- **Ball too big:** keep the tennis ball **small**; oversized props were repeatedly rejected.
- **Keep collars fixed:** Golden=red, Shepherd=blue. Drifting collar colors breaks continuity.
- **No elderly owners**, young men & women only, for owner-leaving scenes.
- **Confirm config before spending credits** — never invent ratio/mode/resolution for Gommo.
- **Big PDFs/exports:** if the thread is exported as PDF, extract text with `pymupdf`
  (`page.get_text`) and pull key images by `xref` (`fitz.Pixmap(doc, xref)`, then `.shrink(2)`);
  do NOT read the raw PDF bytes — they're mostly embedded JPEG data.

## 8. Video Pipeline (image-to-video, VEO 3.1 via Gommo)

### ⭐ Cross-scene character SCALE consistency (tested — fixes "dogs look different sizes each scene")
Separately-generated keyframes drift in character scale/framing scene-to-scene (Goldie fills 40% of
one frame, 20% of the next), so a multi-scene cut looks like different-sized dogs. FIX (validated
4/5): make ONE **Character Reference Sheet** first — both leads, FULL BODY, correct relative size,
neutral background, eye-level — then generate every scene keyframe with **Nano Banana Pro
(`google_image_gen_banana_pro`)** passing that sheet as `subjects:[{url}]`. This anchors breed,
proportions, collar colors AND relative scale across all scenes.
- **CRITICAL:** Nano Banana models REQUIRE a `mode` (`vip`/`vip2`/`vip3`/`standard`/`relaxed`) — omitting
  it returns HTTP 500 "Thiếu tùy chọn bắt buộc mode". (Seedream's only mode is `vip`.) Pass `mode:"vip"`.
- Schema fields: `subjects:[{url}]` (character anchor — best for scale/identity), `references:[{url}]`
  (style/composition), `images:[{url}]` (edit/start frame). Use `subjects` for the reference sheet.
- Reinforce with framing words in every scene prompt: "full body, eye-level, dogs at consistent scale".
- **Ready-to-run:** `scripts/scene_keyframes_with_ref.py` implements this whole flow — builds the
  reference sheet, then generates each scene keyframe with `subjects=[ref]` + `mode:vip` + scale-lock
  and the retry/fallback ladder (bananapro+subjects → bananapro no-subjects → Seedream 5). Import
  `build_reference_sheet()` / `gen_scene()` or run it directly.
- Weak spot: very busy backgrounds (dense jungle) still compress the size gap slightly — acceptable,
  not perfect. Keep the human gate on cross-scene scale.
- **Confirmed at 15-scene scale (tested):** subject-reference genuinely locks scale; TEXT-ONLY
  character description does NOT — the same batch drifted to 2.5/5 on the scenes that fell back to
  no-subjects (Golden shrank to puppy proportions), then recovered to 4/5 after re-gen WITH the
  subject sheet + an explicit scale-lock line: `"the golden retriever is a FULL-GROWN ADULT the same
  size as the reference, NOT a puppy, normal tail; two similar adult-size dogs (shepherd slightly
  taller)."` Always include that adult/scale-lock sentence — the model puppy-fies the smaller/rounder
  breed otherwise, especially in WIDE two-shots (P08/P10-type framings are the worst offenders).
- **Nano Banana subject-anchoring quota is flaky:** it intermittently returns "Hiện gói dịch vụ
  không khả dụng tại thời điểm này" (service package unavailable) — the SAME call succeeds moments
  later. Treat it as transient: retry 2-3× with a 20s wait before falling back. Fallback ladder for
  images: bananapro+subjects → (retry) → bananapro no-subjects → Seedream 5 (`mode:vip`). Note which
  scenes used the weaker fallback — they're the ones most likely to need a scale re-gen.



Turn approved keyframes into 8s clips, then stitch into footage.

### Model & config (VEO 3.1)
- `gommo.video_create` · model `veo_3_1` · ratio `16:9` · resolution `1080p` · duration `8` · mode `fast`
  → **mode `fast` + 1080p = price 0** (billed against monthly plan quota, not per-clip credit).
- Image-to-video: pass the approved keyframe as `images:[{url: <cdn png url>}]` (start frame).
- Result URL is in **`videoInfo.download_url`** (NOT `url`, which stays null). Success token:
  `MEDIA_GENERATION_STATUS_SUCCESSFUL`. Download immediately (CDN ~7 days) with `curl -A node`.
- Account plan "Starter (Video)": 1500 img + 1500 vid / month via quota; concurrent 12.

### ⚠️ CRITICAL video prompt rule — character count (learned S35)
When generating video FROM an image, VEO invents/removes dogs. Always embed a count directive:
- **1-dog scene:** `"keep EXACTLY ONE dog in frame the whole time, do NOT add a second dog"`.
  (Without this, VEO hallucinates a wrong-breed/wrong-collar 2nd dog.)
- **2-dog scene:** `"keep BOTH dogs (golden retriever RED collar + german shepherd BLUE collar)
  fully visible and on-model from first to last frame, do not remove/add a dog, no collar swap"`.
- Always add anti-morph: `"no morphing, no flickering, no distortion, no melting in the final frame"`.

### ⭐ Scale/identity drift & the camera-lock fix (tested — the single biggest naturalness lever)
ROOT CAUSE of "size not maintained across the clip", "characters morph", and "doesn't feel like
real 3D animation": VEO has **no persistent 3D mesh** — it re-paints each frame from the previous
one, so there is no locked geometry. The bigger the frame-to-frame change (camera push-in, large
pose flip, fast motion), the more scale/identity DRIFTS and accumulates (e.g. a dog's head balloons
by the end, the two dogs' relative size wanders, faces shimmer = uncanny).

**Stability is inversely proportional to motion amplitude.** Tested fix (validated head-to-head on
the same jungle scene): a **camera-lock + size-lock + micro-motion** prompt eliminated the
ballooning and produced output that reads as one coherent 3D shot. Add to the motion prompt:
> `"the camera stays completely still and locked (no zoom, no push-in, no pan); both dogs stay the
> SAME SIZE and same positions the whole time, consistent scale and proportions; only small natural
> motions — blink, ears twitch, tails wag, slight head turns; no big pose change, no size change,
> grounded with weight."`

Practical policy (fits 'cartoon for dogs' which wants calm pacing anyway):
- **Calm/mood shots (~80% of footage):** use camera-lock + micro-motion → highest stability & the
  most convincing "real 3D" look. This is the DEFAULT for this series.
- **High-energy shots (chase/jump):** accept more drift, keep them SHORT (4s), or fall back to Ken
  Burns. Never expect locked-scale stability from a big-motion clip.
- Small side-creatures (parrot/squirrel/bird) morph the most under motion — keep them larger,
  slower, or static; expect to Ken-Burns or drop them if they fail the circuit breaker.

### ⚠️ Camera-lock is NOT free — it makes footage BORING (tested; user feedback)
An all-camera-lock 15-scene footage came back as: "the dogs are static, the scenes aren't
interesting, too little action." Over-locking to protect scale kills entertainment value — the same
trap as the flat C3A staging. Balance is required: some scenes MUST have real action or the footage
is lifeless. Tested action approaches (interest / stability out of 5):
- 🏆 **Play/pounce with opening-and-closing gap (A4): 4.5 interest / 3.5 stable — the winning
  formula.** Big playful motion (pounce → back off → play-bow → chase) stays lively AND avoids
  constant body-fusion because the dogs repeatedly separate. Combine with depth staging. USE THIS for
  the interactive/energetic beats.
- **Chase where camera tracks the dogs (A3): 3.5 interest / 4 stable** — stable but the dogs look
  like they run on a treadmill (background doesn't rush past). FIX: let the dogs cross the frame with
  the camera slower than them (or static) so the ground genuinely moves = real sense of speed.
- **Single-dog jump/fetch (A1): 3 interest / 4 stable** — the ball (small fast prop) flickers in/out
  and travel direction reverses; VEO can't hold a small fast prop. Keep props big/slow or cut around.
- **Flat-out straight sprint (A2): VEO repeatedly returns UNKNOW / drops the job** — very fast full
  sprints fail generation outright; storyboard them as bounding play instead, or Ken Burns.
- **Rule:** mix ~70% calm camera-lock beats with ~30% A4-style playful-action beats so the footage
  breathes. Pure calm = boring; pure action = unstable. The play-with-gap beat is the sweet spot.


### Complex-action prompts (tested — simple motion is easy, complex motion needs extra guards)
Simple actions (float/sit/gaze) animate cleanly. Complex actions (jump, run, chase, wrestle, fast
camera) are where VEO breaks: fused legs mid-stride, warped paws, body-merge on contact, morphing
side-creatures. For any complex-action shot, ADD these anatomy/physics guards to the motion prompt:
- Legs/gait: `"keep four distinct legs per dog at all times, natural running gait, no fused or
  disappearing legs, clean paws"`.
- Two-dog contact (wrestle/play): `"keep the two dogs as two clearly separate bodies, do not merge
  or overlap into one shape, correct limb count on each"`.

### Two dogs in close contact = the hardest case (root cause + tested fix)
Wrestling/tumbling where two same-size dogs fully overlap is where VEO fails worst: it loses
per-character body ownership during occlusion and fuses them into one blob with extra paws and a
grafted face (worst in the mid-clip contact window, not the endpoints — the keyframe is fine).
**Tested fixes (best first):**
- ✅ **BEST — depth staging (human-preferred):** put **one dog in the foreground, one slightly
  behind and overlapping**, muzzle-to-muzzle with mutual eye contact, shot as a **3/4 medium angle
  with shallow depth-of-field / soft background bokeh**. Tested 3/5 → 4/5 on the artifact checklist,
  but a **human viewer judged this the most NATURAL** of all versions. Naturalness comes from
  **occlusion + interaction + lens depth** — overlap reads as real 3D volume, converging gaze reads
  as "playing *with* each other," and DoF mimics a real camera.
- ⚠️ **Gap / side-by-side (artifact-safe but looks fake):** "play-bow with a clear GAP between
  bodies, slow motion" scored **higher on the artifact checklist (4.5/5)** because nothing can fuse
  — BUT a human found it **less natural**: equidistant non-overlapping dogs on one flat plane look
  like **paper cutouts / sprite layers**, and parallel locomotion has no real interaction. Use only
  as a fallback when depth staging keeps fusing.
- ⚠️ **Key lesson — checklist score ≠ perceived quality.** The artifact-review (fusion/limbs/morph)
  rewarded the flat "safe" version, but the human preferred the depth version. Always keep a HUMAN
  gate on motion naturalness; don't let a clean checklist auto-approve a lifeless clip.
- Both still leave a minor jerky pose-transition mid-clip (VEO 8s can't interpolate a big pose flip);
  cut to a fresh clip at the transition if it matters.
- **Prompting principle for lively multi-character motion:** *stage in depth, don't line up
  side-by-side.* Reusable snippet: `"two dogs playing, staged in depth — one foreground, one
  slightly behind and overlapping, muzzle-to-muzzle with mutual eye contact, expressive faces,
  dynamic twisting poses, 3/4 medium shot, shallow depth-of-field with soft background bokeh."`
- Rule of thumb for AVOIDING fusion while STAYING natural: separate by **depth (occlusion)**, not by
  a flat gap. Depth beats gap — it fixes fusion AND looks more alive.
- Side-creatures (squirrel/bird): `"the squirrel stays the exact same small size and shape the whole
  time, it does not morph or grow"`.
- Fast camera / tracking: `"smooth camera tracking, background moves naturally, face stays on-model,
  no smear-morph on the face"`.
- Prefer keyframes where the action pose is already legible (mid-jump with visible legs, clear gap
  between the two dogs) — VEO extrapolates cleaner motion from an unambiguous start frame.
- Complex-action clips fail more often → they hit the circuit breaker (§9) sooner; Ken Burns is the
  reliable fallback when a chase/wrestle refuses to animate cleanly after 3 tries.

## 9. Production Flow v2 (the proven end-to-end sequence)

0. **Lock characters FIRST** — generate & approve a Character Bible (portrait keyframes of the
   leads, multiple angles) BEFORE writing the storyboard. These double as reference images.
1. **Storyboard** — tag each shot with its **character count** (1 or 2) for difficulty batching.
2. **Generate images BY DIFFICULTY TIER, not all at once:**
   Tier A = 1-character scenes → Tier B = 2-character → Tier C = complex/crowd/creatures.
   Approve each tier before the next (locks the correct "prompt formula" cheaply before scaling).
3. **AI review images** (≥4/5, contact sheet per tier): breed, collar color, Pixar style, no AI errors.
4. **🚦 MANDATORY HUMAN GATE #1 — approve images.** STOP here. Do NOT start video generation until
   the human has explicitly approved the scene images. (This gate is required, not optional.)
5. **Generate videos** (image-to-video) with the character-count directive from §8 (+ complex-action
   guards for any non-simple motion).
6. **AI review videos (advanced):** extract frames per clip via ffmpeg → `vision_analyze`.
   Check morph, identity drift, collar drift, **extra/missing dog**, cross-scene consistency, behavior.
   (`video_analyze` can't be routed to Gemini here — frame-extract is the working substitute.)
   ⚠️ **FRAME DENSITY DEPENDS ON ACTION COMPLEXITY (tested, confirmed):**
   - **Simple/static actions** (float, sit, gaze, sleep): 3-frame sparse (start/mid/end) is reliable.
   - **COMPLEX actions** (jump, run/chase, 2-dog wrestle, fast camera/surf): 3-frame sparse GIVES
     FALSE PASSES. In a controlled test, the same chase clip scored 4/5 PASS on 3-frame but 2.5/5
     FAIL on 8-frame — the sparse view literally skips the frames where legs fuse, paws warp, and
     the squirrel morphs. **Use 8-frame dense (2×4 grid, ~1s apart) for any clip with running,
     jumping, tumbling, multi-character contact, or fast camera.** Tag each shot's action complexity
     in the storyboard so QC knows which density to apply.
   - Highest-risk zones to inspect on complex clips: gait/leg articulation mid-stride, paw
     terminations inside dust/spray, body-merge where two characters overlap, muzzle-length drift
     during lunges, and small side-creatures (squirrel) which morph continuously.
7. **🚦 MANDATORY HUMAN GATE #2 — approve videos.** STOP here. Do NOT stitch the final footage
   until the human has explicitly approved the per-scene clips. (Required, not optional — the last
   pawtopia run wrongly auto-continued past this; always pause for sign-off before stitching.)
8. **Stitch** — normalize clips (1920×1080/30fps), ffmpeg **concat demuxer** (NOT a 38-way xfade —
   that OOMs), then mux relaxing background music with a 4s fade-out.
9. **Report** — cost, retries, time, prompts, storyboard + a **FAIL TABLE** (scene, stage, #fails,
   reason, resolution).

### 🛑 Circuit breaker (mandatory — avoid infinite retry loops)
- Fail 1–2× → regenerate with a prompt tuned to the exact error.
- Fail 3× → **change tactic**: Ken Burns from the approved still keyframe / change model / change keyframe.
- Fail 5× → escalate: swap or drop the scene & ask the human. Never loop forever.
- **Log every fail** (scene + reason) for the report's fail table.

### Ken Burns fallback (for shots VEO can't animate cleanly)
When a clip fails 3× (VEO returns `UNKNOW`, pushes a prop out of frame, or drops a character),
build a static 8s clip from the approved keyframe with a slow zoom — reliable, never morphs:
```
ffmpeg -y -loop 1 -t 8 -i keyframe.png -f lavfi -t 8 -i anullsrc=r=48000:cl=stereo \
  -filter:v "scale=2400:-1,zoompan=z='min(zoom+0.0006,1.12)':d=240:\
x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=1920x1080:fps=30,setsar=1" \
  -map 0:v -map 1:a -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p -c:a aac -shortest out.mp4
```

## 10. Dog-Vision Note (market research — optional creative upgrade)
Top "cartoon for dogs" channels (Siesta Dog TV, Blubey, DOGTV; and Bluey) deliberately use a
**blue + yellow** palette because dogs are red-green colorblind (see only blues/yellows). Reds and
greens read as gray/muddy to a dog. If the goal is genuine dog engagement (not human aesthetics),
bias scenes toward blue/yellow and avoid red/green as the *functional* colors. NOTE: this conflicts
with the established red-collar/green-ball character bible — only apply if the user opts into a
dog-vision redesign (they may prefer to keep brand colors for human-facing marketing).
