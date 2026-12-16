# NeuroSurvivor · Department directory / 部门通讯录

Tianyu is Studio Head and Creative Director. You can consult a specialist directly. Athena is optional. Start in the project workspace and address the person by name. Use English, Chinese or a mix. [Discussion](COLLABORATION_PROTOCOL.md) is the default.

| Profile | Responsibility | Project agent configuration | Example request |
| --- | --- | --- | --- |
| [Athena](../agents/athena/PROFILE.md) | Executive Producer & Project Manager · 执行制作人 / 项目经理 | [athena.toml](../.codex/agents/athena.toml) | Athena, Which milestone is blocked and why? |
| [Iris](../agents/iris/PROFILE.md) | Art Director · 美术总监 | [iris.toml](../.codex/agents/iris.toml) | Iris, 对照实机画面，双生首领能否一眼区分？ |
| [Lyra](../agents/lyra/PROFILE.md) | Audio Director · 音频总监 | [lyra.toml](../.codex/agents/lyra.toml) | Lyra, Do both rush warnings read over the region loop? |
| [Mnemos](../agents/mnemos/PROFILE.md) | Narrative & Worldbuilding Director · 叙事与世界观策划 | [mnemos.toml](../.codex/agents/mnemos.toml) | Mnemos, How can the pair suggest shared memory without adding exposition? |
| [Echo](../agents/echo/PROFILE.md) | Lead Systems Designer · 系统策划 | [echo.toml](../.codex/agents/echo.toml) | Echo, Which mechanics currently require a shop purchase? |
| [Atlas](../agents/atlas/PROFILE.md) | Game Balance & Economy Director · 数值策划 / 经济系统策划 | [atlas.toml](../.codex/agents/atlas.toml) | Atlas, How much does enrage change damage and pursuit speed? |
| [Nyx](../agents/nyx/PROFILE.md) | Boss & Encounter Design Director · 首领 / 敌人 / 关卡策划 | [nyx.toml](../.codex/agents/nyx.toml) | Nyx, Can a player predict which side the next attack comes from? |
| [Forge](../agents/forge/PROFILE.md) | Technical Director & Lead Engineer · 技术总监 / 首席开发工程师 | [forge.toml](../.codex/agents/forge.toml) | Forge, Where are the spawn and resume paths different? |
| [Sentinel](../agents/sentinel/PROFILE.md) | Quality Assurance Director · 测试与质量保障总监 | [sentinel.toml](../.codex/agents/sentinel.toml) | Sentinel, What evidence is still missing for stage 15? |
| [Nova](../agents/nova/PROFILE.md) | Player Experience & Accessibility Director · 玩家体验策划 | [nova.toml](../.codex/agents/nova.toml) | Nova, 没有说明文字，玩家能看懂潮珠的方向吗？ |

## Consult a department in a new conversation

Open the same workspace in a fresh project chat so the client can load its project configuration. Send one of the requests above. For an explicit delegation, use the lowercase role name from the configuration file. For example, “Use the iris subagent in Research mode. Review this native combat capture against the approved character identities.” Include the capture path or relevant decision ID. Only the named specialist is needed.

如果换到本项目的新对话，可以说“请调用 nyx 子代理，用讨论模式评估记忆双生的反击窗口。” 如果客户端无法调用指定代理，请明确说明，并读取相应部门的配置与记录后继续咨询。

When native delegation is unavailable, ask the current chat to read the linked TOML, the [charter](STUDIO_CHARTER.md), [status](PROJECT_STATUS.md), [working modes](COLLABORATION_PROTOCOL.md), relevant [decisions](DECISION_LOG.md) and all four files in the selected profile’s folder. For instance, “Read .codex/agents/iris.toml and agents/iris/ together with the studio records. Answer as Art Director in Discussion mode and state whether a separate agent ran.”

## Continuity and limitations

The role definitions and knowledge files persist in this workspace. Dedicated departmental conversations are optional organization. Resume the original chat where the client offers that option. A new consultation may start a fresh agent. Avoid assuming shared conversation history, live execution state, usage allowances or a permanent background process.

Tools, repository access and permissions depend on the active session. The profiles grant no additional permissions. Where available, live agents can exchange task messages in their current team. Route other requests through the requesting conversation. Cross-chat continuity comes from recorded decisions and handoffs. A fresh local Codex prompt on 16 December 2026 listed all ten roles and descriptions. A separate ephemeral read-only session invoked Iris and returned her role and the twins-only decision. The remaining nine roles passed discovery. They were not individually launched in fresh sessions. Recheck after moving workspaces or changing clients. See [Codex subagent documentation](https://developers.openai.com/codex/subagents/).

## Maintenance

For approved work, follow the [closing procedure](COLLABORATION_PROTOCOL.md). Each department owns its PROFILE.md, MEMORY.md, DECISION_LOG.md and HANDOFF.md. Link sources and record evidence gaps. Update the corresponding configuration when the role changes. Keep the [roadmap](ROADMAP.md) and [backlog](BACKLOG.md) aligned with Tianyu’s priorities. [Iris’s historical record](../agents/iris/MEMORY.md) separates preserved direction from future reviews.
