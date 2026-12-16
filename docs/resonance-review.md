# Neural Resonance B / 神经共鸣 B

Desktop design review, 2026-12-15. Only the first section describes current shop behavior. All recipes, costs in Shards and new UI are proposals.

桌面版设计评审。第一部分记录当前商店。共鸣配方、碎片消耗与新界面均为提案，尚未实装。

[English tree](../output/pdf/Tree-EN.png) · [中文共鸣树](../output/pdf/Tree-ZH.png) · [Shop / 商店](../output/pdf/Shop-Paths.png) · [Audio / 试听](../output/audio/Resonance-Audition.wav)

## 1. Current shop / 现有商店

26 items and one service. Offers normally have four slots. Every third visit includes an eligible Eidolon, even on a reroll. Four locked offers can push it into a fifth slot. Base prices below vary at checkout with stage, holdings and discounts. Shady Loan lists at 0 but costs 1 after the minimum.

26 件道具与 1 项服务。通常四个商品位，每第三次进店会保底提供符合条件的幻灵，刷新后仍保留。若四格均锁定，幻灵可出现在第五格。下列基价受关卡、持有量和折扣影响。黑市借贷基价为 0，最低实付 1 金币。

Existing path scores add owned levels to each tag. The 2 and 4 point thresholds describe progress. Neither threshold checks a particular recipe.

当前流派分数按每个标签累加已持有道具等级。2 分与 4 分描述流派进度，均不检查特定共鸣配方。

### Bullets and Blast / 弹道与爆破

| Item / 道具 | Base / Cap 基价与上限 | Path / 流派 | English | 中文 |
|---|---|---|---|---|
| Piercing Rounds 穿透弹 | 12 / 5 | Ballistic 弹道 | Each rank lets a player shot pass through one extra enemy. A hit can spend both a pierce and a bounce. | 每级让玩家子弹多穿透一个敌人。同一次命中可能同时消耗一次穿透和一次弹射。 |
| Ricochet Scope 弹射瞄镜 | 14 / 3 | Ballistic 弹道 | Each rank adds one bounce. On hitting a wall or enemy, the shot turns toward the nearest eligible living enemy. | 每级增加一次弹射。击中墙壁或敌人后，子弹转向最近的有效存活目标。 |
| Shrapnel Shells 破片弹 | 16 / 3 | Ballistic 弹道 | Bullet kills have a 25/35/45% chance to scatter 3 or 4 fragments. Each deals 40% of the HP actually lost on the final hit. Fragments cannot split again. | 子弹击杀有 25/35/45% 概率产生 3 至 4 枚破片。每枚造成致命一击实际扣血量的 40%，溢出伤害不计，破片不会再次分裂。 |
| Explosive Rounds 爆裂弹 | 18 / 3 | Ballistic 弹道 | Bullet kills deal 25/35/45% bullet damage around the victim within 0.65/0.8/0.95 tiles. Bosses take half of the splash damage. | 子弹击杀时，在目标周围 0.65/0.8/0.95 格内造成子弹伤害的 25/35/45%。首领受到的爆炸伤害减半。 |
| Solar Lens 日耀透镜 | 14 / 3 | Ballistic 弹道 | Each rank adds 20% Blast damage against enemies and destructible obstacles. This upgrade does not increase ordinary bullet damage. | 每级使爆破对敌人和可破坏障碍的伤害提高 20%。普通子弹伤害不变。 |

A 40-damage shot that kills an enemy with 10 HP yields 4 damage per fragment if the split triggers. Blast has its own upgrade.

一发 40 伤害的子弹击杀剩 10 血的敌人，若触发破片，每枚只造成 4 点伤害。爆破单独升级。

### Turrets and status effects / 炮塔与异常

