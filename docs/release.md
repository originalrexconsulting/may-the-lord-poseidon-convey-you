# Building and releasing

How the downloadable builds are made. What they are and where they unpack is in
`SYSTEM.md` ("Build and release"); the user-side instructions are in `README.md` and the
`docs/setup-*.md` guides.

## Versions

Calendar tags: `v2026.09.13`. A second release the same day is `v2026.09.13.1`, a third
`.2`. The release workflow rejects any other shape. The version is the tag without the
`v`, stamped into `poseidon --version` and into gdarchive's User-Agent
(`may-the-lord-poseidon-convey-you/2026.09.13 (+https://github.com/originalrexconsulting/may-the-lord-poseidon-convey-you)`).
Between tags a checkout reports `git describe` (`v2026.09.13-3-gabc1234`, `-dirty` when
modified) and a copy without `.git` reports `dev`.

## Cutting a release

```
git checkout main && git pull
make check-src && make dist && make check     # the same build CI will do, on this machine
git tag -a v2026.09.13 -m "v2026.09.13"
git push origin v2026.09.13
```

The tag push runs `.github/workflows/release.yml`:

1. `build`, a four-runner matrix: `ubuntu-24.04` (x86_64), `ubuntu-24.04-arm`,
   `macos-15` (Apple silicon), `macos-15-intel`. Each checks out with full history,
   installs Python 3.13, runs `make check-src`, then `make scie smoke-scie` for its own
   platform. The x86_64 Linux runner also runs `make pex smoke-pex` for the universal
   `.pex`. Every smoke test runs the artifact against a throwaway `HOME`: `--version`
   must print the tag's version, `gdarchive --help` must work, and `doctor` under a pty
   must show `terminfo: ok` and a numpy version. mpv is absent on runners by design;
   `doctor` says `mpv: not found` and nothing greps for it.
2. `release`: downloads the five artifacts, writes `SHA256SUMS`, and runs
   `gh release create` with the tag, install notes and auto-generated notes.

About ten minutes end to end. Each build job has `timeout-minutes: 15`: twice on
2026-09-14 (the Linux x86_64 job of `v2026.09.14`, the Intel Mac job of `v2026.09.14.2`)
a runner hung in `make scie smoke-scie` while the same step took minutes elsewhere, and
without the timeout it would have sat for GitHub's six hours. The hang was found on
2026-09-20, after the Linux x86_64 job hung three times in one evening (`v2026.09.19.1`
twice, `v2026.09.19.2` once): `smoke-scie` piped `doctor`'s pty output into `grep -q`,
grep exits on its first match, the next write to the pipe fails, and Python's `pty.spawn`
then stops reading the child for good (it marks stdout dead and only selects on stdin), so
the child is never drained or reaped. It bit only where the output arrived in more than one
chunk; locally it lands in one and gets through. `smoke-scie` now captures the output to a
file and greps that. When one job times out, or a download to a runner drops mid-transfer (the Intel Mac job of
`v2026.09.14.8`),
`gh run rerun --job <job-id>` reruns just that job; the other jobs' artifacts are kept and
the publish job follows. The release page then has six assets:
`poseidon-<ver>.pex`, the four `poseidon-<ver>-<os>-<arch>` binaries, and `SHA256SUMS`.
`sha256sum -c SHA256SUMS --ignore-missing` verifies a downloaded pair.

`workflow_dispatch` (Actions tab, "Run workflow", or `gh workflow run release.yml`) runs
the `build` matrix without publishing: the artifacts appear on the run page for a week.
Do that once before the first tag after a change to the build.

`.github/workflows/ci.yml` runs on every push to `main` and every pull request: syntax
check, the `scripts/deadtui.py` symlink guard, and the `.pex` build with its smoke test.

## Building locally

```
make dist                # dist/poseidon-<ver>.pex and dist/poseidon-<ver>-<os>-<arch> for this machine
make check               # check-src + smoke-pex + smoke-scie
make dist VERSION=2026.09.13
make clean               # removes build/ and dist/
```

