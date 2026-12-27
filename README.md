# Life Math Podcast

The files behind https://lifemathpodcast.iliya.ai: the website, the podcast feed and the audio.

- Vercel serves the website, the feed, the covers and the transcripts at lifemathpodcast.iliya.ai.
- GitHub Pages serves the audio at iliyavalchanov.github.io/life-math-podcast, because Vercel does not allow media hosting. Do not set a custom domain in GitHub Pages: it would redirect the audio.
- OP3 counts the downloads. Its address stands in front of each audio link in the feed. The stats are public: https://op3.dev/show/7ca7f0cf-7b26-5466-b968-e3f816158059

`feed.xml` is the podcast. Apple Podcasts, Spotify and the other apps read it. `index.html` is made from it by a script.

## Add an episode

1. Master the audio. This sets the loudness (-19 LUFS, mono, 96 kbps) and needs `ffmpeg`:
   `scripts/master.sh recording.wav audio/14-title.mp3`
2. Put a square cover of 1400 px or more in `images/episode-14.jpg`.
3. Copy the first `<item>` in `feed.xml` and change every field. Give it a new `guid`, the exact file size in bytes in `length`, and the seconds in `itunes:duration`.
4. Run `python3 scripts/build.py`. It checks the feed against the files and writes `index.html`.
5. Commit and push to `main`. That publishes the audio on GitHub Pages.
6. When the audio opens, publish the site: `vercel deploy --prod`

## Rules

- Never change the `guid` of a published episode. Apps would show it as a new episode.
- Never rename `feed.xml`, the repository or a file in `audio`.
- If OP3 stops working, remove `https://op3.dev/e,pg=.../` in front of the audio links in `feed.xml` and in `scripts/build.py`.
- Keep the whole site under 1 GB and each file under 100 MB. These are GitHub limits.

The show moved here from Buzzsprout in December 2026. The Buzzsprout account stays open on the free plan, because it redirects the old feed to this one.