| Item / 道具 | Base / Cap 基价与上限 | Path / 流派 | English | 中文 |
|---|---|---|---|---|
| Auto-Turret 环绕炮塔 | 14 / 5 | Turret 炮塔 | Each rank adds one orbiting gun. It fires independently for 4 base damage every 0.9s at 80% range. Its shots skip player bullet effects. | 每级增加一座环绕炮塔。独立射击，基础伤害 4，间隔 0.9 秒，射程为玩家的 80%。不触发玩家子弹特效。 |
| Stationary Turret 固定炮塔 | 14 / 99 | Turret 炮塔 | Each rank adds one solid turret on a random free tile each stage, space permitting. Same firing stats as the orb. Shots can trigger DoT, fragments and explosions. | 每级增加一座固定炮塔，每关随机部署在空格，空间不足时少放。占据地块，射击参数同环绕炮塔，可触发侵蚀、破片和爆炸。 |
| D.O.T. Rounds 侵蚀弹 | 20 / 3 | Status 异常 | Eligible hits apply 10/16/22% bullet damage every 0.5s for 2.5/3/3.5s. Stack limit 1/1/2. Bosses take 70% of each tick. | 有效命中每 0.5 秒造成子弹伤害的 10/16/22%，持续 2.5/3/3.5 秒，最多 1/1/2 层。首领承受每跳伤害的 70%。 |
| Curing Paint 凝固涂层 | 12 / 3 | Status 异常 | Moving leaves damaging ink for 2/3/4s. Every 0.5s it deals 4/6/8% scaled by intensity. Only the strongest overlap counts. Bosses take 70%. Disabled in Fire. | 移动留下墨迹，持续 2/3/4 秒。每 0.5 秒按强度造成 4/6/8% 伤害。重叠取最强值，首领承受 70%。火域禁用，不提供治疗。 |
| Ground Spikes 地刺 | 18 / 3 | Status 异常 | Moving drops single-use spikes for 3/4/5s, up to 6/10/14. They deal 30/40/50% damage and slow by 5% for 1s. Each purchase multiplies your speed by 0.96. | 移动布下一次性地刺，持续 3/4/5 秒，上限 6/10/14。命中造成 30/40/50% 伤害并减速 5%，持续 1 秒。每次购买自身移速乘以 0.96。 |
| Mark of Vulnerability 易伤印记 | 22 / 3 | Status 异常 + Ballistic 弹道 | Every 5/4/3s mark an unmarked boss, then elite, then ordinary foe in priority order. Eligible hits gain 15/22/30% for 5/6/7s. Blast, ink and DoT ticks are excluded. | 每 5/4/3 秒标记一个未标记目标，依次优先首领、精英、普通敌人。有效命中增伤 15/22/30%，持续 5/6/7 秒。爆破、墨迹及侵蚀跳伤除外。 |

Neither turret inherits piercing or bounce counts. Fixed shots currently count as player shots for several effects. Keep this difference visible until it is reviewed.

两种炮塔都不继承穿透和弹射次数。目前固定炮塔的子弹按玩家射击触发部分特效。应先确认是否保留该差异。

### Shields and Dash / 护盾与冲刺

| Item / 道具 | Base / Cap 基价与上限 | Path / 流派 | English | 中文 |
|---|---|---|---|---|
| Carapace 甲壳 | 6 / No cap 可重复 | Shield 护盾 | Gain 20 shield HP per purchase. Its displayed rank is remaining HP divided by 20, rounded up. Damage drains Stone, then Bone, then Carapace, then health. | 每次购买获得 20 点护盾。显示等级为剩余盾值除以 20 后向上取整。受击依次消耗山域护盾、骨甲、甲壳，最后扣生命。 |
| Bone Plating 骨甲 | 12 / 5 | Shield 护盾 | Gain 2 plating per rank every 6s. Each purchase multiplies speed by 0.98. At rank 5, any remaining plating can absorb a full hit for up to 2 plating. | 每 6 秒获得等级乘以 2 的骨甲。每次购买移速乘以 0.98。满级时只要还有骨甲，最多消耗 2 点即可抵消整次攻击。 |
| Aegis Pulse 圣盾脉冲 | 28 / 5 | Shield 护盾 | Cooldown advances with shields up. Emit 1/2/3/3/3 waves, 0.35s apart, each dealing 30/45/60/80/100% max HP. Radius 100 to 180 px. Cooldown 4 to 1.5s. | 有盾时才推进冷却。每轮 1/2/3/3/3 波，间隔 0.35 秒，每波造成生命上限的 30/45/60/80/100% 伤害。半径 100 至 180 像素，冷却 4 至 1.5 秒。 |
| Slipstream 逐风 | 13 / 3 | Shield 护盾 | Each rank cuts Dash cooldown by 0.6s, from 8s to 6.2s at rank 3. Dash follows your movement for up to 4.5 tiles, stops at walls and grants 0.32s immunity. | 每级使冲刺冷却缩短 0.6 秒，从 8 秒降至满级 6.2 秒。沿移动方向冲刺最多 4.5 格，遇墙停止，无敌 0.32 秒。 |

