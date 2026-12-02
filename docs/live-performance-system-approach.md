# Live Performance System — Architecture Approach

**Goal:** Pull music easily from a central library, then use AI so each live show is uniquely generated/augmented — not a replay of the same set.

**Your stack today:** Ableton Live · Max/MSP · TouchDesigner · iPad (AUM + others) · Synido TempoPAD **C16**.

**Doc purpose:** Decide an architecture and a first build slice. Planning only — no implementation yet.

**Companion:** [project-context.md](./project-context.md) (durable locked decisions).

---

## Locked decisions

| # | Question | Decision |
| --- | --- | --- |
| 1 | Show format | **All of them**, day-by-day: DJ/club · AV install · band+electronics → architecture uses **scenario profiles**, not one fixed show type |
| 2 | Library | **Both** own stems/productions **and** a large collected library |
| 3 | Machines | **One machine** (Ableton + Max + TD + control on the same box) |
| 4 | Safe rehearsed fallback | **Yes — mandatory every night** |
| 5 | Controller | Synido TempoPAD **C16** — pad-accurate map required |

---

## TL;DR — Locked recommended path

> **Ableton-centric Session View + Max for Live “show brain” + TDAbleton on one box + Synido C16**, with **scenario profiles** (`club` / `av` / `band`) that swap clip banks, control maps, TD looks, and AI behavior while sharing one core stack and one library of record.
>
> Every show boots with a **rehearsed SAFE bank** always one pad away; AI is dice/overlays only and can be muted mid-show.
>
> Library MVP = **folders + CSV/SQLite** covering own stems *and* collected tracks — **not Lexicon first**. Prove multi-scenario + safe fallback in one weekend before buying library SaaS or writing a heavy custom brain.

---

## 1. Problem framing

“AI-augmented unique performance every time” can mean several systems. With multi-scenario + mandatory safe set, the practical definition is:

1. Same **owned local palette** (own stems + collected library, tagged).
2. Per night: pick a **scenario profile**, then vary **selection + scene graph + generative overlays**.
3. Human can always **mute AI** and fall back to the **rehearsed SAFE scenes** without rebuilding the set.

| Interpretation | Night-to-night change | Fit | Notes for locked stack |
| --- | --- | --- | --- |
| **A. Selection** | Which clips enter the set | Excellent | Profile filters which bank AI/human can pull from |
| **B. Arrangement** | Scene graph / order | Excellent | Session View; SAFE scenes fixed, AI scenes optional |
| **C. Generative layers** | MIDI / FX / stem mutes | Excellent | Profile sets how aggressive AI may be |
| **D. Reactive visuals** | TD looks | Excellent | Profile swaps TD scene set; soft-fail on one box |
| **E. Hybrid DJ + live** | Deck + Ableton layers | Later | Club profile *may* add Rekordbox+Link later — **not MVP** (one-box + safe set first) |
| **F. Fully generative audio** | Real-time diffusion | Side path only | Offline / buffer import; never critical path |

---

## 2. Library / database layer

**Need:** one library of record that holds **own stems** and **collected tracks**, with tags that scenario profiles and AI can filter (`scenario`, `role`, `safe`, BPM, key, energy).

