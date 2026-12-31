---
name: bilingual-subtitle-immersion-coach
description: Turn any foreign video .srt/.vtt subtitle file, podcast transcript, or bilingual excerpt into natural spoken idiom notes, ready-to-import Anki .tsv flashcards, Obsidian Callout notes, and 3-sentence shadowing drills.
---

# Bilingual Subtitle Immersion Coach

A practical language-learning skill that transforms real-world foreign video subtitles (`.srt` / `.vtt`), podcasts, and lecture transcripts into structured, high-retention immersion study material.

## When to Use This Skill

- After watching a foreign YouTube video, lecture, or podcast with `.srt` / `.vtt` subtitles and wanting to mine real spoken expressions instead of textbook vocabulary
- When converting bilingual subtitle snippets into ready-to-import Anki `.tsv` flashcards without manual formatting
- When designing a focused 5-minute shadowing drill from native speech

## What This Skill Does

1. **Key Spoken Expressions & Idioms**: Extracts the 5-10 highest-leverage spoken phrases (skipping basic textbook words) with natural meaning, nuance/register, and one fresh example sentence.
2. **Grammar & Connected Speech Notes**: Explains spoken contractions, particles, or idioms that differ from written textbook style.
3. **Ready-to-Import Anki Flashcards (`.tsv`)**: Outputs a clean tab-separated code block (`#separator:tab`, `#html:false`, `#tags column:4`) ready for Anki `File -> Import`.
4. **Shadowing Drill Plan**: Selects the 3 most practical sentences and marks stress, natural pauses (`/`), and listening rhythm steps (`0.85x -> 1.0x`).

## How to Use

### Basic Usage

```
Use the bilingual-subtitle-immersion-coach skill on this French podcast transcript (I am an English speaker at B1 level):
[paste .srt/.vtt or transcript excerpt]
```

### Advanced Usage

```
Analyze this Japanese lecture .srt file, focus strictly on casual workplace idioms, and tag the Anki .tsv output with `japanese-workplace` and `jlpt-n2`.
```

## Example

**User**: "Break down this short French podcast excerpt for an English speaker:
1) Franchement, ça vaut vraiment le coup d'écouter des podcasts natifs chaque matin.
2) On va pas se mentir, au début ça va vite, mais on s'habitue en deux semaines."

**Output**:
```markdown
### 1. Key Expressions & Idioms
- **ça vaut vraiment le coup** — "it's really worth it" (natural spoken French, far more common than formal *cela mérite*).
  - Example: *Ce documentaire vaut vraiment le coup si tu t'intéresses à l'histoire.*
- **on va pas se mentir** — "let's be honest / not gonna lie" (conversational drop of *ne* before *pas*).
  - Example: *On va pas se mentir, la première semaine est toujours la plus dure.*

### 2. Grammar & Connected Speech Notes
- Spoken French routinely drops **ne** in negations (*on [ne] va pas se mentir*).

### 3. Anki Flashcards (.tsv)
#separator:tab
#html:false
#columns:Front	Back	Notes	Tags
#tags column:4
ça vaut vraiment le coup	it's really worth it	everyday spoken French	french immersion
on va pas se mentir	let's be honest / not gonna lie	drops 'ne' in speech	french immersion

### 4. Shadowing Drill Plan (0.85x -> 1.0x)
1. *Franchement, / ça **vaut** vraiment le **coup** / d'écouter des podcasts natifs chaque matin.*
2. *On va pas se men**tir**, / au début ça va **vite**, / mais on s'habi**tue** en deux semaines.*
```

**Inspired by:** [Speci Studio / Hearline Open Subtitle Immersion Kit](https://github.com/yuyaspeci/bilingual-subtitle-immersion-coach) (also available as a 1-click [Gemini Skill](https://gemini.google.com/customize/skills/d/1A8ZUrwH3UJgRxcqZrazjUDv58grfCbgC?usp=sharing) and paired with the zero-upload browser SRT/VTT converter at [hearlineapp.com/en/subtitle-tool](https://hearlineapp.com/en/subtitle-tool)).

## Tips

- Paste 15-40 subtitle lines at a time for the deepest idiom and shadowing feedback.
- State your current proficiency level (e.g., A2, B2, JLPT N2) so the skill skips vocabulary you already know.
- Save the `.tsv` block directly as `cards.tsv` and import in Anki with tab separator auto-detected.

## Common Use Cases

- Mining native idioms from foreign YouTube tech talks, dramas, and podcasts
- Generating bilingual Anki decks from `.srt` / `.vtt` subtitle tracks in seconds
- Preparing daily 5-minute shadowing scripts with marked pauses and stress
