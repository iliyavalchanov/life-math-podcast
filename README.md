# Life Math Podcast

The files behind https://podcast.iliya.ai: the website, the podcast feed and the audio. GitHub Pages serves this folder as it is.

`feed.xml` is the podcast. Apple Podcasts, Spotify and the other apps read it. `index.html` is made from it by a script.

## Add an episode

1. Master the audio. This sets the loudness (-19 LUFS, mono, 96 kbps) and needs `ffmpeg`:
   `scripts/master.sh recording.wav audio/14-title.mp3`
2. Put a square cover of 1400 px or more in `images/episode-14.jpg`.
3. Copy the first `<item>` in `feed.xml` and change every field. Give it a new `guid`, the exact file size in bytes in `length`, and the seconds in `itunes:duration`.
4. Run `python3 scripts/build.py`. It checks the feed against the files and writes `index.html`.
5. Commit and push.

## Rules

- Never change the `guid` of a published episode. Apps would show it as a new episode.
- Never rename `feed.xml`.
- Keep the whole site under 1 GB and each file under 100 MB. These are GitHub limits.

The show moved here from Buzzsprout in December 2026. The Buzzsprout account stays open on the free plan, because it redirects the old feed to this one.
