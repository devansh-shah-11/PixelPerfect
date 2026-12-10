# 3-slide progress presentation: plan (agreed 2026-12-09)

Team-wide: **3 slides in total**, 3 minutes. Speaker split: decide later. No v5 run.
Every number below was recomputed from logged files this session (sources in §6).

---

## 1. The professor's guidelines → our choices

| Guideline (quoted) | Our choice |
|---|---|
| "not intended to showcase the final outcome" | Slide 3 ends with what's next |
| "focus on what you have learned and the insights" | Slide 3 = 3 simple insights |
| "Don't be afraid to share negative results … challenges" | Failure GIF; "VLM said yes to everything"; "wires are still hard" |
| "only 3 minutes … less is more" | One message per slide, about 410 spoken words |
| "avoid … excessive text, tables" | 1 table + 2 small charts in the whole deck; numbers mostly spoken |
| "audience's shoes" | Plain words: *referee*, *perfect referee* |
| Bonus: "engaging demos" | Success and failure GIFs side by side, slide 1 |
| Bonus: "in-depth insights" | The yes-rate chart: one picture explains the VLM problem and the fix |

---

## 2. Slide 1: Problem, idea, demo (~60 s)

### On the slide
- **Title:** *When should a drone ask for help?*
- **Two GIFs side by side**, labelled ✓ landed / ✗ crashed.
- **Flow line:**
  `depth model (every frame)` → `referee: "is depth wrong here?"` → *only if yes* → `VLM: "is the drawn path blocked?"` → sidestep
- **1 related-work line** (drop it if the slide feels crowded): *"Prior drone systems call the VLM on fixed rules (CoDrone) or unusual scenes (AESOP); we learn when the fast perception is wrong."*
- Footer, small: *Simulation (Project AirSim) · Depth Anything V2-Small · Qwen3-VL-8B · each VLM call costs 1 s of flight time*

### Demo picks (`~/Downloads/demo_gifs/`, job 69627, same setup as the test run)

| | GIF | What happens |
|---|---|---|
| ✓ | **`demo_val/val_101086_gate_mlp/flight.gif`** | Referee asks; VLM says **yes** at 11.2 s on a placed obstacle; drone sidesteps and **lands** |
| ✗ | **`demo_train/train_100007_gate_mlp/flight.gif`** | Flies into a **1 cm wire at 3 s**; the referee **never asked** (0 calls). Short and instantly readable. |
| ✗ alt | `demo_val/val_101064_gate_mlp/flight.gif` | 1 cm wire crash at 16 s after 7 calls (VLM said no). A val seed, but harder to explain. |

**On cropping:** not needed, so dropped. I suggested it only because two 4-panel GIFs (800×729 each) get small side by side. The 4 panels (camera, depth estimate, true depth, top-down map) actually tell the story: depth says clear, truth shows the wire. Use the full GIFs; check in the room that they're readable.

### Related work (inside the ~20 s)
- **CoDrone** (arXiv 2512.19083): drone + VLM in AirSim; VLM trigger = hand-written rule.
- **AESOP** (Sinha et al., RSS 2024, arXiv 2407.08735): learned detector triggers a slow LLM on **unusual scenes**.
- Ours: referee trained on simulator ground truth for "depth just missed an obstacle" (label L1, `gate/train.py`).
- ⚠️ `report/related_work.md`: neither paper was read in full (CoDrone through an AI summary, AESOP abstract only). Someone reads both before we present this line.

### Speaker notes (~140 words)
> "Our drone flies in simulation with a fast depth model on every frame. It's quick, but it misses thin wires and glass. A vision-language model can see those, but it's slow, so we charge every call one second of flight time. Our idea: a small learned *referee* that predicts when the depth model is wrong, and only then asks the VLM one yes/no question about the path drawn on the image. Left: the referee fires, the VLM says yes, the drone sidesteps and lands. Right: a one-centimetre wire; the referee never asked, and it crashed. Other drone systems trigger the VLM with fixed rules, like CoDrone, or on unusual scenes, like AESOP; we learn when the drone's own perception is wrong."

---

## 3. Slide 2: Result table + latency chart (~60 s)

### On the slide (left): the table

| Asking policy | When it calls the VLM | Val crashes (/80) | **Test crashes (/100)** | VLM calls / flight (test) |
|---|---|---|---|---|
| Never ask | never | 50 | **61** | 0 |
| **Our referee** | when it predicts depth is wrong | 17 | **29** | 13.5 |
| Always ask | at most once per second | 10 | **16** | 24.8 |
| Perfect referee | only when ground truth says depth is wrong | 12 | **14** | 2.9 |

Caption, small: *Train 180 seeds (referee + VLM classifier learned) · Val 40 seeds (tuning) · Test 100 unseen seeds, flown once.*
Takeaway line: **"Half the crashes of never asking, at half the calls. A perfect referee needs only 3."**

**Val, one number per policy:** the two val runs of the same setup gave different results (referee 7 vs 10, always 7 vs 3, out of 40). Showing just one run would mean picking the one that suits us. **Recommended: one pooled column (/80).** If you prefer a single run, use the one less favourable to us (job 67314: 25/10/3/6 of 40) so it can't look cherry-picked.

**Your question: how does the perfect referee call the VLM if it has ground truth?**
Ground truth decides only **when** to ask: it asks exactly on frames where the depth model is wrong (`policies/base.py:154`, `Oracle`). The **answer still comes from the VLM**, and the drone still has to dodge. So it's the best possible *referee*, not a perfect drone:
- 2.9 calls/flight = how often depth is actually wrong;
- its 14 crashes = the VLM said no or the dodge failed.

Slide wording: *"Perfect referee: knows when depth is wrong (from ground truth), still asks the VLM."*

