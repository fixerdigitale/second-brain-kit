---
slug: ricerca-trascrizioni-locali
title: "Local transcripts: audio and video stay on your PC"
area: ricerca
where_it_runs: PC
level: basic
cost: "€0 pay-per-use; model storage and your computer's time"
package: "pacchetti/ricerca-trascrizioni-locali/"
status: "I use it"
---

# Local transcripts: audio and video stay on your PC

**The problem.** Before calls, voice notes and videos could become searchable I needed text. Pay-per-use services were convenient, but added a charge for every minute and another place to send the audio.

**How I solved it.** I run faster-whisper on the PC. A script uses ffmpeg to extract a mono 16 kHz WAV, then transcribes on CPU with `compute_type=int8`, voice activity detection and a selectable language. If the computer has enough memory it chooses `large-v3-turbo`; otherwise it uses `small`. It writes two files: `.txt` for reading and search, and timestamped `.srt` for video, quotations and storyboards. I keep the original file and can repeat the transcript with a different model.

**Why this way.** Cost does not grow with minutes. Audio does not leave the computer. Timing stays beside the text and can drive editing and search.

**When you need it.** For recorded calls, voice notes, lessons or videos that should enter your vault, become subtitles or start a storyboard.

**When you DON'T need it.** If your recorder already includes a good transcript, use it. A long transcript can take hours on a slow PC.

**How to get it.** Install ffmpeg and faster-whisper, then copy `trascrivi.py`. My rule is: no pay-per-use transcription when local is enough. Instructions: [package guide](../../pacchetti/ricerca-trascrizioni-locali/LEGGIMI.md).
