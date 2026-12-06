# Best AI Video Formula for Animation — Milo the Orange Cat and the Rain Lantern

A tiny deterministic Python program (standard library only) that writes one
reusable AI animation video formula — under 1000 characters — to
`/output/entry.txt`. The formula packs a reusable prompt template, a
step-by-step workflow, exact tools and settings (1080x1920, 9:16, 24fps,
seed 4177), character lock (character sheet + fixed seed + reference image),
sound lock (one voice per character, rain and piano design), and quality lock
(Pixar-style 3D, warm soft light) into a scene-by-scene plan for the story
"Milo the Orange Cat and the Rain Lantern", with a carry-over rule so every
scene stays consistent. Any creator can re-run the same formula tomorrow
morning and get the same locked look, sound, and motion.

## How to run

```sh
python3 main.py
```

This creates `/output/` if needed and writes the formula to
`/output/entry.txt`. Running it twice produces byte-identical output.

[![Bounty](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![Rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/muherilobak-web/ai-video-formula/rank.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![Reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/muherilobak-web/ai-video-formula/reward.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