### On the slide (right, small): latency chart, "Measured latency per call (A100)"
Bar chart, ms per call, median of 50 (job 35101):

| Model | ms | GPU memory |
|---|---|---|
| Depth Anything V2-Small (fast stack) | 15 | 0.2 GB |
| Qwen3-VL-2B | 76 | 4.4 GB |
| **Qwen3-VL-8B (used)** | **91** | 17.7 GB |
| Qwen3-VL-8B, 4-bit | 138 | 6.9 GB |
| Qwen3-VL-8B, 8-bit | 354 | 10.3 GB |

One line under it: *"We tested 4 Qwen3-VL variants. In the simulator, every call costs 1 s of flight time (`delay_s: 1.0`); the measured cost is lower, so the charge is on the safe side."*
Note: these are **4 variants of 2 models** (2B, 8B, and 8B at 4-bit and 8-bit), not 4 different models. Say "4 Qwen3-VL variants".

### Speaker notes (~130 words)
> "We train on 180 courses, tune on 40, and test once on 100 unseen ones. Never asking: 61 crashes. Always asking: 16, but 25 VLM calls per flight. Our referee: 29 crashes with 13 calls, so half the crashes at half the cost, though always-asking is still safer. The last row is a perfect referee: it uses ground truth to know when depth is wrong, but still asks the VLM. It needs only 3 calls for 14 crashes, so a better referee has a lot of room. On the right: we tested 4 Qwen3-VL variants; the 8B answers in about 90 ms on an A100. In simulation we charge every call a full second of flight time, to be on the safe side."

---

## 4. Slide 3: What we learned (~60 s)

### On the slide: 3 insights + 1 chart

**Lesson 1: The VLM said "yes" to almost everything, so we added a small classifier on top.**

Chart: "How often the answer is *yes*", grouped bars:

| | on clear frames | on frames with a hazard |
|---|---|---|
| Qwen3-VL-8B's own yes/no | **80%** | 82% |
| + our probe classifier on its hidden state | **8%** | 60% |

Plain explanation: the VLM's own answer couldn't tell danger from clear. A small linear classifier on its internal features, trained on simulator labels, can.

**Lesson 2: Thin wires (1 to 3 cm) are still the hardest.**
- The depth model catches **0%** of wires (frame benchmark).
- **2 of every 3 crashes** when the VLM is asked are wires (26 of 39, v4 val runs).

**Lesson 3: *When* you ask matters more than *how often*.**
- Always asking: 25 calls per flight → 16 crashes.
- Perfect referee: **3 calls** per flight → 14 crashes (test run).
- Asking at the right moment beats asking all the time; that's the referee's job.

Footer: *Next: make the referee ask earlier near thin wires.*

### Speaker notes (~140 words)
> "Three things we learned. First, the 8-billion-parameter VLM said 'yes, the path is blocked' on 80% of clear frames, about as often as when there really was something there. So its answer was useless as a signal. We kept the model frozen and trained a tiny classifier on its internal features: now it says yes on 8% of clear frames and 60% of real hazards. Second, thin wires. They're one to three centimetres thick; the depth model doesn't see them at all, and they cause two thirds of our remaining crashes. Third, *when* you ask matters more than *how often*: always asking uses 25 calls a flight, while a perfect referee gets slightly fewer crashes with just 3. Closing that gap, especially near thin wires, is what we're working on next."

### Decisions for this slide
- The "Next" line: "ask earlier near thin wires" or something else?
- The 60% hazard yes-rate is from the test run's always-ask flights. Under the referee it's 72% on scenery and 45% on placed obstacles, but with fewer calls. Recommended: keep the single always-ask number; it's the cleanest comparison with the raw VLM, which was also measured under always-ask.

---

## 5. Timing

| Part | Target | ≈ words |
|---|---|---|
| Slide 1 | 1:00 | 140 |
| Slide 2 | 1:00 | 130 |
| Slide 3 | 0:60 | 140 |
| Buffer | 0:00 | — |
| **Total** | **3:00** | **≈ 410** |

≈ 410 words is tight for 3:00 (≈ 140 wpm). If a rehearsal runs over: drop the related-work line, then the latency sentence.

---

## 6. Sources for every number

| Number | Source (recomputed this session unless marked) |
|---|---|
| Test 61/29/16/14 crashes, calls 0/13.5/24.8/2.9 | `results/sweeps/cone_vlm_probe_test/results.jsonl` @ `766c411` (job 69795) |
| Val pooled 50/17/10/12 of 80 | `results/sweeps/cone_vlm_probe_v4/` + `cone_vlm_probe_v4_job67314/` `results.jsonl` |
| Latency 15/76/91/138/354 ms, memory | `results/vlm_latency_35101.json` |
| Raw 8B yes: 80% clear, 82% hazard | `results/sweeps/cone_vlm_data/results.jsonl`, always, `extra.vlm_calls` by truth class (clear 945/1188; scenery + placed 131/159) |
| Probe yes: 8% clear, 60% hazard | test `results.jsonl`, always (clear 122/1528; scenery + placed 77/129) |
| Depth catches 0% of wires | `results/benchmark.md` (frame bank; wire_1cm n=84, wire_3cm n=123) |
| 26 of 39 crashes are wires | AGENT_LOG 2026-12-09 14:00 (v4 val, VLM-asking policies), not re-derived |
| Demo outcomes | `~/Downloads/demo_gifs/*/result.json` |
| CoDrone / AESOP | `report/related_work.md`, **not read in full** |

---

## 7. After we agree
0. GIFs stay full: all 4 views, no cropping.
1. Make the 2 charts (matplotlib, laptop, from the files above).
2. Build the 3 slides in the team's format.
3. Then the deferred merge of `origin/B/ultralytics-vlm` into `B/probe-v5`.
