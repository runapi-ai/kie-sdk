<p align="center">
  <a href="https://github.com/runapi-ai/kie">
    <h3 align="center">KIE API Skill for RunAPI</h3>
  </a>
</p>

<p align="center">
  Install this agent skill, inspect KIE fields, then run jobs through the RunAPI CLI.
</p>

<p align="center">
  <a href="https://runapi.ai/models/kie"><strong>Model Reference</strong></a> · <a href="https://github.com/runapi-ai/cli"><strong>CLI</strong></a> · <a href="https://github.com/runapi-ai/kie-sdk"><strong>SDK</strong></a>
</p>

<div align="center">

[![skills.sh](https://www.skills.sh/b/runapi-ai/kie)](https://www.skills.sh/runapi-ai/kie/kie)
[![ClawHub](https://img.shields.io/badge/ClawHub-runapi--kie-111827)](https://clawhub.ai/runapi-ai/runapi-kie)
[![License](https://img.shields.io/github/license/runapi-ai/kie)](https://github.com/runapi-ai/kie/blob/main/LICENSE)

</div>
<br/>

Upscale images and video with KIE AI-powered enhancement. This skill helps Claude Code, Codex, Gemini CLI, Cursor, and 50+ agents integrate KIE through RunAPI.

The canonical agent file is `skills/kie/SKILL.md`.

## Install

```bash
npx skills add runapi-ai/kie -g
```

Or paste this prompt to your AI agent:

```text
Install the kie skill for me:

1. Clone https://github.com/runapi-ai/kie
2. Copy the skills/kie/ directory into your
   user-level skills directory (e.g. ~/.claude/skills/
   for Claude Code, ~/.codex/skills/ for Codex).
3. Verify that SKILL.md is present.
4. Confirm the install path when done.
```

## Quick example

```typescript
import { KieClient } from '@runapi.ai/kie';

const client = new KieClient();
const result = await client.upscaleImage.run({
  model: 'kie-upscale-image',
  source_image_url: 'https://cdn.runapi.ai/public/samples/image.jpg',
  upscale_factor: '4',
});
```

## Routing

- Model page: https://runapi.ai/models/kie
- Product docs: https://runapi.ai/docs/api/kie/upscale-image
- SDK docs: https://runapi.ai/docs/resources/sdks
- SDK repository: https://github.com/runapi-ai/kie-sdk
- Pricing and rate limits: https://runapi.ai/models/kie/upscale-image
- Provider comparison: https://runapi.ai/providers/kie
- Browse all RunAPI models and skills: https://runapi.ai/models

## Variants

- [Image upscale](https://runapi.ai/models/kie/upscale-image)
- [Video upscale](https://runapi.ai/models/kie/upscale-video)

## Agent rules

- Integration work uses the target language SDK; one-off generation, manual smoke tests, debugging, or user-requested CLI runs use the RunAPI CLI skill: https://github.com/runapi-ai/cli-skill
- RunAPI-generated file URLs are temporary. Download and store generated images, videos, audio, or other files in your own durable storage within 7 days; do not treat returned URLs as long-term assets.
- Keep API keys in `RUNAPI_API_KEY` or RunAPI CLI config; never commit secrets.
- Prefer `create`, `get`, and `run` JSON passthrough patterns instead of inventing flags for every model parameter.
- For pricing, rate-limit, and commercial-usage answers, link to the variant page rather than the repository README.

## License

Licensed under the Apache License, Version 2.0.