At rank 5, normal Bone regeneration grants 10 plating. Losing the last Carapace point erases its visible rank. Buying a shell and still having shield HP are distinct conditions.

五级骨甲每次正常生成 10 点。甲壳盾值耗尽时显示等级消失。“本局买过甲壳”和“仍有甲壳盾值”是两个条件。

### Summons and support / 召唤与辅助

| Item / 道具 | Base / Cap 基价与上限 | Path / 流派 | English | 中文 |
|---|---|---|---|---|
| Eidolon 幻灵 | 18 / 6 | Summoner 召唤 | Fires 1/3/3/3/3/5 seekers every 1.25s. From rank 3, its kills add 1% damage and max HP each, capped at 100%, then 200% at rank 6. Falling clears growth and charge. | 每 1.25 秒发射 1/3/3/3/3/5 枚追踪弹。三级起自身每次击杀增加 1% 伤害和生命上限，上限 100%，六级提升至 200%。倒下清空成长与充能。 |
| Sunwing 曦羽 | 18 / 3 | Summoner 召唤 | While equipped, strikes a visible enemy within 7 tiles for 24 damage per rank every 1.7s. Solid cover blocks its attack. | 出战时每 1.7 秒攻击 7 格内视线可达的敌人，每级造成 24 点伤害。实体障碍会挡住攻击。 |
| Tideveil 潮幕 | 22 / 3 | Summoner 召唤 + Shield 护盾 | While equipped, heals the player for 2 HP per rank every 8s. Holds the heal while the player is at full health. | 出战时每 8 秒为玩家恢复等级乘以 2 的生命。玩家满血时保留治疗，等待受伤后使用。 |
| Soul Link 灵魂链接 | 16 / 3 | Summoner 召唤 | Each rank adds 20% summon damage and healing. Healing resolves in whole HP, so a small bonus may round away. | 每级提高召唤物伤害与治疗量 20%。治疗按整数生命结算，小幅提升可能被舍入。 |

Eidolon has 80/95/120/145/175/220 HP and 10/11/14/17/20/24 damage. Rank 6 adds a 40-charge Procession and a separate eye beam. Up to three companions can be equipped.

幻灵生命为 80/95/120/145/175/220，伤害为 10/11/14/17/20/24。六级解锁 40 点充能的暗影巡游与独立瞳光射线。最多同时出战三名伙伴。

### Income and contracts / 收益与悬赏

| Item / 道具 | Base / Cap 基价与上限 | Path / 流派 | English | 中文 |
|---|---|---|---|---|
| Coin Magnet 金币磁石 | 10 / 5 | Economy 经济 | Each rank extends the pull on loose coins by 60 px from a 60 px base. Coins still have to reach you before they count. | 基础吸引半径 60 像素，每级增加 60 像素。地上的金币需要实际接触玩家才会入账。 |
| Golden Interest 黄金利息 | 12 / 4 | Economy 经济 | On leaving the shop, earn 5/10/15/20% of unspent coins, rounded down and capped at 30/50/70/90. Interest posts before debt collection. | 离开商店时按剩余金币的 5/10/15/20% 结息，向下取整，上限 30/50/70/90 金币。先结息，再扣款。 |
| Coupon 折扣券 | 10 / 4 | Economy 经济 | Each rank discounts shop prices by 5%, including Reroll. Rounding keeps a 3-coin reroll at 3 until rank 4, when it costs 2. | 每级降低商店价格 5%，刷新也享受折扣。受取整影响，刷新费用到四级才从 3 金币降至 2 金币。 |
| Wanted Poster 悬赏令 | 15 / No cap 可重复 | Economy 经济 + Lucky 幸运 | Adds two stages to the bounty window. The first qualifying Bandit kill pays 30 plus the stolen amount on top of the refund. It ends the entire stacked contract. | 每次延长 2 关悬赏期。首次有效击杀盗贼时，除返还失窃金币外再奖励 30 加失窃数额。所有叠加的剩余悬赏期同时结束。 |

A Bandit carrying 20 returns 20 and pays a 50 bounty. The proposed Predator bonus adds only 6 more. Buying multiple posters extends time but still pays one bounty.

