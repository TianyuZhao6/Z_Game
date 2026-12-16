# Five regions in play

Desktop art review · 15 December 2026 · Approved direction · [Desktop results](../../desktop-20261216.md)

Iris is the art lead for this review. The boards show the proposed effects at close range. Keep the original actor sprites, wall footprints, map seeds and camera scale in play. The [original region notes](../../region-interactions.md) contain the broader ideas. All values here are starting points for testing.

## The decision in each region

![Five landmark concepts in stage order](five-regions.png)

| Stages | Ready cue | Player action and result | Limit |
| --- | --- | --- | --- |
| 01–05 · Sinking Archive | A twin arch casts a bright reflection on open floor. | Step on the reflection to raise a fixed shelter. Three engraved ticks in its rim go dark as it catches ordinary enemy shots. Keep shooting outward. | End after 3 hits or 3 s. Recharge in 14 s. Contact, floor hazards and boss attacks still reach the player. |
| 06–10 · Fractured Depths | One crystal has a deep luminous cleft aligned with a lane. | Touch the prism. After collection, the cleft lights for 0.45 s, then fires through the pack. One normal shot of damage per enemy, half to a boss. | Stop at the first wall or 5 tiles. The core stays solid. Rest 10 s. No chain reactions. |
| 11–15 · Vital Mycelium | A ripe drop hangs under a shelf mushroom for 3 s. | Brush it while injured to heal 2 HP. Walk past and it releases a low cloud that slows ordinary enemies by 25% for 3 s within 2 tiles. | One result per cycle. Full HP preserves the drop. Regrow in 15 s. Limit healing to 6 HP per stage. |
| 16–20 · Neural Tides | A double trumpet vents bubbles from the prospective outlet. | Collect either pearl on open floor. The other releases a 3-tile stream for 3 s. It sweeps ordinary enemies up to one tile sideways and carries loose coins toward the outlet. | Rest 12 s. Stop at walls. Leave the player, boss, breach warning and enemy shots untouched. |
| 21–25 · Membrane Sanctum | One dark-edged porcelain petal at a time. Three sockets show progress. | Collect two and wait for a crowded lane. Touch the third to clear ordinary hostile shots within 3 tiles of the player once. | Two waves per stage. No immunity. Boss patterns stay intact. Petals wait indefinitely and never spawn in a pending strike. |

## Read these pairs from left to right

![Mushroom, coral and petal states](landmark-states.png)

Use these paired frames for the last three landmarks where the overview compresses time. The mushroom row shows the wait outcome. Harvesting instead leaves an empty husk and a small healing pulse, with no cloud. The coral player stays on an adjacent tile. The last petal disappears before the wave. Replace the gold diamonds on the overview dome with incised marks so they cannot read as pickups. Keep the existing regional enemy families.

## Boss and enemy timing

![Vesper entrance and two defeat poses](motion.png)

Use the existing boss focus moment. For the first 0.30 s show a local environmental change. Bring the boss into pose by 0.85 s. Settle its localized name into the health bar and return control at 1.20 s. Freeze stage time, hazards, attacks and theft through the introduction. Allow skipping on a repeat. Resume a saved encounter without replaying it.

| Boss | Opening beat | Keep readable |
| --- | --- | --- |
| Memory Devourer | Gold reflections draw into the jaws. A glass note cuts out. | The rush lane cuts through shelter. |
| Mistweaver | A sleeve lifts from the fog, followed by three veil folds. | Volley gaps stay above fog. A crystal hit can expose a copy's hollow center within sight. |
| Twin Bosses of Memory | Both Devourers appear together with I/II markings and a shared title. | Preserve the individual health bars, rush warnings and surviving twin’s identity. |
| Vesper | Fin, rising crown, then the existing hovering coil. Leave a shadow gap. | Remove the reflection before play resumes. Reserve the red landing rim for the real breach. Preserve the 50% transformation. |
| Archon | Petals fold inward as the bell hangs in the air. | Dark underpainting keeps both safe gaps readable over pale stone. |

On a lethal hit, remove collision and eye light immediately. Settle a crawler on its folded legs, drop a bat along its last heading, extinguish a dart from tail to body or collapse a spore inward. Fade the body, shadow and at most two loose plates together by about 0.28 s. Use full poses for the nearest six in a burst and a short two-pose fade for the rest. Draw rewards and warnings above the fade. Never move the reward or repeat a kill event.

## Proposed first desktop test after approval

1. Start at stage 16 with one coral fork. This tests the two-sided choice, solid-wall collision and whether a player can predict the exit without text. At stage 20 show Vesper rising and let the player clear a lane through minor enemies while avoiding the breach.
2. Select a reachable interior building from the existing [building layout](../../../zgame/chapters.py#L107). Keep its collision footprint. Require clear approach tiles and an open outlet. Skip an unsuitable seed rather than moving walls. Use one working landmark in the introductory stage and at most two later, with a single discharge at a time.
3. Keep the four rolled domains independent. Check the coral under Wind first because both move enemies. Keep the vent low and horizontal. Preserve the cyan-blue, purple, red and pale gold networks and existing fog. Check Forest visibility, Fire contact pressure and Stone shields.
4. Check [focus timing](../../../zgame/app_flow.py#L949) and [drawing order](../../../zgame/render_runtime.py#L989). At desktop scale inspect a full ground illumination cycle, one crowded death burst, boss skip, save and continue, a blocked outlet and a normal-health escape. Compare the same seed with the landmark unused. A player must still be able to evade the boss without it.
5. After this passes, test the other four regions across all four domains. Track whether players spot the cue, predict the effect and deliberately change their route. Adjust the cue before increasing power.

[Image prompts and references](prompts.md)