Streaming = discovery only (online, licensing, no Ableton-native Spotify path for live). See [Spotify DJ integration](https://support.spotify.com/us/article/dj-integration/).

### Comparison (unchanged options, locked recommendation)

| Option | Pros for you | Cons | Verdict |
| --- | --- | --- | --- |
| **[Lexicon](https://www.lexicondj.com/features)** | Energy/custom tags; DJ-app sync; CSV/M3U ([analyzer](https://www.lexicondj.com/manual/analyzer), [share](https://www.lexicondj.com/manual/share)) | No Ableton sync; paid analyzer | **Phase 2+** when collected library cleanup hurts |
| **Rekordbox** | Cues/grids; Link; live STEMS | STEMS not Ableton exports ([FAQ](https://rekordbox.com/en/support/faq/stems-7/)) | Optional club-profile later |
| **Engine DJ / MIK** | Prep / analysis | Not full Ableton hub | Analysis adjunct only |
| **Folders + CSV/SQLite (or Beets)** | Owns both stem + collected trees; queryable for AI ([autobpm](https://docs.beets.io/en/stable/plugins/autobpm.html), [keyfinder](https://docs.beets.io/en/stable/plugins/keyfinder.html)) | DIY discipline | **MVP library of record** |
| **Ableton Sets / Collections** | Warped performance cache | Bad catalog | **Performance cache per profile**, not catalog |
| **Streaming APIs** | Discovery | Not live-safe | Prep only |

### Folder + CSV schema (MVP)

```
Library/
  own/stems/...
  own/clips/...
  collected/...
manifest.csv
```

Suggested columns: `id, path, source(own|collected), bpm, key, energy, tags, scenarios(club|av|band|*), role(safe|palette|ai), stem_group`

- Warp everything that will fire in Live ahead of time.
- Own stems: Live 12 Separate Stems or exported stems into `own/stems/` ([Live manual](https://www.ableton.com/en/manual/stem-separation/)).
- Collected: full files + optional stems; tag before they enter a profile bank.

---

## 3. System architectures

### Locked choice: Option 1 + scenario profiles + generative overlay mode

```mermaid
flowchart TB
  LIB[Library of record\nfolders + CSV/SQLite\nown stems + collected]
  PROF[Scenario profile\nclub / av / band]
  SAFE[SAFE scene bank\nrehearsed, always reachable]
  LIVE[Ableton Live\nSession + stems + racks]
  M4L[Max for Live\nshow brain + AI mute]
  TD[TouchDesigner\nTDAbleton — same machine]
  C16[Synido TempoPAD C16 USB]

  LIB --> PROF
  PROF --> LIVE
  PROF --> SAFE
  SAFE --> LIVE
  C16 -->|MIDI Remote| LIVE
  C16 -->|AI / profile CCs| M4L
  M4L -->|Live API fire / macros| LIVE
  LIVE -->|TDAbleton local OSC| TD
  M4L -.->|look cues| TD
```

| Layer | What sits here |
| --- | --- |
| Library | Own + collected; CSV tags feed profile filters |
| Profiles | Swap banks, C16 CTRL/PAD bank meanings, TD looks, AI aggressiveness |
| SAFE | Fixed scenes 1–N; never overwritten by AI |
| Audio | Ableton only (clock master) |
| Brain | M4L — suggestions under quantize; global AI mute |
| Visuals | TD same box via [TDAbleton](https://docs.derivative.ca/TDAbleton); audio continues if TD dies |
| Control | C16 USB; iPad optional chooser (not required for MVP) |

### Why not the other options (for now)

| Option | Status |
| --- | --- |
| **2 Max as hub** | Deferred — more crash surface on one box; Live API in M4L is enough for MVP |
| **3 Hybrid DJ + Link** | Deferred — second app fights safe-set simplicity; revisit for club nights only |
| **4 Generative overlay** | **Adopted as mode** of Option 1 (AI routes fixed library; does not replace it) |

### Scenario profiles

One Ableton **template Set** + one TD project + one C16 hardware config; profiles change *what is armed*, not the whole OS.

| Profile | Clip banks | AI behavior | TD | C16 emphasis |
| --- | --- | --- | --- | --- |
| **`club`** | Collected + dance stems; energy ladder scenes | Dice next-compatible clip (BPM/key/energy); stem mute matrix OK | Beat-reactive / club looks | Scenes + dice + filters |
| **`av`** | Own ambient/texture stems + sparse collected | Slow suggestions; long clips; AI mostly TD + macros | Dominant looks; section-driven | TD macros + SAFE pads |
| **`band`** | Own instrument racks, click/cues, stem beds | Conservative; MIDI co-pilot only on side lanes | Subtle reactive | Live play (PAD BANK for drums/keys) + SAFE |

**Profile switch (show day):**

1. Load template Set (or Set with profile scenes already filled).
2. Run “Load profile” (M4L or checklist): enable profile scene rows, set tempo range, load TD look set, set AI policy preset, label C16 PAD/CTRL banks.
3. Soundcheck **SAFE** scenes only first.
4. Arm AI only after SAFE works.

### One-machine constraints

| Constraint | Practice |
| --- | --- |
| CPU/GPU | Cap TD resolution/FX; prefer TDAbleton racks over heavy gen during audio peaks; no local LLM on stage for MVP |
| Audio | One interface; Ableton exclusive/low-latency; TD not in audio path |
| TDAbleton | Localhost OSC only ([docs](https://docs.derivative.ca/TDAbleton)); no second-box Link for MVP |
| C16 | **USB wired** for show (BLE has no MIDI Clock; jitter risk — [C16 FAQ](https://www.synido.com/pages/synido-tempopad-c16-faqs)) |
| iPad/AUM | Optional; if used, USB preferred for anything rhythmic |
| Failure | Kill/mute TD → music continues; AI mute → SAFE pads still work; Ableton crash → only real disaster (standard DAW risk) |

### Safe set as first-class

- **SAFE scenes** occupy a fixed Session region (e.g. scenes 1–8) and PAD BANK A.
- Content is **rehearsed**, profile-specific (club SAFE ≠ band SAFE), and **never** the target of AI auto-fire.
- Hardware: dedicated **AI MUTE** control (latched) stops M4L from firing/suggesting; does not stop SAFE pads.
- Panic: Stop clip + return to SAFE scene 1 (map to a button).
- Pre-show gate: cannot mark show “ready” until SAFE run-through passes.

---

## 4. AI role options (buildable)

### Do put AI here

| Role | Profile use | Latency |
| --- | --- | --- |
| Clip/set recommender from tags | All — offline “tonight’s palette”; club live dice | Offline / seconds |
| Stem remix matrix | club, light av | Real-time safe |
| MIDI co-pilot (side lanes) | band (careful), club fills | Local; write-to-clip then play |
| OSC show director | av (looks + sparse clips) | Quantized; human Commit |
| Offline “generate tonight’s set” | All — then rehearse SAFE + AI lanes | None on stage |
| TD look chooser | av heavy, others light | Soft-RT OK |

### Do **not** put on critical path

Cloud LLM deciding whether the kick continues · real-time diffusion as only source · Wi-Fi model calls · live auto-warp of full tracks.

**Rule:** AI proposes; Ableton + you dispose. Every AI action is quantized, reversible, and killed by **AI MUTE**.

---

## 5. Synido TempoPAD C16 — pad-accurate map

Hardware ([manual](https://manuals.plus/synido/tempopad-c16-wireless-midi-controller-bluetooth-beat-maker-manual)): **4×4 pads**, **8 knobs K1–K8**, **4 faders F1–F4**, **12 assignable buttons** (4 columns × M/S/R), **Play / Stop / Record**, PAD BANK A–D, CTRL BANK A–D. Use **CUSTOM mode** (MODE green) for shows.

### Pad grid orientation

```
PAD13  PAD14  PAD15  PAD16
PAD9   PAD10  PAD11  PAD12
PAD5   PAD6   PAD7   PAD8
PAD1   PAD2   PAD3   PAD4   ← bottom row (closest to you)
```

Factory CUSTOM pad notes (ch 1): **BANK A = notes 36–51**, B 52–67, C 68–83, D 84–99 (PAD1 = lowest note in bank).

### Recommended show mapping (CTRL BANK A + PAD banks)

**Transport (factory CC):** Play **CC97** · Stop **CC98** · Record **CC99** (ch 1) → map to Live transport (or leave Record unmapped live).

#### PAD BANK A — SAFE scenes (red) — *never AI-written*

| Pad | Note (A) | Function |
| --- | --- | --- |
| PAD1–PAD8 | 36–43 | SAFE scenes 1–8 (profile-specific rehearsed set) |
| PAD9 | 44 | SAFE home (re-fire scene 1 / stop AI clips) |
| PAD10 | 45 | Next SAFE scene |
| PAD11 | 46 | Prev SAFE scene |
| PAD12 | 47 | Panic: stop all + SAFE 1 |
| PAD13–16 | 48–51 | Profile spare / reserved |

#### PAD BANK B — Palette / AI commit (green)

| Pad | Note (B) | Function |
| --- | --- | --- |
| PAD1–PAD8 | 52–59 | Palette scenes 1–8 (human or Commit targets) |
| PAD9 | 60 | **Dice roll** (request suggestion) |
| PAD10 | 61 | **Commit** suggestion |
| PAD11 | 62 | **Skip** suggestion |
| PAD12 | 63 | Undo AI last action |
| PAD13–16 | 64–67 | Optional stem mute hits / fills |

#### PAD BANK C — Live play / band (blue)

| Pad | Notes 68–83 | Function |
| --- | --- | --- |
| All 16 | Drum rack or instrument chromatics | Band profile primary; club/av can leave empty or one-shots |

#### PAD BANK D — TD / utility (yellow)

| Pad | Notes 84–99 | Function |
| --- | --- | --- |
| PAD1–PAD8 | 84–91 | TD look / scene cues 1–8 |
| PAD9–12 | 92–95 | TD macros flash / blackout / hold |
| PAD13–16 | 96–99 | Profile switch hotkeys (optional; prefer pre-show) |

#### CTRL BANK A — knobs, faders, buttons

Factory-ish defaults to verify with MIDI learn: knobs often **CC1–8**; faders **CC33–36**; buttons **CC49–60** ([manual tables](https://manuals.plus/m/b5bf63e346e81ecf1fefdd50f43379327de7758ca5e4bf727d3d4ebd47a574ee)).

| Control | Map |
| --- | --- |
| K1–K4 | Track/filter macros (profile rack) |
| K5–K6 | Stem bus levels (e.g. drums / music) |
| K7 | TD macro bus (via TDA Rack) |
| K8 | Master cue / dry-wet FX |
| F1–F4 | Scene energy / send A–D or four stem groups |
| Buttons col1 M/S/R | **AI MUTE** (latch) · AI arm · — |
| Buttons col2 M/S/R | Quantize half / default / — |
| Buttons col3 M/S/R | TD blackout · TD next look · — |
| Buttons col4 M/S/R | Metronome · tap follow · — |

Save: Ableton default template MIDI map **per profile** (or one map + M4L interprets profile). Keep C16 on USB.

### iPad + AUM

Optional secondary chooser (suggestion list UI). Not required to pass MVP. If used: USB; AUM as Link satellite only ([AUM](https://apps.apple.com/us/app/aum-audio-mixer/id1055636344)).

---

## 6. Architecture options scorecard (context)

| | Unique shows | Reliability on one box | Multi-scenario | Build effort |
| --- | --- | --- | --- | --- |
| **1 Ableton-centric + profiles** ★ | High | Highest | Designed-in | Low–medium |
| 2 Max hub | Highest | Medium | Possible | High |
| 3 Hybrid DJ | Medium–high | Medium | Club-biased | Medium |
| 4 Overlay mode | Highest as mode of 1 | High if AI optional | Yes | Medium |

---

## 7. Phased build plan (revised)

### Phase 0 — Locked (done)

Scenarios, dual library, one machine, safe fallback, C16.

### Phase 1 — MVP weekend (next) ← prove multi-scenario + SAFE

See **§8 First weekend MVP checklist**. No Lexicon. No cloud LLM. No second machine. No Rekordbox.

**Success criteria:**

- Switch `club` ↔ `av` ↔ `band` in &lt;5 minutes with same template.
- Each profile: SAFE scenes playable with AI muted.
- With AI on: at least one dice→commit path changes the set vs SAFE-only.
- TD reacts to scene changes; quitting TD does not stop audio.
- C16 map matches §5 without touching the mouse for SAFE / dice / AI mute / transport.

### Phase 2 — Library of record hardening

- Expand CSV/SQLite (or Beets) across collected library; optional Lexicon when cleanup/search is the bottleneck.
- Stem pipeline for high-use collected tracks.
- Profile export: “gig pack” folder + manifest.

### Phase 3 — Live AI co-pilot

- M4L brain: quantized suggestions, logging, per-profile policies.
- Optional local MIDI co-pilot on band/club side lanes only.

### Phase 4 — Optional expansions

- Club hybrid Rekordbox+Link nights.
- Offline diffusion → import buffers.
- Second machine only if one-box GPU proves insufficient.

### Decision gates

| Gate | Validate | If fail |
| --- | --- | --- |
| After MVP | Multi-scenario + SAFE feel show-ready? | Fix banks/maps before any AI sophistication |
| Before Lexicon $ | Is search/tagging the bottleneck? | Stay CSV/SQLite |
| Before cloud on stage | Show runs AI-off? | Keep LLM to prep |
| Before Max-hub rewrite | Is M4L enough? | Stay Ableton-centric |
| Before 2nd machine | TD dropping frames under load? | Optimize TD first |

---

## 8. First weekend MVP checklist

Exact build slice — do in order.

### Weekend prep (Fri night, ~1–2 h)

- [ ] Create `Library/own/stems`, `Library/own/clips`, `Library/collected` (even if collected is a small sample set).
- [ ] Create `manifest.csv` with columns in §2; tag **≥8 SAFE + ≥8 palette** items per profile (`club`, `av`, `band`) — can reuse files across profiles with different `role`/`scenarios`.
- [ ] Ableton template Set: scenes **1–8 = SAFE**, **9–16 = palette**; empty AI target slots OK.
- [ ] Install/confirm [TDAbleton](https://docs.derivative.ca/TDAbleton) on the show machine; TDA Master on Master track.

### Saturday — banks + SAFE

- [ ] Warp and load SAFE clips for **club** into scenes 1–8; color-code SAFE.
- [ ] Duplicate/adapt SAFE for **av** and **band** (can be alternate Set scenes or swapped clip rows via a simple “profile” locator — checklist swap is fine for MVP).
- [ ] Map C16 **USB**: transport CC97/98; PAD BANK A → SAFE scenes 1–8 + panic (PAD12).
- [ ] Map button **AI MUTE** (even if AI stub does nothing yet).
- [ ] Rehearse: AI muted, full SAFE run per profile.

### Sunday — profiles + light AI + TD

- [ ] Fill palette scenes 9–16 for at least **two** profiles (club + one other).
- [ ] Minimal dice: M4L or even a written rule card + iPad note — pick next clip by key±1 / energy±1 from `manifest.csv`; map PAD BANK B PAD9–11 = Dice / Commit / Skip (Commit can be manual scene fire for MVP).
- [ ] TD: one look per profile; bind to scene change or PAD BANK D PAD1–3.
- [ ] Stress: run Ableton + TD + C16 together; drop TD mid-playback — audio must continue.
- [ ] Profile switch drill: club → av → band using checklist; confirm SAFE still works each time.
- [ ] Write a one-page “show open” card: cable USB C16 → open Set → load profile → SAFE soundcheck → arm AI.

### MVP done when

1. Three profiles selectable.  
2. SAFE playable with AI muted.  
3. Dice/commit changes at least one non-SAFE scene.  
4. No Lexicon, no cloud, no second computer required.

---

## 9. Recommendation (locked)

**Ship architecture:** Ableton-centric + scenario profiles + generative overlay mode + mandatory SAFE + one-box TDAbleton + Synido C16 map in §5.

**Library:** folders + CSV now (own + collected); Lexicon only after Phase 1 proves the performance model.

**AI:** offline planning + live dice/overlays; AI MUTE always; never on the clock.

**Next action:** execute the concrete weekend pack — [mvp-weekend-guide.md](./mvp-weekend-guide.md), [synido-c16-map.md](./synido-c16-map.md), starters in `../internal/mvp/`.

---

## Sources (light)

- Synido TempoPAD C16: [manual](https://manuals.plus/synido/tempopad-c16-wireless-midi-controller-bluetooth-beat-maker-manual), [FAQs](https://www.synido.com/pages/synido-tempopad-c16-faqs), [MIDI guides](https://www.synido.com/pages/guides-midi)
- Lexicon: [features](https://www.lexicondj.com/features), [analyzer](https://www.lexicondj.com/manual/analyzer), [share](https://www.lexicondj.com/manual/share)
- Community library hub discussion: [r/DJs](https://www.reddit.com/r/DJs/comments/opecmo/what_does_everyone_use_as_their_central_music/)
- Rekordbox STEMS: [FAQ](https://rekordbox.com/en/support/faq/stems-7/)
- Ableton stems: [Live 12](https://www.ableton.com/en/manual/stem-separation/)
- TDAbleton: [Derivative docs](https://docs.derivative.ca/TDAbleton)
- Live API / OSC: [Cycling '74](https://docs.cycling74.com/userguide/m4l/live_api/), [LiveAPI-to-OSC](https://maxforlive.com/library/device/15889/liveapi-to-osc)
- Streaming caveats: [Spotify DJ](https://support.spotify.com/us/article/dj-integration/)
