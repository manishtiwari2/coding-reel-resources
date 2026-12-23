# YouTube link to handwritten notes

A Claude Code skill. Send a YouTube link and get topic-wise notes, diagrams,
flashcards, key terms and a revision list as a PDF. Every time stamp is checked
against the captions and opens the video at that moment.

See the [example PDF](example/system-design-notes.pdf): notes on ByteByteGo's
[7 System Design Concepts](https://www.youtube.com/watch?v=Qd9tJ3H_hPE).

## Install

You need Claude Code, Python 3, and Chrome or Edge.

Paste this into Claude Code:

```
Install this skill: copy the folder reel-06-youtube-notes/youtube-notes from
https://github.com/manishtiwari2/coding-reel-resources to ~/.claude/skills/youtube-notes,
then run: pip install yt-dlp
```

Read the two scripts first. It is a good habit for any skill.

## Use

```
Make notes from this video: <YouTube link>
```

## Limits

- The video needs captions.
- Automatic captions can be wrong. Check important facts in the video.
- If yt-dlp fails, update it: `pip install -U yt-dlp`.