Needs `git`, `make`, a CPython 3.13 on PATH as `python3.13` (`make PYTHON=python3.12`
also works; numpy 2.5 needs 3.12 or newer), and network access to PyPI and GitHub: the
first `make scie` downloads python-build-standalone and the `science` tool into
`~/.cache/pex`. `build/venv` holds pex itself and is the only place pip is used; the
runtime never needs pip. `make stage` copies the six shipped scripts into `build/src/`
and writes `_version.py` there; the checkout never holds a version file.

The scie build is pinned at the top of the Makefile: `PBS_RELEASE` (the
python-build-standalone release), `PY_VERSION` (its CPython patch) and `NUMPY`. A
rebuild months later produces the same binary. To move to a newer Python, bump the
three together, `make scie smoke-scie`, and run the release workflow's dry run before
tagging.

`science`, pex's scie builder, asks `api.github.com` for the release's asset list even
when the release is pinned. Unauthenticated, GitHub's shared runner addresses hit the
API rate limit (the v2026.09.13.4 run failed that way on the Apple silicon job). The
workflow exports `SCIENCE_AUTH_API_GITHUB_COM_BEARER` with the job's token; locally,
`SCIENCE_AUTH_API_GITHUB_COM_BEARER=$(gh auth token) make scie` does the same if you
ever see a 403 from the build.