盗贼携带 20 金币时，返还 20 并支付 50 悬赏。提案中的掠食经济额外只给 6 枚。购买多张悬赏令延长期限，仍然只结算一次。

### Risk and shop services / 风险与商店服务

| Item / 道具 | Base / Cap 基价与上限 | Path / 流派 | English | 中文 |
|---|---|---|---|---|
| Bandit Radar 盗贼雷达 | 18 / 4 | Economy 经济 + Status 异常 | Highlights the Bandit and slows it by 8/12/16/20% for 2/3/4/5s. The six-tile theft radius stays the same. | 高亮盗贼并使其减速 8/12/16/20%，持续 2/3/4/5 秒。盗窃半径仍为 6 格。 |
| Lockbox 保险箱 | 14 / 4 | Economy 经济 | Reserves 25/40/55/70% of your coins when a Bandit appears, rounded down. Repayment also protects a share of the prepayment balance, which can cause default. | 盗贼出现时保护当时金币的 25/40/55/70%，向下取整。还贷时也会按扣款前余额保留一部分，可能因此违约。 |
| Shady Loan 黑市借贷 | 0 / 3 | Economy 经济 + Lucky 幸运 | Receive 80/120/160 and owe 96/144/192. Purchase stage is exempt. Each purchase adds a payment period. Final shortfall costs 30/35/40% of max HP. | 获得 80/120/160，需偿还 96/144/192 金币。购买当关免还，每次购买增加一期还款。到期未还清损失生命上限的 30/35/40%。 |
| Reroll 刷新 | 3 / - |  | Service. Replace only unlocked offers. Locked cards stay in place. Reroll contributes no rank or recipe ingredient. | 商店服务。只替换未锁定商品，锁定卡牌原位保留。刷新没有等级，也不参与配方。 |

Interim loan payments take 25/30/35% up to 50/80/110. With 100 coins and 96 due, a rank 1 Lockbox protects 25. Only 75 can be paid, leaving a 21 shortfall at maturity.

中途还款按 25/30/35% 扣款，上限 50/80/110。持有 100 金币，到期应还 96，一级保险箱保留 25，最多还 75，仍差 21，触发违约。

## 2. Proposed tree / 共鸣树提案

**Current run / 本局构筑** shows seven color-coded branches with text labels, owned ranks and a status symbol. A dual-tag item has one node with a secondary badge. The shop offers a full-width path banner, a fixed lock and price, and a text-only reverse on hover or focus. Pause to inspect. Spend only in the shop.

**本局构筑**显示七条带名称的彩色分支、持有等级和状态符号。跨流派道具共用一个节点并附副标签。商店采用整条流派色带，锁定和价格固定，悬停或聚焦时原地翻到纯文字说明。暂停可查看，商店才可支付。

**Archive / 共鸣图鉴** records each paid tier independently. Start with an unnamed slot. One ingredient gives a clue. Both distinct items reveal exact ranks, effect and cost. Show rank shortage separately from Shard shortage. After activating I, show only a clue to II until its full requirements are met. Previously paid entries stay readable in a new run.

**共鸣图鉴**分别记录已支付的共鸣与升华。初始匿名，持有一件时给线索，两件齐全后显示准确等级、效果和费用。分别提示缺等级或缺碎片。激活基础共鸣后，只给升华线索，首次满足升华要求才公开完整配方。新局可查阅已付费条目。

**Budget / 预算**. One optional reachable pickup per stage, including bosses. Only direct contact collects it. It expires on exit. No coin conversion, magnet, bounty, debt or impact on objective gems. Pay 2 Shards for I and 3 more for II. Confirm once and preserve spent tiers on Continue. A fresh run resets power and currency. At most 25 pickups can fund five complete builds if there is a final spending opportunity. Six would cost 30. Test early access and the last usable shop before fixing the costs.

**预算**。每关含首领关有一枚可达的可选碎片。接触拾取，离场失效。与金币、磁石、悬赏、债务和目标宝石独立。共鸣消耗 2 枚，升华再花 3 枚。确认时只扣一次，续玩保留，新局重置战力和货币。若最后仍可消费，25 枚理论最多完成五条路线，六条共需 30 枚。定价前需验证前期获取节奏与最后可消费时点。

## 3. Proposed recipes / 配方提案

