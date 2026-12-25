# Captions

## Transcribe

Use the NLE's own transcription when the editor is in one (Resolve: Timeline > Create Subtitles from Audio, Studio only; Premiere: Text panel > Transcribe; CapCut: Captions > Auto captions). Outside an NLE, Whisper:

```bash
pip install openai-whisper
whisper final_mix.wav --model medium --language en --output_format srt
```

Always proofread names, brand words and numbers against the script. Speech recognition gets them wrong most often.

## Timing and length rules

These follow widely used broadcast and streaming guidance (Netflix Timed Text Style Guide for English):

| Rule | Value |
|---|---|
| Characters per line | 42 maximum |
| Lines per caption | 2 maximum |
| Reading speed | 17 to 20 characters per second at most |
| Shortest caption | about 0.83 s (20 frames at 24 fps) |
| Longest caption | 7 s |
| Gap between captions | at least 2 frames |

Break lines at natural pauses: after punctuation, before "and", "but", "to". Never split a name or a number across lines.

## Social captions

Short, punchy, one to four words at a time, centred in the safe area (9:16: between about y=230 and y=1530 on a 1080x1920 frame). Burn them in, because many viewers watch muted and some platforms ignore sidecar files. Keep a clean version without burn-in as well.

## Burn in with FFmpeg

```bash
ffmpeg -i final.mp4 -vf "subtitles=final.srt:force_style='FontName=Inter,FontSize=14,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=1,Outline=2,Alignment=2,MarginV=60'" -c:a copy final_captioned.mp4
```

Use the brand font if the font file is installed on the machine; otherwise FFmpeg falls back silently, so check a frame.

## Deliver

- `.srt` sidecar for YouTube and most platforms.
- Burned-in version for Reels, TikTok and Shorts if the brief asks for it.
- For TV, the station's caption format and rules win.
