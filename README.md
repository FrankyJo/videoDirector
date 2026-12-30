# Video Prompt Director

Use `/video-prompt-director` in Claude Code or `$video-prompt-director` in Codex to develop a story, plan each shot, and write prompts for Kling, OpenArt, or another AI video generator. The skill works in your language. You run the final prompts in your chosen video generator.

## Set up the skill in Claude Code

If the skill is already available in Claude Code, skip to [Your first request](#your-first-request).

On macOS or Linux, open a terminal in the root of this repository and run the following commands.

```sh
mkdir -p "$HOME/.claude/skills"
ln -s "$PWD" "$HOME/.claude/skills/video-prompt-director"
```

This creates a symbolic link to the repository so local edits carry over automatically. If the link already exists, skip this step.

Open a new Claude Code session and type `/video-prompt-director`. Claude can also start the skill on its own when you ask for a video idea, a screenplay, or a video prompt.

## Set up the skill in Codex

If the skill is already available in Codex, skip to [Your first request](#your-first-request).

On macOS or Linux, open a terminal in the root of this repository and run the following commands.

```sh
mkdir -p "$HOME/.agents/skills"
ln -s "$PWD" "$HOME/.agents/skills/video-prompt-director"
```

This creates a symbolic link to the repository so local edits carry over automatically. If the link already exists, skip this step.

Open a new Codex chat, type `$`, and look for **Video Director**. If the skill doesn't appear, restart Codex.

## Your first request

Copy this example into the chat and replace the story with your own idea. It uses the Codex command. In Claude Code, start with `/video-prompt-director` instead of `$video-prompt-director`.

> $video-prompt-director I want a 10-second vertical video (9:16) for Kling. A tiny robot finds the last flower in an abandoned city. I want viewers to feel lonely at first and hopeful by the end. No dialogue. Suggest two possible endings.

You can also start with a single sentence. If you have reference photos or videos, attach them and explain what to keep from each file. For example, use the robot’s shape from the first photo and only the city’s color palette from the second.

## From idea to final prompt

1. **Refine the idea.** The skill asks one to three questions at a time. To delegate the remaining decisions, say “Choose the remaining details for me.”
2. **Choose a story.** For example, “Let’s go with the second ending. Write the screenplay.” You’ll get screenplay v1 with shot IDs, timing, action, camera movement, lighting, and sound.
3. **Request edits by shot ID.** For example, “In S02, hold the robot’s gaze on the flower for another half second. Keep the total runtime at 10 seconds.” Use the ID from your screenplay. The skill will show you the full revised version.
4. **Approve the latest version.** Once you’ve reviewed v2 and are happy with it, say “I approve screenplay v2. Write the final prompt for Kling.”

**The skill writes generation prompts only after you explicitly approve the latest screenplay.** Choosing a story or saying “continue” doesn’t count as approval. If you approve a version and request a creative change in the same message, you’ll need to review and approve the revised version.

## What you’ll receive

- A director’s treatment at screenplay review, with a shared timeline for performance or animation, camera, lighting, sound and editing. Each shot identifies the key action, how the audience will read it and what carries into the next shot.
- After approval, a self-contained master prompt in English by default, with the approved staging, sound cues and exact dialogue.
- If you plan to generate multiple clips separately, a standalone prompt for each clip with its duration, required references, and timing measured from the start of that clip.
- A short editing and synchronization checklist.

To request a single prompt in another language, add “Give me only the master prompt in Ukrainian” to your approval message.

## Check shot timing manually

The skill runs [scripts/check.py](scripts/check.py) automatically for timed projects when Python 3 is available. To check your own shot list, run the script from the repository root. The first argument is the total duration in seconds. The optional second argument is the frame rate, which defaults to 30 fps.

```sh
python3 scripts/check.py 10 24 <<'SHOTS'
0.00–3.00 | The robot stops in the middle of an empty street
3.00–7.50 | The robot leans toward the flower
7.50–10.00 | A smile lights up the robot’s face
SHOTS
```

The expected output is `3 shots, 10.00s, 240 frames at 24 fps`. The script checks that the sequence starts at zero, has no gaps or overlaps, gives each shot at least one frame, and ends at the specified duration.

For internal beats, place a space before and after each absolute cue, as in `0.00–3.00 | @0.40 She reaches. @1.20 The latch clicks.` Cues must advance by at least one frame and fall inside their shot. The [directing guide](references/direction.md) covers timing, acting and continuity checks that require judgment.