I costs 2 Shards. II extends paid I for 3 more. A spent shield still counts as a Carapace purchase for this run. Preserve paid unlocks while temporary conditions lapse. Show what restores them. Resolve one death and one reward per enemy. Secondary hits cannot generate repeat transfers.

基础共鸣花 2 枚碎片，升华需先购买基础共鸣再花 3 枚。甲壳耗尽后，本局购买记录仍算。临时条件失效时保留已购能力并显示恢复方式。每个敌人只结算一次死亡和奖励，次生伤害不重复传递。

### 1. Chain Reaction / 连锁反应 → Synaptic Avalanche / 突触雪崩

| Tier | Ingredients / 道具 | Effect / 效果 | Clue / 线索 |
|---|---|---|---|
| I | Piercing Rounds Lv2  +  Ricochet Scope Lv2 | Bounce a piercing player shot between two living enemies to link them for 2s. A direct hit transfers 25% of resolved damage to each linked neighbor. Up to six links. Wall bounces and transferred hits cannot start a chain. | A shot that changes course can bind two lives. |
| I | 穿透弹 2 级  +  弹射瞄镜 2 级 | 玩家穿透弹从存活敌人弹向另一存活敌人时，将两者连接 2 秒。直接命中会向每个相连目标传递实际伤害的 25%。最多六条连接。撞墙和传递伤害不能触发连锁。 | 改变方向的一发子弹，能把两个敌人的命运连在一起。 |
| II | Piercing Rounds Lv4  +  Ricochet Scope Lv3  +  Shrapnel Shells Lv3 | When a linked kill triggers Shrapnel, fragments seek linked survivors first. Each fragment can send 25% of its first hit along one surviving link. At rank 3 the normal 45% roll still applies. No further splits or transfers. | Even a broken signal can travel. |
| II | 穿透弹 4 级  +  弹射瞄镜 3 级  +  破片弹 3 级 | 击杀相连敌人并触发破片时，破片优先追踪仍有连接的敌人。每枚破片的首次命中可沿一条现存连接传递 25% 伤害。仍按满级 45% 概率触发，不能再次分裂或传递。 | 信号碎了，仍有回响。 |

### 2. Neural Network / 神经网络 → Cortex Nexus / 皮层中枢

| Tier | Ingredients / 道具 | Effect / 效果 | Clue / 线索 |
|---|---|---|---|
| I | Auto-Turret Lv2  +  Stationary Turret Lv2 | Each orb links to its nearest visible fixed turret within 250 px. Move to sweep up to four beams across foes. Each enemy takes 35% of base bullet damage at most once per 0.75s across all beams. Walls break the link. | What keeps moving needs something that stays. |
| I | 环绕炮塔 2 级  +  固定炮塔 2 级 | 每座环绕炮塔连接 250 像素内最近且无遮挡的固定炮塔。移动可拖动最多四条光束扫过敌人。所有光束合计每 0.75 秒对同一敌人最多造成一次基础弹伤的 35%。墙体阻断连接。 | 移动的光点，需要一个不动的支点。 |
| II | Auto-Turret Lv4  +  Stationary Turret Lv3  +  Mark of Vulnerability Lv3 | Linked turrets focus a marked foe touching a beam and in their own range. Hitting it discharges 40% base bullet damage to up to three other foes touching beams. The network shares a 1.5s cooldown. Discharges cannot chain. | One marked signal can direct the whole network. |
| II | 环绕炮塔 4 级  +  固定炮塔 3 级  +  易伤印记 3 级 | 连网炮塔优先攻击自身射程内接触光束的易伤目标。命中后向最多三个接触光束的其他敌人放电，各造成基础弹伤的 40%。全网共用 1.5 秒冷却，放电不会连锁。 | 一个醒目的印记，能让整张网同时转向。 |

### 3. Afterimage / 残影 → Memory Fracture / 记忆裂痕

