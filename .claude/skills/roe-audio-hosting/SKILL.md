---
name: roe-audio-hosting
description: Prepare and host audio answers for TDS ROE (public, CORS-enabled direct audio URL) and script the spoken answer — e.g. "why did you donate", "something you did on your own initiative". Use when a question asks for an audio URL or a voice recording.
---

# Audio answers + CORS hosting

## Hosting requirements (from past ROEs)
- Direct link to the audio file (.mp3/.m4a/.webm/.opus/.wav), not an HTML player page
- Response `Content-Type: audio/*`
- Header `Access-Control-Allow-Origin: *`
- Stays live for ≥ 1 week after the exam. Recordings are made public.

## Recommended hosts
1. **GitHub Pages**: add the file to a public repo with Pages enabled. URL `https://<user>.github.io/<repo>/answer.mp3`. Pages sends `Access-Control-Allow-Origin: *` and sets the audio content type.
2. **Cloudflare R2 public bucket** with a CORS rule allowing `*` GET.
3. Avoid Google Drive, OneDrive and Dropbox share links (they serve HTML pages or redirects, without CORS).

## Verify before submitting (you can run this)
```bash
curl -sI "$URL" | grep -iE "^(HTTP|content-type|access-control-allow-origin)"
```
You need HTTP 200, `content-type: audio/...` and `access-control-allow-origin: *`. Then press **Check** in the exam to confirm.

## Convert or trim recordings
```bash
ffmpeg -i input.m4a -t 120 -ac 1 -b:a 64k answer.mp3   # mono, ≤120 s
ffprobe -v error -show_entries format=duration -of csv=p=0 answer.mp3
```

## Script help
Help the user write *their own* honest talking points (never invent facts about them):
- **Donation reason:** name each person + email, then one concrete, specific reason (a shared project, a barter agreement, help they gave). Specific beats flattering.
- **Own initiative:** what they did → why nobody required it → ONE public artifact spelled out (URL / package name / PR number) → how an agent can verify it (a timestamp that predates any requirement, a contrast with what was assigned). Keep it to ≤120 s (~280 spoken words).
Remind them to speak naturally rather than reading AI text, since grading penalises generic answers.
