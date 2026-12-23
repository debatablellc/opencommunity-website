# Meeting Video Recording and Archiving

Recording government meetings and making those recordings publicly accessible is
one of the highest-value things a local government body can do for its community.
A video archive of your meetings gives residents who couldn't attend a way to see
exactly what happened — not just what the minutes say, but the full deliberation,
the questions asked, the public comments, and the votes.

This page is a resource for government clerks and administrators on how to record,
publish, and archive meeting videos at low cost.

---

## Why video matters

Meeting minutes are the official record, but they don't capture everything:

- **Nuance in deliberation.** A board member's reasoning for a vote, a staff
  presentation, the back-and-forth between officials on a complex question —
  these are in the video, not in the minutes.
- **Public comment in full.** Minutes often summarize public comments or list
  names without quoting speakers. Video preserves every resident's voice.
- **Accountability.** When a vote's context is recorded, officials can be held
  to what they said, not just what was written down afterward.
- **Accessibility.** Residents who work during meeting hours, have mobility
  limitations, or live outside the meeting area need a way to see what happened.

---

## Recording options by budget

### Free: Zoom or Teams + YouTube

If your body already holds hybrid or fully virtual meetings on Zoom or Microsoft
Teams, both platforms can stream directly to YouTube at no cost:

**Zoom → YouTube Live:**
1. Enable "Live Streaming" in your Zoom account settings
2. Connect your YouTube channel
3. When starting a meeting, click "More" → "Live on YouTube"
4. Set the stream to Public or Unlisted

**Teams → YouTube:** Teams live events can be streamed to external platforms
via RTMP. This requires a bit more setup but is available on most Teams plans.

After the meeting ends, the YouTube stream automatically becomes a recorded video
on your channel — instantly archived and publicly accessible.

**Cost:** Free for Zoom Basic/Pro with YouTube. The YouTube channel is free.

---

### Low cost: a dedicated camera + YouTube

For in-person meetings, a single camera pointed at the board dais with a USB
or HDMI connection to a laptop running OBS Studio (free) can produce a
professional-quality recording.

**Equipment for a typical meeting room:**
- A PTZ camera or wide-angle webcam ($100–$400) on a tripod
- A laptop or dedicated mini PC to run OBS
- A USB or HDMI capture card if the camera uses HDMI out
- A boundary microphone or ceiling mic for audio (critical — bad audio makes
  recordings unusable)

**OBS Studio** (free, open source) handles recording and can stream directly
to YouTube Live while simultaneously saving a local copy. Many township and
school board clerks use this setup.

**Cost:** $200–$600 one-time for equipment. Zero ongoing cost with YouTube.

---

### Municipal platforms: Granicus / Swagit / Civic Media

Larger cities and counties often use dedicated municipal video platforms:

- **Granicus** — integrates with Legistar and other Granicus products; supports
  captioned video synced to agenda items
- **Swagit** — widely used by Texas municipalities; produces indexed video
- **Civic Media / 12 Twenty** — regional provider common in the Midwest

These platforms are more expensive ($500–$3,000/year) but provide features like
agenda-indexed video (jump to a specific agenda item) and automatic closed
captioning. If your body is already a Granicus customer for meeting management,
video through the same account is often low incremental cost.

---

### Live cable channel (PEG access)

Many communities still operate Public, Educational, and Government (PEG) access
channels on local cable networks. If your area has a PEG channel, it may be
able to record and air your meetings at no cost to you.

PEG access is funded by cable franchise fees. Contact your local cable company
or municipal telecommunications coordinator to find out what's available in
your area.

---

## Publishing your recordings

**YouTube** is the most practical archive for most government bodies:

- Free unlimited storage and streaming
- Automatically indexed by Google Search
- Shareable direct links for specific timestamps
- Automatic caption generation (quality varies; human review recommended)
- Playlists let you organize by year, body, or topic

**Recommended YouTube practices:**
- Create a dedicated channel for your government body (e.g. "Cascade Township
  Government")
- Use consistent video titles: `Township Board Meeting — March 11, 2026`
- In the video description, paste a link to the corresponding agenda PDF
- Set videos to Public (not Unlisted) so they're searchable
- Keep old videos — don't delete them when a year ends

**Your government website.** Many meeting portals (CivicEngage, BoardDocs,
CivicClerk) allow attaching a video URL to a meeting record. Adding the YouTube
link to the meeting entry creates a single source of truth — the agenda, minutes,
and video are all in the same place.

---

## Closed captioning and accessibility

The Americans with Disabilities Act requires that government information be
accessible to people with hearing disabilities. For video recordings, this means
closed captions.

**YouTube auto-captions** are a starting point but are not ADA-compliant on their
own — they can have significant errors, especially on names, technical terms, and
local place names.

**Options for compliant captioning:**

- **Rev.com** — human-reviewed transcripts starting at $1.50/minute. Upload
  your video, download the VTT caption file, upload it to YouTube.
- **Otter.ai** — AI transcription with human review features. Good for teams
  that want an affordable hybrid option.
- **In-house review** — Your clerk or a volunteer reviews and corrects the
  auto-generated captions in YouTube's built-in caption editor.

For most township and school board meetings (60–120 minutes), human-reviewed
captions cost $90–$180 per meeting at professional transcription rates.

---

## Long-term archiving

Video files are large. YouTube is free and reliable but is a commercial platform —
it could change its terms. For bodies that want a local archive:

**Local backup.** OBS Studio saves a local copy of every recording by default.
An external hard drive ($60–$100) stores roughly 500 hours of 1080p video.
A simple policy of "quarterly backup to external drive" costs almost nothing.

**Internet Archive (archive.org).** The Internet Archive accepts government
records for permanent free hosting. Meeting videos can be uploaded as a public
collection. This is not a substitute for YouTube (Archive.org is slower and
less discoverable) but serves as a permanent secondary copy.

**Municipal server or cloud storage.** Bodies with IT staff can store originals
in a local NAS or in a cloud bucket (AWS S3, Backblaze B2). This requires
more infrastructure but gives the government direct control over its archive.

---

## Connecting video to OpenCommunity

OpenCommunity indexes the meeting records your body publishes — agendas, minutes,
and document packets. If your meeting portal includes a video URL in the meeting
record, that link is indexed alongside the documents.

For bodies using Granicus or Swagit, OpenCommunity can index video metadata when
it's part of the platform's public feed. For bodies using YouTube, the most
effective approach is to include the YouTube link in your meeting portal's notes
or description field for each meeting.

If you have questions about connecting your video archive to OpenCommunity's index,
contact [trent@mercature.net](mailto:trent@mercature.net).

---

## Resources

- [National Association of Counties — Meeting Technology Guide](https://www.naco.org)
- [Municipal Clerks Education Foundation](https://www.iimc.com) — IIMC offers
  training for municipal clerks on records management and technology
- [OBS Studio](https://obsproject.com) — free, open-source recording and streaming
- [YouTube for Nonprofits and Government](https://support.google.com/youtube)
- [Rev.com captioning](https://www.rev.com) — human-reviewed transcripts
- [Internet Archive upload](https://archive.org/upload/) — free permanent archiving
- [ADA Title II guidance on digital accessibility](https://www.ada.gov/resources/2024-03-08-web-rule/)
  — updated 2024 rules covering government websites and video captioning