| Tier | Ingredients / 道具 | Effect / 效果 | Clue / 线索 |
|---|---|---|---|
| I | Curing Paint Lv2  +  Ground Spikes Lv2 | A successful Dash leaves a ghost at your starting point for 3s. Its path lays normal ink and one-use spikes up to the wall. Only one trail persists. In Fire, keep the ghost and spikes and suppress the ink. Failed casts leave nothing. | Give a footprint a sharp edge. |
| I | 凝固涂层 2 级  +  地刺 2 级 | 冲刺成功后，起点留下 3 秒残影，实际路径铺设墨迹与一次性地刺，遇墙截止。仅保留最新一条，遵守原有上限。火域保留残影和地刺，禁用墨迹。冲刺失败不触发。 | 让足迹也长出尖刺。 |
| II | Curing Paint Lv3  +  Ground Spikes Lv3  +  D.O.T. Rounds Lv3 | Catch the ghost in Blast before it fades. Consume it and its trail to release a 100 px wave at the origin for 50% base bullet damage and apply D.O.T. Rounds with normal stack and boss limits. Dash short or double back to reach it. | An old wound waits for a spark. |
| II | 凝固涂层 3 级  +  地刺 3 级  +  侵蚀弹 3 级 | 在残影消失前用爆破覆盖它。消耗残影及轨迹，在起点释放半径 100 像素的冲击波，造成基础弹伤的 50% 并附加侵蚀，遵守叠层和首领限制。短冲或折返更容易引爆。 | 旧伤在等一次引爆。 |

### 4. Predator Economy / 掠食经济 → Apex Predator / 顶级掠食者

| Tier | Ingredients / 道具 | Effect / 效果 | Clue / 线索 |
|---|---|---|---|
| I | Bandit Radar Lv2  +  Wanted Poster (valid) | Claim a valid bounty for an extra 30% of stolen coins, rounded down, capped at 25. The regular refund and reward stay intact. A pending contract counts. Renew an expired or spent poster to wake the effect. No Shards. | A trail is worth more with a price on the target. |
| I | 盗贼雷达 2 级  +  悬赏令 有效期内 | 完成有效悬赏，额外获得失窃金币的 30%，向下取整，上限 25 枚。原有返还与奖励保留。待生效的悬赏令也算。过期或结算后休眠，续签即可恢复。不奖励碎片。 | 猎物有了身价，追踪才有回报。 |
| II | Bandit Radar Lv4  +  Mark of Vulnerability Lv3  +  3 claims since I | After three bounty claims since activation, prioritize detected Bandits for marking. The first claim each stage grants +10% direct player bullet damage until stage end. Ordinary foes within 160 px of a live bounty move 10% faster. Neither bonus stacks. | A seasoned hunter knows where to leave a mark. |
| II | 盗贼雷达 4 级  +  易伤印记 3 级  +  激活后完成 3 次悬赏 | 激活后完成三次悬赏方可升华。优先标记被侦测的盗贼。每关首次完成悬赏后，玩家直接弹伤提高 10% 至关底。有效悬赏目标周围 160 像素内普通敌人移速提高 10%。两项均不叠加。 | 老练的猎手知道该标记谁。 |

### 5. Living Fortress / 活体堡垒 → Bastion Heart / 堡垒之心

| Tier | Ingredients / 道具 | Effect / 效果 | Clue / 线索 |
|---|---|---|---|
| I | Bone Plating Lv2  +  Aegis Pulse Lv2 | When Bone Plating actually regenerates, store one charge. The next shielded Aegis activation spends it for +15% radius on the first wave only. Charges cannot stack and expire at stage end. Damage, wave count and speed penalties stay the same. | A growing defense has a heartbeat. |
| I | 骨甲 2 级  +  圣盾脉冲 2 级 | 骨甲实际生成时储存一次充能。下次有盾并触发圣盾脉冲时消耗充能，仅首波半径扩大 15%。最多储存一次，过关清空。伤害、波数与移速惩罚不变。 | 生长的护甲也有心跳。 |
| II | Bone Plating Lv5  +  Aegis Pulse Lv4  +  Carapace (bought) | When damage empties Bone Plating or Carapace, release a 100 px counterpulse for 20% of max HP. One pulse per hit, 6s shared cooldown. No trigger on loading or stage reset. Full-hit protection still works. | A broken shell remembers the impact. |
| II | 骨甲 5 级  +  圣盾脉冲 4 级  +  甲壳 本局买过 | 受击耗尽骨甲或甲壳时，释放半径 100 像素的反击波，造成生命上限的 20% 伤害。每次受击最多触发一次，共用 6 秒冷却。读档和换关不触发，整次抵伤仍有效。 | 破裂的甲壳仍记得冲击的力量。 |

### 6. Mutual Protection / 共生护卫 → Symbiotic Covenant / 共生契约