Releases so far: `v2026.09.13` (the publish job failed for want of `-R`, so it was
published by hand from the run's artifacts), `v2026.09.13.1` (the fix, published by the
workflow), `v2026.09.13.2` (enik), `v2026.09.13.3` (cyclops), `v2026.09.13.4` (convey
and athena; the tag's run failed on the API rate limit above, so there is no release
for it), `v2026.09.13.5` (the same code with the pin and the token), `v2026.09.13.6`
and `.7`, `v2026.09.14` (the owl's dance; the Linux x86_64 job hung in `make scie
smoke-scie` for a quarter of an hour while the other three runners finished, the run was
cancelled, and there is no release for it), `v2026.09.14.1` (the same code plus
althea, published by the workflow), `v2026.09.14.2` (the owl's level gaze; the Intel
Mac job hung the same way and was rerun on its own), `v2026.09.14.3` (the 15-minute
timeout on the build jobs), `v2026.09.14.4` (the owl's grey eyes give light, the
far wing lifts against the lean; all four runners in about ninety seconds) and
`v2026.09.14.5` (the Memories section is gone, and JGB is Jerry's own band, 1970-1995:
the taperssection tapes under creator Jerry Garcia, since archive.org's `JGB`
collection is Melvin Seals' band after him) and `v2026.09.14.6` (volume control: +/-
step mpv's software gain by 5 within 0-100, m mutes, the level is remembered in
state.json; all four runners in under two minutes) and `v2026.09.14.7` (the day's big one, three merged PRs: This day, Tours, On the air, Bookmarks, Stats and the taper's notes in the TUI; the scylla, sleestak, stealie and wall light show modes, 24 in all; the sleep timer with a fade, the phone remote on port 8402, and `poseidon play` / `poseidon remote` for a player without the TUI; all four runners and the publish job in about a minute and a half) and `v2026.09.14.8` (README screenshots for the day's menus and modes, the Sleestak warming up at real loudness, Charybdis drinking less often; the Intel Mac job failed in `make scie` when the download of its Python dropped mid-transfer, `httpx.RemoteProtocolError: Server disconnected without sending a response`, and was rerun on its own with `gh run rerun --job`, a minute; the publish job followed) and `v2026.09.15` (docs only: AUDIO-ANSIBLE.md now says the DAC re-clocks only from an idle device, a sink already RUNNING resamples into its current rate, and the section 5 check waits for SUSPENDED first; all four runners and the publish job in a minute and a quarter) and `v2026.09.15.1` (the Sleestak chase the Marshalls: Will and Holly carry the torch, each Sleestak on its own step clock with a four-phase walk, the cornered charge, the crossbow bolt, and the sea creatures in poseidon each on their own stroke; all four runners and the publish job in two and a half minutes) and `v2026.09.15.2` (Athena's olive bough is a real bough, rooted off the left edge, twigs, leaves and olives, swaying in a wind that gusts with the music, and she rides it with the talons hooked under the wood, dancing on top of the sway; the Linux x86_64 job hung in `make scie smoke-scie` a third time while the other three runners finished in under a minute, the 15-minute timeout cancelled it, `gh run rerun --failed` picked the cancelled job up on its own (`gh run rerun --job` refuses once that rerun is in progress) and it took 34 seconds; the publish job followed) and `v2026.09.17` (the light show scales with the terminal's density: shrinking the font used to shrink stars, particles, the wall and every one-dot braille trace, now they keep their size on the glass and gain resolution; the waterfall falls, newest row at the top, and the up/down arrows flip it; rain is blue; the README links Releases and says what the rig is for; all four runners in about a minute and the publish job in a quarter of one, six assets) and `v2026.09.18` (the Stealie redrawn from the 1969 design, traced from a reference image into polygons: the skull's silhouette, the thirteen-point bolt, the eye sockets, nose and teeth, the field blue and red behind the skull, the disc red and blue either side of the bolt, built as mask layers once per terminal size; and the TUI holds the panel awake while the music plays, `KeepAwake` with `xset` and a logind idle inhibitor for up to 90 minutes past the last key, since mpv has no window here to stop the screensaver from; all four runners in under a minute, the slowest the Intel Mac at 50 seconds, and the publish job in 14, six assets) and `v2026.09.19` (the panel is held awake with `xset s reset` on every poll, the way mpv does it on X11, instead of switching the screen saver and DPMS off and putting them back: xfce4-screensaver reads the X state rather than ignoring it, so `xset s off` switched the desktop's screensaver off outright, and a killed player never ran the restore, which is how the box's panel stopped blanking for a day; nothing is switched off now, so when poseidon is not running the desktop blanks on its own timeout, on its own settings. SIGTERM and SIGHUP become the KeyboardInterrupt the UI loop already treats as quit, so a kill writes the position, stops the light show's parec child instead of orphaning it, and hands the terminal back; all four runners in 81 seconds end to end, the slowest the Intel Mac at 63, the publish job in 9, six assets) and `v2026.09.19.1` (the panel's display found through
logind instead of `$DISPLAY`, so the hold works from tmux on a tty, which is how the box is
driven; the Linux x86_64 job hung in `make scie smoke-scie` on the first attempt and again
on the rerun, the deadlock above, and there is no release for it) and `v2026.09.19.2` (the
same code plus Poseidon's eyes the colour of the water, cyan pair 1 instead of red, he is
not a stoner; the Linux x86_64 job hung a third time, the run was cancelled, and the
release was published by hand from the three green runners' artifacts plus a local build of
the Linux x86_64 binary and the `.pex`, the "If CI cannot publish" recipe below, six
assets; the Makefile fix followed) and `v2026.09.20` (KDFC is back on StreamTheWorld's
96 kbps mount with 36 more classical streams, 52 stations in all, and the radio list's
first row tunes a random one; the first tag since the `smoke-scie` fix, and the Linux
x86_64 job that used to hang finished in 38 seconds, the slowest the Intel Mac at 52,
the publish job in 10, six assets) and `v2026.09.23` (the panel is held for as long as
the light show is on the screen, the 90 minutes past the last key bounding the list view
only, after the box went dark mid-show again with nobody touching a key for hours; the
little owl's markings, pale scowling brows, spots over the crown, a hooked beak, navy
pupils and gold feet; a small touch to Althea; all four runners in 85 seconds end to end,
the slowest the Intel Mac at 65, the publish job in 10, six assets) and `v2026.09.27` (Find a song on the
home screen, the song index kept for good, and z streams random versions of a song; the
panel hold stands down while the lid is closed: the box is shut in a cabinet now with the
show watched over ssh, so `KeepAwake` reads `/proc/acpi/button/lid/*/state` on every poll
and a closed lid releases the hold as the music stopping does, the box side, never
suspend on the lid and `xrandr --output eDP-1 --off` at login, living in the owner's Ansible playbook;
all four runners in 114 seconds end to end, the slowest the Intel Mac at 97, the publish
job in 8, six assets) and `v2026.09.29` (`poseidon doctor` flags an audio card parked at
PipeWire's `off` profile — plugged in and enumerated but given no sink, so every stream
lands on the fallback device, which is how the Rotel went silent with nothing looking
broken; and the station list sorted by what it sounds like rather than by the printed
number, AAC weighted at about 1.5x MP3 so the France Musique streams outrank the MP3
320s; all four runners in 80 seconds end to end, the slowest the Intel Mac at 63, the
publish job in 8, six assets) and `v2026.10.02` (`poseidon doctor` also flags a card on
an output profile whose sink was never built, the Rotel twice on 2026-10-01 and 10-02:
WirePlumber's open raced the hot-plugged device, got EBUSY and never retried, and a power
cycle did not clear it, `systemctl --user restart wireplumber` did; and profile names that
hold a colon, like `output:analog-stereo`, are no longer cut to `output`; all four runners
in 70 seconds end to end, the slowest the Intel Mac at 51, the publish job in 12, six
assets) and `v2026.10.03` (`poseidon doctor` fixes the audio faults it finds and checks
again: a missing node gets WirePlumber restarted, a card at `off` gets its pinned profile
set, since WirePlumber restores a remembered `off` across a restart; the Rotel loses its
sink about one power-on in eight, reproduced by re-attaching the USB device in software,
and dropping the pro-audio pin only swaps that for the `off` failure; all four runners in
89 seconds end to end, the slowest the Intel Mac at 72, the publish job in 8, six assets)
and `v2026.10.04` (`o` plays the night a streamed song came from, from this second on: a
song stream, a random Dark Star after another, every version in date order, Rain and Snow,
plays one track per show and now carries each track's night, so `o` trades the stream for
that whole show at the same track and the same second and the set list goes on; on a row
of the queue, that row's night; the night rides in the saved queue and in History, where
↵ on a streamed song plays its night from the song on; all four runners in 80 seconds end
to end, the slowest the Intel Mac at 78, the publish job in 15, six assets) and
`v2026.10.04.1` (`o` keeps the song playing while the night is built around it: the first
cut reloaded the file and seeked back, and a stream took a breath doing it, which the owner
heard as a short pause; mpv's `playlist-clear` keeps the playing entry, so `Mpv.surround`
puts the night's tracks before and after it and the file plays on untouched, the clock
running 300.3, 300.5, 301.0 through the keypress on a sandboxed mpv against real
archive.org streams; all four runners in 63 seconds end to end, the slowest the Intel Mac
at 62, the publish job in 12, six assets) and `v2026.10.04.2` (the piece on the status
line: a FLAC Icecast mount, HLS and Radio France's AAC carry no in-band title, so the line
said "(no now-playing metadata on this stream)" through a whole symphony; the station
publishes the piece out of band all the same, `radio.py`'s `FEEDS` says where, the
sibling MP3 mount's title on the same Icecast status page for Naim, Rondo and Sector,
Triton for KDFC and KUSC, Radio France's livemeta, WNYC's whats_on, ABC, NPO, BBC and
Czech Radio, and the TUI's `NowPlaying` thread polls it every 20 s for the status line,
the light show's title bar, the remote, `i` and `poseidon play status`; `radio.py title`
lists it from the shell; identification by ear was dropped since AcoustID cannot match a
clip from the middle of a movement; and the splash screenshot retaken with Poseidon's
eyes the colour of the water, as the code has had them since `v2026.09.19.2`; all four
runners in 79 seconds end to end, the slowest the Intel Mac at 60, the publish job in
10, six assets) and `v2026.10.04.3` (Sector Nota loses its feed row: its three mounts carry one
programme, the FLAC 2.5 s behind the MP3s by envelope correlation, but the titles on
nota-160 and nota-mp3 and the site's own nowplaying-nota.txt sat frozen for an hour and a
half while the Jazz channel's moved, and a wrong piece is worse than the placeholder; the
README says classical radio beside the Dead collection, counts the 52 stations, and
catches up with `o` and the volume keys; all four runners in 91 seconds end to end, the
slowest the Intel Mac at 70, the publish job in 12, six assets) and `v2026.10.04.4` (the
player on another box: `poseidon --host box` runs the TUI, `play` and `remote` on the
machine in front of the owner while mpv runs on the box, reached over one ssh master that
forwards the box's mpv socket here with `-O forward`, so either side adopts the same player;
the light show's parec runs on the box too and its stream comes back over the same master,
so the FFT and the drawing cost the controller and the box runs mpv, parec and sshd only,
the show within a frame of the speakers as before; the box's shows on disk are indexed over
ssh and play from there, `d` fetches onto it, `poseidon doctor` says what the box has, the
status line says `@box` and `@box: reconnecting` while a dropped link is brought back
with the music never stopping; found on the way, mpv 0.40 leaves its socket file behind on
quit, so `Mpv.probe()` asks whether anything answers instead, and a sandbox without
`XDG_RUNTIME_DIR` never created the directory mpv binds in; `make check-remote` runs 33
checks against a stand-in `ssh`; the three PRs were merged into their base branches
rather than main, so the README PR carried two of them over; all four runners in 67
seconds end to end, the slowest the Intel Mac at 44, the publish job in 11, six assets) and
`v2026.10.04.5` (the first run from the desk machine showed `stopped  @box: reconnecting` and nothing
else: the desk machine's `~/.ssh/config` entry for the box carries LocalForward lines the interactive
session already held, the TUI's master inherited them, could not bind the ports and, with
`ExitOnForwardFailure`, exited before forwarding the mpv socket; `ClearAllForwardings=yes` on
every connection the TUI opens; the reason now stays on the message row in red until the box
answers and each retry restarts a player a rebooted box lost; `poseidon stop | pause | next |
prev | status` without the `play`; all four runners in 74 seconds end to end, the slowest the
Intel Mac at 57, the publish job in 9, six assets) and `v2026.10.04.6` (the show's keys sat dead
from the desk machine: its title bar asked `mpv.status()` every frame, twelve `get_property` round trips
each over the forwarded socket, and a stalled link made every one wait out three seconds;
`Mpv.get_many()` pipelines the twelve into one round trip, the title bar keeps the answer for
half a second, and over the link three silent seconds mark the socket dead so the reconnect
takes over; locally fifty status calls went from 12 to 6 ms; all four runners in 132 seconds
end to end, the slowest the Intel Mac at 113, the publish job in 10, six assets) and
`v2026.10.04.7` (two mpvs on the box on the same socket, the music on the one nobody could
reach: a restart from the desk machine failed to adopt the player, took "nothing answers" at its word,
`rm -f`'d the box's socket and started another; `Mpv.probe()` stopped at the first newline
and mpv broadcasts its events to a fresh client, so a live player changing tracks read as
absent one probe in a hundred, and a stalled link read the same; the probe now reads on
until the answer with its request id, and `Host.mpv_alive()` asks the box with `pgrep`
before anything unlinks the socket, so a player that is there but not answering is left
alone and the reconnect tries again; ssh forwarded the terminal's stdin to the box's
commands, the show's parec among them, and took keystrokes meant for curses, so every ssh the
TUI runs gets `/dev/null`; `poseidon doctor --host` runs the audio check, and its WirePlumber
fix, on the box as `host audio cards` by sending that section of poseidon.py to its python3;
all four runners in 64 seconds end to end, the slowest the Intel Mac at 47, the publish job
in 14, six assets) and `v2026.10.06` (three feed fixes from a day of two-hourly samples of all
18 station feeds, which found no composer-and-performer swap and no filename shown: Czech
Radio's items carry the performers in `interpret` and the work in `track` with the composer
in a trailing parenthesis when the station bothered, so the parser reads it that way instead
of calling the orchestra the composer; Rondo's Icecast titles arrive as UTF-8 read as
Latin-1, "JoÃ£o Pires", and a latin-1 round-trip repairs them where the bytes survived; NPO
named the conductor twice when the same person sat in two fields; all four runners in 77
seconds end to end, the slowest the Intel Mac at 58, the publish job in 11, six assets) and `v2026.10.06.1` (a start with no `--host` that takes the box from state.json says so
on the message line, "playing on box, the box named last time (--no-host plays here)", after
the desk sat silent with the music in the cabinet; and a stream with no sound twelve
seconds after it was asked for is reported in red, with one HEAD at the stream's host to tell
"can't reach archive.org (timed out)" from "archive.org answers, the stream has not started",
and "mpv could not open archive.org and stopped" when mpv drops the track, after archive.org
went down and the 1985-06-24 show sat "playing" in silence; the Intel Mac job failed in
`make scie` on a DNS lookup, `nodename nor servname provided, or not known`, two and a half
minutes in while the other three runners finished in under a minute, was rerun on its own with
`gh run rerun --job` in 107 seconds, and the publish job followed in 9, six assets),
`v2026.10.07` (college and public radio: two more rows under the classical one, 23 college
stations from KALX, KFJC and KZSU out to WFMU, WKCR and WREK, and 28 public ones from KPFA,
KPOO, KALW and KQED out to KCRW, KEXP, WWOZ and the NPR flagships, the Bay first in each,
every stream verified with ffprobe and six seconds of `mpv --ao=null`; the same list screen,
a random row per list, the home cursor back on the saved station's row, `poseidon play radio
kalx` and `radio college | public` from the shell; all four runners in 71 seconds end to end,
the slowest the Intel Mac at 69, the publish job in 10, six assets),
`v2026.10.08` (a proper moon for Athena's owl: its own ramp, grey to silver to pale ivory to
white, resting light silver where the star ramp had rested it on a periwinkle that read as
purple; 94 seconds end to end, the slowest the Intel Mac at 57, the publish job in 11, six
assets), `v2026.10.09` (docs only: the Lord Poseidon won't convey anyone, or Nobody, where
the README had him conveying nobody, which with the Cyclops's pun is Odysseus; 85 seconds end
to end, the slowest the Intel Mac at 64, the publish job in 13, six assets), `v2026.10.09.1`
(five light-show changes, PRs #92-#96, 24 modes to 28: the Sirens, whose song is the vocal band
fraying Odysseus's ropes at the mast; tonight's moon in its real phase over Athena and the night
seas; Circe, the cup, the wand, the sty and Hermes's moly blooming with the treble; Grumpy the
tyrannosaur, a stride on every beat, at the cave too small for him; and the marching bears,
traced from the owner's sticker sheet, five poses stepped on the beat; 88 seconds end to end,
the slowest the Intel Mac at 68, the publish job in 12, six assets), `v2026.10.17` (the phone
remote's Browse tab, PR #98: the TUI's own menus on the phone, a row tap for ↵ and its ▶ for `p`,
run on the UI thread on the phone's own menu stack, so the TUI's cursor stays put and whatever
plays is the TUI's; 72 seconds end to end, the slowest the Intel Mac at 54, the publish job in 9,
six assets) and `v2026.10.17.1` (the taper's notes on the phone, PR #100: an ⓘ on each show row,
in the Browse bar on a track list and beside the title for what is playing, the TUI's `i` wrapped
at 40 columns; 106 seconds end to end, the slowest the Intel Mac at 86, the publish job in 11,
six assets) and `v2026.10.25` (two merged PRs: one history.jsonl on the box the player is on,
PR #102, every machine that drives it adding to the same file over the ssh master with a 5 s
read deadline and a local fallback; and the Sirens are Draper's women, PR #103, both figures
traced from the 1909 painting into polygon loops, the standing one singing with dark auburn
hair, the reclining one red-haired with an eye, a soft nose and her sea-green tail kept to
the rock face at any terminal size, the lyre on the meadow at her side; 122 seconds end to
end, the slowest the Intel Mac at 97, the publish job in 15, six assets), `v2026.12.24` (Enik
boogies, PR #106: three beats in a row start him and three seconds without one bring back the
lumber; every beat drops him into a squat, feet planted, knees out, and the move changes every
eight; 102 seconds end to end, the slowest the Intel Mac at 63, the publish job in 32, six
assets) and `v2026.12.24.1` (Enik after the owner watched him, PR #107: one spike, not a crown;
a tunic that stops at the hips; the boogie in the hips, the cloth only following; a grimace in
the deep squat; a turn on his axis at the end of every eight beats; the hands weaving round
each other at the pace of the playing, apart and together again; a deeper, wider squat; 89
seconds end to end, the slowest the Intel Mac at 48, the publish job in 34, six assets) and
`v2026.12.24.3` (Enik never still, PR #1 of the re-created repository: with music he always
grooves, a bounce, the hips going, one foot tapping, keeping his own time when no beat comes,
and three beats in a row get him down, the squat, the steps, the hands; six moves now, the wave
and the swim among them, arms reaching out in front with depth of their own; he turns from side
to side instead of facing the viewer, sways, shimmies his shoulders, hops and leaps; limbs with
girth, lit from the left, a shadow on the floor; and only silence stops him, where a soft
classical passage used to; the costume lumber is gone; 93 seconds end to end, the slowest the
Intel Mac at 71, the publish job in 14, six assets) and `v2026.12.30` (Canta Napoli, PR #4:
a fourth radio row for the songs that come from Naples, six stations chosen by what they play
and two from Sicily, with a listening guide in `docs/canta-napoli.md`; 88 seconds end to end,
the slowest the Intel Mac at 66, the publish job in 13, six assets) and `v2027.01.01` (Athena
in the round, PR #3: her head and body shaded as balls lit from the moon's side, pale gold
facing it, burnt orange turned away, a silver rim on the moon's edge, brighter the louder the
music; the head turns on its neck instead of sliding, the breast chevrons twist with the sway,
a ripple of light runs over her feathers, and now and then she goes once round on her talons,
slowly, eight beats, the wings half open; the first push of the tag was refused, the agent's
fine-grained token being owned by the account and not the organisation, so it could read the
public repository and write nothing, and a web `gh auth login` put it right; the build host had
no `make`, venv or mpv, so the local `make dist && make check` was skipped and CI's green run
on the merge stood in for it; 104 seconds end to end, the slowest the Intel Mac at 75, the
publish job in 21, six assets).

## If CI cannot publish

Build on the machines you have and publish by hand:

```
gh auth login
make dist VERSION=2026.09.13
cd dist && sha256sum * > SHA256SUMS
gh release create v2026.09.13 --title v2026.09.13 --generate-notes *
```

`gh release upload v2026.09.13 <file>` adds an artifact built elsewhere to an existing
release; regenerate and re-upload `SHA256SUMS` (`--clobber`) afterwards.

## Cross-building

Only if a native runner is unavailable (the Intel Mac label is the likely casualty). On
a machine of the same OS, replace `--python $(PYTHON) --scie-platform current` in the
`scie` recipe with a wheel-only target:

```
--platform macosx_10_13_x86_64-cp-313-cp313 --scie-platform macos-x86_64
--platform manylinux_2_28_aarch64-cp-313-cp313 --scie-platform linux-aarch64
```

The result cannot be smoke-tested on the build host; skip `smoke-scie` for that job and
test the file on a real machine before tagging.

## Caches on a user's machine

- `~/.cache/nce` (macOS `~/Library/Caches/nce`): the scie's unpacked CPython, about
  120 MB per release, never pruned. `SCIE_BASE=/elsewhere` relocates it.
- `~/.cache/pex`: the venv the scie builds on first run, and the `.pex`'s own unpacked
  state. `PEX_ROOT` relocates it.
- Deleting either is always safe; the next run rebuilds it in a few seconds.
- `~/.cache/deadtui` is the program's own state and is unaffected by any of this.

Escape hatches if a built binary misbehaves on some terminal: `TERMINFO_DIRS=/path`
(the build's ncurses is static; `poseidon doctor` shows what it found), or use the `.pex`
with the system Python.
