# NeuroSurvivor · Desktop product requirements

Version 1.4 draft · 2026-12-31 · Native desktop · 产品需求文档

**Read first.** [Campaign rules](#3-player-journey-and-run-structure) and the [five encounters](#8-enemies-encounters-and-hazards) describe the desktop game. [Story and endings](#13-story) describe the writer’s story, proposed scenes and unresolved branches. This revision changes documentation only. It authorizes no gameplay, balance, save, script or asset changes.

## 1. Product definition

### 1.1. Game overview

**Survive inside a novelist’s fading memory.** In this single-player isometric action game, a healing agent moves through five chapters of the writer’s inner world. Automatic fire frees the player to dodge, line up Blast, time a Dash and decide when to risk collecting resources. On boss stages, staying alive buys time. Pursuing a kill puts that safety at risk and, in the proposed story, can restore a specific memory.

The central experience is a repeating exchange between action and planning. Combat tests the current build; level-up choices strengthen it during a stage; the shop lets the player spend what they earned, address a weakness, or pursue a different combination before the next encounter. A run gradually changes from a lone agent relying on movement and basic fire into a more elaborate combination of projectile effects, ground hazards, defenses, turrets, and an evolving companion.

| Product aspect | Current definition |
| --- | --- |
| Genre | Survivor-style action with wave-based encounters and roguelike build choices. Current retry behavior is described separately; the genre label does not establish permanent death or a complete roguelike progression system. |
| Player count | One player controlling one healing-agent character. Turrets and companions are autonomous allies. |
| Platform | Native/local desktop, with Windows as the current development environment. |
| View and movement | Isometric presentation with movement across a continuous combat floor, blocking terrain, and breakable obstacles. |
| Main interactions | Move, dodge, let automatic attacks engage targets, aim Blast, Dash while moving, collect resources, choose upgrades and shop. |
| Immediate objective | Keep the agent alive until the current stage's survival timer expires. |
| Run progression | Carry the intended player upgrades, purchased props, and companion progression through successive stages and shops. |
| Campaign | 25 stages in five ordered chapters, each with a guardian encounter. The four gameplay domains vary independently. |
| After Stage 25 | Choose Endless for a 60-second opening survival round. Subsequent rounds rotate the domain and encounter, requiring at least 60 seconds of survival and all bosses defeated. |

### 1.2. Premise, world, and player role

**Story direction · 剧情设定.** A celebrated novelist retires after signing copies of his final book. Two years later he receives an Alzheimer’s diagnosis in hospital. As he loses the connections between names, people and events, scenes from his books mingle with his own past. The same imagination that gave him a career now supplies the threats the player faces. Leviathan once lived in one of his novels.

**Player role.** The agent is a fictional composite of experimental therapy, nanobots, neurotransmitter support and cognitive training. These are narrative explanations for one controllable character. Keeping the agent alive sustains a treatment attempt. Defeating a guardian can reconnect a story to the person or event behind it. The writer should still remember the creature he invented when the battle is over.

**What the player can see today.** The desktop campaign resolves stages by survival and offers Endless after Stage 25. The hospital scenes, changes in memory and branching endings in [§13](#13-story) are design requirements under review. Recovery belongs to the fiction and makes no claim about treatment in real life.

### 1.3. Core gameplay loop and decisions

**Campaign loop** — Enter a stage → survive waves and collect resources → choose upgrades during combat → resolve the stage. After Stages 1–24, shop and roll the next domain. After Stage 25, resolve the campaign and offer Endless.

| Time scale | What the player does | Why the choice matters |
| --- | --- | --- |
| Moment to moment | Move around obstacles, maintain firing distance, avoid hazards and use Blast or Dash. | A safe route creates time to attack and collect. |
| Within a stage | Gather currency and healing, gain XP, select level-up improvements, and respond to changing enemy composition or a boss. | The player balances immediate safety against resources and power that will help later in the run. |
| Between stages | Buy or upgrade props, lock offers, reroll and leave the shop for an automatic four-sided domain roll. | The build carries forward. The stage number determines the chapter. |

The campaign has 20 ordinary stages at 45 seconds and five boss stages at 60 seconds. One uninterrupted clear therefore budgets **20 minutes of combat timers**, excluding menus, pauses, upgrade choices, shops, retries and future cutscenes. Losing all HP leads to failure. Retry and New Run have different consequences (§3 and §12).

Build decisions should remain understandable through their effects. A projectile-focused build changes how shots reach groups of enemies. Ground-effect props reward useful movement routes. Shield props can turn protection into offensive pulses. Turrets add supporting fire, while Eidolon supplies an autonomous ally that evolves through purchases. Economy props affect when money is collected, saved, spent, protected, or borrowed. These are overlapping approaches rather than fixed character classes, and current path labels do not imply implemented set bonuses or locked specialization trees.

### 1.4. Intended play experience

The game should feel approachable at the level of basic controls and demanding at the level of decisions. A new player should quickly understand that moving keeps them safe, automatic fire handles routine attacks, and pickups and purchases improve their chances. With experience, the player should learn to read enemy roles, plan routes, time skills, and judge how an offer contributes to the current build.

Combat should alternate between manageable pressure and moments that require a deliberate response: a dangerous enemy closes in, a Bandit threatens resources, a boss changes phase, or several hazards limit the available route. Growth should be visible through changed attack behavior, stronger defenses, added allies, and clearer build identity. More effects should not make it harder to recognize the agent, a threat, or an escape route.

For example, with eight seconds left and a guardian nearly defeated, the player can circle behind cover or spend Dash to get back into firing range. Either route can clear the stage. Taking the second route gives the player a better chance to finish the guardian. The proposed chapter scene shows the consequence in the writer’s daily life.

Replay value currently comes from changing upgrade and shop choices, enemy pressure, resource decisions, and combinations of the present systems. Permanent account unlocks, a completed branching campaign, and ending-dependent progression must not be used as current product promises. Pause, continue, and clear results support returning to a run; their exact state guarantees are specified in section 12.

### 1.5. Current content and visual identity

Five chapters follow a fixed order (§8.1). Each spans four ordinary stages and one guardian stage. Chapter landmarks and encounters give each area its identity. A separate domain changes combat conditions and neural illumination (§9).

The roster includes specialist enemies, Coin Bandits and five scheduled boss encounters, including a linked pair. The shop offers 26 items plus a separate reroll action. Eidolon evolves over six purchases. Sunwing and Tideveil add attack and healing support. See §§6–8 for individual contracts and verification gaps.

### 1.6. Audience, naming, and product pillars

The intended audience is players who enjoy survival encounters, automatic-attack combat, tactical movement, and experimenting with item combinations. The design should support both a first-time player learning the basic loop and a returning player comparing builds. Target total session length, difficulty expectations, accessibility needs, and audience fit require playtesting; no audience research or final numerical targets are claimed here.

**NeuroSurvivor** identifies the studio project here. Preserve the current desktop title `NeuroSurivor` pending the naming review. Older references include NEURONVIVOR, NEUROSURVIVOR and NEUROSURIVER. This revision does not rename the executable, UI, save keys or distribution artifacts.

1. **Readable survival combat.** The player can identify threats, damage areas, obstacles, and recovery opportunities even when several systems are active.
2. **Meaningful build choices.** Upgrades change recognizable behavior or tradeoffs, and the player can explain why a purchase helps the current run.
3. **A coherent inner world.** Each chapter links one encounter to a specific memory. A player who skips every scene must still understand the combat objective.
4. **Reliable run continuity.** Purchases, upgrades, resources, and progress behave predictably across combat, shops, pause, retry, and resume.
5. **Responsive desktop play.** Movement, skill targeting, feedback, and menus remain usable during dense encounters.

These pillars guide the detailed requirements that follow. A successful playable build lets the player understand the objective, recognize why they took damage, see how a choice changed their build, and move through the combat/shop loop without losing progress unexpectedly.

## 2. Scope and authority

The latest user direction and root `AGENTS.md` take precedence over historical notes. Runtime source establishes current behavior; it does not automatically establish final product intent. `ui/Props` supplies detailed prop designs and the current map description. Conflicts and undecided behavior must remain visible instead of being silently resolved by this PRD.

### Current delivery scope

- Native/local desktop game, with Windows as the current development environment. Support for other desktop operating systems requires a separate packaging and validation decision.
- Preserve the five native chapter environments and approved assets. This revision covers how the chapters fit the campaign and story. Visual redesign remains outside scope.
- Preserve the selected `region04-shimmer` baseline from checkpoint `5184282`, including its geometry and rendering until a specific refinement is requested.
- Retain existing gameplay, actors, approved environment assets, deterministic seeds, obstacle handling, world alignment, cached illumination, and save compatibility.
- Keep chapter order separate from gameplay domains and historical asset identifiers. Region 04 refers to the Fractured Depths asset baseline, now used in chapter two.
- Browser development, browser builds, browser optimization, and browser acceptance are outside this milestone. Historical browser sections in `Props` do not create desktop release gates.

Multiplayer, online accounts, cloud saves, monetization, mobile/console ports, and a new engine are outside this PRD's delivery scope. Controller support is a future product decision, not an established feature.

### Status and priority vocabulary

| Label | Meaning |
| --- | --- |
| Present | A corresponding runtime path exists in the inspected source. This does not imply current-session testing or final acceptance. |
| Partial | Supporting code or design exists, but end-to-end behavior, completeness, or presentation still needs verification/work. |
| Required | A completion requirement proposed by this PRD; not a claim of implementation. |
| Story direction | Narrative premise or outcome requested for the PRD. No implementation or final script approval is implied. |
| Proposed | A candidate scene, rule or test for review before production. |
| Deferred | Future content outside the current desktop scope. |
| Decision | Product behavior or a final value needs an explicit choice. |
| P0 | Protect the playable baseline: core loop, correctness, save integrity, readability, and stability. |
| P1 | Complete and polish the desktop product after baseline correctness. |
| P2 | Expand content after its mechanics, art, and assets are approved. |

Priorities are planning recommendations. They are not a request to implement every historical proposal before accepting the current environment milestone.

## 3. Player journey and run structure

Title → New Run or Continue → combat and level-up choices → result. Resume may return to combat, a pending shop or Endless. Pause stops the combat clock. Failure offers recovery without automatically starting a new campaign.

| ID | Requirement | Status / priority | Acceptance condition |
| --- | --- | --- | --- |
| RUN-01 | Launch into an understandable title screen with New Run/Start, Continue when valid, Instructions, Settings, and Exit. | Present / P0 | Every visible action reaches its intended state; unavailable Continue is clearly disabled or absent. |
| RUN-02 | A fresh run resets run-owned currency, props, player progression, summon ownership/harvest, shop state, and run counters while retaining intended preferences. | Present / P0 | Starting again cannot inherit combat power, debt, rewards, or companion progression from the previous run. |
| RUN-03 | Ordinary stages use timed survival; current limits are 45 seconds normally and 60 seconds on boss stages. | Present / P0 | Timer, combat state, and result agree; pause and level-up selection do not spend stage time. |
| RUN-04 | Health depletion causes failure with a clear result and recovery path. | Present / P0 | Death is resolved once; rewards and purchases are not duplicated through retry/home transitions. |
| RUN-05 | After a clear on Stages 1–24, settle the stage, shop, then roll the next domain on exit. | Present / P0 | Continue restores a pending shop without paying out twice or skipping a stage. |
| RUN-06 | Stage 25 closes the campaign. Save the Endless transition without a pending shop. | Present / P0 | The player may enter Endless, leave and continue into it, or retry Stage 25. Retry clears the Endless flag. |
| RUN-07 | Survive the campaign timer, including on guardian stages. | Present / P0 | A living boss at timeout permits a clear. An early boss kill leaves the timer running. Dying before the clear still fails the attempt. |
| RUN-08 | Start Endless on the final map with a 60-second survival round, then cycle the five encounters and rotate domains without shopping. | Present / P1 | In later rounds, time alone or killing the boss early is insufficient. Advance once both requirements hold. |

**Mode boundaries.** The desktop practice jump retains the build and domain and skips normal settlement. The standalone Stage 20 friend trial counts up until Leviathan dies or the player dies. Neither defines campaign progression. Proposed story credit is limited to regular campaign play (§13).

## 4. Controls, camera, and player combat

### Input contract

| Action | Current interaction | Completion requirement |
| --- | --- | --- |
| Movement | WASD by default, mapped to the isometric view; diagonal input is normalized. | Consistent movement in all directions, collision sliding, and no movement through blocking terrain. |
| Basic attack | Automatic target selection and fire within range. Nearby breakable obstacles can take priority. | The target and projectile behavior must be understandable; no burst of stored shots when a target appears after idle time. |
| Blast | Press J to track a nearby valid enemy in range. Press J again to commit the impact point. Moving the mouse takes over aiming and left-click confirms. | Show target, validity and the 10 s cooldown. Right-click or Escape cancels targeting without spending the cast. |
| Dash | Press K while moving to dash in the movement direction. | Show the 8 s base cooldown and Slipstream reduction. Test movement near obstacles and edges. |
| Pause | Escape cancels targeting first. Otherwise it opens Pause. | Resume without spending combat time. |
| Rebinding | Settings stores movement, Blast and Dash bindings. | Preserve custom bindings and update prompts on new and resumed runs. |
| Menus | Mouse selection and existing keyboard handling. | All required actions remain reachable at supported desktop resolutions. |

### Combat requirements

- **COM-01 — P0, Present:** Keep automatic fire, range/cadence limits, enemy and wall collision, and projectile ownership. Fast projectiles must not skip intervening targets or walls.
- **COM-02 — P0, Present:** Support direct damage, critical hits, shields, HP, contact invulnerability, healing, vulnerability, damage over time, and source-specific effects. Resolve enemy death, rewards, and kill attribution once.
- **COM-03 — P0, Present:** Preserve piercing, ricochet, shrapnel, explosions, turrets, spikes, and paint interactions. Secondary effects need explicit propagation limits and must not create recursive proc loops.
- **COM-04 — P0, Present:** Separate player-bullet effects from summon and environmental damage. An effect inherits another system's stats or triggers only when its specification explicitly grants that interaction.
- **COM-05 — P0, Present:** Display HP, shield state, skill cooldowns, damage/hit feedback, and relevant status changes. Critical warnings remain visible during dense effects and boss encounters.
- **COM-06 — P0, Present:** Camera transforms, actor depth sorting, aim previews, world coordinates, collision footprints, and ground effects must agree. Decorative sprite size must not silently change collision.
- **COM-07 — P1, Required:** Consolidate damage-order and stacking rules into one maintained specification. Include mitigation, shield overflow, damage-over-time rounding, boss modifiers, kill attribution, and simultaneous-hit ordering.

Acceptance: movement and aiming work in all directions and near walls; hits do not double-award kills; shields and HP change correctly; every cast has clear feedback; dense overlapping effects preserve player and threat readability.

## 5. Progression, pickups, and build identity

Fresh desktop runs start at 40 HP and 14 shot damage. Enemy health grows 8% per stage through index 10, then 4.8% per stage, and 4% per wave before elite and type modifiers. Wind retains the cyclone and +12% movement speed. Forest retains fog, grants +40% XP and adds 20% to direct player shots, Blast and Aegis hits within three tiles of the player. Fire multiplies player shots, Blast, Eidolon, Aegis and enemy shots by 1.75. Contact uses the separate chapter and boss rules. Stone grants 50% player shields, 25% ordinary enemy shields and 12.5% boss shields.

The runtime contains XP progression, queued level-up choices, collectible items, coins/spoils, and healing pickups. Player level is separate from stage number, wave number, prop level, and Eidolon evolution; UI must distinguish these concepts.

| ID | Requirement | Status / priority |
| --- | --- | --- |
| PROG-01 | Award source-appropriate XP and process all earned level-ups without losing queued choices. | Present / P0 |
| PROG-02 | Show four sampled choices where eligible: +2 damage, +5% fire rate, +10% range, +5% speed, +5 max HP with healing, or +2 percentage points crit. Respect effective stat caps. | Present / P0 |
| PROG-03 | Apply chosen upgrades once, show the resulting value, and preserve them within the run. | Present / P0 |
| PROG-04 | Coins and healing pickups use correct collection radius, values, caps, ownership, and cleanup. Heal only up to the applicable maximum. | Present / P0 |
| PROG-05 | Preserve collectible/main-block and run item counters without implying that collecting every item is the current stage-clear condition. | Present / P0 |
| PROG-06 | Distinguish temporary level buffs, run-owned upgrades, consumable resources, and permanent preferences. Do not imply unimplemented progression between runs. | Required / P0 |
| PROG-07 | Give props readable path labels, icons, and consistent card colors in shop and pause. | Partial / P1 |
| PROG-08 | Define path completion rewards and higher-tier unlock conditions separately from story outcomes. | Deferred / P2 |

Acceptance: choosing an upgrade updates live stats and pause information consistently; capped options do not offer ineffective purchases/choices; save/reload and level transitions do not compound multipliers or duplicate pickups.

## 6. Shop, economy, and props

### 6.1. Purpose and shop requirements

Props turn currency earned during combat into a distinct build: stronger projectiles, persistent ground damage, shield sustain, allied attackers, or economic risk and reward. Purchases must offer a readable benefit and tradeoff before the player spends currency. In this section, "props" means purchasable gameplay items; Region 04 scenery and environment assets are specified in section 9.

The 2026-12-31 catalog check covers stable IDs, base prices, rarity and catalog limits. The detailed tuning notes below retain the 2026-11-03 review where no later decision supersedes it. Confirm live effects against the desktop build before balance sign-off.

- **SHOP-01 — P0, Present:** Offer a randomized catalog with rarity, current cost, description, ownership/level, and purchase eligibility. Keep four normal offers and the separate reroll mechanism readable.
- **SHOP-02 — P0, Present:** Preserve offer locks, rerolls, level/ownership price scaling, coupon discounts, caps, and shop save state. A completed transaction changes money and ownership exactly once.
- **SHOP-03 — P0, Present:** Display insufficient funds and maximum level clearly; locked/capped items cannot create a dead-end shop. An offer must produce the behavior stated on its card.
- **SHOP-04 — P0, Present:** Preserve interest, debt, protected currency, bounty windows, and Bandit interactions. Settlement order and shop re-entry must not produce duplicate payouts or repayments.
- **SHOP-05 — P0, Present:** Preserve the eligible Eidolon guarantee on every third distinct level's shop visit, including rerolls. If all four normal offers are locked, the temporary extra offer must preserve those locks. At Eidolon's cap, use ordinary eligible offers.
- **SHOP-06 — P1, Required:** Show current/next values, meaningful tradeoffs, debt remaining, relevant payout limits, path identity, and consumable duration in concise player-facing language.
- **SHOP-07 — P1, Present.** Leaving the campaign shop automatically rolls a four-sided die for the next gameplay domain. The roll cannot reorder chapters, select a guardian or change a recorded story result.

### 6.2. Catalog, acquisition, and ownership

The desktop catalog contains **26 purchasable items** and a separate reroll action. Base costs precede scaling and discounts. Rarity is the numeric catalog tier. Reroll occupies no build slot.

| Family | Item / stable ID | Base cost | Rarity | Current limit and purchase result |
| --- | --- | ---: | ---: | --- |
| Ballistic | Piercing Rounds / `piercing_rounds` | 12 | 1 | Level 5; add one piercing charge per purchase. |
| Ballistic | Ricochet Scope / `ricochet_scope` | 14 | 2 | Level 3; add one ricochet charge per purchase. |
| Ballistic | Shrapnel Shells / `shrapnel_shells` | 16 | 3 | Level 3; improve fragment trigger chance. |
| Ballistic | Explosive Rounds / `explosive_rounds` | 18 | 2 | Level 3; improve kill-explosion damage and radius. |
| Status | D.O.T. Rounds / `dot_rounds` | 20 | 2 | Level 3; improve tick damage, duration, and stack capacity. |
| Status / ballistic | Mark of Vulnerability / `mark_vulnerability` | 22 | 3 | Level 3; improve mark frequency, damage amplification, and duration. |
| Ground effects | Curing Paint / `curing_paint` | 12 | 2 | Level 3; improve footprint damage, lifetime, and radius. |
| Ground effects | Ground Spikes / `ground_spikes` | 18 | 2 | Level 3; improve hazard damage, lifetime, and active limit; reduce movement speed. |
| Defense | Carapace / `carapace` | 6 | 1 | No catalog purchase cap; add 20 reserve shield HP. |
| Defense | Bone Plating / `bone_plating` | 12 | 2 | Level 5; improve plating regeneration; reduce movement speed. |
| Defense | Aegis Pulse / `aegis_pulse` | 28 | 3 | Level 5; improve shield-enabled pulses. |
| Economy | Coin Magnet / `coin_magnet` | 10 | 1 | Level 5; add 60 px to pickup reach per level. |
| Economy | Coupon / `coupon` | 10 | 1 | Level 4; increase the run's shop discount. |
| Economy | Golden Interest / `golden_interest` | 12 | 2 | Level 4; increase interest rate and payout cap. |
| Economy / lucky | Shady Loan / `shady_loan` | 0* | 3 | Three active debt tiers; add money, debt, and one repayment step. |
| Economy | Lockbox / `lockbox` | 14 | 2 | Level 4; increase the protected share of current currency. |
| Economy / status | Bandit Radar / `bandit_radar` | 18 | 2 | Level 4; strengthen and extend the Bandit spawn slow. |
| Economy / lucky | Wanted Poster / `wanted_poster` | 15 | 2 | No catalog purchase cap; add two upcoming level activations to the bounty window. |
| Allied damage | Auto-Turret / `auto_turret` | 14 | 2 | Level 5; add one orbiting turret per level. |
| Allied damage | Stationary Turret / `stationary_turret` | 14 | 1 | Owned-count cap 99; add one placement attempt per upcoming level. |
| Companion | Eidolon / `evolving_skull` | 18 | 2 | Level 6, evolving one companion across purchases. |
| Support | Sunwing / `sunwing` | 18 | 2 | Level 3. Strike a visible enemy every 1.7 s for 24 damage per rank. |
| Support | Tideveil / `tideveil` | 22 | 3 | Level 3. Restore 2 HP per rank every 8 s. |
| Mobility | Slipstream / `slipstream` | 13 | 2 | Level 3. Reduce Dash cooldown by 0.6 s per rank. |
| Skill | Solar Lens / `solar_lens` | 14 | 2 | Level 3. Increase Blast damage by 20% per rank. |
| Support | Soul Link / `soul_link` | 16 | 2 | Level 3. Increase summon damage and healing by 20% per rank. |
| Shop action | Reroll / `reroll` | 3 | — | Repeatable while affordable; refresh unlocked offers. |

*Shady Loan's catalog base cost is zero, but the current shared price function floors the payable cost at one coin. This discrepancy must be resolved before describing the offer as free; this PRD does not change that behavior.*

**PROP-01 — P0, Required:** Distinguish permanent-for-the-run levels, remaining consumable resources, owned actor counts, and active debt state. Do not present all of them as identical upgrade tracks. Carapace's displayed canonical level is derived from remaining reserve in 20-HP units, Wanted Poster tracks its remaining window, and Shady Loan tracks an active cycle. Those values can decrease without selling an item.

**PROP-02 — P0, Required:** Apply a purchase once, update its live benefit, remove the purchased offer and its lock, refresh the displayed currency and ownership, and preserve the result when leaving or saving the shop. If all normal slots are exhausted, the current shop generates another set. Purchases should never be mistaken for persistent account unlocks; ordinary prop ownership belongs to the current run.

**PROP-03 — P1, Decision:** Selling, refunds, inventory capacity, and manual placement are not established features of the current prop shop. Do not design dependent mechanics around them until their rules are approved. Companion equip/store behavior is separate and is covered in section 7.

### 6.3. Build paths and identity

Path tags help players recognize a build and compare offers. The current path score sums each tagged item's canonical level/count; dual-tagged items contribute to both paths. Scores are not counts of distinct pieces. The UI thresholds are 2 for **online** and 4 for **full**, so one level-4 item can reach full. Consumable depletion or debt resolution can reduce a score.

| Path | Current contributors | Presentation and intended role |
| --- | --- | --- |
| Ballistic | Piercing, Ricochet, Shrapnel, Explosive, Mark | Orange; projectile reach and kill conversion. |
| Turret | Auto-Turret, Stationary Turret | Cyan; supporting firing positions. |
| Shield | Carapace, Bone Plating, Aegis | Blue; damage absorption and shield-enabled offense. |
| Status | D.O.T., Curing Paint, Ground Spikes, Mark, Radar | Green; lingering damage, vulnerability, and control. |
| Economy | Magnet, Coupon, Interest, Lockbox, Radar, Wanted, Loan | Gold; collection, spending, protection, and risk. |
| Summoner | Eidolon | Violet; an evolving mobile ally. |
| Lucky | Wanted, Loan | Pink; risk/reward identity shared with economy. |

**PROP-04 — P1, Required:** Show path name as well as color, owned state, and the effect of the proposed purchase. Path colors identify item families and do not replace the approved ground-network palettes. Current path thresholds provide build labels; they must not promise damage bonuses, unlocks, or set effects that are not implemented. Proposed distinct-piece sets are separate in section 6.10.

### 6.4. Projectile, status, and ground-effect requirements

Values separated by slashes correspond to successive item levels. Damage percentages below use the current player bullet-base damage unless stated otherwise; they are effect coefficients, not guaranteed final damage after all modifiers. Tile-relative measurements use the existing world cell size. Final balance remains subject to playtesting.

| Prop | Current effect and scaling | Required behavior and presentation |
| --- | --- | --- |
| Piercing Rounds | One additional piercing charge per level, up to five. | Make remaining projectile continuation distinct from ricochet. Verify combined charges and collision order; one overlap must not damage the same target repeatedly without a valid new hit. |
| Ricochet Scope | One additional ricochet charge per level, up to three. | Redirect only toward eligible targets using current targeting rules. Handle no available target and an exhausted charge pool without a stuck projectile. |
| Shrapnel Shells | Eligible lethal player hits have a 25% / 35% / 45% chance to emit 3–4 fragments. Each fragment uses 40% of HP actually removed by the lethal hit, rounded with a minimum of one damage; range is half the player's range and speed is 85% of bullet speed. | Explain that this is an on-kill chance, not extra bullets on every shot. Fragments start without pierce/ricochet charges and cannot generate further shrapnel. Overkill and absorbed damage must not inflate the HP-loss basis. |
| Explosive Rounds | Eligible player-source kills explode for 25% / 35% / 45% damage in a 0.65 / 0.80 / 0.95-tile radius. Boss coefficient is 50% of that damage. | One death may produce only one explosion from this effect. Preserve the existing queued chain handling; do not describe it as an unconditional ban on all chains. Radius, damage feedback, and boss reduction must agree. |
| D.O.T. Rounds | Tick every 0.5 s for 10% / 16% / 22% damage per stack, lasting 2.5 / 3 / 3.5 s. Stack caps are 1 / 1 / 2. Boss coefficient is 70%. | At the cap, a new application replaces the oldest stack. Show a recognizable status indicator and preserve fractional damage accumulation rather than rounding weak ticks away. |
| Mark of Vulnerability | Apply a mark every 5 / 4 / 3 s; marked enemies take 15% / 22% / 30% extra damage for 5 / 6 / 7 s. Choose an unmarked living boss first, otherwise an elite, otherwise another enemy; selection within a priority group is random. | The mark must be visible without obscuring enemy telegraphs. Multiple enemies can be marked as timers overlap; this is not permission to stack the same vulnerability bonus repeatedly on one target. |
| Curing Paint | Footprints use a 0.25-s spawn interval and 0.50-tile movement-distance setting. Radius is 0.60 tile × 1.15 / 1.30 / 1.50; lifetime is 2 / 3 / 4 s. Base ticks are 4% / 6% / 8% every 0.5 s, with a 70% boss coefficient. | This is damaging ground coverage, not healing. Preserve the existing kill-based growth factor, `1 + 0.002 × floor(kills / 10)`, and current footprint intensity/overlap rules. State sustained coverage separately from raw tick coefficients. |
| Ground Spikes | Spawn settings are 0.35 s and 0.75 tile of travel. Damage is 30% / 40% / 50%; lifetime 3 / 4 / 5 s; active limit 6 / 10 / 14; trigger radius 0.28 tile. A hit slows movement by 5% for 1 s. Each purchase multiplies the player's speed multiplier by 0.96, subject to its 0.30 floor. | Spikes are one-hit hazards. Show the movement penalty before purchase and the active hazard footprint in combat. Expiry, consumption, and replacement at the active limit must release their gameplay state. |

**PROP-05 — P0, Required:** Define eligible damage sources for every hit, kill, status, and proc. Current player-source fragments may still interact with D.O.T. and explosions even though recursive shrapnel is blocked. Do not assume all secondary attacks inherit every player prop, or that every secondary effect is prohibited from triggering another effect.

**PROP-06 — P0, Required:** Audit source attribution across player bullets, fragments, explosions, ground effects, turrets, and Eidolon. Auto-Turret explicitly emits turret-source bullets, while Stationary Turret's current creation call relies on the default bullet source. Their inheritance must be reconciled before the UI promises uniform turret behavior. Record this as a current consistency gap, not an approved balance change.

**PROP-07 — P0, Required:** Process each death, coin reward, bounty, and eligible kill effect once, including simultaneous damage and chained kills. Cleanup must remove dead targets and expired hazards from effect processing. Visual culling must not remove damage that the simulation still owes.

### 6.5. Defense and allied damage

| Prop | Current effect and scaling | Required behavior and presentation |
| --- | --- | --- |
| Carapace | Each purchase adds 20 reserve shield HP. The reserve is spent when absorbing damage. There is no catalog purchase cap. | Display remaining HP rather than implying permanent maximum-shield growth or free replenishment every level. Purchase history and remaining protection are different values. |
| Bone Plating | Regenerate 2 / 4 / 6 / 8 / 10 plating HP every 6 s; level entry resets the accumulated plating and regeneration timer. Each purchase multiplies the movement-speed multiplier by 0.98, subject to its 0.30 floor. At level 5, positive plating can negate the remaining hit while consuming up to two plating HP. | Show regeneration, speed cost, and the level-5 rule independently. Define and verify any reserve cap across gameplay and saves before promising one; the regeneration loop alone does not establish a storage cap. |
| Aegis Pulse | Requires positive base shield, Carapace reserve, or plating. Radius is 100 / 120 / 140 / 160 / 180 px; nominal damage per wave is 30% / 45% / 60% / 80% / 100% of player maximum HP. Cooldown is 4 / 3.375 / 2.75 / 2.125 / 1.5 s. Wave count is 1 / 2 / 3 / 3 / 3, spaced 0.35 s apart. | Show when the effect is inactive for lack of shielding. Distinguish damaging waves from decorative rings, and apply existing domain modifiers consistently rather than displaying nominal coefficients as final damage. |
| Auto-Turret | Owned level determines orbiting turret count, one through five. Turrets follow the player and select nearby living enemies within their effective range. | Recreate the correct count on level entry without duplicating actors. Expose count, attack interval, range, and actual damage; do not imply purchases raise per-turret damage unless the source does so. |
| Stationary Turret | Owned count supplies placements each level. Current placement searches up to 40 candidate tiles per turret, skips occupied obstacle tiles, and registers a successfully placed turret as an obstacle. | Keep navigation and shots consistent with the placed footprint. A failed placement must not silently erase ownership. Define player feedback for crowded maps; 99 is a catalog cap, not proof that every layout can host 99 turrets. |
| Eidolon | One unique actor evolves from Bloombone to Soulflame to Rift Skull through six purchases. It has its own health, harvesting, skills, and equip/store state. | Use section 7 for level stats and ability requirements. Preserve the `evolving_skull` save ID; upgrading must not create an extra Eidolon or consume turret capacity. |

**PROP-08 — P0, Required:** Preserve and explain the current player damage-absorption order: base shield, Bone Plating, Carapace reserve, then HP. Test the level-5 plating exception with partial shielding and large hits. Do not substitute a proposed temporary-shield system for the existing reserves.

**PROP-09 — P1, Required:** Show actual compounded movement penalties when Bone Plating and Ground Spikes coexist. Maintain readable ally silhouettes and projectile ownership against Region 04's subdued ground network, obstacles, and enemy attacks. Ally effects must not require changes to the approved environment geometry or lighting baseline.

### 6.6. Economy, debt, and Bandit interactions

| Prop | Current effect and scaling | Required explanation |
| --- | --- | --- |
| Coin Magnet | +60 px pickup reach per level; +300 px at level 5. | Show added reach or the resulting total with a clear label. The bonus is not the player's entire pickup radius. |
| Coupon | 5% / 10% / 15% / 20% discount within the run. | Show the actual rounded payable price, including the minimum price. Recalculate affected offers and reroll cost immediately after purchase. |
| Golden Interest | On shop exit, pay `floor(current coins × 5% × level)`, capped at 30 / 50 / 70 / 90 coins. | Show expected payout and cap; spending before exit reduces the interest basis. Interest is settled before loan repayment in the current exit flow. |
| Lockbox | Protect 25% / 40% / 55% / 70% of the currency held immediately before an applicable loss, rounded down. | Protection is recomputed for each event; it is not a separate permanent bank balance. Ordinary voluntary purchases still spend coins. Protection can leave loan debt unpaid and therefore does not prevent default. |
| Bandit Radar | On Bandit spawn, apply an 8% / 12% / 16% / 20% slow for 2 / 3 / 4 / 5 s, with tracking feedback. | Distinguish a temporary spawn slow from permanent enemy slowdown. Keep the Bandit readable among normal enemies. |
| Wanted Poster | Each purchase adds two upcoming level activations. Level entry consumes one remaining activation and arms the bounty for that level. A qualifying Bandit kill pays `30 + stolen_total` bounty and clears the remaining window. | Show remaining activations and whether the current level is armed. The bounty is separate from ordinary stolen-coin return. Do not call this three independent bounty charges or a permanent leveled stat. |
| Shady Loan | Active tiers grant 80 / 120 / 160 coins while adding 96 / 144 / 192 debt. Each purchase adds one repayment step and grants purchase-level grace. | Present the loan grant, payable purchase cost, total debt, active tier, remaining steps, and default consequence together. This is a debt cycle, not a permanent three-level passive. |

**Loan settlement contract — P0, Present behavior with acceptance still required:**

1. Purchasing during an active debt cycle increases its tier up to three and adds the corresponding grant, debt, and one step. At active tier three with debt outstanding, further purchases are capped. Resolving the cycle permits a later loan; the cap is not a lifetime purchase limit.
2. The purchase level is a grace period. Closing its shop must not immediately collect a repayment or consume a repayment step.
3. At a later regular repayment step, request 25% / 30% / 35% of available coins, rounded down and capped at 50 / 80 / 110. Limit the request to available coins and remaining debt, then apply Lockbox protection.
4. At the final step, attempt to collect all remaining debt rather than using the regular percentage/cap. Available funds and Lockbox protection still limit the actual payment.
5. Any debt remaining after that final collection causes default: reduce maximum HP by 30% / 35% / 40% for the active tier, with maximum HP never below one, and clear the debt cycle. Record the default outcome and update carried player health consistently.
6. Successful repayment clears the active cycle. Historical last-tier/status data is distinct from currently owned prop level.

The current code uses fields named "waves" for repayment and bounty windows, but the relevant transitions are level entry/shop exit. Player-facing copy must identify the actual transition rather than confusing it with a timed enemy spawn wave. A single-tier loan with only one remaining step goes directly from its grace period to final collection at the next eligible settlement.

**PROP-10 — P0, Required.** Resolve shop-exit interest before calculating the loan payment. Prevent duplicate payouts or collections across the domain roll, shop re-entry and resume.

**PROP-11 — P1, Required:** Explain outcomes with a short receipt: balance before settlement, interest earned, requested debt payment, amount actually paid, protection applied, debt remaining, and any default penalty. For example, Lockbox level 4 protects 70 of 100 coins from one applicable loss; it does not guarantee those same 70 coins remain protected through every later event. With 100 coins and Interest level 2, interest adds 10 before a subsequent loan calculation uses the resulting balance.

### 6.7. Pricing, offers, locks, and rerolls

Desktop stage clears grant 12, 18, 24, 30 or 36 coins per stage in chapters 1–5, respectively. Bank the bonus once with collected coins. Ordinary kills roll a 70% chance to drop their type's amount. Ravagers always drop 2–5. Returning absorbed coins, Bandit refunds and bounties remain separate. XP for regular kills follows the same base, enemy level, elite and absorbed-coin rules across weapons, summons and skills.

Ordinary items use this price formula.

`scaled = round(base cost × 1.08^stage index × 1.10^owned level)`

`payable = max(1, round(scaled × (1 − 0.05 × Coupon level)))`

Stage index is zero-based and Coupon level is capped at four. Use the game's existing rounding behavior at both stages. "Owned level" is the canonical value for that prop, including reserve/window/count-based values; it is not always the number of previous purchases. Reroll uses its base cost and Coupon discount with the same one-coin minimum, without ordinary stage/ownership scaling in the current price function. Do not infer an escalating reroll schedule from unused tuning constants.

- **PROP-12 — P0, Required:** The displayed price, affordability state, amount deducted, and saved balance must agree. Buying Coupon must refresh prices; a zero-base item must not display a free purchase if the shared function charges one coin.
- **PROP-13 — P0, Required:** Keep four normal offers, a separate reroll action, and up to four preserved locks. Rerolls and Continue retain valid locks within a run. Starting a new run clears all locks and cached offers, including after defeat. Rerolls exclude capped candidates. Rarity weights vary with stage; do not publish invented fixed odds. The selection fallback for a small eligible pool may repeat candidates, so uniqueness must not be promised without revising that behavior.
- **PROP-14 — P0, Required:** Preserve the existing Eidolon guarantee on every third distinct level's shop visit, including rerolls while eligible. If all four offers are locked, use the temporary fifth offer without replacing a lock. Do not let repeatedly opening one level's shop count as additional levels.
- **PROP-15 — P1, Required:** Explain lock state, cap state, unaffordable state, and empty purchased slots independently. Provide clear feedback for a rejected purchase without taking money or advancing item state.

### 6.8. Item cards, feedback, and content requirements

The compact shop card must communicate name, icon, rarity, path labels, actual price, current ownership/resource state, next purchase result, and any immediate drawback. The expanded detail view must provide trigger, target, damage basis, cooldown, duration, stacking/cap, boss differences, and relevant interactions. Put health penalties, movement penalties, debt, and consumable expiry ahead of flavor copy. Keep essential rules available even if the compact tooltip must truncate text.

**PROP-16 — P1, Required:** Use different state labels where appropriate: "Level 2 → 3," "Shield reserve 15 → 35 HP," "Turrets 2 → 3," "Bounty window +2 levels," and "Borrow 80; add 96 debt." The Loan card must separately show its actual purchase price and repayment deadline. At a cap, show "Max" rather than a misleading next value.

**PROP-17 — P1, Required:** The pause/build summary must use the same values as the shop and combat state. Show passive levels, actor counts, remaining shield resources, bounty activation, loan debt/steps, and path scores. A depleted consumable must not remain displayed as a fully active permanent bonus.

**PROP-18 — P1, Required:** Maintain an asset entry for each prop: stable ID, player-facing name, family icon, rarity treatment, shop/pause icon, combat indicator where applicable, activation/impact/expiry feedback, sound cue, and fallback status. Distinguish purchase success, insufficient funds, upgrade, cap, loan payment/default, and bounty redemption. Missing bespoke art must not make the item unidentifiable or hide its state.

**PROP-19 — P1, Required:** Convey statuses through text/shape as well as color. Dense shrapnel, paint, spikes, pulses, and allied shots must preserve player visibility, enemy attack warnings, and obstacle boundaries. Specify effect limits and audio concurrency without changing damage or rewards to match the number of rendered effects. Review these on native desktop scenes when implementation is tested.

### 6.9. Data, save, and lifecycle contract

Each prop specification must contain the following before it is implemented or substantially revised:

| Area | Required definition |
| --- | --- |
| Identity and acquisition | Stable save/catalog ID; name; role; path tags; rarity; base price; offer eligibility; cap; first purchase versus repeat purchase. |
| Effect | Eligible trigger and damage source; target filters; range/shape; value per level; rounding; cooldown; duration; stacking/replacement; boss behavior; movement or health tradeoff. |
| Interactions | Which effects can trigger other effects; attribution of kills/rewards; order of damage modifiers and shields; chain termination; interaction with domain modifiers. |
| Lifecycle | When the effect starts; what persists between levels; what expires; equip/store behavior where relevant; failure retry, restart, new-run, and load behavior. |
| Persistence | Owned level/count; remaining consumable resources; active economy state; any combat snapshot state; defaults for older saves; valid ranges and migration behavior. |
| Presentation | Short and expanded descriptions; current/next values; icons; VFX and sound; disabled/max/depleted states; pause summary and settlement feedback. |
| Acceptance | Acquisition, upgrade, cap, effect, interaction, transition, save/load, and worst-case load scenarios with expected results. |

**PROP-20 — P0, Required:** Save ownership separately from transient effect instances. Persistent level/count must not cause a second purchase effect when reconstructing a player or spawning allies. Persist the shop's offers/locks and economy cycle consistently with its balance. Preserve stable IDs, including legacy Eidolon naming.

**PROP-21 — P0, Required:** Restore the intended retry baseline for consumable shielding and bounty state, alongside ordinary prop levels and player multipliers. A fresh run must reset run-only benefits and debt according to the game-wide reset rules. Loading older saves must neither award free items nor preserve an impossible active debt state.

**PROP-22 — P0, Required:** Audit combat snapshot coverage for active statuses, footprints, spikes, pulses, turrets, and companion state before promising exact mid-combat continuation. Define whether each timer/effect resumes or is deliberately reconstructed. Section 12's persistence requirements apply; presence of a save field alone does not establish full effect fidelity.

### 6.10. Proposed props and set bonuses

The following are design backlog from `Props`, not additions to the current purchasable roster. Section 13 remains the broader deferred-feature list. A proposal needs a completed item contract, approved balance, assets, and acceptance evidence before it becomes a release requirement.

| Deferred group | Named proposals | Required design resolution |
| --- | --- | --- |
| Projectile and elemental builds | Bleeding Edge, Explosive Crits, Razor Focus, Frost Brand, Shock Relay | Define critical-hit interactions, bleed/chill/chain rules, boss resistance, and how each differs from existing D.O.T. or Explosive Rounds. |
| Defense and retaliation | Guardian Charm, Blood Pact, Retaliation Thorns, Shield Capacitor, Mirror Shell, Shardstorm, Retaliation Core | Define damage/health costs, shield ownership, reflection eligibility, trigger cooldowns, and protection against retaliation loops. |
| Economy | Black Market Pass, VIP Punchcard, Spoil Splitter | Specify offer access, discount stacking, payout timing, and interaction with Coupon, Interest, Lockbox, and loans. |
| Movement and ground control | Time Dilation Boots, Sticky Tar Flask, Cleanse Step, Paint Converter, Phantom Dash | Specify movement, status and ground conversion rules. Distinguish Phantom Dash from the existing Dash and Slipstream. |
| Companions and summon support | Threadweaver, Bulwark Golem, Mender Sprite, Ember Hound, Frost Raven, Pack Tactics | Define roles, capacity/equip rules, targeting, survival/revival, scaling, and save data alongside Eidolon. |

`Props` also proposes **Ballistic Engine** (Piercing + Ricochet, with Shrapnel as a third piece), **Fortress Loop** (Carapace + Bone Plating, with Aegis), **Predator Economy** (Wanted + Radar, with Lockbox), and **Cold Circuit** (Frost Brand + Shock Relay, with D.O.T.). These named bonuses must not be inferred from the current online/full path labels.

**PROP-23 — P2, Deferred:** Before implementing sets, approve exact two-/three-piece bonuses, distinct-item counting, consumable depletion behavior, activation/deactivation timing, and a visible set summary. Resolve whether percentage changes add percentage points or multiply a rate, and cap any proc chance appropriately. Cold Circuit also depends on props absent from the current catalog. Selling-related set recomputation is out of scope until selling exists.

### 6.11. Prop acceptance matrix

These are required future checks for the desktop build, not tests executed as part of this documentation update. Every catalog item needs an acquisition-to-effect check; the combined scenarios below cover failures that individual item checks miss.

| ID / priority | Scenario | Pass condition |
| --- | --- | --- |
| PROP-A01 / P0 | Buy each item at first level, intermediate levels, and its limit; attempt purchase without funds. | One debit and one benefit per successful transaction; correct cap/resource state; rejected purchases leave state unchanged. |
| PROP-A02 / P0 | Buy Coupon with other offers locked; reroll; exhaust normal offers; reload the shop. | Prices, locks, offers, eligibility, currency, and ownership remain consistent without granting free rerolls or purchases. |
| PROP-A03 / P0 | Reach a guaranteed Eidolon shop with zero through four locks and with Eidolon capped. | Eligible guarantee survives rerolls; four locks remain intact; capped Eidolon is excluded; same-level re-entry does not advance the guarantee counter. |
| PROP-A04 / P0 | Combine Piercing, Ricochet, Shrapnel, Explosive, D.O.T., and Mark against clustered enemies and a boss. | Correct charge consumption, source eligibility, stack replacement, boss coefficients, and one death/reward per enemy; chains terminate. |
| PROP-A05 / P0 | Keep paint/spikes active while moving, pausing, reaching effect limits, and transitioning levels. | Correct damage/slow/lifetime, no repeated one-hit spike triggers, no unintended stationary spawning, and no stale collision/damage state. |
| PROP-A06 / P0 | Take small and large hits with mixed shield reserves, including level-5 Bone Plating; let all reserves expire. | Correct absorption order and plating exception; Carapace falls by actual consumption; Aegis eligibility and wave damage match the remaining protection. |
| PROP-A07 / P0 | Run Interest, Coupon, Lockbox, and all Loan tiers through grace, regular repayment, final repayment, and default. | Correct calculation order, actual price, debt/step updates, protected losses, and maximum-HP penalty; receipts match saved state. |
| PROP-A08 / P0 | Reopen, save/load or retry around shop settlement and the domain roll. | No duplicate interest, loan collections, bounty activations or purchase effects. Restore the intended retry baseline. |
| PROP-A09 / P0 | Kill a wanted Bandit through player, turret, ground-effect, and companion damage; allow another window to expire. | Each supported kill path gives the intended bounty and stolen-coin return exactly once, clears the window correctly, and does not grant expired rewards. |
| PROP-A10 / P0 | Enter successive levels with both turret types and Eidolon; use a crowded layout. | Counts/evolution persist, actors are not duplicated, stationary placement respects navigation, and placement failures preserve ownership. |
| PROP-A11 / P1 | Compare shop, expanded details, pause summary, combat feedback, and saved state at representative resolutions. | Matching current/next values and resource labels; readable costs/penalties; path labels do not imply unimplemented bonuses. |
| PROP-A12 / P1 | Stress a high-level mixed build in the approved Region 04 desktop scene. | Readable actors and enemy telegraphs, bounded effect processing, correct damage/rewards under visual limits, and compliance with the game's performance targets. |

## 7. Allied actors and Eidolon

Auto-Turrets and Stationary Turrets are present and retain their existing count, placement, targeting, and collision rules. They do not consume mobile-companion slots. Their visuals must remain distinct from enemies and their projectiles.

Eidolon uses the shop/save identifier `evolving_skull`. Its first purchase auto-equips it. Further purchases upgrade the same actor up to level 6. Between stages it can be stored or equipped. Sunwing and Tideveil have separate support effects (§6.2). These three items do not establish a general three-slot loadout.

| Level | Form | Base max HP | Base shot damage | Shots per volley | Harvest cap | Unlock |
| --- | --- | ---: | ---: | ---: | --- | --- |
| 1 | Bloombone | 80 | 10 | 1 | None | Homing volley |
| 2 | Bloombone | 95 | 11 | 3 | None | Expanded volley |
| 3 | Soulflame | 120 | 14 | 3 | +100% damage/max HP | Soul Harvest |
| 4 | Soulflame | 145 | 17 | 3 | +100% | Base-stat improvement |
| 5 | Soulflame | 175 | 20 | 3 | +100% | Base-stat improvement |
| 6 | Rift Skull | 220 | 24 | 5 | +200% | Shadow Procession and eye beam |

These are current first-playable values, not final balance.

- **SUM-01 — P0, Present:** Autonomous following, obstacle-aware movement, target selection, homing volleys, and retreat below 25% HP. Ordinary attacks use a 7-tile range and 1.25-second volley interval. Body and normal shots respect walls.
- **SUM-02 — P0, Present:** Use independent summon damage/HP scaling. Player weapon damage, crit, and bullet-only props do not automatically apply to Eidolon.
- **SUM-03 — P0, Present:** From level 3, each eligible personal enemy kill grants one percentage point of Soul Harvest damage/max-HP bonus up to the current cap. Preserve HP percentage when max HP increases. Player kills do not grant harvest.
- **SUM-04 — P0, Present:** Preserve harvest across levels, storage, and same-run saves; retain it on evolution without adding free stacks. Downing and fresh runs clear harvest.
- **SUM-05 — P0, Present:** At level 6, Shadow Procession charges from 40 eligible combined player/Eidolon kills while active. Cast automatically with at least five living enemies or a living boss/Bandit; clear charge on successful cast.
- **SUM-06 — P0, Present:** Procession emits 36 spectral crossings across 2.5 seconds around the moving viewport. Contact damage is 1.5 times cast-time shot damage with a shared 0.3-second per-target gap. Spectral skulls cross walls and damage breakable walls. Another cast waits for all crossings plus a five-second cooldown.
- **SUM-07 — P0, Present:** The final-form eye beam attacks for three seconds at three times current shot damage per second, then cools down for 12 seconds. Walls block it; destructible walls take damage. It operates independently of volleys and Procession.
- **SUM-08 — P0, Present:** Regenerate 2% max HP per second after five damage-free seconds. At zero HP remain downed until the next level, with upgrades retained. Same-level resume must not revive the companion.
- **SUM-09 — P0, Present:** A released Procession can finish after downing; downed-owner kills cannot restore harvest or charge. Downing interrupts the eye beam. New levels reset Procession charge.
- **SUM-10 — P0, Present:** Preserve approved forms, eight-direction facing, exact approved shop avatars, compact collision body, and HUD: Eidolon +harvest%, HP bar, skill bar, and DOWN state. Visual horns, trails, and halos do not add collision or damage.
- **SUM-11 — P1, Required:** Make stored/equipped/downed state and next-level recovery understandable in the companion UI. Complete the wider roster UI only when additional companions are approved.

Acceptance: exercise each evolution, full harvest caps, downing, storage, reconstruction, same-level resume, wall interactions, moving-camera Procession, beam retargeting, concurrent attacks, and kill attribution. Maintain approved existing visuals until a specific change is requested.

## 8. Enemies, encounters, and hazards

### 8.1. Encounter scope and shared requirements

Contact against a player uses the stage band below. A gold double crest marks a rolled elite, which takes precedence over light and normal tiers. Ravagers always use their own tier. Fire multiplies these values by 4/3 and rounds to the nearest whole HP before defenses. Boss damage rules remain separate. Body hits and hostile shots share a 0.6 s cooldown. Acid damage is calculated separately.

| Attacker | 1–5 | 6–10 | 11–15 | 16–20 | 21–25 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Fast or Splinterling | 5 | 6 | 7 | 8 | 9 |
| Normal | 8 | 9 | 10 | 11 | 12 |
| Elite | 11 | 12 | 13 | 14 | 15 |
| Ravager | 14 | 16 | 18 | 20 | 22 |

Ravagers first become eligible on Stage 4. Limit live Ravagers to one through Stage 15 and two afterward. Exclude them for the first ten seconds of boss fights. They enter with eligible waves, warn for 0.30 s and rush for 0.65 s. Stop spawning when the wave budget is exhausted.

Ordinary ranged enemies lock their direction during a 0.25 s warning. A separate open chevron indicates the shot path. The crimson wake and ivory head use a 32 px sprite length independent of collision. Fog still dims distant threats.

The runtime supports basic pursuers, fast/strong/tank variants, ranged/spitter attackers, explosive enemies, buffers, shielders, splitting enemies, charging Ravagers, special mist/corruption enemies, and Coin Bandits. Exact spawn eligibility and weights belong to the active threat tables, not to the existence of an enemy class alone.

**Desktop schedule · 章节与首领.** Stage numbers below start at 1. The runtime uses indices 0–24. Chapter progress follows the stage number, regardless of domain. Each row counts as one encounter for the proposed story.

| Stages | Chapter | Landmark interaction | Scheduled encounter | Combat decision |
| --- | --- | --- | --- | --- |
| 1–5 | Sinking Archive · 沉没档案馆 | A seal blocks three ordinary shots. | 5 · Memory Devourer · 记忆吞噬者 (`boss_mem`) | Keep a route around acid and deny the boss its healing adds. |
| 6–10 | Fractured Depths · 破碎深渊 | A violet prism fires after 0.45 s. | 10 · Mistweaver · 织雾者 (`boss_mist`) | Find the real target through fog, illusions and blinks. |
| 11–15 | Vital Mycelium · 生息菌境 | Dew heals or releases slowing spores. | 15 · Twin Bosses of Memory · 记忆双生 (two linked `boss_mem`) | Manage two health pools of 5,500 each. The survivor heals and enrages. |
| 16–20 | Neural Tides · 神经潮汐 | A pearl sweep can interrupt a dive. | 20 · Vesper · 利维坦 (`boss_tide`) | Read the head and body, then respond to the change of form at half health. |
| 21–25 | Membrane Sanctum · 灵膜圣所 | Three petals clear nearby ordinary shots. | 25 · Archon of the Last Hour · 终时执政官 (`boss_archive`) | Find the gaps in the clock pattern while avoiding delayed strikes. |

The first wave requests the scheduled boss alongside ordinary threats. Verify placement in crowded layouts. Campaign survival and boss defeat are separate outcomes (§3). The detailed attack notes in §§8.2–8.4 retain the November review and later encounter updates. Verify tuning against the current build before acceptance.

| ID | Requirement | Status / priority | Acceptance condition |
| --- | --- | --- | --- |
| EN-01 | Budget-based waves scale threat, composition, elites, HP, damage, and movement with progression. | Present / P0 | Valid spawns, bounded active populations, and a reproducible difficulty curve without unavoidable spawn damage. |
| EN-02 | Distinct enemy roles have identifiable silhouettes, behaviors, and warning cues. | Present/Partial / P0 | Players can distinguish charging, ranged, explosive, shielded, support, and stealing threats during combat. |
| EN-03 | Navigation respects collision, destruction, and appropriate actor size; permitted boss wall-crushing remains explicit. | Present / P0 | Actors do not become permanently trapped or clip through walls without an intentional ability. |
| EN-04 | Preserve enemy coin absorption/growth, relevant XP transfer, split-child behavior, and ordinary drops. | Present / P0 | Source ownership and death guards prevent duplicated growth, rewards, or split events. |
| EN-05 | Bandits communicate arrival, stealing/escape pressure, and bounty/recovery opportunities. | Present / P0 | Lockbox, Radar, Wanted Poster, death, and escape resolve consistently and display the outcome. |
| EN-06 | Bosses provide readable health, phase changes, telegraphs, attacks, and twin enrage feedback. | Present/Partial / P0 | Boss attacks remain avoidable/readable; resolve the ability and UI gaps below, and preserve intended encounter rules on fresh entry and resume. |
| EN-07 | Acid pools, hostile paint, fire effects, fog, wind hazards, slows, and damage-over-time distinguish hazards from cosmetic effects. | Present / P0 | Telegraph, collision, lifetime, and actual damage area agree; visual culling does not cancel gameplay. |
| EN-08 | Run the five scheduled encounters in chapter order and preserve mode-specific clear rules. | Present / P1 | Stages 5, 10, 15, 20 and 25 match the table. Rewards require actual deaths. Stage settlement follows §3. |

Each future enemy needs a role, unlock point, spawn cost, base/scaled stats, AI states, attacks, telegraphs, damage windows, collision size, rewards, animation set, sound cues, and save-state policy before implementation.

### 8.2. Boss I — Memory Devourer

**Role:** A large pursuing boss whose acid and summons constrain the player's movement. The intended combat rhythm alternates repositioning, avoiding a committed rush, and choosing between boss damage and clearing its support enemies. Its current identity uses purple body colors, green corrosive hazards, and a darker purple enrage treatment. These are existing presentation cues, not approval for replacement art.

| Attribute | Current source baseline |
| --- | --- |
| Class / save type | `MemoryDevourerBoss` / `boss_mem`. |
| Maximum HP | Stage 5 starts at 2,900. Stage 15 starts at 5,500 per twin, before shields and subsequent gains. |
| Blast focus | Aim the center of Blast directly at a twin to prioritize it for three seconds from cast. Auto-fire falls back to ordinary targets outside weapon range, and the lock ends on death. The comet still strikes the selected location. |
| Contact attack | The attack stat starts at 60. Player contact costs 18 HP before defenses, or 27 for linked twins and 36 for the solo boss in Fire. Enrage does not multiply player contact. |
| Movement and body | Configured base speed 1.5 is cast to integer 1 by the constructor; later phases modify speed. Initial body size is 1.6 world cells, with a half-size radius. Speed values are internal movement parameters, not a promise of pixels per second. |
| Entry and navigation | Initial spawn delay 0.6 s. The boss can crush blocking objects; spawn placement clears overlapping obstacles. Dash temporarily enables no-clip movement. These exceptions must remain distinct from ordinary navigation. |

**Phase selection — Present:** Recomputed from current HP each update, rather than permanently latched on first crossing. Healing can therefore move a non-enraged boss back into an earlier phase. Enrage overrides the HP test and selects phase 3.

| Phase | HP range | Current behavior and important limits |
| --- | --- | --- |
| 1 | Above 70% | Base acid spit and two-Corruptling summon cycle; periodic dash is also available when not in the charging state. |
| 2 | Above 40%, up to and including 70% | Earlier-phase logic remains active. The phase branch sets speed to 2.0 and enables fusion with aged Corruptlings. Stronger spit/summon branches exist, but share cooldowns with phase 1; see the sequencing gap below. |
| 3 | 40% or lower | Adds threshold-driven acid rain. At 10% or lower, sets the charging flag and a speed value of 3.0; new periodic dash windups are blocked while charging. Earlier-phase branches continue to run. |

| Ability | Current timing and effect | Required player response / feedback |
| --- | --- | --- |
| Acid spit | Base cycle 5 s. Builds 18 pool positions in a 60-degree cone toward the player's sampled position, extending up to six cells. A 0.6-s telegraph precedes pools with radius 24 px, lifetime 6 s, 15 DPS, and 45% slow. | Move out of the threatened cone and preserve an escape route. The warning must identify the future danger area; the current cast marker is centered on the boss rather than outlining every pool. |
| Corruptling summon | Base cycle 12 s; creates two nearby Corruptlings. Each starts with 50 HP, 10 contact attack, constructor speed 2, and a 0.25-s entry delay. Its death-effect path creates a 20-px acid pool lasting 4 s at 12 DPS. | Make support enemies and their death zones recognizable. Verify death effects across all damage sources rather than assuming the special-update hook always executes before removal. |
| Fusion | From phase 2 onward, Corruptlings at least 15 s old within eight cells are consumed; each eligible consumed entity adds 100 HP, capped at boss maximum HP. | Show absorption and healing separately from incoming damage. Verify that one consumed entity cannot heal repeatedly while awaiting removal. Clearing adds is the intended way to deny this sustain. |
| Acid rain | Phase 3 processes HP thresholds starting at 40% in 10-percentage-point steps. Each crossed threshold schedules 18 random map pool positions after 0.5 s; radius 22 px, lifetime 6 s, 15 DPS, and 45% slow. Multiple thresholds can be processed in one update. | Distinguish rain warnings from ordinary spit and preserve visible safe movement. Large bursts of player damage must not silently produce an unreadable stack of simultaneous attacks. |
| Periodic dash | Initial/repeat cooldown sampled from 4.5–6 s. Windup lasts 0.40 s at reduced movement speed, followed by a 0.60-s rush using a 4.2× speed boost; the enraged boost setting is 4.8×. Direction is sampled at windup. The rush emits afterimages and temporarily enables no-clip. | Telegraph the committed direction and start of movement. The visible rush, collision, and contact-damage window must agree even around walls and map boundaries. |
| Low-HP charge | At 10% HP or lower, the phase logic sets a persistent charging flag and writes speed 3.0 once. | Communicate the late-fight pressure change. Do not describe a stable sustained speed increase as verified: later updates also write phase-2 speed. |

**Memory Devourer sequencing gaps — Partial / P0:** Phase-1 spit/summon logic runs before the later-phase branches and resets their shared cooldowns. Consequently, the configured phase-2 double spit on a 4-s cycle and three-add summon on a 7-s cycle are not reliable descriptions of the active attack cadence. The low-HP and enrage speed changes also compete with the phase-2 speed assignment. Before balance acceptance, establish which phase owns each cooldown and speed value, then verify the resulting attacks over a complete phase cycle. This PRD records the conflict without authorizing a change to the patterns.

### 8.3. Memory Devourer twin encounter

Both twins use the same boss class and level scaling, receive their own domain modifiers, and are linked by a shared twin ID and partner reference. Their health pools remain independent. The desktop entrance frames both twins together. Memory I and II open with acid at 0.75 and 3.25 seconds. Rushes alternate, leaving at least 0.35 seconds after a spit lands. One contour follows the exposed edges of each connected warning area, preserving gaps. Normal acid deals 15 HP per second inside, then 9 HP per second for one second after exit. Only the strongest overlapping pool counts. Stable I/II markers match their independent health bars. Resuming restores the pair or the surviving twin, including remaining HP, shield, rain thresholds and cooldowns. See [desktop verification](../docs/desktop-20261216.md).

**Survivor enrage — Present:** When one linked boss dies and its partner is still alive, trigger the partner's enrage once. Restore that survivor to its current maximum HP, multiply the attack stat by 1.35 (contact damage uses the separate domain rule), add 1 to its speed at the transition, set its cooldown multiplier to 0.65, change its color, append `[ENRAGED]` to its name, and show `ENRAGE!`. The shared phase logic then forces phase 3 and uses an effective HP fraction of zero for rain/charge checks. Each outstanding rain threshold queues one 18-impact wave. Waves begin 1.25 seconds apart with 0.75 seconds of warning. The queue and active warning survive a reload. A dead partner must not be revived when both bosses die together.

**BOSS-01 — P0, Required:** Treat enrage as one atomic encounter transition: one heal, one attack multiplier, one identity change, and one partner-death response. Preserve its guard across load/retry according to the chosen snapshot policy. Explain the full heal through visible feedback so it does not resemble lost player damage. Verify the actual post-transition speed and attack cadence against the sequencing gaps in section 8.2.

**BOSS-02 — P1, Required.** Keep bar identity stable while both twins live, then show the surviving boss and its enrage clearly. Review attack coverage, separation and escape space on the Vital Mycelium map.

### 8.4. Boss II — Mistweaver

**Role:** A visibility and positioning boss supported by illusions, radial projectiles, and mist-covered ground. Its current palette is cool purple, with paler illusions and light mist/door effects. The player should be able to identify the real boss, use available visibility around lanterns, and react to repositioning without losing all readable safe space.

| Attribute | Current source baseline |
| --- | --- |
| Class / save type | `MistweaverBoss` / `boss_mist`; illusions use `MistClone` / `mist_clone`. |
| Maximum HP | `int(8000 × (1 + 0.12 × max(0, stage index − 9)))`; 8,000 at its scheduled level 10 before later modifiers. |
| Contact and movement | Contact attack 28; configured speed 2.2 is cast to integer 2 in the constructor. Initial boss size is 1.6 cells with a half-size radius. |
| Navigation | Can crush blocking objects; spawning clears the body footprint. Its regular blink and hit-response teleport have separate triggers and destination logic. |
| Phase boundaries | Phase 1 above 70%; phase 2 above 35% through 70%; phase 3 at 35% or lower. Phase is recomputed from current HP, so healing can reverse a transition. |

| Ability / phase | Current behavior | Completion requirement or limitation |
| --- | --- | --- |
| Illusions / all phases | Maintain a target of two living illusions. Each clone has 1 HP, contact attack 8, and a 0.6-cell body. Its death-effect path creates a 0.6-cell pool for 1.2 s, at 8 DPS and 25% slow. | Identify clones without hiding the real boss. Clone placement currently retries until enough valid cells are found; require a bounded fallback for crowded or blocked layouts. Verify that death pools are produced once through every supported kill path. |
| Blink doors / all phases | Every 10 s, relocate toward a randomly chosen left/right-side map position. Create pools at departure and destination: 0.9-cell radius, 2-s lifetime, 5 DPS, and 20% slow. | Show departure and arrival distinctly. Validate destination bounds, body clearance, and player separation; random selection alone does not establish a safe landing. |
| Radial mist volleys / all phases | Initial cooldown 2–3.5 s, then a 5.5-s cycle. Fire three rings spaced 0.2 s apart, each containing 28 projectiles: 84 shots per full volley. Each shot uses speed 420, radius 10 px, and damage 18. | Keep gaps between shots readable. The current short circle effect accompanies firing; a meaningful advance warning remains an acceptance requirement. Preserve projectile collision and damage under dense effects. |
| Mist blades / phase 1 | First blade timer 1.5 s, then 3.5 s. Place three radial strips aimed at the player at −40°, 0°, and +40°, with four pools along each strip at one- through four-cell distances. Each pool uses radius 0.45 cell, lifetime 1.2 s, 10 DPS, and 35% slow. | Describe this as ground hazards rather than three traveling blade projectiles. Current pools appear directly; establish readable startup and safe lanes before calling the attack fully telegraphed. |
| Mistling summon / phase 1 | Initial storm/summon timer 2 s, then 6.5 s; summon three Mistlings near the boss. Each starts at 24 HP, attack 10, and speed 3. Their death-blast path deals 18 damage within 70 px. | Distinguish Mistlings from one-HP illusions. Their lifetime counter does not by itself enforce the configured 10-s lifetime; do not promise timed expiry without a working expiry rule. |
| Mistling absorption / all phases | Mistlings within 7.5 cells are set to zero HP; if any are found during an update, the boss receives one 120-HP heal capped at maximum HP. Unlike Memory Devourer's fusion, this scan has no age threshold. | Close-spawned adds can be absorbed immediately. Check living-state filtering and removal order to prevent a removed/dead add from sustaining repeated heals. Show one aggregate heal per update, not 120 per add. |
| Mist storm / phase 2 | On its shared storm timer, request eight random locations, a 0.8-s warning, then 0.5-cell pools lasting 4 s at 14 DPS and 40% slow; reset timer to 8 s. | **Partial:** the request uses `dash_mist` telegraphs, but the current telegraph resolver creates pools only for `acid`. Do not claim these requested storm pools currently activate. The phase-1 timer is carried into phase 2 rather than freshly reset. |
| Large slowing field / phase 2 | A 0.007 probability per special-update call creates a random radius-three-cell field for 3 s, at zero DPS and 50% slow. | Its name/constants refer to silence, but the current action applies slow rather than skill lockout. Treat the trigger as update-rate dependent until a time-based rate is approved; it is not 0.7% per second. |
| Sonar and pursuit / phase 3 | Requests 0.6-s sonar telegraphs as HP crosses 10-percentage-point steps; the threshold tracker initially starts at 100%, so entering phase 3 can enqueue several past thresholds together. A chase branch requests +1 speed while the player has a mist mark. | **Partial:** the `mist_sonar` payload has no active resolver in the inspected telegraph path, and the mist-mark timer has no application path there. The configured 3-s mark and pursuit response must not be presented as a completed attack. |
| Hit-response teleport | Eligible hit paths check a 15% chance to reject the hit and shift the boss roughly two cells away from the player. Player-projectile handling consumes that projectile and displays `TELEPORT`. | Verify valid landing coordinates and consistent treatment across bullets, skills, and allied damage. A configured 0.7-s phase time is not evidence of an active invulnerability duration. |
| Long-range resistance | Damage paths contain an 80% damage multiplier for a distance test of at least five cells. | **Partial:** the distance reference differs by damage path; the projectile path measures projectile-to-boss distance at collision. Do not promise a consistent player-distance resistance until its origin and applicable sources are reconciled. |

**Fog and lanterns — Present/Partial:** Fog uses a configured six-cell player reveal radius and three lanterns with 60 HP and a 3.2-cell reveal radius. The renderer applies its own mask treatment, so configured opacity is not sufficient evidence of the final visibility. Current code has separate fog flags and lantern initialization paths; encounter acceptance must verify one intended lantern population, consistent navigation occupancy, and complete cleanup when the boss disappears. Destroyed lanterns must update their reveal and collision state together. Preserve the approved environment beneath the fog.

**BOSS-03 — P0, Required:** Complete or explicitly defer Mistweaver's storm resolution, sonar/mark behavior, and intended silence behavior before player-facing descriptions claim them. Document the approved result for each ability rather than treating the existence of constants or telegraph requests as proof of gameplay. Phase changes must define how shared cooldowns and already queued attacks carry over.

### 8.5. Shared boss presentation, rewards, and persistence

- **BOSS-04 — P0, Required:** Give each active attack a clear warning, dangerous interval, and recovery/expiry state. Render warnings in the same world position and footprint as their damage. Differentiate acid, mist, door hazards, and player paint; ground-network illumination must not look like an attack indicator. Preserve the established arena art and deterministic layout.
- **BOSS-05 — P1, Required.** Show name, HP, shields, phase and exceptional states. Use encounter-specific thresholds, including Mistweaver’s 70% and 35% transitions. Distinguish absorption, evasion, healing and HP loss.
- **BOSS-06 — P0, Required:** Preserve shared hazard semantics. Overlapping pool processing currently uses the strongest overlapping DPS and slow rather than summing every pool. Pool contact refreshes a 2-s lingering damage timer at 60% of the selected pool DPS and a short slow tail. Verify the subsequent damage path, fractional accumulation, and expiry when leaving a pool, pausing, or transitioning stages.
- **BOSS-07 — P0, Required:** Apply vulnerability, player prop boss coefficients, allied targeting, shield overflow, and kill ownership consistently. Boss identity must survive reconstruction so boss-only rules continue to apply. Illusions and summoned adds must not accidentally receive boss rewards solely because they belong to a boss encounter.
- **BOSS-08 — P0, Required:** Resolve boss death once across player shots, ground effects, skills, and companions. Current death paths include two healing pickups for a boss and ordinary coin/XP handling with boss-specific branches. The configured 24–36 boss-loot constants are not used by the inspected common coin-roll helper; do not promise guaranteed loot in that range. Approve exact reward amounts and verify every death route before claiming parity. No exclusive prop drop, path unlock, or narrative ending is established by these boss classes alone.
- **BOSS-09 — P0, Required.** Specify cleanup of bodies, bars, summons, attacks, telegraphs, fog and twin links on death, timeout, retry and load. Record actual boss deaths before cleanup. Removing an actor at timeout cannot award a kill.
- **BOSS-10 — P0, Required:** Audit boss save/retry fidelity. The current general enemy snapshot records basic enemy fields but does not explicitly capture the full boss state below. Required state includes boss class/type/name, health/shields, phase, cooldowns, active dash direction/timer, rain/sonar threshold cursor, charge/enrage guards, twin identity/link, clone/add ages, active projectiles and hazard payloads, fog/lantern state, and reward/death guards. Restore a consistent encounter or document a deliberate reset policy; neither ordinary enemy reconstruction nor value sanitization alone proves boss continuation.
- **BOSS-11 — P1, Required:** Maintain an asset/feedback inventory for each boss: body and movement, spawn, attack startup, active attack, recovery, hit/shield response, healing, death, phase change, and unique state cues. Include Corruptlings, Mistlings, illusions, acid/mist pools, doors, rings, sonar, lanterns, and enrage. Mark existing fallback visuals and missing animation/audio explicitly; do not label every configured ability as having finished art.

### 8.6. Boss acceptance matrix

These are future native-desktop acceptance checks, not tests performed for this documentation update. Current behavior gaps above must be resolved or deliberately deferred before their associated feature is accepted.

| ID / priority | Scenario | Pass condition |
| --- | --- | --- |
| BOSS-A01 / P0 | Enter Stages 5, 10, 15, 20 and 25, then repeat with crowded spawns. | Correct type, count and initial health. No missing, duplicated or obstructed guardian or invalid player placement. |
| BOSS-A02 / P0 | Cross Memory Devourer's 70%, 40%, and 10% boundaries, then heal across a boundary. | Phase and actual attack cadence follow the approved rules; shared cooldown/speed writes do not contradict the specification; threshold attacks execute the intended number of times. |
| BOSS-A03 / P0 | Observe spit, dash, rain, summons, Corruptling deaths, and fusion around obstacles. | Warnings match damage geometry; dash respects intended movement exceptions and bounds; expired/dead adds cannot heal or trigger damage repeatedly. |
| BOSS-A04 / P0 | Kill either twin first; deal simultaneous lethal damage; save/reload after enrage. | One survivor transition where applicable, no resurrection of a dead partner, no repeated heal/multiplier, correct two-bar to one-bar transition, and no duplicate rewards. |
| BOSS-A05 / P0 | Cross Mistweaver's 70% and 35% boundaries, including a large burst that skips thresholds and subsequent healing. | Correct phase selection and UI ticks; cooldown carryover is defined; storm/sonar requests resolve only according to the approved completed behavior. |
| BOSS-A06 / P0 | Run full radial volleys, blade strips, blinks, and hit-response teleports in open and blocked terrain. | Intended shot count/timing/damage, readable dodge space, valid teleport destinations, consistent hit rejection, and no unexplained invulnerability. |
| BOSS-A07 / P0 | Spawn/kill illusions and Mistlings with each supported damage source; fill nearby clone spawn cells. | Clone generation terminates safely, add death effects occur once, healing follows living/consumed state, and adds do not generate boss rewards. |
| BOSS-A08 / P0 | Start, end, retry, and resume Mistweaver's fog encounter; destroy lanterns. | Intended lantern count, matching reveal/collision state, readable hazards, and complete fog cleanup without altering the approved environment baseline. |
| BOSS-A09 / P0 | Compare near/far damage, shields, vulnerability, D.O.T., explosions, turrets, and Eidolon across all five encounters. | Correct source-specific rules and feedback; no accidental bypass of boss modifiers or inconsistent distance origins after those rules are approved. |
| BOSS-A10 / P0 | Kill a boss or let the survival timer expire while hazards, summons, and rewards are pending. | Correct result under current survival rules, one reward settlement for each actual death, defined cleanup, and no implicit campaign unlock or ending. |
| BOSS-A11 / P0 | Save/resume during dash windup, a volley, a phase threshold, enrage, or fog; compare with retry/new run. | Encounter identity and required state follow the documented persistence policy without free heals, skipped attacks, duplicate drops, or lost twin links. |
| BOSS-A12 / P1 | Observe each attack cycle and phase in its native chapter with a dense build. | Readable actors, safe areas, health bars and audio cues at the agreed performance target. |
| BOSS-A13 / P0 | Hit Leviathan across multiple segments, a dive and the half-health transition. | One hit per projectile against valid parts. A change of form cannot trigger a defeat. |
| BOSS-A14 / P0 | Reach the second half of Archon’s fight. Compare a kill, timeout and death with a resumed attempt. | Strike warnings preserve escape routes. Only a successful Stage 25 opens Endless. |

### 8.7. Stage 20 · Vesper / 利维坦

**Present.** Vesper starts at 14,100 HP as the Tide Serpent and becomes the Abyssal Leviathan at half health. Both forms are one guardian. Read the bite, jet, vortex and sweeping blade through their windups. Direct projectile hits on the exposed head deal 1.5× damage and body or tail hits deal 0.75×. A piercing shot can hit this guardian once. Dive and transformation windows protect it. The standalone untimed duel is a separate test mode.

### 8.8. Stage 25 · Archon / 终时执政官

**Present.** Archon starts at 18,200 HP. Radial volleys leave two opposing lanes open. Delayed strikes avoid those lanes. At half health the cadence increases and a strike can target the player outside them. Stage 25 follows the campaign timer.

**Proposed encounter revision.** Disabling both hands would bring Archon down and expose a vulnerable core. Depleting the core would kill the boss. A later phase could cut away parts of the arena to restrict movement. Phase timing, remaining safe space and retry restoration need review. This proposal does not change the current encounter or introduce a sixth boss.

## 9. Chapter environments and preserved assets

Stage number selects one of five environments (§8.1). The independent gameplay domain controls modifiers and network color (§5 and ENV-03). The A1–A8 inventory below documents the preserved **Fractured Depths** baseline, historically called Region 04. It describes the cracked-stone platform above the violet abyss. See [Props](Props) for that design’s original details.

| Asset group | Required role | Current boundary |
| --- | --- | --- |
| A1 — Cracked slate ground | Readable, mostly flat stone floor with irregular slabs and fine fractures. | Preserve the approved production floor and world alignment. |
| A2 — Neural synapses | Branching ground conduits, selected major junctions, subdued secondary branches, and sparse glints/halos. | Preserve `5184282` geometry; asynchronous light breathing only. The reference's cyan/growth wording does not override current palette/motion decisions. |
| A3 — Pale breakable wall | Pale masonry, clear damage states, destruction feedback. | Keep current wall assets and collision footprints. |
| A4 — Permanent root-wall | Dark stone and knotted roots distinguish solid obstacles. | Keep approved height families, root overhang, and depth ordering. |
| A5 — Cavern cliff/root rim | Clearly bounded platform above the abyss. | Decorative cliff roots do not create hidden walkable paths or collision. |
| A6 — Distant abyss pillars | Layered depth, distant formations, violet light, haze, and camera parallax. | Preserve the approved backdrop and cached behavior. |
| A7 — Neural lotus landmark | A memorable distant violet bloom with radiating branches in the reference. | Reference role; do not claim a separately completed lotus asset or replace the approved background. |
| A8 — Lilac biolights | Sparse edge growth and rooted rubble. | Preserve combat readability; decorative additions must not add unannounced collision. |

**ENV-01 — P0, Present:** Procedural layouts must provide usable player routes, valid spawns, readable obstacle groups, and correct handling of wall removal. Preserve saved layouts rather than regenerating them merely to match a newer art pass.

**ENV-02 — P0, Present:** Network layout must remain deterministic and stable after wall destruction, camera movement, and save/resume. Seed and initial obstacle context must survive persistence.

**ENV-03 — P0, Present:** Preserve approved ground-network palettes: Wind cyan-blue, Forest purple, Fire red, Stone pale gold/yellow. `Bastion of Stone` / `Mountain` are retained identifiers. These are existing modifier/palette settings, not authorization to produce additional regional asset sets.

**ENV-04 — P0, Required:** Judge illumination in actual desktop scenes through a full breathing cycle, including dim, rising, peak, and falling states. Most branches remain subdued; no uniform neon, traveling particles, or moving geometry.

**ENV-05 — P1, Required:** Maintain an asset inventory with source/provenance, production path, transparency, dimensions, anchors, collision relationship, animation frames, and active/fallback/reference status. Missing optional art may use a controlled fallback; a release must include all required assets.

Additional regions remain deferred until each region's art and asset set are finalized. Do not reintroduce the removed five-region atlas descriptions as active production requirements.

## 10. UI, onboarding, and accessibility

| Surface | Present foundation | Completion requirement |
| --- | --- | --- |
| Intro/title | Neural-themed animated/menu presentation and music. | Clear title, responsive transitions, understandable start/continue distinction, and an approved skip/intro policy. |
| Instructions | Movement, survival timer, auto-fire, Bandits, shop, and pause guidance. | Add targeted-skill instructions, rebinding-aware prompts, shield/HP meaning, pickups, and companion basics. |
| Gameplay HUD | Health, shields, XP/progression, timer, resources, skills, bosses, and companion feedback. | Readable hierarchy at supported resolutions; urgent information survives dense effects and tall-wall occlusion. |
| Level-up | Paused choice overlay. | Legible eligible choices, correct caps, and no time loss or duplicated selections. |
| Shop | Offers, pricing, ownership, locks/rerolls, companion toggle, next-stage flow. | Current/next values, path labels, disabled reasons, debt/payout information, and clear navigation. |
| Pause | Player stats, owned props, descriptions, and run navigation. | Distinguish base values from bonuses; show companion and temporary-state information consistently. |
| Settings | BGM/effects volume, controls, and save export. | Persist intended preferences, handle unavailable audio gracefully, and confirm meaningful actions. |
| Results | Stage success/failure and follow-up actions. | Clear outcome, earned resources/progression where applicable, and unambiguous Retry, New Run, Home, and Exit semantics. |

- **UI-01 — P0, Required:** No required text, buttons, tooltips, or panels may clip or become unreachable at the approved minimum resolution and OS display scale. Those targets remain to be selected.
- **UI-02 — P0, Required:** Use text, shape, and icons alongside color for enemy warnings, prop paths, cooldown readiness, and downed states.
- **UI-03 — P1, Required:** Provide accessible text contrast, readable font sizes, predictable focus, and clear selection/disabled states. Audit keyboard access to critical menu actions.
- **UI-04 — P1, Decision:** Specify reduced flashes, reduced screen motion, text scaling, and other accessibility settings to include in the desktop release. These are not established current options.
- **UI-05 — P1, Required.** Preserve existing English and Simplified Chinese UI support. Check chapter names, encounter names, result labels and future skippable subtitles in both languages, including rebound inputs.

Acceptance: a first-time player can start, understand the timer objective, move, use both skills, choose an upgrade, purchase an item, pause, and resume without external explanation. Validate instructions with the actual behavior, not solely by reviewing their wording.

## 11. Audio and audiovisual feedback

The project contains background music, effects playback, mixer initialization/fallback logic, volume settings, and audio analysis used by neural/menu presentation.

- **AUD-01 — P0, Present:** Music and effects volume controls must affect their intended channels and survive supported transitions without unexpected volume resets.
- **AUD-02 — P0, Present:** Menu/combat music and important skill effects must start, stop, pause, or resume consistently. Re-entering a menu must not create stacked tracks or leaking playback resources.
- **AUD-03 — P0, Required:** An unavailable audio device or optional analysis dependency must not make the game unplayable; communicate actionable startup failures when required resources are missing.
- **AUD-04 — P1, Required:** Maintain a sound inventory for player attacks/skills, impacts, pickups, purchases, level-ups, enemy telegraphs, boss phases, companion evolution/downing, results, and UI actions. Mark missing cues explicitly.
- **AUD-05 — P1, Required:** Mix dense encounters so warnings and important feedback remain distinguishable; essential information also has a visual cue.

Acceptance: repeated gameplay/menu transitions do not duplicate audio; settings apply immediately as intended; mute works; audio failure leaves a responsive visual game; asset distribution rights are recorded.

## 12. Saves, restart, and state integrity

Desktop persistence uses JSON with atomic replacement. The source includes progress saves, versioned combat snapshots, input sanitization, pending-shop restoration, level-start baselines, and save export. Not every transient combat field is visibly represented in the general snapshot format; complete resume fidelity requires a field-by-field audit.

| ID | Requirement | Status / priority | Acceptance condition |
| --- | --- | --- | --- |
| SAVE-01 | Preserve run stage, player progression, currency, props, consumables/debt, biome state, shop offers/locks, and equipped companion progression. | Present / P0 | Load restores the same meaningful choices and values without reapplying bonuses. |
| SAVE-02 | Resume in-level state according to an explicit snapshot contract. | Partial / P0 | Position, HP, timer, obstacles/items, network context, enemies, bullets, companion state, and any omitted transient fields have a tested restore/reset policy. |
| SAVE-03 | Audit boss phases, enemy shields/statuses, active player skills, hazards/paint, wave timing, and projectile metadata for resume fidelity. | Required / P0 | Each field is saved or intentionally reset with a documented player impact; resume cannot duplicate rewards or bypass core encounter rules. |
| SAVE-04 | Distinguish Retry Level, Continue, Home, Exit, and New Run. Restore the correct baseline for retries. | Present/Partial / P0 | Repeating a stage cannot farm purchases, currency, consumables, XP, or companion growth through unintended state carryover. |
| SAVE-05 | Validate malformed/old saves and preserve recoverable data where possible. | Present/Partial / P0 | Bad fields do not crash launch; unsupported versions and corruption have clear recovery behavior. |
| SAVE-06 | Export the current save with a useful filename and reported destination. | Present / P1 | Exported content represents current progress and can be inspected; import UI is a separate decision. |
| SAVE-07 | Define autosave/checkpoint timing, visible save feedback, and write-failure handling. | Required / P0 | The player knows the practical resume point; failed writes do not silently appear successful. |

Keep save identifiers stable. Renaming a display label must preserve legacy keys. Specify a migration before introducing incompatible fields. No cloud save, multiple-slot UI or permanent account progression is assumed.

**SAVE-08 · Proposed.** A campaign story record would need to distinguish individual guardian defeats from stage survival and preserve pending scenes across Continue. The current Endless flag and stage index cannot reconstruct those outcomes. See [§13.5](#story-save) before changing the save format.

<a id="13-story"></a>

## 13. Writer’s story and endings · 作家的故事与结局

**Story direction · 已讨论的方向** — 作家笔下的怪物进入了他的记忆。每场首领战结束后，镜头回到他的现实生活。五战全胜通向康复，存活到最后却未能全胜则延缓遗忘。第三条时间线待定。

**Production status · 制作状态** — 桌面版已实现第 3 节的战役流程。以下序章、战后 CG、剧情存档和结局均未实装。 签名、家人、对白和镜头均为提案。剧本定稿和中英本地化另行确认。

### 13.1. Prologue · 最后一场签售会

**序章设定。** 一位享誉盛名的作家在最后一本书的签售会上宣布退休。两年后，镜头切到医院，他被确诊患有阿尔茨海默病。玩家以治疗代理的身份进入他的大脑。

**开场分镜提案。** 最后一位读者把一本翻旧了的海洋小说推过来，书签正夹在画着利维坦的那一页。作家翻到扉页，一边问对方的名字，一边熟练地签下自己的名字。快门声停了。两年后，医院里，同一只手握着笔。医生把表格往他面前挪了一点。他看着签名栏，迟迟写不出第一笔。笔尖洇开的一点墨，接入第一章的神经网络。

**脑内世界。** 他记得小说里的海，却渐渐想不起自己曾坐在谁身边，写下那片海。现实经历和虚构情节混在一起，书里的角色、地方和危险开始占据同一段记忆。利维坦来自他写过的海洋故事。战斗结束后，那条龙依然可以留在书里。玩家想帮他找回的是“这个故事是我写的，我还记得最先把它读给了谁”。

**写作约束（提案）。** 每位首领都要能追溯到一本书中的片段，以及一段他与他人共同经历的往事。先让玩家在现实中接触到线索，再让它在脑内出现。序章里的书签可以在第四章被家人取下，翻回那一页。玩家由此认出利维坦，无需另加一段解释它来历的旁白。

### 13.2. Chapter scenes · 五章战后短片（CG）

**STORY-01 · Proposed.** 每章围绕一个具体问题。战斗结束后回到同一个现实场景，让一句话或一个动作随战果改变。五章从记得作品，走到认出自己。每行是同一场戏的三种演法，单次结算只播放其中一种。“存活但未击败”对应的暂时维持是为现有计时通关规则补充的提案。

| 关卡与记忆 | 击败首领并存活 · Recovered | 存活但未击败 · Held | 战败 · Setback |
| --- | --- | --- | --- |
| **05 沉没档案馆** · 他还记得第一本书吗？记忆吞噬者正在吃掉开头。 | 家人翻开一本旧书。他没看书页就念出了第一句。 | 他认得封面，等家人读出开头才跟着念了几个字。 | 他把书递回去，问“这是谁写的？” |
| **10 破碎深渊** · 他还认得来读书的人吗？织雾者让熟悉的声音找错了面孔。 | 门还没打开，他听见脚步就叫出了家人的名字。 | 他往旁边挪了挪，给来人让座，却叫不出名字。 | 他客气地问来人是不是也在排队等签名。 |
| **15 生息菌境** · 他还分得清两段往事吗？记忆双生把第一次投稿和最后一次签售叠在一起。 | 他从两张旧照片里挑出投稿那张，说“这时候还没人肯出我的书。” | 两张他都认得，先后顺序却要看背面的日期。 | 他指着退休签售的照片，担心稿子又被退了回来。 |
| **20 神经潮汐** · 他还记得利维坦从何而来吗？ | 家人故意念错一句。他笑着纠正“它是在等船回来。”停了一下又说“你小时候，总要我再念一遍。” | 他接得上利维坦的名字，却想不起曾把这个故事读给谁听。 | 他听到海浪的段落，伸手合上书，问“船上的人回来了吗？” |
| **25 灵膜圣所** · 他能把故事和署名连起来吗？终时执政官守住最后一刻。 | 他在扉页上独自签下全名。 | 他照着旧签名，一笔一笔地临摹。 | 他把笔推到家人面前，低声问“这里该写谁的名字？” |

**第 25 关的短片只交代当下，尾声才交代余生。** 例如，玩家在第 15 关只击败了双生中的一位，最后击败了执政官。作家此刻能独立签名，但五章合计只恢复了四段记忆，仍进入普通线。这样既保留最后一战的意义，也让早先的选择有后果。

### 13.3. Encounter settlement · 战果与过场

**STORY-02 · Proposed.** Explain both goals before the first guardian. Suggested prompt — “撑到倒计时结束即可过关。击败首领并活下来，帮他找回这段记忆。” Keep the timer visible. Resolve the actual combat result first. Use the same rules on fresh entry and Continue.

| Final campaign result | Scene and credit | Next destination |
| --- | --- | --- |
| Clear with all required guardians defeated in this attempt | Recovered · 该章记忆恢复. Record one chapter victory. | Stages 5, 10, 15 and 20 return to the regular result and shop. Stage 25 continues to the epilogue and final choices. |
| Clear with at least one required guardian alive | Held · 暂时维持. Record a clear with no chapter victory. | Same progression and shop rules as any clear. |
| Failed guardian attempt, including death after a kill but before the clear | Setback · 症状加重. Show the failed attempt without committing a chapter clear. | Existing failure flow with Retry or Home. |
| Ordinary stage, pause, manual restart, Home or quit without a battle result | No guardian scene and no new story credit. | Follow §3 and §12. |

**STORY-03 · Proposed.** Count confirmed deaths of the scheduled guardians in this attempt, including valid ally kills. Stage 15 requires both twins and grants one victory. Mistweaver’s illusions, summoned enemies, dives, transformations, an interrupted attack, despawning and cleanup never count. A missing spawn or missing history is an unknown result requiring recovery. Never infer victory from an empty arena.

### 13.4. Endings · 三条时间线

| Route | Campaign condition | Narrative payoff |
| --- | --- | --- |
| **完美线 · Recovery** | Survive Stage 25 with victories in all five encounters, including both twins. | 在游戏的虚构世界里，他的症状逐渐好转，最终康复。镜头提案沿用开场的书桌。这一次，他写完署名，又在一张空白稿纸上写下新故事的第一句。 |
| **普通线 · More Time** | Survive Stage 25 with zero to four victories and a known result for every chapter. | 病情得到延缓，他和家人多了一段能一起读书的时间。多年后，他最终忘记了一切。家人再次读起海上的故事。他听得入神，问“后来呢？” |
| **第三条时间线 · Open** | Trigger, point of no return and interaction with Retry remain undecided. | 保留第三条线的位置。单次战败先表现为症状恶化。是否会走向独立终局、何时触发、最后一幕是什么，均待确认。 |

**STORY-04 · Proposed.** Resolve the epilogue once after the final chapter scene and before Endless gameplay. Use the five chapter results from this campaign only. Neither money, build, domain nor Endless score changes the outcome. Earlier README labels such as *Silent Collapse* and *The Empty Crown* remain historical ideas. The current last encounter is Archon.

<a id="story-save"></a>

### 13.5. Retry, Continue and presentation · 重试、续玩与播放

| ID | Proposed requirement | Decision or risk |
| --- | --- | --- |
| STORY-05 | On a successful chapter, save its outcome, pending scene and next destination together with settlement. Keep actual guardian deaths in a mid-stage snapshot. Resume pending playback before the next shop or Endless. | Today Stage 25 sets the Endless flag before the result menu. A future save must also preserve any pending epilogue. Skip or replay must never repeat rewards. |
| STORY-06 | Retry starts a new attempt. Retain earlier committed chapters. A failed attempt can show a setback without granting a victory. On a successful-stage retry, replace that stage’s result at most once per new clear. | Decide whether earlier failures prevent Recovery and whether a Stage 25 retry may revise a previously viewed ending. Never count two victories for one chapter. |
| STORY-07 | New Run clears run-specific story history. Practice jumps, the isolated trial and Endless cannot generate or rewrite campaign credit. | Keep saves without story records playable. Mark missing outcomes unknown until migration or a fallback has been approved. |
| STORY-08 | Offer skip and localized subtitles for the prologue, chapter scenes and epilogue. Freeze combat during playback. Skip leads to the same destination with the same recorded outcome. | The failure path can clear the active save. A setback must play from the attempt result without restoring a dead run. Permanent replay access remains open. |

### 13.6. Narrative acceptance · 剧情验收用例

| Test | Expected result once implemented |
| --- | --- |
| NAR-01 · Clear all five encounters with both twins dead. Repeat with one twin alive at timeout. | First run earns 5/5 and Recovery. Second earns 4/5 and More Time, even if Archon dies. |
| NAR-02 · Survive every guardian stage without a kill. | Five Held scenes, 0/5 and More Time. The campaign and Endless remain accessible. |
| NAR-03 · Kill the guardian early, then die before timeout. Retry and survive. | Setback, no first-attempt credit. Resolve the retry from its own evidence. No duplicate victory, currency or shop. |
| NAR-04 · Save after the first twin dies, during Leviathan’s transformation and after Stage 25 settlement. | Preserve the surviving twin, award no transformation kill and finish any pending scene before Endless. |
| NAR-05 · Skip every scene, replay a practice encounter, then enter Endless. | Story outcome matches uninterrupted campaign play. No practice or Endless credit. |
| NAR-06 · Death and timeout occur on the same update, on fresh and resumed runs. | Resolve one identical combat outcome before selecting a scene. Confirm precedence before implementation. |
| NAR-07 · Load a pre-story save at Stage 25. | Continue remains available. Unknown history cannot silently produce either a perfect record or five losses. |

### 13.7. Other deferred content

| Area | Deferred features from existing notes | Dependency |
| --- | --- | --- |
| Build-path progression | Higher-tier path unlocks, complete-path rewards, multi-path combinations. | One consistent path taxonomy and explicit thresholds/rewards; current props alone do not prove unlock logic exists. |
| Offense/status/crit | Bleeding Edge, Explosive Crits, Razor Focus, Frost Brand, Shock Relay. | Unique roles, proc rules, balance, feedback, and persistence. |
| Defense | Guardian Charm, Blood Pact, Retaliation Thorns, Shield Capacitor, Mirror Shell, Shardstorm, Retaliation Core. | Shield/damage order, caps, anti-loop rules, and clear risk/reward. |
| Economy | Black Market Pass, VIP Punchcard, Spoil Splitter. | Transaction order, payout limits, non-recursive reward generation, and shop UI. |
| Movement/control/paint | Time Dilation Boots, Sticky Tar Flask, Cleanse Step, Paint Converter and Phantom Dash. | Specify interactions with the existing Dash, Slipstream and ground effects. |
| Additional companions | Threadweaver, Bulwark Golem, Mender Sprite, Ember Hound, Frost Raven, Pack Tactics. | Individual design review, supernatural art, evolution progression, roster/loadout UI, and summon interaction rules. |
| Additional regions | Environments beyond the five current chapters. | Separate approval of gameplay, narrative role and assets. |

Threadweaver's mechanical appearance was rejected and its design is deferred. Do not treat that historical draft as approved art. Other summon drafts likewise require distinct tactical roles and their own approved forms; they must not simply duplicate Eidolon's attacks under new colors.

## 14. Technical, performance, and distribution requirements

The current production entry point is `main.py`, loading `ZGame.py` and the extracted `zgame` systems. Python/Pygame remains the desktop implementation. Prototype files, `unity_draft`, and older `core`/UI scaffolding are not evidence that a second production game must be completed.

| ID | Requirement | Status / priority |
| --- | --- | --- |
| TECH-01 | Maintain a reproducible desktop dependency setup and one documented launch path, with required assets resolved independently of the user's shell working directory. | Partial / P0 |
| TECH-02 | Separate simulation results from optional rendering density. Cached art, spatial queries, and VFX limits must not silently remove damage, rewards, or status effects. | Present/Required / P0 |
| TECH-03 | Preserve deterministic environment generation and saved layout context. Art randomness must not perturb gameplay randomness. | Present / P0 |
| TECH-04 | Avoid unbounded projectile, particle, damage-text, pickup, trail, hazard, and cache growth. Release expired actors and surfaces. | Present/Required / P0 |
| TECH-05 | Keep actionable error logs and graceful startup/failure handling. Distinguish missing required assets from optional fallback conditions. | Partial / P0 |
| TECH-06 | Choose the minimum desktop hardware, operating-system versions, supported display sizes/scales, and a representative maximum-load scene. | Decision / P0 |
| TECH-07 | Target smooth 60 FPS desktop play; measure complete update/render/present frame time, p95/p99 stalls, cold startup, and input responsiveness on the selected hardware. | Required; target unverified / P1 |
| TECH-08 | Produce a self-contained desktop distribution with versioning, dependency/license inventory, asset credits, writable save location, and clean install/update behavior. | Required / P1 |
| TECH-09 | Verify the distribution on a clean machine without the developer's project paths or Python environment. | Required / P1 |
| TECH-10 | Document local diagnostics and balance metrics; external telemetry requires a separate product/privacy decision. | Required / P1 |

The retained desktop shimmer report shows representative render costs above a 16.67 ms frame budget. Network rendering was relatively inexpensive; environment/background work remained a larger cost. Those measurements are historical and are not proof of a current 60 FPS release. Performance work must preserve approved visual behavior and be evaluated on actual desktop scenes.

## 15. Validation and release acceptance

This PRD was prepared by reading source and existing documentation. No game, build, benchmark, or test suite was run for this documentation task. Existing reports are historical evidence, not fresh validation.

### Acceptance matrix

| Gate | Required evidence |
| --- | --- |
| Full player journey | New Run → combat → level-up → clear → shop → domain roll → Continue. Test failure and retry, Stage 25 → Home → Continue, Stage 25 retry and the first two Endless rounds. |
| Combat correctness | Direct/projectile/area/DoT/summon damage, shields, wall hits, status expiry, critical hits, single death/reward resolution, and proc-chain bounds. |
| Progression/economy | Purchase/cap/discount/lock/reroll cases, XP choices, pickup limits, debt/interest/bounty settlement, and no re-entry/retry duplication. |
| Encounters | All five scheduled fights, twin enrage, Leviathan transformation, Archon lanes, Bandit outcomes, hazards and resume. Apply §13.6 only when story work enters production. |
| Summons | All Eidolon levels, harvest caps/lifetime, storage/downing/reconstruction, beam, moving-viewport Procession, and turret placement/targeting. |
| Environment | Actual center/edge scenes, multiple seeds, camera movement, tall-wall occlusion, destruction, save/resume alignment, and a complete asynchronous breathing cycle. |
| UI/accessibility | Supported resolutions/scales, readable text/contrast, icons plus color, bindings, targeting instructions, disabled states, and menu accessibility. |
| Persistence | Fresh and older saves, malformed data, interrupted/failed writes, pending-shop saves, repeated resumes, and restart baselines. |
| Stability/performance | Representative dense combat and at least a 30-minute desktop session; no crashes, accumulating state, or uncontrolled memory growth. Record frame-time distributions and hardware. |
| Distribution | Clean-machine launch, bundled assets/audio, writable saves, version identification, credits/licenses, export, and safe update behavior. |

Existing verification tools include `tools/verify_bullet_runtime.py`, `tools/verify_game_state_runtime.py`, `tools/verify_environment_runtime.py`, and `tools/verify_vessel_network.py`. Desktop preview/review tools and the retained captures support visual review. The dedicated Eidolon verification/playtest scripts and their dependent illumination playtest were removed during the 2026-11-19 cleanup; the summon acceptance requirements remain applicable. Tool availability is not an acceptance result; use only the relevant native desktop paths when future verification is authorized.

Automated correctness checks alone cannot close visual acceptance. Review actual rendered scenes through a full breathing cycle. The user retains final artistic acceptance of Region 04.

Suggested product measures for future playtests: first-run instruction comprehension, successful use of both skills, deaths by source/stage, time to first upgrade, shop purchase/skip distribution, build diversity, boss engagement, summon contribution/downing, save-resume success, frame-time distribution, and crash-free session length. Numerical targets require baseline data; none are invented here.

## 16. Proposed delivery sequence

| Milestone | Scope | Exit condition |
| --- | --- | --- |
| M0 — Requirements alignment | Resolve naming, win/retry semantics, current source/spec mismatches, and the desktop target. | Decisions recorded and feature statuses agreed; no implied approval of deferred content. |
| M1 — Reliable playable baseline | Core loop, combat, current catalog, Eidolon/turrets, economy, menus, and saves. | P0 correctness and persistence gates pass with the current art preserved. |
| M2 — Region 04 acceptance | Only specifically requested refinements to the selected environment baseline. | Actual desktop visual review, full breathing cycle, world alignment, and accepted art/assets. |
| M3 — Desktop release readiness | Onboarding, UI/accessibility polish, audio completeness, performance, distribution, and release documentation. | Approved platform targets and release acceptance matrix satisfied. |
| M4 — Content expansion | Approved story scenes, endings, props, companions or further chapters. | Each addition has explicit scope, assets, balance, persistence and acceptance evidence. |

This document sets no delivery dates or production commitments. The campaign and Endless are playable. Scheduling the story layer requires decisions on retries, the third route and older saves.

## 17. Open decisions and known documentation gaps

| Decision/gap | Why it matters | Current handling |
| --- | --- | --- |
| Release title | Studio and desktop spellings differ. | Preserve the existing title until the naming review (§1.6). |
| Third story route | Two outcomes have conditions. A failed attempt currently allows retry. | Keep the third route open. Do not turn a single death into an ending. |
| Retry and finality | Stage 25 can be retried after success. | Decide whether failures affect the perfect route and when an ending becomes final (§13.5). |
| Legacy saves and last-frame conflicts | Missing guardian history or a simultaneous death and timeout can change the ending. | Approve migration and precedence after comparing fresh and resumed runs. |
| Story production | The premise is defined. Scene details, dialogue, length and localization remain drafts. | Review one complete chapter with all three outcomes before producing the rest. |
| Prop balance conflicts | Some `Props` rows differ from catalog/settlement code, including Shady Loan and Wanted Poster. | Current source describes current behavior; reconcile exact values before final balance approval. |
| Path taxonomy and unlock rewards | README protocol names and `Props` path tags are not a complete implemented unlock system. | Use existing item behavior; defer new progression gates until specified. |
| Snapshot fidelity | General snapshots do not visibly enumerate every boss, hazard, projectile, and skill field. | Require a field-level persistence audit before claiming exact combat resume. |
| Accessibility and display targets | Release-readable UI needs defined resolutions, scale, and input coverage. | Record as requirements/decisions rather than existing options. |
| Performance and hardware baseline | Prior timings do not establish whole-loop 60 FPS. | Select a target machine and validate native presentation under representative load. |
| Desktop package, save location, and update policy | Source execution is not equivalent to a distributable product. | Require clean-machine packaging and compatibility checks. |
| Final asset/audio coverage and rights | A reference sheet is not a completed production inventory. | Maintain active/fallback/reference status and provenance before distribution. |

## 18. Source map and maintenance

| Source | Use in this PRD |
| --- | --- |
| [Project direction](../AGENTS.md) | Desktop scope, palettes, selected baseline, preservation, and visual acceptance. |
| [Props](Props) | Region 04 description, detailed prop/summon designs, pending path/UI requirements, and deferred catalog. |
| [README](../README.md) | Fictional setting, broad product vision, proposed protocols and endings; not implementation proof. |
| [main.py](../main.py), [ZGame.py](../ZGame.py), [app flow](../zgame/app_flow.py) | Launch, constants, skills/upgrades, timed loop, transitions, and restart behavior. |
| [World generation/pathing](../zgame/worldgen_pathing.py), [spawn logic](../zgame/spawn_logic.py) | Layout, routing, stage configuration, threat budgets, and boss scheduling. |
| [Enemy core](../zgame/enemy_core.py), [bosses](../zgame/enemy_subclasses.py), [hazards](../zgame/hazards.py) | Enemy roles, boss mechanics, and hazard foundations. |
| [Player projectiles](../zgame/player_projectiles.py), [game state](../zgame/game_state.py), [paint](../zgame/paint.py) | Combat effects, status/ground systems, and state integration. |
| [Player/entity core](../zgame/entity_core.py) | Bone Plating regeneration and level-entry reset behavior. |
| [Shop catalog](../zgame/shop_support.py), [shop UI](../zgame/shop_ui.py), [domain die](../zgame/domain_die.py) | Item IDs, caps, offers, settlement and automatic domain roll. |
| [Summons](../zgame/summons.py), [summon VFX](../zgame/summon_vfx.py), [turrets](../zgame/turrets.py) | Allied actors, current Eidolon balance, abilities, persistence, and presentation. |
| [Menu flow](../zgame/menu_flow.py), [screens](../zgame/screens.py), [persistence](../zgame/persistence.py) | User journey, settings, results, saves, and export. |
| [Audio runtime](../zgame/audio_runtime.py), [asset paths](../zgame/paths.py), [requirements](../requirements.txt) | Playback, resource resolution, and dependency foundations. |
| [Environment assets](../assets/sprites/environment/README.md), [desktop shimmer report](../docs/region04-desktop-shimmer-validation.md) | Preserved baseline, historical visuals and performance limits. |
| [Chapters](../zgame/chapters.py), [landmarks](../zgame/landmarks.py), [localized names](../zgame/locale_ui.py), [studio handbook](../studio/PROJECT_STATUS.md) | Chapter order, localized labels, landmarks and current desktop decisions. |
| [Guardians](../zgame/sovereigns.py), [Dash](../zgame/resonance.py), [Vesper](../zgame/vesper.py), [desktop handoff](../docs/next-session.md) | Stage 20 and 25, collision rules, controls and trial scope. |
| [Endless](../zgame/endless.py), [practice](../zgame/dev_panel.py) | Mode boundaries and progression. |
| Creative direction · 2026-12-31 | Writer, retirement, diagnosis, fictional origins, post-boss scenes and two defined routes. Scene examples and unresolved rules are marked separately in §13. |

Update this PRD when an approved decision changes scope or a feature's state. A feature moves from Present/Partial to accepted only with relevant functional evidence and, for art, actual desktop visual review. Keep detailed tuning in the maintained feature specification/source rather than duplicating conflicting formulas across documents.