| Tier | Ingredients / 道具 | Effect / 效果 | Clue / 线索 |
|---|---|---|---|
| I | Eidolon Lv3  +  Bone Plating Lv2 | Give a living, equipped Eidolon within 250 px 25% of newly generated plating, rounded down, minimum 1. Its shield caps at 15% of its max HP. Only the amount that fits leaves your new gain. A gain of 4 becomes 3 for you and 1 for it. | Armor can shelter a second soul. |
| I | 幻灵 3 级  +  骨甲 2 级 | 把新生骨甲的 25% 转给 250 像素内存活且出战的幻灵，向下取整，至少 1 点。幻灵盾上限为其生命上限的 15%。只从本次新增量中扣除实际转移值。例如新增 4 点，自己留 3 点，幻灵得 1 点。 | 一副骨甲也能守护另一个灵魂。 |
| II | Eidolon Lv6  +  Bone Plating Lv4  +  Carapace (bought) | If already below 30% HP, your living, equipped Eidolon within 250 px intercepts 30% of damage left after shields, up to its own shield and HP. It can fall and lose growth. Cooldown 12s. A fully blocked hit costs nothing. | Protection can flow in both directions. |
| II | 幻灵 6 级  +  骨甲 4 级  +  甲壳 本局买过 | 受击前生命低于 30% 时，250 像素内存活且出战的幻灵用自身护盾和生命分担破盾后剩余伤害的 30%，最多承担自身可用总量。可能倒下并失去成长。冷却 12 秒。完全格挡时不消耗。 | 守护可以双向传递。 |

## 4. Later options / 后续候选

First two items form the pair. The last extends it. Levels and prices remain open. 前两件构成基础共鸣，第三件用于升华。等级和价格待定。

| Build / 流派 | Pair + third / 组合 | English | 中文 |
|---|---|---|---|
| Corrosive Outbreak 侵蚀扩散 | D.O.T. Rounds 侵蚀弹 + Explosive Rounds 爆裂弹 + Mark of Vulnerability 易伤印记 | Explosions spread a weak DoT. Marked victims extend it once. | 爆炸传播弱化侵蚀。命中易伤目标时延长一次持续时间。 |
| Minefield 雷区 | Ground Spikes 地刺 + Stationary Turret 固定炮塔 + Explosive Rounds 爆裂弹 | Fixed shots trip a nearby spike. An explosive tip adds splash and consumes the spike. | 固定炮塔命中可引爆附近一枚地刺。爆裂弹使其造成范围伤害并消耗地刺。 |
| Compound Growth 复利增长 | Golden Interest 黄金利息 + Coupon 折扣券 + Coin Magnet 金币磁石 | Save twice for one free refresh. Collect loose coins to shorten the next cycle. | 连续两次留有存款获得一次免费刷新。拾取散落金币可缩短下次周期。 |
| Fortune Vault 财富金库 | Lockbox 保险箱 + Golden Interest 黄金利息 + Coupon 折扣券 | Protected savings earn capped interest. A coupon converts excess into a one-use discount. | 受保护的存款产生有限利息。折扣券可将超额部分转成一次折扣。 |
| Blood Contract 血契 | Shady Loan 黑市借贷 + Aegis Pulse 圣盾脉冲 + Eidolon 幻灵 | Pay on time to empower a pulse. Eidolon echoes it once. Default still hurts. | 按时还款强化下一轮脉冲。幻灵额外复现一次。保留违约惩罚。 |
| Orbital Barrage 轨道弹幕 | Auto-Turret 环绕炮塔 + Ricochet Scope 弹射瞄镜 + Piercing Rounds 穿透弹 | Every fifth orbital shot bounces once. It can later pierce one enemy as well. | 环绕炮塔每第五发弹射一次。进阶后该弹还能额外穿透一个敌人。 |
| Soul Conductor 灵魂导体 | Eidolon 幻灵 + Mark of Vulnerability 易伤印记 + D.O.T. Rounds 侵蚀弹 | Eidolon favors marks. Its marked kills spread a weak DoT once. | 幻灵优先攻击易伤目标。击杀该目标时传播一次弱化侵蚀。 |
| Golden Harvest 黄金收割 | Coin Magnet 金币磁石 + Wanted Poster 悬赏令 + Eidolon 幻灵 | Bounties draw in loose coins. Eidolon assists add a small coin drop. No Shards. | 结算悬赏时吸引散落金币。幻灵助攻击杀额外掉落少量金币，不掉碎片。 |
| Eclipse 日蚀 | Sunwing 曦羽 + Eidolon 幻灵 + Solar Lens 日耀透镜 | Sunwing lights one target for Eidolon. Blast consumes that light for one focused strike. | 曦羽为幻灵点亮一个目标。爆破消耗光印，触发一次集中打击。 |
| Second Wind 再生之风 | Sunwing 曦羽 + Tideveil 潮幕 + Soul Link 灵魂链接 | After Tideveil heals, Sunwing guards its next target area. Soul Link turns a hit into a small shield. | 潮幕治疗后，曦羽守护下一次攻击区域。灵魂链接让一次命中生成小护盾。 |
| Tripwire 绊索 | Slipstream 逐风 + Ground Spikes 地刺 + Piercing Rounds 穿透弹 | Dash connects two spikes. A piercing shot crossing the wire triggers both once. | 冲刺连接两枚地刺。穿透弹经过绊索时一次触发两枚地刺。 |

## 5. Audio audition / 音乐试听

[80 seconds / 80 秒](../output/audio/Resonance-Audition.wav)

Neural Bloom opens both menu screens. Existing map themes play for five seconds each before new ten-second boss sketches. The four die results still color any map. The examples use Wind, Forest, Fire, Stone and a clean region track in that order. Calls are synthesized, with no spoken dialogue.

开始页与主页共用 Neural Bloom。每段先播放五秒现有地图音乐，再切入十秒首领配乐草稿。四种骰子领域均可叠加在任意地图上。示例依次为风、林、火、山、纯地图主题。首领使用合成拟声，无台词。

| Map / 地图 | Boss / 首领 | Voice and tell | 拟声与预警 |
|---|---|---|---|
| 00:05 Sinking Archive 沉没档案馆 | 00:10 Memory Devourer 记忆吞噬者 | Low, uneven drums. A short snarl rises as the red lane locks. Cut the voice before the 0.82s rush and leave recovery quiet. | 低鼓错拍。红色冲撞路径锁定时短吼上扬，在 0.82 秒冲撞前收声，恢复期留白。 |
| 00:20 Fractured Depths 破碎深渊 | 00:25 Mistweaver 织雾者 | Glass plucks answer a breathy two-pitch call. Light the pools on the inhale. Three taps follow the volleys, away from the safe lanes. | 玻璃拨音回应双音气声。吸气时点亮雾池，三次轻击对应三轮齐射，安全通道保持清晰。 |
| 00:35 Vital Mycelium 生息菌境 | 00:40 Twin Bosses of Memory 记忆双生 | The old solo cue in this audition is superseded. Keep both rush warnings clear. | 旧试听中的单体首领提示音已停用。两位首领的冲刺预警都应清晰可辨。 |
| 00:50 Neural Tides 神经潮汐 | 00:55 Vesper 暮星 | A reed phrase bends into a rising serpent call. At half health, drop into the armored Leviathan register. A widening pool warns of the breach for 1.18s. | 簧管滑向潮蛇长吟。半血变身为重甲巨兽，声线下沉。水圈扩张 1.18 秒后破水。 |
| 01:05 Membrane Sanctum 灵膜圣所 | 01:10 Archon of the Last Hour 终时执政官 | High chimes and a split-vowel choir. Hold the chord through the 1.05s warning. Keep the two openings clear when the hour strikes. | 高钟与双声部吟唱。预警和弦持续 1.05 秒，时钟落击时保留两条清晰出口。 |

## Sources / 核对依据

[Catalog and rolls](../zgame/shop_support.py) · [Prices, paths and skills](../ZGame.py) · [Bullet effects](../zgame/player_projectiles.py) · [Turrets](../zgame/turrets.py) · [Companions](../zgame/summons.py) · [Chinese labels](../zgame/locale_ui.py) · [Chapter order](../zgame/chapters.py) · [Boss attacks](next-session.md#boss-cues-and-regional-loops)

Recipe starting point / 配方参考文件  NeuroSurvivor_Resonance_Spec.md, v0.1. The five additional current items are Sunwing, Tideveil, Soul Link, Solar Lens and Slipstream. Afterimage uses Dash. 现版多出曦羽、潮幕、灵魂链接、日耀透镜和逐风。残影按冲刺设计。
