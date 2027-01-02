#!/usr/bin/env python3
"""deadviz.py - terminal light show driven by whatever PipeWire is playing.

Captures the default sink's monitor (so it hears exactly what the Rotel gets,
from any player) with parec, runs a small FFT with numpy, and draws patterns
in curses. Used by May-The_Lord_Poseidon-Convey-You.py, formerly deadtui.py (key v, and as an idle screensaver) and runs on
its own for testing:

    deadviz.py            # v next mode (V previous), 1-9/0 pick the first ten, Esc quits
    deadviz.py --host box   # the music plays on another box: parec runs there over ssh and
                             # its stream is read here, so the FFT and the drawing cost this
                             # machine (poseidon --host; POSEIDON_HOST and state.json remember)

Modes:
  bars       mirrored spectrum with peak markers
  plasma     blue/green colour field that breathes with the bass
  scope      stereo Lissajous in braille
  rings      pulsing tunnel
  waterfall  blue/cyan scrolling spectrogram, newest at the bottom
  fire       red/orange/yellow flames whose heat comes from the spectrum
  rain       blue falling glyph columns, white at the head, spawned where the music is loud
  stars      blue/white warp-speed starfield, faster with the bass
  wave       cyan/white stereo waveform, left over right
  radial     orange/gold spectrum around a circle, bass at the top
  particles  fireworks: every beat launches a burst in its own colour
  meters     big green/yellow/red VU meters: L, R, bass, mid, treble with peak hold
  spiral     purple/pink rotating three-arm spiral that flares with each band
  life       green/white Conway's Life, seeded by the beat
  poseidon   the Earth Shaker swims a night sea: the bass raises the swell, the
             treble puts stars in the sky and foam on the crests, a real beat shakes
             the earth and lights the trident. He gets bored (or the music goes
             quiet), dives, lurks on the bottom with his eyes burning, and a big
             beat brings him back up. Company drops by now and then, never all at
             once: sharks (more with the bass), a whale that spouts, dolphins that
             jump on the beat, drifting jellyfish, a crab on the bottom
  enik       Enik the Altrusian, head to foot, and with music he is never still.
             Grooving, he bounces a little, his hips go side to side, his arms
             hang loose and one foot taps; with no beat to go by he keeps his own
             time. Three beats in a row and he gets down: every beat drops him
             into a squat, knees out, the hips swing wide, a foot comes up on
             each beat, and the hands dance too; every eight beats the move
             changes (the bounce, arms pumping; down low; the side step; the wave; the swim; his
             mojo, the hands weaving round each other in front of him at the pace
             of the playing, apart and together again), and at the end of every
             eight he turns once round on his axis. Three seconds without a beat
             and he eases back to the groove. He does not stand square to us: he
             turns from one side to the other and back, sways over his feet,
             shimmies his shoulders now and then, hops (a leap when he is down),
             and for the wave turns right to one side, both arms reaching out
             level with a ripple running down them, or swims, the
             arms out in front nearly side by side, one light stroke after the
             other. Only silence stops him, not a soft passage. The bass opens the time doorway
             behind him, the treble lights the crystal matrix (one crystal per
             band), a beat flashes his eyes and he hisses; silence stops him,
             arms down, and the doorway will not open
  cyclops    Polyphemus lounges in his cave, breathing with the bass, his one eye on
             the loudest band. Sheep graze at his feet (more with the treble); a few
             are men, some of them hiding underneath. A big beat and he reaches down,
             picks a man, and eats him: a tally on the wall keeps count. Silence puts
             him to sleep, and if it lasts, a glowing stake comes in from the mouth of
             the cave, he wakes up roaring that Nobody did it, the flock runs out with
             the men under it, and the cave starts over
  convey     May the Lord Poseidon convey you: the voyage Polyphemus promised. A black
             ship rows west across the night sea toward Ithaca, faster the louder the
             music, oars on the beat, sail full with the mids. On a big beat the Earth
             Shaker rises ahead of it, trident up, and conveys it his way: a wave
             throws the ship back east and takes a companion. Lose them all and
             Odysseus is alone on a raft. Reach Ithaca at last and it starts over
             at the Cyclops's island, boulder and all
  athena     the grey-eyed goddess, as her owl: the little owl on an olive branch,
             big as the screen, under the moon over the Parthenon. She is round, and the
             moon lights her: pale gold on the moon's side, burnt orange turned away, a
             silver rim, brighter the louder the music, and her feathers shimmer. Once
             in a while, deep in the dance, she turns slowly once round on the bough. Its wings are the
             spectrum, one feather per band, fanning open as the music gets loud and
             snapping wide on a beat. The eyes dilate with the bass and follow the
             stereo balance; the head snaps toward the loudest band the way an owl's
             does, the face riding round the ball of the head. Quiet music and it asks the only question an owl asks; the answer
             here is Nobody. Long enough and it turns its head all the way round.
             The bough sways in a wind that gusts with the music, and she rides it
  althea     the healer, not the goddess: Althaea, at the hearth in Calydon with the
             brand that holds her son's life. The fire is the spectrum, one flame per
             band, the ember of the log glows with the bass, sparks fly on a beat and
             the smoke thickens with the mids. Hollyhocks, her own plant, bloom with
             the treble. She dances seated, hair a beat behind her shoulders, one hand
             keeping time on her knee. Music too hot for too long and she draws the
             brand out and raises a palm: cool down boy. Settled, she puts it back.
             Silence and she stirs the embers: easy Jim
  circe      Aeaea: the goddess of the lovely braids in her hall, at a loom whose warp
             threads are the spectrum, the wine bowl on the table. The companions come
             in from the woods one by one and she gives each the cup; a big beat and her
             wand turns him into a pig, and he trots off to the sty. With six in the sty,
             Odysseus comes with Hermes's moly, black at the root, its flower like milk,
             blooming with the treble; in full bloom he takes it in, the wand fails, he
             draws his sword, she yields, and the pigs are men again, taller than before.
             Silence and she sings at her loom, and the web grows
  sirens     the voyage's next island: the two Sirens on their flowery meadow, traced
             from Draper's 1909 painting — one standing with her head thrown back in
             song, one reclining with an arm stretched toward the ship and her tail
             trailing down the rock — the bones of men at its foot, a lyre at the
             reclining one's hand strung with the treble. Their song is the vocal band:
             the mouths open with it, the figures and their hair sway with it, and
             notes drift out to the ship. The crew row past with wax in
             their ears; Odysseus is lashed to the mast and hears it all. Hold the song
             near the island and the ropes give, one by one, and he begs to be let loose;
             a beat and Perimedes and Eurylochus bind him faster. Lose all three and he is
             over the side and swimming for the meadow until they haul him back. Near the
             island the wind drops and they furl the sail. Silence, and Kafka has the
             last word: their silence is the more fatal weapon
  scylla     the strait, the next chapter of the voyage: Scylla's rock on the left with
             her cave and six necks swaying out of it, Charybdis on the right, a whirlpool
             that dips the sea and spins faster and wider with the bass. The ship rows
             west between them. Near the whirlpool the bass drags on the oars and spins
             the ship, and if it stays high she drinks it down and spits it back three
             seconds later, one companion fewer. In reach of the rock a big beat sends a
             head down to the deck and Scylla takes one. Through the strait, it starts
             again from the east with six at the oars
  sleestak   the Lost City at night: the pylon's crystals lit by the bass, columns in
             the dark, and Will and Holly Marshall with the torch, whose flame is the
             bass. The Sleestak come out of the dark on either side, eyes first, and
             chase them the way Sleestak do: slow, arms out, each on its own step, only
             while the music is warm, faster the warmer, dead still when it goes quiet.
             The torch's light is all that keeps them back: the Marshalls back away from
             whichever side is pressing, cornered against a column they wave the torch
             and push through, and a flare sends the Sleestak back with an arm up. A beat
             flashes their eyes and they hiss, a big one and a crossbow bolt flies wide.
             Long enough in the cold and they go back where they came from
  grumpy     the Land of the Lost by day: Grumpy the tyrannosaur comes out of the tree
             ferns, a stride on every beat and the ground shaking where he puts his foot
             down, roaring on a big one. Will, Holly and Cha-Ka run for their cave, which
             is too small for him: he gets his snout in and snaps at the dark on the beat,
             their eyes looking back at him, then gives up and stomps off, and they come
             out until he comes back. The fronds flutter with the treble. Silence and he
             lies down where he is and sleeps
  stealie    steal your face, traced from the 1969 design: the skull in the ring, blue
             and red behind it, the disc in the cranium red and blue either side of the
             thirteen-point bolt, which flashes white on a beat. The red lights with the
             bass, the blue with the treble, the eye sockets open with the bass, and
             the thirteen points around the ring are one group of bands each, turning
             faster with the music
  bears      the marching bears, traced from the five of the sticker sheet after Bob
             Thomas's 1973 back cover for Bear's Choice: blue, green, yellow, orange and
             pink, each with its ruff, marching across in a line and round again. On each
             beat every bear steps on to the next of the five poses with a hop, so the
             line high-steps the way Bear said they did (marching, not dancing); each
             hops higher and brightens with its own fifth of the spectrum, bass to the
             blue. Silence and they stand and wait for the band
  wall       the Wall of Sound, 1974: the PA as stacks of cabinets, one stack per
             instrument in the places they stood: Bob, Phil's quad bass (four columns,
             one per string), the vocal cluster in the middle and tallest, Jerry, Keith,
             the drums. Each stack lights from the bottom with its own bands, the peak
             cabinet holds, a beat shakes the scaffold

Stock packages only: python3-numpy, pulseaudio-utils (parec via pipewire-pulse).
On macOS there is no monitor source: install BlackHole (brew install blackhole-2ch),
set it as the output device (or a Multi-Output Device with it and the DAC), and the
tap reads it back through ffmpeg's avfoundation input. DEADVIZ_DEVICE names the
device (default "BlackHole 2ch"); DEADVIZ_CAPTURE forces parec or ffmpeg.

The moon over Athena's owl and over the night seas is tonight's, in its real phase;
DEADVIZ_MOON=0.5 forces one (0 new, 0.25 first quarter, 0.5 full, 0.75 last quarter).
"""

import curses
import math
import os
import shutil
import subprocess
import sys
import threading
import time

import numpy as np

RATE = 44100
CHUNK = 1024          # samples per parec read
WINDOW = 2048         # FFT size
BANDS = 48
FPS = 24
TAP_LATENCY_MS = 40   # parec's buffer: how far the show trails the speakers, plus up to one frame
REF_H, REF_W = 40, 140   # the terminal the cell-counted modes were drawn for; Viz.density() scales them from here
MODES = ["bars", "plasma", "scope", "rings", "waterfall", "fire", "rain", "stars",
         "wave", "radial", "particles", "meters", "spiral", "life", "poseidon", "enik", "cyclops", "convey",
         "athena", "althea", "circe", "sirens", "scylla", "sleestak", "grumpy", "stealie", "bears", "wall"]

BLOCKS = " ▁▂▃▄▅▆▇█"
BRAILLE_BASE = 0x2800
BRAILLE_DOTS = [[0x01, 0x08], [0x02, 0x10], [0x04, 0x20], [0x40, 0x80]]  # [row][col]
GLYPHS = "ｱｲｳｴｵｶｷｸｹｺｻｼｽｾｿﾀﾁﾂﾃﾄﾅﾆﾇﾈﾉﾊﾋﾌﾍﾎﾏﾐﾑﾒﾓﾔﾕﾖﾗﾘﾙﾚﾛﾜﾝ0123456789Z:."


# --------------------------------------------------------------------------- audio

class Capture(threading.Thread):
    """Keeps the last WINDOW stereo samples from the default sink monitor: this machine's, or
    with a host (poseidon.Host) the box the music plays on, its parec run over ssh and the raw
    stream read from the pipe. The box pays for parec and ssh; the FFT happens here."""

    PAREC = ["parec", "--raw", "--format=s16le", f"--rate={RATE}", "--channels=2",
             "-d", "@DEFAULT_MONITOR@", f"--latency-msec={TAP_LATENCY_MS}"]

    def __init__(self, host=None):
        super().__init__(daemon=True)
        self.host = host
        self.buf = np.zeros((WINDOW, 2), dtype=np.float32)
        self.lock = threading.Lock()
        self.proc = None
        self.error = None
        self.alive = True

    def backend(self):
        """(name, command) for the audio tap, or (None, why)."""
        if self.host:
            return f"parec@{self.host.name}", self.host.exec_prefix() + self.PAREC
        want = os.environ.get("DEADVIZ_CAPTURE", "auto")
        if want in ("auto", "parec") and shutil.which("parec"):
            return "parec", list(self.PAREC)
        if want in ("auto", "ffmpeg") and shutil.which("ffmpeg") and (sys.platform == "darwin" or want == "ffmpeg"):
            # macOS: no monitor source exists, so route output through a loopback device
            # (BlackHole, free) set as the system output, and read that device back.
            dev = os.environ.get("DEADVIZ_DEVICE", "BlackHole 2ch")
            return "ffmpeg", ["ffmpeg", "-hide_banner", "-loglevel", "error", "-f", "avfoundation", "-i", f":{dev}",
                              "-ac", "2", "-ar", str(RATE), "-f", "s16le", "-"]
        if sys.platform == "darwin":
            return None, "no audio tap: brew install ffmpeg blackhole-2ch, set BlackHole as output (DEADVIZ_DEVICE names it)"
        return None, "no audio tap: parec (pulseaudio-utils, via pipewire-pulse) is not installed"

    def run(self):
        name, cmd = self.backend()
        if not name:
            self.error = cmd
            return
        try:
            # stdin from /dev/null: with the tap on a box the command is ssh, which forwards its stdin,
            # and inherited from the show that is the terminal, so it took keys meant for curses
            self.proc = subprocess.Popen(cmd, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        except OSError as e:
            self.error = f"{name}: {e}"
            return
        need = CHUNK * 2 * 2
        while self.alive:
            data = self.proc.stdout.read(need)
            if not data:
                self.error = (f"{name} ended (the ssh link, or no sink there?)" if self.host
                              else f"{name} ended (is a sink present?)" if name == "parec"
                              else f"{name} ended (is the loopback device present? DEADVIZ_DEVICE)")
                return
            frames = np.frombuffer(data, dtype=np.int16).astype(np.float32) / 32768.0
            frames = frames.reshape(-1, 2)
            with self.lock:
                self.buf = np.concatenate([self.buf[len(frames):], frames])

    def stop(self):
        self.alive = False
        if self.proc:
            self.proc.kill()

    def samples(self):
        with self.lock:
            return self.buf.copy()


class Analyzer:
    """Log-spaced band magnitudes in 0..1 with attack/decay smoothing, plus bass/mid/treble energy."""

    def __init__(self):
        self.window = np.hanning(WINDOW).astype(np.float32)
        freqs = np.fft.rfftfreq(WINDOW, 1.0 / RATE)
        edges = np.geomspace(35, 16000, BANDS + 1)
        self.bins = [np.where((freqs >= lo) & (freqs < hi))[0] for lo, hi in zip(edges[:-1], edges[1:])]
        for i, b in enumerate(self.bins):           # make sure every band owns at least one bin
            if len(b) == 0:
                self.bins[i] = np.array([min(len(freqs) - 1, int(edges[i] / freqs[1]))])
        self.level = np.zeros(BANDS)
        self.peak = np.zeros(BANDS)
        self.bass = self.mid = self.treble = 0.0
        self.beat = 0.0
        self.rms = 0.0
        self.rms_lr = (0.0, 0.0)
        self._bass_hist = []

    def update(self, stereo):
        mono = stereo.mean(axis=1)
        spec = np.abs(np.fft.rfft(mono * self.window)) / (WINDOW / 4)   # full-scale sine -> ~1.0 (0 dB)
        mags = np.array([spec[b].max() for b in self.bins])
        db = 20 * np.log10(mags + 1e-6)
        norm = np.clip((db + 60) / 60, 0, 1)          # -60 dB .. 0 dB -> 0..1
        # tilt: the ear + music both roll off; lift the top so bars look balanced
        norm = np.clip(norm * np.linspace(1.0, 1.35, BANDS), 0, 1)
        self.level = np.where(norm > self.level, norm * 0.6 + self.level * 0.4, self.level * 0.85)
        self.peak = np.where(self.level > self.peak, self.level, self.peak - 0.015)
        third = BANDS // 3
        self.bass = float(self.level[:third].mean())
        self.mid = float(self.level[third:2 * third].mean())
        self.treble = float(self.level[2 * third:].mean())
        self._bass_hist.append(self.bass)
        self._bass_hist = self._bass_hist[-30:]
        avg = sum(self._bass_hist) / len(self._bass_hist)
        self.beat = max(0.0, self.bass - avg) * 4
        self.rms = float(np.sqrt((mono ** 2).mean()))
        self.rms_lr = tuple(float(x) for x in np.sqrt((stereo ** 2).mean(axis=0)))


# --------------------------------------------------------------------------- palette

# Each ramp is 31 colours on the 256-colour cube, registered as a block of colour pairs starting at
# the number below (fg = ink on the default background, bg = background colour). Pairs 1-3 belong to
# deadtui; eight blocks of 31 from pair 4 end at 251, so any 256-colour terminal is fine. Blocks beyond
# that need extended pairs (ncurses 6 / python 3.10+, COLOR_PAIRS 65536); where they are missing,
# build_palette() aliases the block to the main ramp instead.
RAMPS = {   # name: (first pair, kind, cube corners (r, g, b in 0..5), 8-colour fallback)
    "main_fg":  (4,   "fg", [(1, 0, 3), (3, 0, 5), (5, 0, 4), (5, 1, 2), (5, 3, 0), (5, 5, 1)],
                 ["MAGENTA", "RED", "YELLOW", "WHITE"]),           # purple -> magenta -> orange -> yellow
    "main_bg":  (35,  "bg", [(1, 0, 3), (3, 0, 5), (5, 0, 4), (5, 1, 2), (5, 3, 0), (5, 5, 1)],
                 ["MAGENTA", "RED", "YELLOW", "WHITE"]),
    "fire_bg":  (66,  "bg", [(1, 0, 0), (3, 0, 0), (5, 0, 0), (5, 2, 0), (5, 4, 0), (5, 5, 3)],
                 ["RED", "RED", "YELLOW", "WHITE"]),               # dark red -> red -> orange -> yellow -> white
    "star_fg":  (97,  "fg", [(0, 0, 2), (0, 1, 4), (1, 2, 5), (2, 4, 5), (4, 5, 5), (5, 5, 5)],
                 ["BLUE", "BLUE", "CYAN", "WHITE"]),               # navy -> blue -> sky -> white
    "rain_fg":  (128, "fg", [(0, 1, 0), (0, 2, 0), (0, 4, 0), (1, 5, 1), (3, 5, 3), (5, 5, 5)],
                 ["GREEN", "GREEN", "GREEN", "WHITE"]),            # dark green -> green -> pale green -> white
    "water_bg": (159, "bg", [(0, 0, 1), (0, 0, 3), (0, 1, 5), (0, 3, 5), (0, 5, 5), (3, 5, 5)],
                 ["BLUE", "BLUE", "CYAN", "CYAN"]),                # navy -> blue -> cyan -> pale cyan
    "life_bg":  (190, "bg", [(0, 1, 0), (0, 3, 0), (0, 5, 0), (2, 5, 2), (4, 5, 4), (5, 5, 5)],
                 ["GREEN", "GREEN", "GREEN", "WHITE"]),            # dark green -> green -> pale green -> white
    "spark_fg": (221, "fg", [(5, 0, 0), (5, 5, 0), (0, 5, 0), (0, 5, 5), (0, 0, 5), (5, 0, 5)],
                 ["RED", "YELLOW", "GREEN", "CYAN"]),              # hue wheel: red -> yellow -> green -> cyan -> blue -> magenta
    "spiral_fg": (256, "fg", [(1, 0, 2), (2, 0, 4), (4, 0, 5), (5, 0, 4), (5, 2, 4), (5, 4, 5)],
                 ["MAGENTA", "MAGENTA", "MAGENTA", "WHITE"]),      # deep purple -> violet -> magenta -> pink
    "wave_fg":  (287, "fg", [(0, 2, 2), (0, 3, 3), (0, 5, 5), (2, 5, 5), (4, 5, 5), (5, 5, 5)],
                 ["CYAN", "CYAN", "CYAN", "WHITE"]),               # teal -> cyan -> pale cyan -> white
    "radial_fg": (318, "fg", [(3, 1, 0), (5, 2, 0), (5, 3, 0), (5, 4, 0), (5, 5, 1), (5, 5, 3)],
                 ["RED", "YELLOW", "YELLOW", "WHITE"]),            # burnt orange -> orange -> gold -> pale gold
    "meter_fg": (349, "fg", [(0, 4, 0), (0, 5, 0), (0, 5, 0), (2, 5, 0), (5, 5, 0), (5, 0, 0)],
                 ["GREEN", "GREEN", "YELLOW", "RED"]),             # VU: green to ~65%, yellow, red at the top
    "plasma_bg": (380, "bg", [(0, 0, 3), (0, 1, 5), (0, 3, 4), (0, 5, 3), (2, 5, 1), (0, 3, 4)],
                 ["BLUE", "CYAN", "GREEN", "CYAN"]),               # blue -> azure -> teal -> green and back, so it wraps smoothly
    "moon_fg":  (411, "fg", [(2, 2, 2), (3, 3, 3), (4, 4, 4), (5, 5, 4), (5, 5, 5), (5, 5, 5)],
                 ["WHITE", "WHITE", "WHITE", "WHITE"]),            # grey -> silver -> pale ivory -> white
}
# curses attributes carry the pair number in 8 bits, so every pair must stay below 256
# whatever the terminal claims. 14 ramps x 16 steps from pair 8 ends at 231. The "first
# pair" written above is only a label; the real bases are assigned here in order.
STEPS_PER_SEGMENT = 3
RAMP_LEN = 5 * STEPS_PER_SEGMENT + 1
for _i, _k in enumerate(RAMPS):
    RAMPS[_k] = (8 + _i * RAMP_LEN,) + tuple(RAMPS[_k][1:])
assert 8 + len(RAMPS) * RAMP_LEN <= 256
ALIAS = {}  # pair base -> substitute base, for ramps the terminal has no room for
MAIN_FG = RAMPS["main_fg"][0]
MAIN_BG = RAMPS["main_bg"][0]
FIRE_BG = RAMPS["fire_bg"][0]
STAR_FG = RAMPS["star_fg"][0]
RAIN_FG = RAMPS["rain_fg"][0]
WATER_BG = RAMPS["water_bg"][0]
LIFE_BG = RAMPS["life_bg"][0]
SPARK_FG = RAMPS["spark_fg"][0]
SPIRAL_FG = RAMPS["spiral_fg"][0]
WAVE_FG = RAMPS["wave_fg"][0]
RADIAL_FG = RAMPS["radial_fg"][0]
METER_FG = RAMPS["meter_fg"][0]
PLASMA_BG = RAMPS["plasma_bg"][0]
MOON_FG = RAMPS["moon_fg"][0]


def _ramp(steps):
    """Interpolate a list of (r, g, b) 0..5 cube corners into STEPS_PER_SEGMENT colours per segment plus the last one."""
    ramp = []
    for a, b in zip(steps[:-1], steps[1:]):
        for t in np.linspace(0, 1, STEPS_PER_SEGMENT + 1)[:-1]:
            r, g, bl = (round(a[i] + (b[i] - a[i]) * t) for i in range(3))
            ramp.append(16 + 36 * r + 6 * g + bl)
    e = steps[-1]
    ramp.append(16 + 36 * e[0] + 6 * e[1] + e[2])
    return ramp


def build_palette():
    """Register every ramp in RAMPS as colour pairs. Returns the number of steps per ramp."""
    n = None
    ALIAS.clear()
    for base, kind, corners, fallback in RAMPS.values():
        colours = _ramp(corners) if curses.COLORS >= 256 else [getattr(curses, "COLOR_" + c) for c in fallback]
        if base + len(colours) > curses.COLOR_PAIRS:
            ALIAS[base] = MAIN_FG if kind == "fg" else MAIN_BG
            continue
        for i, c in enumerate(colours):
            if kind == "fg":
                curses.init_pair(base + i, c, -1)
            else:
                curses.init_pair(base + i, -1, c)
        n = len(colours)
    return n


# --------------------------------------------------------------------------- braille canvas

class Canvas:
    """Braille dot canvas over the drawing area: (w-1)*2 dots wide, (h-1)*4 dots tall (roughly square dots)."""

    def __init__(self, h, w):
        self.gw, self.gh = max(2, (w - 1) * 2), max(4, (h - 1) * 4)
        self.cells = {}   # (row, col) -> [bits, colour 0..1]

    def dot(self, px, py, col=0.5):
        px, py = int(px), int(py)
        if 0 <= px < self.gw and 0 <= py < self.gh:
            key = (py // 4, px // 2)
            bit = BRAILLE_DOTS[py % 4][px % 2]
            c = self.cells.get(key)
            if c is None:
                self.cells[key] = [bit, col]
            else:
                c[0] |= bit
                c[1] = max(c[1], col)

    def blob(self, px, py, col=0.5, size=1):
        """A dot, or a size x size square of dots: a point that stays visible on a fine grid."""
        if size <= 1:
            self.dot(px, py, col)
            return
        px, py = int(px) - (size - 1) // 2, int(py) - (size - 1) // 2
        for j in range(size):
            for i in range(size):
                self.dot(px + i, py + j, col)

    def line(self, x0, y0, x1, y1, col=0.5, width=1):
        n = int(max(abs(x1 - x0), abs(y1 - y0))) + 1
        if n == 1:
            self.dot(x0, y0, col)
            return
        if width > 1:                                        # parallel strokes, offset across the line
            L = math.hypot(x1 - x0, y1 - y0) or 1.0
            nx, ny = -(y1 - y0) / L, (x1 - x0) / L
            for k in range(width):
                o = k - (width - 1) / 2
                self.line(x0 + nx * o, y0 + ny * o, x1 + nx * o, y1 + ny * o, col)
            return
        for t in np.linspace(0.0, 1.0, n):
            self.dot(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, col)

    def ellipse(self, cx, cy, rx, ry, col=0.5):
        """Filled ellipse."""
        for py in range(int(cy - ry), int(cy + ry) + 1):
            f = 1 - ((py - cy) / max(ry, 0.5)) ** 2
            if f < 0:
                continue
            half = rx * math.sqrt(f)
            for px in range(int(cx - half), int(cx + half) + 1):
                self.dot(px, py, col)

    def poly(self, pts, col=0.5):
        """Filled polygon, scanline by scanline."""
        ys = [p[1] for p in pts]
        n = len(pts)
        for py in range(int(min(ys)), int(max(ys)) + 1):
            xs = []
            for i in range(n):
                (xa, ya), (xb, yb) = pts[i], pts[(i + 1) % n]
                if (ya <= py < yb) or (yb <= py < ya):
                    xs.append(xa + (py - ya) * (xb - xa) / (yb - ya))
            xs.sort()
            for xa, xb in zip(xs[0::2], xs[1::2]):
                for px in range(int(xa), int(xb) + 1):
                    self.dot(px, py, col)

    def circle(self, cx, cy, r, col=0.5, n=None):
        n = n or max(12, int(r * 3))
        for a in np.linspace(0, 2 * math.pi, n, endpoint=False):
            self.dot(cx + math.cos(a) * r, cy + math.sin(a) * r, col)

    def mask(self, m, col=0.5, x0=0, y0=0):
        """Every True dot of a boolean grid whose [0, 0] is dot (x0, y0): a whole layer in one go. x0 must be
        even and y0 a multiple of 4 so the grid lines up with the cells."""
        gh, gw = m.shape
        pad_h, pad_w = (-gh) % 4, (-gw) % 2
        if pad_h or pad_w:
            m = np.pad(m, ((0, pad_h), (0, pad_w)))
        bits = np.zeros((m.shape[0] // 4, m.shape[1] // 2), np.int16)
        for r in range(4):
            for c in range(2):
                bits |= m[r::4, c::2] * BRAILLE_DOTS[r][c]
        rows, cols = self.gh // 4, self.gw // 2
        r0, c0 = y0 // 4, x0 // 2
        for j, i in zip(*np.nonzero(bits)):
            key = (r0 + int(j), c0 + int(i))
            if 0 <= key[0] < rows and 0 <= key[1] < cols:
                cell = self.cells.get(key)
                if cell is None:
                    self.cells[key] = [int(bits[j, i]), col]
                else:
                    cell[0] |= int(bits[j, i])
                    cell[1] = max(cell[1], col)

    def paint(self, viz, bold=False, base=None, attr=None):
        if attr is not None:                                 # one attribute for the whole layer
            for (cy, cx), (bits, _) in self.cells.items():
                viz.put(cy, cx, chr(BRAILLE_BASE + bits), attr)
            return
        for (cy, cx), (bits, col) in self.cells.items():
            viz.put(cy, cx, chr(BRAILLE_BASE + bits), viz.fg(col, bold) if base is None else viz.fg(col, bold, base))


def _parity(U, V, pts, closed=True):
    """For each point of the coordinate grids, whether a ray to the right crosses the polyline an odd number
    of times: inside the polygon when it is closed, or on the left of the chain when it is open."""
    odd = np.zeros(U.shape, bool)
    edges = list(zip(pts, pts[1:] + (pts[:1] if closed else [])))
    for (xa, ya), (xb, yb) in edges:
        if ya == yb:
            continue
        span = (ya <= V) != (yb <= V)
        odd ^= span & (U < xa + (V - ya) * (xb - xa) / (yb - ya))
    return odd


def moon_phase(now=None):
    """The moon's age as a fraction of the synodic month, 0 new, 0.25 first quarter, 0.5 full: the mean month
    counted from the new moon of 2000-01-06 18:14 UTC, so within a day of the sky. DEADVIZ_MOON=0.5 forces one."""
    try:
        return float(os.environ["DEADVIZ_MOON"]) % 1.0
    except (KeyError, ValueError):
        return ((now or time.time()) - 947182440) / (29.530588853 * 86400) % 1.0


def _grow(m, n):
    """Dilate a boolean grid by n dots, 4-connected."""
    for _ in range(n):
        g = m.copy()
        g[1:] |= m[:-1]
        g[:-1] |= m[1:]
        g[:, 1:] |= m[:, :-1]
        g[:, :-1] |= m[:, 1:]
        m = g
    return m


# --------------------------------------------------------------------------- renderers

class Viz:
    def __init__(self, scr, title_fn=None, on_key=None, mode="bars", host=None):
        self.scr = scr
        self.title_fn = title_fn or (lambda: "")
        self.on_key = on_key or (lambda ch: False)
        self.mode = mode if mode in MODES else MODES[0]
        self.cap = Capture(host)
        self.an = Analyzer()
        self.t0 = time.time()
        self.t = 0.0
        self.frame = 0
        self.hue = 0.0
        self.npal = build_palette()
        self.rng = np.random.default_rng()
        self.states = {}   # per-mode persistent state (fire heat, star positions, ...)
        self.flow = "down"   # the waterfall's direction: newest row at the top and falling, or rising; the arrows flip it

    def fg(self, x, bold=False, base=MAIN_FG):
        """Foreground attr for 0..1 on the main ramp or another fg ramp such as STAR_FG."""
        i = int(max(0.0, min(0.999, x)) * self.npal)
        return curses.color_pair(ALIAS.get(base, base) + i) | (curses.A_BOLD if bold else 0)

    def bg(self, x):
        i = int(max(0.0, min(0.999, x)) * self.npal)
        return curses.color_pair(MAIN_BG + i)

    def put(self, y, x, s, attr=0):
        try:
            self.scr.addstr(y, x, s, attr)
        except curses.error:
            pass

    def density(self, h, w):
        """How much finer than the reference grid this terminal is: 1.0 at 40x140 cells, about 2.0 once the
        font is shrunk to half size. Anything counted in cells or dots (stars, sparks, stroke widths, cabinets)
        scales by it, so the picture keeps its size on the glass and gains resolution instead of shrinking."""
        return max(0.5, min(4.0, math.sqrt(h * w / (REF_H * REF_W))))

    def stroke(self, h, w):
        """Braille stroke width in dots for a hairline at this density."""
        return max(1, int(round(self.density(h, w))))

    def state(self, name, h, w, init):
        """Per-mode state dict, rebuilt by init() when the terminal size changes."""
        st = self.states.get(name)
        if st is None or st["_dims"] != (h, w):
            st = init()
            st["_dims"] = (h, w)
            self.states[name] = st
        return st

    def field(self, v, mask=None, base=MAIN_BG):
        """Paint a 2D array of 0..1 values as runs of background colour (rows/cols from the array shape).
        base picks the colour-pair block: MAIN_BG, or one of the mode ramps such as FIRE_BG."""
        idx = (np.clip(v, 0, 0.999) * self.npal).astype(np.int16)
        base = ALIAS.get(base, base)
        if mask is not None:
            idx = np.where(mask, idx, -1)
        for yy in range(idx.shape[0]):
            row = idx[yy]
            change = np.flatnonzero(np.diff(row)) + 1
            starts = np.concatenate(([0], change))
            ends = np.concatenate((change, [len(row)]))
            for s, e in zip(starts, ends):
                i = int(row[s])
                if i >= 0:
                    self.put(yy, int(s), " " * int(e - s), curses.color_pair(base + i))

    def moon(self, h, w, cx, cy, r, glow, bold=False):
        """Tonight's moon, centre (cx, cy) and radius r in dots: the lit part on the moon ramp at glow, the dark
        part only a faint limb of earthshine. Waxing, the right side is lit (as seen from the north); waning, the left."""
        p = moon_phase()
        k = math.cos(2 * math.pi * p)                           # the terminator: an ellipse x = k * half-width
        lit, dark = Canvas(h, w), Canvas(h, w)
        for py in range(int(cy - r), int(cy + r) + 1):
            yn = (py - cy) / r
            if abs(yn) > 1:
                continue
            s = math.sqrt(1 - yn * yn)
            for px in range(int(cx - r * s), int(cx + r * s) + 1):
                xn = (px - cx) / r
                if (xn > k * s) if p < 0.5 else (xn < -k * s):
                    lit.dot(px, py, glow)
                elif math.hypot(px - cx, py - cy) > r - 1.5 or (px * 3 + py * 5) % 7 == 0:   # the limb, and a sparse grain
                    dark.dot(px, py, 0.04)
        dark.paint(self, bold=False, base=STAR_FG)
        lit.paint(self, bold=bold, base=MOON_FG)               # last, so a cell on the terminator shows the light

    def sea_moon(self, h, w, hz):
        """The moon over a night sea: high on the right of the sky, brighter with the treble."""
        gw = max(2, (w - 1) * 2)
        r = max(4.0, min(hz * 4 * 0.22, gw * 0.045))
        self.moon(h, w, gw * 0.84, max(r + 2, hz * 4 * 0.38), r, 0.35 + self.an.treble * 0.6, self.an.treble > 0.4)

    def band_cols(self, n):
        """Band index for each of n columns across the width."""
        return (np.arange(n) * BANDS / max(1, n)).astype(int)

    # ---- bars
    def draw_bars(self, h, w):
        an = self.an
        area_h = h - 2
        n = BANDS
        bw = max(1, (w - 2) // n)
        gap = 1 if bw > 2 else 0
        x0 = (w - n * bw) // 2
        mid = area_h // 2
        for i in range(n):
            lvl = an.level[i] * (mid - 1)
            full = int(lvl)
            frac = lvl - full
            col = self.fg(i / n * 0.6 + an.level[i] * 0.4 + self.hue * 0.2, an.level[i] > 0.7)
            for y in range(full):
                self.put(mid - 1 - y, x0 + i * bw, "█" * (bw - gap), col)
                self.put(mid + 1 + y, x0 + i * bw, "█" * (bw - gap), col)
            if full < mid - 1 and frac > 0:
                c = BLOCKS[int(frac * 8)]
                self.put(mid - 1 - full, x0 + i * bw, c * (bw - gap), col)
                self.put(mid + 1 + full, x0 + i * bw, "▀" * (bw - gap) if frac > 0.5 else " " * (bw - gap), col)
            pk = int(an.peak[i] * (mid - 1))
            if pk > full:
                self.put(mid - 1 - pk, x0 + i * bw, "▁" * (bw - gap), self.fg(0.95, True))
        self.put(mid, 0, "─" * (w - 1), self.fg(0.5 + an.bass * 0.5))

    # ---- plasma
    def draw_plasma(self, h, w):
        an = self.an
        t = self.t
        ys, xs = np.mgrid[0:h - 1, 0:w - 1]
        x = xs / max(1, w) * 2 * math.pi * (1.5 + an.treble * 2)
        y = ys / max(1, h) * 2 * math.pi * (1.0 + an.mid)
        speed = t * (0.6 + an.bass * 2.5)
        v = (np.sin(x + speed) + np.sin((y + speed * 0.7) * 1.3)
             + np.sin((x + y) * 0.5 + speed * 1.1)
             + np.sin(np.sqrt((xs - w / 2) ** 2 * 0.25 + (ys - h / 2) ** 2) * (0.25 + an.beat) - speed * 2))
        v = (v + 4) / 8                                  # 0..1
        v = np.clip(v * (0.7 + an.rms * 3) + self.hue % 1.0, 0, 1.999) % 1.0
        self.field(v, base=PLASMA_BG)

    # ---- scope (stereo Lissajous in braille)
    def draw_scope(self, h, w):
        k = self.density(h, w)
        st = self.cap.samples()[-int(1200 * k):]          # a finer grid gets more of the buffer, so the trace stays dense
        cv = Canvas(h, w)
        gain = 0.9 / max(0.05, float(np.abs(st).max()) if len(st) else 1.0)
        gain = min(gain, 12.0)
        col = 0.3 + self.an.bass * 0.7
        size = self.stroke(h, w)
        for l, r in st[::2 if k < 1.5 else 1]:
            cv.blob((l * gain * 0.5 + 0.5) * (cv.gw - 1), (0.5 - r * gain * 0.5) * (cv.gh - 1), col, size)
        cv.paint(self, self.an.beat > 0.2)
        # spectrum ghost along the bottom
        n = min(BANDS, w - 2)
        for i in range(n):
            lvl = self.an.level[int(i * BANDS / n)]
            self.put(h - 2, 1 + i, BLOCKS[int(lvl * 8)], self.fg(i / n, False))

    # ---- rings
    def draw_rings(self, h, w):
        an = self.an
        t = self.t
        cy, cx = (h - 1) / 2, (w - 1) / 2
        ys, xs = np.mgrid[0:h - 1, 0:w - 1]
        d = np.sqrt(((xs - cx) * 0.5) ** 2 + (ys - cy) ** 2)
        ang = np.arctan2(ys - cy, (xs - cx) * 0.5)
        v = np.sin(d * (0.8 + an.treble) - t * (2 + an.bass * 6) + np.sin(ang * 3 + t) * an.mid * 2)
        v = (v + 1) / 2
        v = (v * (0.5 + an.rms * 4) + self.hue) % 1.0
        chars = " ·∘○◎●"
        for yy in range(h - 1):
            for xx in range(w - 1):
                val = v[yy, xx]
                if val < 0.3:
                    continue
                self.put(yy, xx, chars[min(5, int(val * 6))], self.fg(val, val > 0.8))

    # ---- waterfall (spectrogram: newest row at the top and falling, as water does; the up arrow makes it rise)
    def draw_waterfall(self, h, w):
        st = self.state("waterfall", h, w, lambda: {"rows": []})
        rows = st["rows"]
        rows.append(self.an.level[self.band_cols(w - 1)])
        del rows[:-(h - 1)]
        v = np.zeros((h - 1, w - 1))
        if self.flow == "down":
            v[:len(rows)] = np.array(rows[::-1])
        else:
            v[h - 1 - len(rows):] = np.array(rows)
        self.field(v, mask=v > 0.05, base=WATER_BG)

    # ---- fire (classic cellular flame, fed by the spectrum along the bottom)
    def draw_fire(self, h, w):
        an = self.an
        st = self.state("fire", h, w, lambda: {"heat": np.zeros((h, w - 1))})
        heat = st["heat"]
        cols = w - 1
        src = an.level[self.band_cols(cols)] * 0.9 + an.rms * 2 + an.beat * 0.5
        heat[-1] = np.clip(src * (0.5 + self.rng.random(cols) * 0.7), 0, 1)
        below = heat[1:]
        spread = (np.roll(below, 1, axis=1) + below * 2 + np.roll(below, -1, axis=1)) / 4
        cool = self.rng.random((h - 1, cols)) * (0.05 + 0.12 * (1 - an.bass))
        heat[:-1] = np.clip(spread - cool, 0, 1)
        self.field(heat[:-1] ** 0.8, mask=heat[:-1] > 0.04, base=FIRE_BG)

    # ---- rain (falling glyph columns, spawned where the music is loud)
    def draw_rain(self, h, w):
        an = self.an
        cols = w - 1
        st = self.state("rain", h, w, lambda: {"y": np.full(cols, -1.0), "spd": np.zeros(cols),
                                                "len": np.zeros(cols, dtype=int)})
        lvl = an.level[self.band_cols(cols)]
        idle = st["y"] < 0
        spawn = idle & (self.rng.random(cols) < lvl * 0.12 + an.beat * 0.2 + 0.005)
        k = int(spawn.sum())
        if k:
            st["y"][spawn] = 0
            st["spd"][spawn] = 0.3 + self.rng.random(k) * 0.7
            st["len"][spawn] = self.rng.integers(3, max(4, h // 2), k)
        active = st["y"] >= 0
        st["y"][active] += st["spd"][active] * (0.4 + an.treble * 1.5 + an.bass * 0.8)
        g = len(GLYPHS)
        for x in np.flatnonzero(active):
            y, L = int(st["y"][x]), int(st["len"][x])
            if y - L > h - 2:
                st["y"][x] = -1
                continue
            for k in range(L):
                yy = y - k
                if 0 <= yy < h - 1:
                    ch = GLYPHS[(x * 7 + yy * 13 + self.frame // 4) % g]
                    fade = 1 - k / L
                    col = 0.98 if k == 0 else 0.1 + fade * 0.5 + lvl[x] * 0.25   # white head, blue tail
                    self.put(yy, int(x), ch, self.fg(col, k == 0, base=STAR_FG))   # blue rain (the green ramp keeps its old name for the Sleestak and the leaves)

    # ---- stars (warp field, faster with the bass)
    def draw_stars(self, h, w):
        an = self.an
        n = int(180 * self.density(h, w) ** 2)            # the same stars per square inch of glass at any font size
        st = self.state("stars", h, w, lambda: {"p": self.rng.random((n, 3)) * [2, 2, 1] - [1, 1, 0]})
        p = st["p"]                                       # x, y in -1..1, z depth 0..1 (small is near)
        speed = 0.006 + an.bass * 0.05 + an.beat * 0.08
        p[:, 2] -= speed
        cx, cy = (w - 1) / 2, (h - 1) / 2
        trail = int(an.bass * 4 + an.beat * 3)
        for i in range(n):
            x, y, z = p[i]
            if z <= 0.02:
                p[i] = [self.rng.random() * 2 - 1, self.rng.random() * 2 - 1, 1.0]
                continue
            sx, sy = int(cx + x / z * cx), int(cy + y / z * cy)
            if not (0 <= sx < w - 1 and 0 <= sy < h - 1):
                p[i] = [self.rng.random() * 2 - 1, self.rng.random() * 2 - 1, 1.0]
                continue
            for k in range(trail, 0, -1):                 # streaks behind the star when the bass is up
                zz = z + speed * k * 2
                tx, ty = int(cx + x / zz * cx), int(cy + y / zz * cy)
                if (tx, ty) != (sx, sy) and 0 <= tx < w - 1 and 0 <= ty < h - 1:
                    self.put(ty, tx, "·", self.fg((1 - z) * 0.5, base=STAR_FG))
            ch = "·" if z > 0.6 else ("•" if z > 0.3 else "●")
            self.put(sy, sx, ch, self.fg(1 - z, z < 0.25, base=STAR_FG))

    # ---- wave (stereo waveform, left above right)
    def draw_wave(self, h, w):
        an = self.an
        st = self.cap.samples()
        cv = Canvas(h, w)
        n = cv.gw
        idx = np.linspace(0, len(st) - 1, n).astype(int)
        gain = min(8.0, 0.9 / max(0.05, float(np.abs(st).max())))
        half = cv.gh // 2
        lw = self.stroke(h, w)
        for chan, (top, hh) in enumerate(((0, half), (half, cv.gh - half))):
            ys = top + hh / 2 - st[idx, chan] * gain * (hh / 2 - 1)
            amp = np.abs(st[idx, chan] * gain)                # loud swings go white, quiet stays cyan
            for x in range(1, n):
                cv.line(x - 1, ys[x - 1], x, ys[x], 0.3 + min(1.0, amp[x]) * 0.7, width=lw)
        cv.paint(self, an.beat > 0.3, base=WAVE_FG)
        self.put(0, 1, "L", self.fg(0.5, base=WAVE_FG))
        self.put((h - 1) // 2, 1, "R", self.fg(0.5, base=WAVE_FG))

    # ---- radial (spectrum around a circle, bass at the top, mirrored left/right)
    def draw_radial(self, h, w):
        an = self.an
        cv = Canvas(h, w)
        cx, cy = cv.gw / 2, cv.gh / 2
        rmax = min(cx, cy) * 0.95
        rmin = rmax * (0.18 + an.beat * 0.1)
        rot = self.hue * 2 * math.pi
        lw = self.stroke(h, w)
        for i in range(BANDS):
            r = rmin + an.level[i] * (rmax - rmin)
            col = 0.2 + an.level[i] * 0.8                     # quiet bands orange, loud ones gold
            for sign in (1, -1):
                a = -math.pi / 2 + rot + sign * (i + 0.5) / BANDS * math.pi
                cv.line(cx + math.cos(a) * rmin, cy + math.sin(a) * rmin,
                        cx + math.cos(a) * r, cy + math.sin(a) * r, col, width=lw)
        for o in range(lw):
            cv.circle(cx, cy, rmin * 0.85 - o, 0.6 + an.bass * 0.4)
        cv.paint(self, an.beat > 0.3, base=RADIAL_FG)

    # ---- particles (fireworks: each beat launches a burst in its own colour)
    def draw_particles(self, h, w):
        an = self.an
        st = self.state("particles", h, w, lambda: {"p": np.zeros((0, 6))})
        p = st["p"]                                       # x, y, vx, vy, life, hue
        d = self.density(h, w)                            # speeds are in cells per frame: a finer grid needs faster sparks
        k = int((an.beat * 80 + an.rms * 10) * d)
        if k:
            if an.beat > 0.15:                            # a real beat: one shell, one colour, off-centre
                ox = (w - 1) * (0.25 + self.rng.random() * 0.5)
                oy = (h - 1) * (0.25 + self.rng.random() * 0.4)
                hue = np.full(k, self.rng.random()) + self.rng.random(k) * 0.08
            else:                                         # quiet trickle: a few sparks of every colour
                ox, oy = (w - 1) / 2, (h - 1) * 0.6
                hue = self.rng.random(k)
            ang = self.rng.random(k) * 2 * math.pi
            spd = (0.4 + self.rng.random(k)) * (0.6 + an.bass * 2) * d
            new = np.column_stack([np.full(k, ox), np.full(k, oy),
                                   np.cos(ang) * spd * 2.2, np.sin(ang) * spd - (0.3 + an.beat) * d,
                                   np.ones(k), hue % 1.0])
            p = np.vstack([p, new])
        if len(p):
            p[:, 0] += p[:, 2]
            p[:, 1] += p[:, 3]
            p[:, 3] += 0.07 * d                           # gravity
            p[:, 2] *= 0.985
            p[:, 4] -= 0.015 + 0.02 * (1 - min(1.0, an.rms * 4))
            keep = ((p[:, 4] > 0) & (p[:, 0] >= 0) & (p[:, 0] < w - 1)
                    & (p[:, 1] >= 0) & (p[:, 1] < h - 1))
            p = p[keep][-int(700 * d * d):]
            for x, y, _, _, life, hue in p:
                self.put(int(y), int(x), "●" if life > 0.7 else ("•" if life > 0.35 else "·"),
                         self.fg(hue, life > 0.85, base=SPARK_FG))
        st["p"] = p

    # ---- meters (big VU: L, R, bass, mid, treble with peak hold)
    def draw_meters(self, h, w):
        an = self.an
        st = self.state("meters", h, w, lambda: {"pk": np.zeros(5)})
        l, r = an.rms_lr
        to_db = lambda x: min(1.0, max(0.0, (20 * math.log10(x + 1e-6) + 42) / 42))   # -42..0 dB -> 0..1
        vals = np.array([to_db(l), to_db(r), an.bass, an.mid, an.treble])
        st["pk"] = np.where(vals > st["pk"], vals, st["pk"] - 0.006)
        names = ["L", "R", "bass", "mid", "treble"]
        rows = max(1, (h - 1) // 5)
        bar_h = max(1, rows - 1)
        x0, segs = 8, max(4, w - 10)
        for m in range(5):
            y0 = m * rows + (rows - bar_h) // 2
            if y0 + bar_h > h - 1:
                break
            self.put(y0 + bar_h // 2, 1, f"{names[m]:>6}", self.fg(vals[m], vals[m] > 0.85, base=METER_FG))
            filled = int(vals[m] * segs)
            i = 0
            while i < filled:                             # runs of equal colour along the green/yellow/red scale
                c = int(i / segs * self.npal)
                j = i
                while j < filled and int(j / segs * self.npal) == c:
                    j += 1
                for yy in range(bar_h):
                    self.put(y0 + yy, x0 + i, "█" * (j - i), self.fg(i / segs, base=METER_FG))
                i = j
            pk = min(segs - 1, int(st["pk"][m] * segs))
            if pk > filled:
                for yy in range(bar_h):
                    self.put(y0 + yy, x0 + pk, "▌", self.fg(pk / segs, True, base=METER_FG))
            for yy in range(bar_h):                       # faint scale
                for x in range(filled + 1, segs, 10):
                    if x != pk:
                        self.put(y0 + yy, x0 + x, "·", curses.A_DIM)

    # ---- spiral (rotating three-arm spiral that flares with each band)
    def draw_spiral(self, h, w):
        an = self.an
        cv = Canvas(h, w)
        cx, cy = cv.gw / 2, cv.gh / 2
        big = min(cx, cy) * 0.95
        arms, n = 3, 160
        rot = self.t * (0.4 + an.bass * 2.5) + self.hue * 2
        twist = 2.2 + an.mid * 2
        lw = self.stroke(h, w)
        for arm in range(arms):
            px = py = None
            for k in range(n):
                f = k / (n - 1)
                lvl = an.level[int(f * (BANDS - 1))]
                rad = f * big * (0.5 + lvl * 0.5)
                a = f * math.pi * twist + rot + arm * 2 * math.pi / arms
                x, y = cx + math.cos(a) * rad, cy + math.sin(a) * rad
                if px is not None:
                    cv.line(px, py, x, y, min(1.0, f * 0.6 + lvl * 0.4), width=lw)   # purple core -> pink tips
                px, py = x, y
        cv.paint(self, an.beat > 0.3, base=SPIRAL_FG)

    # ---- life (Conway's Life, seeded by the beat where the spectrum is loud)
    def draw_life(self, h, w):
        an = self.an
        hh, ww = h - 1, w - 1

        def init():
            g = (self.rng.random((hh, ww)) < 0.12).astype(np.uint8)
            return {"g": g, "age": g.astype(np.int32), "tick": 0}

        st = self.state("life", h, w, init)
        st["tick"] += 1
        every = max(1, int(5 - min(1.0, an.rms * 5) * 4))     # louder -> faster generations
        if st["tick"] % every == 0:
            g = st["g"]
            nb = sum(np.roll(np.roll(g, dy, 0), dx, 1) for dy in (-1, 0, 1) for dx in (-1, 0, 1) if dy or dx)
            g = ((nb == 3) | ((g == 1) & (nb == 2))).astype(np.uint8)
            prob = an.level[self.band_cols(ww)] * (0.003 + an.beat * 0.08)
            g |= (self.rng.random((hh, ww)) < prob[None, :]).astype(np.uint8)
            st["age"] = np.where(g, st["age"] + 1, 0)
            st["g"] = g
        v = np.clip(st["age"] / 25.0, 0, 1)                  # newborn dark green -> old cells white
        self.field(v, mask=st["g"] == 1, base=LIFE_BG)

    # ---- loop
    # ---- poseidon (the Earth Shaker swims the swell, dives, and lurks on the bottom)
    SWIM = [  # two stroke frames, facing right; mirrored for left. Ψ is the trident, ò ó the eyes.
        ["        Ψ    ", "  (ò_ó)_|__  ", " _/ \\  )  \\_ ", "      \\/     "],
        ["        Ψ    ", "  (ò_ó)_|__  ", " _/ \\  )  \\_ ", "     /\\      "],
    ]
    LURK = [  # crouched on the bottom, trident across the knees, eyes open
        ["   (ò_ó)     ", "  _/   \\_    ", " /  Ψ==== \\  ", "_|_______|_  "],
        ["   (ò_ó)     ", "  _/   \\_    ", " /  Ψ==== \\  ", "_|_______|_  "],
    ]
    MIRROR = str.maketrans("/\\()òó<>`'", "\\/)(óò><'`")
    # the cast (all drawn facing right; mirrored when they swim left)
    FAUNA = {
        "shark": {"frames": [["        /\\      ", "  ~~^~~/  \\____ ", " <__  o      __>", "    \\/\\/      "]],
                  "base": "wave", "col": 0.55, "bold": False},
        "whale": {"frames": [["       _.--~~~~~~~--._    ", "  _.-'`    o           `-.", "   `~~~~~~~~~~~~~~~~~~~~~'"]],
                  "base": "wave", "col": 0.75, "bold": True},
        "dolphin": {"frames": [["   __,-.      ", "  (   `-.__/\\ ", "   `-.____)   "]],
                    "base": "star", "col": 0.95, "bold": True},
        "jelly": {"frames": [[" .-\"-. ", "(     )", " `|||' ", "  |||  ", "  | |  "],
                             [" .--.  ", "(    ) ", " `||'  ", "  ||   ", "  ||   "]],
                  "base": "spiral", "col": 0.7, "bold": False},
        "crab": {"frames": [["(\\/) (°,,°) (\\/)", "   /\\/\\/\\/\\   "], ["(\\/) (°,,°) (\\/)", "   \\/\\/\\/\\/   "]],
                 "base": "radial", "col": 0.6, "bold": True},
    }
    FAUNA_BASE = {"wave": "WAVE_FG", "star": "STAR_FG", "spiral": "SPIRAL_FG", "radial": "RADIAL_FG"}

    def spawn_fauna(self, st, h, w, surf, an):
        """Now and then someone else shows up. Never everyone at once: three at most, one of a kind
        (two jellyfish), and the music has a say: bass brings sharks, beats launch dolphins."""
        fauna = st["fauna"]
        if len(fauna) >= 3:
            return
        kinds = [f["kind"] for f in fauna]
        p = self.rng.random()
        per_s = 1 / FPS
        sw = len(self.FAUNA["shark"]["frames"][0][0])
        bottom = h - 2
        if "dolphin" not in kinds and ((an.beat > 0.4 and p < 0.35) or p < per_s / 60):
            d = 1 if self.rng.random() < 0.5 else -1
            fauna.append({"kind": "dolphin", "x": -14.0 if d > 0 else float(w), "dir": d, "prog": 0.0,
                          "jx": self.rng.random() * (w - 40) + 20})
        elif "shark" not in kinds and p < per_s / (40 - an.bass * 30):
            d = 1 if self.rng.random() < 0.5 else -1
            fauna.append({"kind": "shark", "x": -sw if d > 0 else float(w), "dir": d,
                          "y": float(self.rng.integers(int(surf.max()) + 2, max(int(surf.max()) + 3, bottom - 6)))})
        elif "whale" not in kinds and p < per_s / 90:
            d = 1 if self.rng.random() < 0.5 else -1
            fauna.append({"kind": "whale", "x": -26.0 if d > 0 else float(w), "dir": d, "spout": 0})
        elif kinds.count("jelly") < 2 and p < per_s / 25:
            fauna.append({"kind": "jelly", "x": float(self.rng.integers(2, max(3, w - 10))), "dir": 1,
                          "y": float(self.rng.integers(int(surf.max()) + 2, max(int(surf.max()) + 3, bottom - 5))),
                          "ph": self.rng.random() * 6.28, "life": 20 + self.rng.random() * 25})
        elif "crab" not in kinds and p < per_s / 50:
            d = 1 if self.rng.random() < 0.5 else -1
            fauna.append({"kind": "crab", "x": -16.0 if d > 0 else float(w), "dir": d, "life": 40 + self.rng.random() * 40,
                          "pause": 0})

    def draw_fauna(self, st, h, w, surf, an):
        keep = []
        for f in st["fauna"]:
            k = f["kind"]
            spec = self.FAUNA[k]
            frames = spec["frames"]
            fph = f.setdefault("fph", int(self.rng.integers(16)))       # its own stroke: no two swim in step
            frame = frames[((self.frame + fph) // 8) % len(frames)]
            fw, fh = len(frame[0]), len(frame)
            alive = True
            if k == "shark":
                f["x"] += f["dir"] * (0.22 + an.bass * 0.35 + an.beat * 0.3)
                y = f["y"] + math.sin(self.t * 1.5 + fph) * 0.8
                alive = -fw < f["x"] < w
            elif k == "whale":
                f["x"] += f["dir"] * 0.07
                cx = min(max(int(f["x"]) + fw // 2, 0), w - 2)
                y = surf[cx] - 1                                  # back just breaking the surface
                if an.bass > 0.45 and f["spout"] <= 0:
                    f["spout"] = 18
                if f["spout"] > 0:                                # the spout, from the blowhole
                    f["spout"] -= 1
                    hx = int(f["x"]) + (fw // 2 + 2 if f["dir"] > 0 else fw // 2 - 3)
                    for r, ch in enumerate(("'", ":", "'", ".", " "[:1])[:min(4, f["spout"] // 4 + 1)]):
                        self.put(int(y) - 1 - r, hx + (r % 2) * (1 if r % 3 else -1), ch, self.fg(0.9, True, base=WAVE_FG))
                alive = -fw < f["x"] < w
            elif k == "dolphin":
                f["x"] += f["dir"] * 0.55
                cx = min(max(int(f["x"]) + fw // 2, 0), w - 2)
                dist = abs(f["x"] + fw / 2 - f["jx"])
                jump = max(0.0, 1 - (dist / 14) ** 2)             # a parabola over the jump point
                y = surf[cx] - 1 - jump * (5 + an.beat * 4)
                if 0 < dist < 2 and jump > 0.9 and self.frame % 2 == 0:
                    self.put(int(surf[cx]), cx, "*", self.fg(1.0, True, base=WAVE_FG))   # the splash
                alive = -fw < f["x"] < w
            elif k == "jelly":
                f["life"] -= 1 / FPS
                f["x"] += math.sin(self.t * 0.4 + f["ph"]) * 0.06
                f["y"] += math.cos(self.t * 0.25 + f["ph"]) * 0.05 - an.beat * 0.2
                y = min(max(f["y"], surf.max() + 1), h - 2 - fh)
                alive = f["life"] > 0 and 0 <= f["x"] < w - fw
            elif k == "crab":
                f["life"] -= 1 / FPS
                if f["pause"] > 0:
                    f["pause"] -= 1
                else:
                    f["x"] += f["dir"] * (0.12 + an.beat * 0.5)
                    if self.rng.random() < 0.004:
                        f["pause"] = int(FPS * (1 + self.rng.random() * 2))
                    if self.rng.random() < 0.003 and 0 < f["x"] < w - fw:
                        f["dir"] *= -1
                y = h - 1 - fh
                alive = -fw < f["x"] < w and (f["life"] > 0 or (0 <= f["x"] < w - fw))
                if f["life"] <= 0 and 0 <= f["x"] < w - fw:      # time to go: walk off the nearest edge
                    f["dir"] = -1 if f["x"] < w / 2 else 1
            if not alive:
                continue
            keep.append(f)
            px, py = int(f["x"]), int(y)
            base = globals()[self.FAUNA_BASE[spec["base"]]]
            col = spec["col"] + (0.25 * abs(math.sin(self.t * 3)) if k == "jelly" else 0)
            for i, row in enumerate(frame):
                if f["dir"] < 0:
                    row = row[::-1].translate(self.MIRROR)
                first = len(row) - len(row.lstrip())
                last = len(row.rstrip())
                yy = py + i
                if not (0 <= yy < h - 1):
                    continue
                if yy >= surf[min(max(px + fw // 2, 0), w - 2)] - 1:   # a dark halo, but only under water
                    x0, x1 = max(0, px + first), min(w - 1, px + last)
                    if x1 > x0:
                        self.put(yy, x0, " " * (x1 - x0), curses.color_pair(WATER_BG))
                for j, ch in enumerate(row):
                    xx = px + j
                    if ch != " " and 0 <= xx < w - 1:
                        self.put(yy, xx, ch, self.fg(col, spec["bold"], base=base))
        st["fauna"] = keep

    def draw_poseidon(self, h, w):
        an = self.an
        st = self.state("poseidon", h, w, lambda: {
            "x": 2.0, "y": None, "dir": 1, "phase": "surface", "until": self.t + 8, "quiet": 0.0,
            "bub": np.zeros((0, 3)), "shake": 0, "fauna": [],
            "stars": np.column_stack([self.rng.random(50) * (w - 1), self.rng.random(50) * max(1, h // 3),
                                      self.rng.random(50)])})
        hz = int(h * 0.3)                                        # horizon row
        t = self.t
        x = np.arange(w - 1)
        amp = 0.5 + an.bass * (h * 0.10) + an.beat * 1.5         # swell height in rows
        surf = (hz + amp * np.sin(x * 0.16 - t * 1.6) + amp * 0.4 * np.sin(x * 0.37 + t * 2.4)
                + 0.4 * np.sin(x * 0.06 + t * 0.5))
        if an.beat > 0.35:                                       # Earth Shaker
            st["shake"] = 3
        dx = dy = 0
        if st["shake"] > 0:
            st["shake"] -= 1
            dx, dy = int(self.rng.integers(-1, 2)), int(self.rng.integers(-1, 2))
        # sky: a few stars, twinkling with the treble
        for sx, sy, ph in st["stars"]:
            band = int(sx / max(1, w - 1) * (BANDS // 2)) + BANDS // 2
            tw = 0.2 + 0.8 * abs(math.sin(t * 1.5 + ph * 6.28)) * (0.3 + an.level[min(BANDS - 1, band)])
            if sy + dy < surf[min(int(sx), w - 2)] - 1 and tw > 0.45:
                self.put(int(sy) + dy, int(sx) + dx, "✦" if tw > 0.85 else "·", self.fg(tw, tw > 0.85, base=STAR_FG))
        self.sea_moon(h, w, hz)
        # sea: dark, depth-shaded, brighter near the surface so the figure stands out below
        rows = np.arange(h - 1)[:, None]
        depth = (rows - surf[None, :]) / max(1.0, (h - 1) - hz)
        under = rows >= surf[None, :]
        v = np.clip(0.55 - depth * 0.9 + an.bass * 0.1, 0.0, 0.999)
        self.field(v, mask=under, base=WATER_BG)
        # foam only on the crests
        for xx in range(0, w - 1):
            yy = int(surf[xx])
            if 0 <= yy < h - 1 and surf[xx] <= surf[max(0, xx - 1)] and surf[xx] <= surf[min(w - 2, xx + 1)]:
                self.put(yy + dy, xx + dx, "≈" if an.treble > 0.35 else "~", self.fg(0.9, an.treble > 0.35, base=WAVE_FG))
        # the others: sharks, a whale, dolphins, jellyfish, a crab; behind Poseidon
        self.spawn_fauna(st, h, w, surf, an)
        self.draw_fauna(st, h, w, surf, an)
        # ---- where is he: surface -> dive -> lurk -> rise -> surface
        sw, sh = len(self.SWIM[0][0]), len(self.SWIM[0])
        bottom = h - 1 - sh
        cx = min(max(int(st["x"]) + sw // 2, 0), w - 2)
        top_y = surf[cx] - 2
        if st["y"] is None:
            st["y"] = top_y
        st["quiet"] = st["quiet"] + 1 / FPS if an.rms < 0.06 else 0.0
        ph = st["phase"]
        if ph == "surface":
            st["y"] = top_y
            if t > st["until"] or st["quiet"] > 3:            # bored, or the music went quiet: down he goes
                st["phase"], st["until"] = "dive", t + 60
        elif ph == "dive":
            st["y"] += 0.12 + an.bass * 0.1
            if st["y"] >= bottom:
                st["y"] = bottom
                st["phase"], st["until"] = "lurk", t + 6 + self.rng.random() * 10
        elif ph == "lurk":
            st["y"] = bottom
            if t > st["until"] or an.beat > 0.55:             # a big beat wakes the Earth Shaker
                st["phase"], st["until"] = "rise", t + 60
        elif ph == "rise":
            st["y"] -= 0.25 + an.beat * 0.6 + an.bass * 0.15
            if st["y"] <= top_y:
                st["phase"], st["until"] = "surface", t + 8 + self.rng.random() * 12
        speed = {"surface": 0.12 + an.rms * 1.6, "dive": 0.05, "lurk": 0.02, "rise": 0.1}[st["phase"]]
        st["x"] += st["dir"] * speed
        if st["x"] > w - sw - 2:
            st["dir"] = -1
        if st["x"] < 1:
            st["dir"] = 1
        px, py = int(st["x"]) + dx, int(st["y"]) + dy
        frames = self.LURK if st["phase"] == "lurk" else self.SWIM
        frame = frames[(self.frame // 6) % 2]
        # a dark halo behind him so he reads against the water
        for i in range(sh):
            self.put(py + i, px, " " * sw, curses.color_pair(WATER_BG))
        for i, row in enumerate(frame):
            if st["dir"] < 0:
                row = row[::-1].translate(self.MIRROR)
            for j, ch in enumerate(row):
                if ch == " ":
                    continue
                yy, xx = py + i, px + j
                if not (0 <= yy < h - 1 and 0 <= xx < w - 1):
                    continue
                if ch == "Ψ":
                    self.put(yy, xx, ch, self.fg(0.7 + an.beat, True, base=RADIAL_FG))
                    if an.beat > 0.3 and st["phase"] != "lurk":       # the trident lights the sky
                        for k in range(1, yy + 1):
                            zig = xx + int(math.sin(k * 1.3 + t * 40) * 1.2 * an.beat * 3)
                            self.put(yy - k, zig, "│" if k % 3 else "╱", self.fg(0.95, True, base=WAVE_FG))
                elif ch in "òó":
                    self.put(yy, xx, ch, self.fg(1.0, True, base=RADIAL_FG))   # the eyes burn
                elif ch == "=":
                    self.put(yy, xx, ch, self.fg(0.6, False, base=RADIAL_FG))
                else:
                    self.put(yy, xx, ch, self.fg(0.99, True, base=WAVE_FG))
        # bubbles: a trail while he moves under water, a few while he lurks
        bub = st["bub"]
        k = int(an.mid * 2 + an.beat * 3) if st["phase"] in ("dive", "rise") else (1 if self.frame % 24 == 0 else 0)
        if k and st["phase"] != "surface":
            new = np.column_stack([px + sw // 2 + self.rng.random(k) * 4 - 2, np.full(k, py - 0.0), np.ones(k)])
            bub = np.vstack([bub, new])
        if len(bub):
            bub[:, 1] -= 0.2 + an.mid * 0.4
            bub[:, 0] += (self.rng.random(len(bub)) - 0.5) * 0.5
            bub[:, 2] -= 0.015
            keep = (bub[:, 2] > 0) & (bub[:, 0] >= 0) & (bub[:, 0] < w - 1) & (bub[:, 1] >= 0)
            bub = bub[keep][-120:]
            for bx, by, life in bub:
                if by >= surf[min(int(bx), w - 2)]:
                    self.put(int(by) + dy, int(bx) + dx, "°" if life > 0.5 else "·", self.fg(0.85, False, base=WAVE_FG))
        st["bub"] = bub
        if an.beat > 0.5:
            self.put(1, max(0, (w - 12) // 2) + dx, "EARTH SHAKER", self.fg(1.0, True, base=RADIAL_FG))
        self.put(h - 2, 1, {"surface": "", "dive": "diving…", "lurk": "lurking", "rise": "rising!"}[st["phase"]],
                 self.fg(0.5, False, base=WAVE_FG))

    # ---- enik (the Altrusian, head to foot, moving the way the costume did)
    HISS = ["sss", "Ssssss", "SSSssss", "sssSSS"]
    ENIK_SAYS = ["the doorway will not open", "you are not my ancestors", "I must return to Altrusia",
                 "do not touch the crystals", "the Mageti has been moved"]

    def draw_enik(self, h, w):
        an = self.an
        t = self.t
        st = self.state("enik", h, w, lambda: {
            "x": 0.5, "dir": 1, "phase": 0, "tick": -1, "arm": [70.0, 70.0], "fore": [40.0, 40.0],
            "lean": 0.0, "look": 0.0, "quiet": 0.0, "hiss": 0, "say": None, "say_until": 0.0,
            "bob": 0.0, "swing": 0.0, "crystals": np.zeros(BANDS),
            "groove": 0.0, "dance": False, "beat_prev": 0.0, "beat_at": -1.0, "beats": 0, "kick": 0.0, "dip": 0.0, "hip": 0.0, "ival": 0.55, "turn_at": -9.0, "weave": 0.0, "down": 0.0, "yaw": 0.0, "sway": 0.0, "shim": 0.0, "reach": 0.0, "hop_at": -9.0, "hop_h": 0.0, "swim": 0.0})
        cv = Canvas(h, w)
        gw, gh = cv.gw, cv.gh
        # the beat: a real one tops the groove up, and it drains in about three seconds without one. When none
        # comes he keeps his own time, a soft beat a little late, so there is always something to tap a foot to
        st["quiet"] = st["quiet"] + 1 / FPS if an.rms < 0.004 else 0.0   # silence, not a soft passage: a pianissimo still has him dancing
        quiet = st["quiet"] > 2
        since = t - st["beat_at"]
        hit = an.beat > 0.3 and st["beat_prev"] <= 0.3 and since > 0.25
        soft = not hit and not quiet and since > st["ival"] * 1.1
        st["beat_prev"] = an.beat
        st["groove"] = 0.0 if quiet else st["groove"] * 0.985
        if hit or soft:
            if hit and 0.3 < since < 1.0:
                st["ival"] = since                             # how long a beat is just now
            st["beat_at"] = t
            st["beats"] += 1
            st["kick"] = min(1.0, 0.75 + an.beat * 0.5) if hit else 0.6
            if hit:
                st["groove"] = min(1.0, st["groove"] + 0.25)
                if an.beat > 0.4 and st["hiss"] <= 0:
                    st["hiss"] = 10
            if st["dance"] and st["beats"] % 8 == 6:
                st["turn_at"] = t                              # the last two beats of every eight: round he goes
            if st["beats"] % 8 == 3 and (st["dance"] or st["beats"] % 16 == 11):
                st["hop_at"] = t                               # a hop: a little one now and then when he grooves, a leap in every eight when he is down
                st["hop_h"] = 0.045 + 0.07 * st["down"] * st["kick"]
        was = st["dance"]
        dance = st["dance"] = st["groove"] > (0.3 if was else 0.6)   # three beats in a row and he gets down, three seconds without and he eases off
        st["down"] += ((1.0 if dance else 0.0) - st["down"]) * 0.1
        down = st["down"]                                      # 0 just grooving .. 1 all the way down
        n = st["beats"]
        side = 1 if n % 2 else -1
        move = (n // 8) % 6 if down > 0.5 else -1              # 0 the bounce, 1 down low and weaving, 2 the side step, 3 the mojo, 4 the wave, 5 the swim; -1 grooving
        low = move == 1 and n % 4 < 2                          # down for two beats, up for two
        wave = move == 4 or (move < 0 and (n // 8) % 4 == 1)   # the wave: turned to one side, both arms reaching out, a ripple running down them
        swim = move == 5 or (move < 0 and (n // 8) % 4 == 3)   # the swim: turned to one side, arms out in front and nearly side by side, one stroke after the other, lightly
        frac = min(1.0, (t - st["beat_at"]) / st["ival"])      # how far through the beat
        bp = n + frac
        if not quiet:
            # with music he is never still. Grooving: a small bounce, the hips going a little, arms loose, one foot
            # tapping. Down: the beat pushes his hips into a squat and they spring back before the next one, the
            # hands dance, and every eight beats the move changes
            st["kick"] *= 0.9
            st["dip"] += (max(st["kick"], 0.9 if low else 0.0) - st["dip"]) * 0.7
            st["look"] = side * 0.012
            # the boogie is in the hips: they swing out to the side of the beat, further on a hard one, and the
            # shoulders go a little the other way
            st["hip"] += (side * (0.035 + down * (0.06 if move == 2 else 0.04) + st["kick"] * 0.03 * down) - st["hip"]) * 0.35
            st["lean"] += (-side * 0.03 - st["lean"]) * 0.35
            # he does not stand square to us: he turns slowly from one side to the other and back, a nudge with
            # each beat, and right round to the side for the wave. His whole body sways over his feet, one way
            # for two beats and back for two, and now and then the shoulders shimmy, twice to the beat
            facing = math.sin(math.pi * bp / 8)
            yaw = math.copysign(0.95, facing) if wave or swim else 0.55 * facing + 0.12 * side
            st["yaw"] += (yaw - st["yaw"]) * 0.12
            st["sway"] += (0.04 * math.sin(math.pi * bp / 2) - st["sway"]) * 0.3
            st["shim"] += ((1.0 if (n // 4) % 3 == 1 and not wave and not swim else 0.0) - st["shim"]) * 0.2
            st["reach"] += ((1.3 if wave or swim else 0.25) - st["reach"]) * 0.2
            st["swim"] += ((1.0 if swim else 0.0) - st["swim"]) * 0.2
            st["x"] = min(0.75, max(0.25, st["x"] + math.sin(st["yaw"]) * 0.0012 - (st["x"] - 0.5) * 0.004))   # he drifts the way he faces, never far from the doorway
            for i, sx in enumerate((-1, 1)):
                up = sx == side
                if wave:                                       # arms out level, the ripple a little later in the forearm, and in the far arm
                    arm = 82 + 14 * math.sin(st["weave"] + i * 0.5)
                    fore = 30 * math.sin(st["weave"] - 1.3 + i * 0.5)
                elif swim:                                     # each arm goes round a small circle, up and over and forward, the other half a stroke behind
                    arm = 78 + 24 * math.sin(st["weave"] * 0.7 + i * math.pi)
                    fore = 10 + 28 * math.cos(st["weave"] * 0.7 + i * math.pi)
                elif move == 0:                                  # arms pump in opposition, elbows bent
                    arm, fore = (105, 65) if up else (40, 80)
                elif move == 2:                                # both arms swing the way he steps
                    arm, fore = 75 + sx * side * 30, 30
                elif move > 0:                                 # working his mojo: the hands weave round each other in front of him,
                    ph = st["weave"] + i * math.pi             # drift apart, and come back together
                    apart = max(0.0, math.sin(st["weave"] / 3)) ** 2
                    arm = 12 + apart * 70 + 10 * math.cos(ph)
                    fore = -105 + apart * 110 + 28 * math.sin(ph)
                else:                                          # grooving: arms loose at his sides, swinging with the hips, the forearms nodding on the beat
                    arm, fore = 28 + sx * side * 8, 30 + st["kick"] * 30
                st["arm"][i] += (arm - st["dip"] * 15 * down - st["arm"][i]) * 0.4
                st["fore"][i] += (fore - st["fore"][i]) * 0.4
            st["weave"] += 0.12 + (an.mid + an.treble) * 0.35 + st["kick"] * 0.15   # the weaving goes at the pace of the playing
            if move == 2:                                      # the side step carries him across the floor, the leap further
                st["x"] += st["dir"] * (0.004 + (0.006 if 0 < t - st["hop_at"] < 0.7 * st["ival"] else 0.0))
                if st["x"] > 0.78 or st["x"] < 0.22:
                    st["dir"] *= -1
        else:                                                  # nothing to hear: he stops, arms down
            st["dip"] *= 0.8
            st["hip"] *= 0.8
            st["lean"] = 0.0
            for k in ("yaw", "sway", "shim", "reach", "swim"):
                st[k] *= 0.85
            st["arm"] = [max(20.0, a - 2.5) for a in st["arm"]]
            st["fore"] = [max(-20.0, f - 2.5) for f in st["fore"]]
            if t > st["say_until"]:
                st["say"] = self.ENIK_SAYS[int(self.rng.integers(len(self.ENIK_SAYS)))] if self.rng.random() < 0.5 else None
                st["say_until"] = t + 6
        st["hiss"] = max(0, st["hiss"] - 1)
        # geometry: H is his height in dots; everything is a fraction of it
        floor = h - 2                                          # the row he stands on
        H = min(floor * 4 - 12,   # headroom for the spike
                 gw / 1.05)
        top = floor * 4 - 2 - H
        cx0 = st["x"] * gw
        p = (t - st["hop_at"]) / (0.7 * st["ival"])
        hop = 4 * p * (1 - p) * st["hop_h"] * H if 0 < p < 1 and not quiet else 0.0   # both feet off the floor, up and down in most of a beat
        bob = st["dip"] * (0.06 + 0.16 * down) * H - hop       # a bounce when he grooves, a squat when he is down
        lean = st["lean"] * H

        # the turn: he goes round on his axis in two beats. From the front that is his width closing to a profile
        # and opening again, his back to us in the middle; what is on his front (the face, the medallion) rides
        # round the side on the way and is gone while his back is turned
        p = (t - st["turn_at"]) / (2 * st["ival"])
        th = st["yaw"] + (2 * math.pi * p * p * (3 - 2 * p) if 0 < p < 1 else 0.0)
        c, sn = math.cos(th), math.sin(th)
        back = c < 0
        if abs(c) < 0.25:
            c = math.copysign(0.25, c)                         # he has some depth: never thinner than a quarter
        zf = [0.0]                                             # how far in front of his axis the thing being drawn is

        shake = st["shim"] * 0.022 * math.sin(t * 4 * math.pi / st["ival"])   # the shoulder shimmy, twice to the beat

        def P3(u, v, z):                                      # figure units (across, down, toward his front) -> canvas dots
            return (cx0 + (u * c + z * sn + (1 - v) * st["sway"] + shake * max(0.0, 1 - abs(v - 0.38) / 0.25)) * H + v * lean,
                    top + bob + v * H)

        def P(u, v):
            return P3(u, v, zf[0])
        # ---- the time doorway behind him: three broken rings that open with the bass
        door = Canvas(h, w)
        dcx, dcy = P(0, 0.42)
        for k in range(3):
            r = (0.16 + k * 0.10) * H * (0.6 + an.bass * 1.2)
            spin = t * (0.8 - k * 0.3) * (1 if k % 2 else -1)
            for a in np.linspace(0, 2 * math.pi, int(r * 3), endpoint=False):
                if (a + spin) % (math.pi / 2) < math.pi / 2.6:   # four arcs with gaps
                    door.dot(dcx + math.cos(a) * r * 1.0, dcy + math.sin(a) * r, 0.3 + k * 0.2 + an.bass * 0.3)
        # ---- the body: green hide, front view
        body = Canvas(h, w)
        tunic = Canvas(h, w)
        eyes = Canvas(h, w)
        gem = Canvas(h, w)
        skin = 0.45 + an.mid * 0.3
        lw = max(2, int(H / 60))                               # limb width in dots
        # head: dome, then the jaw tapering to the chin
        hx, hy = P(0, 0.13)
        rx, ry = 0.145 * H, 0.13 * H
        body.ellipse(hx, hy, rx, ry, skin)
        body.poly([P(-0.12, 0.17), P(0.12, 0.17), P(0.05, 0.30), P(-0.05, 0.30)], skin)
        # the one spike, on top of the dome
        body.poly([(hx - 0.028 * H, hy - ry * 0.9), (hx + 0.028 * H, hy - ry * 0.9), (hx, hy - ry - 0.07 * H)], skin * 0.9)
        # the light is up and to the left: the far side of the dome and the jaw fall into shade, so the head reads round
        shade = Canvas(h, w)
        for py in range(int(hy - ry), int(hy + ry) + 1):
            for px in range(int(hx), int(hx + rx) + 1):
                if ((px - hx) / rx) ** 2 + ((py - hy) / ry) ** 2 <= 1 < ((px - hx + 0.05 * H) / rx) ** 2 + ((py - hy + 0.02 * H) / ry) ** 2:
                    shade.dot(px, py)
        shade.poly([P(0.075, 0.17), P(0.12, 0.17), P(0.05, 0.30), P(0.02, 0.30)])
        face = Canvas(h, w)
        zf[0] = 0.11
        face.line(*P(-0.10, 0.215), *P(-0.04, 0.285))          # the cheekbone on the lit side
        # brow ridge, overhanging the eyes
        grim = st["dip"] > 0.4                                 # deep in the squat he grimaces: brows knit, teeth set
        bo, bi = (0.092, 0.118) if grim else (0.11, 0.09)
        face.line(*P(-0.115, bo), *P(-0.015, bi), width=lw + 1)
        face.line(*P(0.015, bi), *P(0.115, bo), width=lw + 1)
        for sx in (-1, 1):                                     # nostrils
            face.blob(*P(sx * 0.014, 0.225), size=lw)
        # the eyes: huge, dark, and they flash on the beat. Each is a ball: dim at the rim, brighter toward the
        # light, and a glint that never goes out
        # They are luminous, and they mirror the room: the doorway's rings turn in the lower half of each, and
        # the loudest crystal is a spark on the side the matrix is on
        flash = 0.35 + min(1.0, an.beat * 2.5) * 0.65
        door_in = Canvas(h, w)
        spark_in = Canvas(h, w)
        loud = int(np.argmax(st["crystals"]))
        for sx in (-1, 1):
            ex, ey = P(sx * 0.065 + st["look"], 0.155)
            eyes.ellipse(ex, ey, 0.04 * H, 0.05 * H, flash * 0.55)
            eyes.ellipse(ex - 0.008 * H, ey - 0.01 * H, 0.026 * H, 0.033 * H, flash)
            eyes.ellipse(ex - 0.016 * H, ey - 0.022 * H, 0.009 * H, 0.009 * H, 1.0)
            for a in np.linspace(0.15 * math.pi, 0.85 * math.pi, 24):
                if (a + t * 0.8) % (math.pi / 4) < math.pi / 6:
                    door_in.dot(ex + math.cos(a) * 0.027 * H, ey + math.sin(a) * 0.036 * H, 0.5 + an.bass * 0.5)
            if st["crystals"][loud] > 0.4:
                spark_in.blob(ex + 0.024 * H, ey - 0.004 * H, loud / BANDS, size=lw)
        # mouth: a slit, open when he hisses
        if grim:                                               # lips pulled wide and apart, the corners down
            for v in (0.243, 0.268):
                face.line(*P(-0.055, v), *P(0.055, v), width=lw)
            for sx in (-1, 1):
                face.line(*P(sx * 0.055, 0.243), *P(sx * 0.068, 0.275), width=lw)
        elif st["hiss"] > 0:
            face.poly([P(-0.045, 0.245), P(0.045, 0.245), P(0.025, 0.275), P(-0.025, 0.275)])
        else:
            face.line(*P(-0.04, 0.255), *P(0.04, 0.255), width=lw)
        zf[0] = 0.0
        # neck and shoulders
        body.line(*P(0, 0.29), *P(0, 0.35), skin, width=lw * 2)
        # the tunic, and the medallion at the collar
        # the cloth only follows him: the shoulders hold, the waist goes half the way with the hips, the hem all the way
        shim = st["hip"] * H

        def T(u, v, k):
            x, y = P(u, v)
            return x + shim * k, y
        # the tunic is cut like one: cap sleeves, a V at the neck for the medallion, a belt, and a short straight
        # hem at the hips
        cloth = 0.25 + an.bass * 0.2
        hem = [T(0.14 - i * 0.28 / 8, 0.665 if i % 2 else 0.655, 1) for i in range(9)]
        tunic.poly([P(-0.215, 0.365), P(-0.17, 0.33), P(-0.05, 0.325), P(0, 0.395), P(0.05, 0.325), P(0.17, 0.33),
                    P(0.215, 0.365), P(0.165, 0.41), T(0.125, 0.52, 0.5)] + hem + [T(-0.125, 0.52, 0.5), P(-0.165, 0.41)], cloth)
        for u in () if back else (-0.05, 0.05):                # the neckline
            tunic.line(*P(u, 0.325), *P3(0, 0.395, 0.06), 0.6, width=lw)
        tunic.line(*T(-0.125, 0.52, 0.5), *T(0.125, 0.52, 0.5), 0.75, width=lw + 1)   # the belt
        for i in (2, 4, 6):                                    # folds below the belt, so the cloth is seen to move
            tunic.line(*T((0.14 - i * 0.28 / 8) * 0.85, 0.535, 0.5), *hem[i], 0.6)
        gx, gy = P3(0, 0.405, 0.07)
        gem.ellipse(gx, gy, 0.035 * H, 0.035 * H, (self.hue + 0.5) % 1.0)
        arms = Canvas(h, w)                                    # their own layer: in front of the tunic when the hands come together
        # limbs have girth: each bone is a tapered slab with a round joint, thicker at the body end
        def limb(cv, a, b, wa, wb, col):
            L = math.hypot(b[0] - a[0], b[1] - a[1]) or 1.0
            nx, ny = -(b[1] - a[1]) / L * H / 2, (b[0] - a[0]) / L * H / 2
            cv.poly([(a[0] + nx * wa, a[1] + ny * wa), (a[0] - nx * wa, a[1] - ny * wa),
                     (b[0] - nx * wb, b[1] - ny * wb), (b[0] + nx * wb, b[1] + ny * wb)], col)
            cv.ellipse(*b, wb * H / 2, wb * H / 2, col)
        # the arms live in three dimensions: each bone swings out to his side by its angle, then forward by the
        # reach, so turned to the side we see them stretch out in front of him. The far limb is the darker one
        for i, sx in sorted(enumerate((-1, 1)), key=lambda e: -e[1] * sn):   # far arm first
            col = skin * (0.7 if sx * sn > 0.15 else 1.0)
            reach = st["reach"] + st["swim"] * 0.2 * math.cos(st["weave"] * 0.7 + i * math.pi)   # swimming, the arm stretches forward as it comes over
            cr, sr = math.cos(reach), math.sin(reach)
            a1 = math.radians(st["arm"][i])
            a2 = math.radians(st["arm"][i] + st["fore"][i])
            su, sv = sx * 0.19, 0.36
            eu, ev, ez = su + sx * math.sin(a1) * 0.19 * cr, sv + math.cos(a1) * 0.19, abs(math.sin(a1)) * 0.19 * sr
            hu, hv, hz = eu + sx * math.sin(a2) * 0.18 * cr, ev + math.cos(a2) * 0.18, ez + abs(math.sin(a2)) * 0.18 * sr
            s0, e, hnd = P3(su, sv, 0), P3(eu, ev, ez), P3(hu, hv, hz)
            arms.ellipse(*s0, 0.022 * H, 0.022 * H, col)         # the shoulder
            limb(arms, s0, e, 0.04, 0.032, col)
            limb(arms, e, hnd, 0.03, 0.024, col)
            arms.ellipse(*hnd, 0.028 * H, 0.028 * H, col)        # a tortoise's hand: a stubby pad, three short blunt claws
            fx, fy = hnd[0] - e[0], hnd[1] - e[1]
            for k in (-1, 0, 1):                               # claws fan out along the line of the forearm as we see it
                ca = math.atan2(fy, fx) + k * 0.55
                arms.line(hnd[0] + math.cos(ca) * 0.02 * H, hnd[1] + math.sin(ca) * 0.02 * H,
                          hnd[0] + math.cos(ca) * 0.05 * H, hnd[1] + math.sin(ca) * 0.05 * H, col * 0.8, width=lw)

        def paw(fx, fy, sx):                                   # a tortoise's foot: a broad round pad, flat on the floor, three blunt nails
            px = fx + sx * 0.025 * H
            for yy in range(int(fy - 0.03 * H), int(fy) + 1):
                half = 0.055 * H * math.sqrt(max(0.0, 1 - ((fy - yy) / (0.03 * H)) ** 2))
                body.line(px - half, yy, px + half, yy, skin)
            for k in (-1, 0, 1):
                shade.blob(px + sx * 0.03 * H + k * 0.018 * H, fy - 1, size=lw)
        # legs: the hips ride on two equal bones, so the knee is halfway down and out to the side. Grooving, one
        # foot taps: up between beats, down on the beat. Down, he steps: the foot on the side of the beat comes up
        for sx in sorted((-1, 1), key=lambda e: -e * sn):       # far leg first, and darker
            col = skin * (0.7 if sx * sn > 0.15 else 1.0)
            hip = P(sx * 0.08, 0.64)
            hip = (hip[0] + st["hip"] * H, hip[1])
            foot = (cx0 + sx * 0.13 * H * c, top + H - hop * 1.2)   # in the air the feet tuck up a little
            if not quiet and not low and (sx == 1 if move < 0 else sx == side):   # the tapping or stepping foot
                foot = (foot[0], foot[1] - (0.03 + 0.03 * down) * H * math.sin(math.pi * frac))
            dx, dy = foot[0] - hip[0], foot[1] - hip[1]
            dist = math.hypot(dx, dy) or 1.0
            out = math.sqrt(max(0.0, (0.18 * H) ** 2 - (dist / 2) ** 2))
            nx, ny = dy / dist, -dx / dist
            if nx * sx * c < 0:                             # out to his own side, whichever way he is facing
                nx, ny = -nx, -ny
            knee = (hip[0] + dx / 2 + nx * out, hip[1] + dy / 2 + ny * out)
            limb(body, hip, knee, 0.05, 0.038, col)
            limb(body, knee, foot, 0.036, 0.026, col)
            paw(*foot, sx)
        # the light is up and to the left, so every part of him is round: along each row, each run of cells is
        # bright on its lit side and falls away to the other
        for cv_ in (body, arms, tunic):
            rows_ = {}
            for cy, cx in cv_.cells:
                rows_.setdefault(cy, []).append(cx)
            for cy, xs in rows_.items():
                xs.sort()
                start = 0
                for j in range(1, len(xs) + 1):
                    if j == len(xs) or xs[j] != xs[j - 1] + 1:
                        span = xs[j - 1] - xs[start]
                        for cx in xs[start:j]:
                            rel = (cx - xs[start]) / span if span else 0.0
                            cv_.cells[(cy, cx)][1] *= 1.12 - 0.6 * max(0.0, rel - 0.25) / 0.75
                        start = j
        shadow = (int(cx0 / 2), int((0.19 + 0.05 * st["dip"] * down) * H / 2 * max(abs(c), 0.5) * (1 - 4 * hop / H)))   # his shadow on the floor, wider as he gets lower, smaller when he is in the air
        # ---- paint: floor, the crystal matrix, the doorway, then him in front of it all
        self.put(floor, 0, "▔" * (w - 1), self.fg(0.3 + an.bass * 0.3, False, base=RADIAL_FG))
        self.put(floor, max(0, shadow[0] - shadow[1]), "▀" * (2 * shadow[1]), self.fg(0.05, False, base=RADIAL_FG) | curses.A_DIM)
        # the crystal matrix: one crystal per band, lit by its level, in the pylon's corner
        cols, rows = 12, 3
        st["crystals"] = np.maximum(an.level, st["crystals"] * 0.9)
        mx = w - 2 - cols * 2
        for c in range(cols):
            lvl = st["crystals"][int(c * BANDS / cols)]
            for r in range(rows):
                lit = lvl > (r + 0.5) / rows
                self.put(floor - 1 - r, mx + c * 2, "◆" if lit else "◇",
                         self.fg(c / cols, lit, base=SPARK_FG) if lit else curses.A_DIM)
        door.paint(self, bold=an.bass > 0.4, base=SPIRAL_FG)
        for cy, cx in list(body.cells) + list(arms.cells):     # a dark halo so he reads against the doorway
            self.put(cy, cx, " ")
        body.paint(self, bold=True, base=RAIN_FG)
        dark = self.fg(skin * 0.4, False, base=RAIN_FG)
        for key, (bits, _) in list(shade.cells.items()) + ([] if back else list(face.cells.items())):   # shade over the hide: keep the hide's dots in the cell
            self.put(key[0], key[1], chr(BRAILLE_BASE + (bits | body.cells.get(key, (0,))[0])), dark)
        tunic.paint(self, bold=False, base=RADIAL_FG)           # over the hide: the hem covers the tops of the thighs
        if not back:
            eyes.paint(self, bold=an.beat > 0.3, base=STAR_FG)
            for layer, base in ((door_in, SPIRAL_FG), (spark_in, SPARK_FG)):   # reflections: the eye's own dots stay in the cell
                for key, (bits, col) in layer.cells.items():
                    self.put(key[0], key[1], chr(BRAILLE_BASE + (bits | eyes.cells.get(key, (0,))[0])), self.fg(col, True, base=base))
            gem.paint(self, bold=True, base=SPARK_FG)
        arms.paint(self, bold=True, base=RAIN_FG)
        # ---- words
        if st["hiss"] > 0:
            mxx, myy = P(0.13, 0.25)
            self.put(int(myy / 4), int(mxx / 2), self.HISS[(self.frame // 3) % len(self.HISS)],
                     self.fg(0.95, True, base=RAIN_FG))
        if an.beat > 0.5:
            self.put(1, max(0, (w - 4) // 2), "ENIK", self.fg(1.0, True, base=RAIN_FG))
        if quiet and st["say"]:
            self.put(h - 2, 1, st["say"], self.fg(0.6, False, base=RAIN_FG))

    # ---- cyclops (Polyphemus at home)
    SHEEP = [["  ,ww,  ", "°(wwww) ", "  ll ll "], ["  ,ww,  ", "°(wwww) ", "  ll ll "]]
    SHEEP_HIDING = [["  ,ww,  ", "°(wwww) ", " ll l ll"], ["  ,ww,  ", "°(wwww) ", "l ll ll "]]
    MAN = [[" o ", "/|\\", "/ \\"], [" o ", "/|\\", " | "]]
    GRABBED = [" o ", "\\|/", "/ \\"]

    def draw_cyclops(self, h, w):
        an = self.an
        t = self.t
        floor = h - 2
        st = self.state("cyclops", h, w, lambda: {
            "tick": -1, "phase": "lounge", "step": 0, "hand": None, "target": None, "held": None,
            "eaten": 0, "cool": 0.0, "quiet": 0.0, "asleep": False, "sleep_t": 0.0, "stake": None,
            "roar": 0.0, "shake": 0, "blink": 0, "flock": [], "zz": [], "reset_at": 0.0})
        cv_gw, cv_gh = max(2, (w - 1) * 2), max(4, (h - 1) * 4)
        # ---- clock: the giant moves on the tick, four times a second, like Enik
        tick = int(t * 4)
        moved = tick != st["tick"]
        st["tick"] = tick
        st["quiet"] = st["quiet"] + 1 / FPS if an.rms < 0.05 else 0.0
        ph = st["phase"]
        # ---- geometry: H is the cave height in dots; he spans most of the width
        H = min(floor * 4 - 8, cv_gw * 0.95)
        ox = 4.0
        oy = floor * 4 - 2 - 0.92 * H
        shake = 0
        if st["shake"] > 0:
            st["shake"] -= 1
            shake = int(self.rng.integers(-2, 3))

        def P(u, v):
            return ox + u * H + shake, oy + v * H
        # ---- the flock: sheep and men on the floor rows, wandering on the tick
        flock = st["flock"]
        want = 3 + int(an.treble * 6)
        if ph != "roar" and len(flock) < want and self.rng.random() < 0.05:
            kind = "man" if sum(f["kind"] == "man" for f in flock) < 3 and self.rng.random() < 0.4 else "sheep"
            flock.append({"kind": kind, "x": float(w - 9), "dir": -1, "hide": kind == "man" and self.rng.random() < 0.5,
                          "until": t + 4 + self.rng.random() * 8, "run": False})
        keep = []
        for f in flock:
            if f["run"]:                                             # out of the cave, fast
                f["x"] += 1.6 + an.rms * 2
                if f["x"] < w:
                    keep.append(f)
                continue
            if moved:
                if self.rng.random() < 0.3:
                    f["dir"] = -f["dir"] if self.rng.random() < 0.3 else f["dir"]
                    f["x"] += f["dir"] * (1 + an.treble * 2)
                if f["kind"] == "man" and t > f["until"]:            # men slip under a sheep, and back out
                    f["hide"] = not f["hide"]
                    f["until"] = t + 4 + self.rng.random() * 10
            f["x"] = min(max(f["x"], 0.32 * H / 2), w - 9)           # not through the giant
            for g in keep:                                           # and not through each other
                if abs(g["x"] - f["x"]) < 7:
                    f["x"] += 7 if f["x"] >= g["x"] else -7
                    f["x"] = min(max(f["x"], 0.32 * H / 2), w - 9)
            if ph != "roar" and len(flock) > want and self.rng.random() < 0.002:
                continue
            keep.append(f)
        st["flock"] = keep
        # ---- the giant's mood: lounge -> reach -> lift -> chew -> wipe -> lounge; or asleep -> stake -> roar
        mouth = P(0.30, 0.27)
        rest = P(0.30, 0.68)
        if ph == "lounge":
            if st["quiet"] > 8 and not st["asleep"]:
                st["asleep"], st["sleep_t"] = True, t
            if an.rms > 0.08 and st["asleep"] and st["stake"] is None:
                st["asleep"] = False
            if st["asleep"] and st["stake"] is None and t - st["sleep_t"] > st.get("nap", 10):
                st["stake"] = {"x": float(cv_gw), "y": P(0, 0.20)[1], "at": None}
            if not st["asleep"] and an.beat > 0.5 and t > st["cool"]:
                men = [f for f in st["flock"] if f["kind"] == "man" and not f["hide"] and not f["run"]]
                if men:
                    st["target"] = min(men, key=lambda f: f["x"])
                    st["phase"], st["step"] = "reach", 0
            if st["hand"] is None:
                st["hand"] = rest
        if moved and ph in ("reach", "lift", "chew", "wipe"):
            st["step"] += 1
        if ph == "reach":
            tf = st["target"]
            k = min(1.0, st["step"] / 3)
            goal = (tf["x"] * 2 + 3, (floor - 1) * 4) if tf in st["flock"] else rest
            st["hand"] = (rest[0] + (goal[0] - rest[0]) * k, rest[1] + (goal[1] - rest[1]) * k)
            if st["step"] >= 3:
                if tf in st["flock"]:
                    st["flock"].remove(tf)
                    st["held"] = st["hand"]
                    st["phase"], st["step"], st["grab_from"] = "lift", 0, st["hand"]
                else:
                    st["phase"], st["step"] = "wipe", 0
        elif ph == "lift":
            k = min(1.0, st["step"] / 3)
            g = st["grab_from"]
            st["hand"] = (g[0] + (mouth[0] - g[0]) * k, g[1] + (mouth[1] - g[1]) * k)
            if st["step"] >= 3:
                st["phase"], st["step"], st["eaten"] = "chew", 0, st["eaten"] + 1
        elif ph == "chew":
            st["hand"] = mouth
            if st["step"] >= 4:
                st["phase"], st["step"] = "wipe", 0
        elif ph == "wipe":
            k = min(1.0, st["step"] / 3)
            st["hand"] = (mouth[0] + (rest[0] - mouth[0]) * k + (1 - k) * 6 * math.sin(t * 12),
                          mouth[1] + (rest[1] - mouth[1]) * k)
            if st["step"] >= 3:
                st["phase"], st["cool"] = "lounge", t + 3 + self.rng.random() * 4
        # the stake, and the roar
        stake = st["stake"]
        if stake is not None and ph == "lounge":
            if stake["at"] is None:
                stake["x"] -= 3.5
                if stake["x"] <= P(0.28, 0)[0]:
                    stake["at"] = t
            elif t - stake["at"] > 0.6 and (an.beat > 0.3 or t - stake["at"] > 2):
                st["phase"], st["roar"], st["asleep"] = "roar", t, False
                for f in st["flock"]:
                    f["run"], f["hide"] = True, f["kind"] == "man"
        if ph == "roar":
            st["shake"] = 2
            if t - st["roar"] > 5:
                st["phase"], st["stake"], st["eaten"], st["cool"] = "lounge", None, 0, t + 3
                st["flock"], st["quiet"], st["nap"] = [], 0.0, 20 + self.rng.random() * 40
        asleep = st["asleep"]
        # ---- draw: the cave, the tally, the flock, the giant, his eye
        wall = Canvas(h, w)
        prev = None
        for x in range(0, cv_gw, 2):                               # the ceiling: a jagged edge, stone hanging from it
            y = 3 + 4 * abs(math.sin(x * 0.11)) + 3 * abs(math.sin(x * 0.037 + 1))
            if prev is not None:
                wall.line(x - 2, prev, x, y, 0.2)
            prev = y
            if x % 28 == 0:
                wall.line(x, y, x + 1, y + 6 + 5 * abs(math.sin(x)), 0.15)
        wall.paint(self, bold=False, base=SPIRAL_FG)
        self.put(floor, 0, "▔" * (w - 1), self.fg(0.25 + an.bass * 0.2, False, base=RADIAL_FG))
        tally = st["eaten"]
        marks = "".join("||||/ " if i < tally // 5 else "" for i in range(tally // 5)) + "|" * (tally % 5)
        if marks:
            self.put(3, max(1, w - 3 - len(marks)), marks[-(w - 4):], self.fg(0.8, True, base=RADIAL_FG))
        for f in st["flock"]:
            if f["kind"] == "sheep" or f["hide"]:
                frame = (self.SHEEP_HIDING if f["kind"] == "man" else self.SHEEP)[(self.frame // 6) % 2]
                attr = self.fg(0.9, True, base=STAR_FG)
            else:
                frame = self.MAN[(self.frame // 6) % 2]
                attr = self.fg(0.95, True, base=WAVE_FG)
            for i, row in enumerate(frame):
                self.put(floor - len(frame) + i, int(f["x"]) + shake, row, attr)
        # the giant
        body = Canvas(h, w)
        hair = Canvas(h, w)
        skin = 0.35 + an.mid * 0.15
        breath = 0.012 * H * (0.5 + math.sin(t * 1.2) * 0.5) + an.bass * 0.03 * H
        lw = max(3, int(H / 40))
        # legs first (he lies on them): the far one straight along the floor, the near one bent up
        hip = P(0.28, 0.72)
        body.line(*hip, *P(0.90, 0.86), skin * 0.9, width=lw + 4)
        body.line(*P(0.90, 0.86), *P(0.99, 0.84), skin * 0.9, width=lw + 2)   # a foot
        knee = P(0.60, 0.50)
        body.line(*hip, *knee, skin, width=lw + 5)
        body.line(*knee, *P(0.70, 0.90), skin, width=lw + 4)
        body.line(*P(0.66, 0.90), *P(0.80, 0.90), skin, width=lw + 2)         # the other foot
        # torso, reclined against the wall, breathing
        body.poly([P(0.12, 0.34), P(0.40, 0.36), P(0.44, 0.72), P(0.10, 0.74)], skin)
        body.poly([(P(0.12, 0.34)[0], P(0.12, 0.34)[1] - breath), (P(0.40, 0.36)[0], P(0.40, 0.36)[1] - breath),
                   P(0.42, 0.55), P(0.11, 0.55)], skin)
        # the far arm rests on the knee
        body.line(*P(0.38, 0.40), *P(0.52, 0.52), skin * 0.9, width=lw + 2)
        body.line(*P(0.52, 0.52), *knee, skin * 0.9, width=lw + 2)
        # head, beard, hair
        hx, hy = P(0.24, 0.20)
        body.ellipse(hx, hy, 0.115 * H, 0.12 * H, skin)
        hair.poly([P(0.13, 0.28), P(0.35, 0.28), P(0.32, 0.40), P(0.24, 0.43), P(0.16, 0.40)], 0.12)  # the beard
        hair.poly([P(0.13, 0.15), P(0.36, 0.15), P(0.30, 0.08), P(0.19, 0.08)], 0.12)                 # the hair
        # the near arm: shoulder to the hand, wherever the hand is, with an elbow that hangs below the line
        sh = P(0.16, 0.40)
        hand = st["hand"] or rest
        mx, my = (sh[0] + hand[0]) / 2, (sh[1] + hand[1]) / 2
        dx, dy = hand[0] - sh[0], hand[1] - sh[1]
        L = math.hypot(dx, dy) or 1.0
        bend = max(0.0, 0.32 * H - L * 0.5)
        elbow = (mx + dy / L * bend, my - dx / L * bend)                    # off to the side, away from the body
        body.line(*sh, *elbow, skin, width=lw + 3)
        body.line(*elbow, *hand, skin, width=lw + 2)
        body.ellipse(hand[0], hand[1], 0.035 * H, 0.03 * H, skin)
        for (cy, cx), _ in body.cells.items():
            self.put(cy, cx, " ")
        body.paint(self, bold=False, base=RADIAL_FG)
        hair.paint(self, bold=True, base=RADIAL_FG)
        # the mouth: shut, chewing, or roaring
        mth = Canvas(h, w)
        if ph == "chew":
            o = 0.02 * H * (1 if (self.frame // 3) % 2 else 0.4)
            mth.ellipse(mouth[0], mouth[1], 0.035 * H, o, 0.05)
        elif ph == "roar":
            mth.ellipse(mouth[0], mouth[1] + 0.02 * H, 0.05 * H, 0.05 * H, 0.05)
        else:
            mth.line(mouth[0] - 0.03 * H, mouth[1], mouth[0] + 0.03 * H, mouth[1], 0.1, width=2 * self.stroke(h, w))
        mth.paint(self, bold=False, base=RADIAL_FG)
        # the eye: one, on the loudest band; blinks; shut asleep; put out after the stake
        ex, ey = P(0.28, 0.19)
        eye = Canvas(h, w)
        if moved and self.rng.random() < 0.06:
            st["blink"] = 3
        st["blink"] = max(0, st["blink"] - 1)
        if ph == "roar" or (stake is not None and stake["at"] is not None and t - stake["at"] > 0.6):
            eye.line(ex - 0.04 * H, ey - 0.04 * H, ex + 0.04 * H, ey + 0.04 * H, 0.9, width=3 * self.stroke(h, w))
            eye.line(ex - 0.04 * H, ey + 0.04 * H, ex + 0.04 * H, ey - 0.04 * H, 0.9, width=3 * self.stroke(h, w))
            eye.paint(self, bold=True, base=RADIAL_FG)
        elif asleep or st["blink"] > 0:
            eye.line(ex - 0.05 * H, ey, ex + 0.05 * H, ey, 0.2, width=2 * self.stroke(h, w))
            eye.paint(self, bold=False, base=RADIAL_FG)
        else:
            eye.ellipse(ex, ey, 0.055 * H, 0.035 * H, 0.95)
            eye.paint(self, bold=True, base=STAR_FG)
            loud = int(np.argmax(an.level)) / BANDS if an.rms > 0.02 else 0.5
            pupil = Canvas(h, w)
            pupil.ellipse(ex + (loud - 0.5) * 0.06 * H, ey, 0.018 * H, 0.02 * H, 0.05)
            pupil.paint(self, bold=False, base=STAR_FG)
        # the man in his hand
        if ph == "lift" or (ph == "chew" and st["step"] < 2):
            hx2, hy2 = int(hand[0] / 2), int(hand[1] / 4) - 1
            for i, row in enumerate(self.GRABBED):
                self.put(hy2 + i - 1, hx2 - 1, row, self.fg(0.95, True, base=WAVE_FG))
        # words and effects
        if ph == "chew" and st["step"] < 3:
            self.put(int(mouth[1] / 4) - 2, int(mouth[0] / 2) + 4 + shake, "CRUNCH", self.fg(0.9, True, base=RADIAL_FG))
        if asleep:
            if self.frame % 12 == 0:
                st["zz"].append([hx + 0.1 * H, hy - 0.1 * H, 0])
            for z in st["zz"]:
                z[1] -= 1.0
                z[2] += 1
                self.put(int(z[1] / 4), int(z[0] / 2) + (z[2] // 6) % 3, "z" if z[2] < 18 else "Z",
                         self.fg(0.6, False, base=STAR_FG))
            st["zz"] = [z for z in st["zz"] if z[1] > 4][-8:]
        else:
            st["zz"] = []
        if stake is not None and ph == "lounge":
            x1 = stake["x"] if stake["at"] is None else P(0.28, 0)[0]
            glow = 0.7 + 0.3 * abs(math.sin(t * 20))
            stk = Canvas(h, w)
            stk.line(x1, stake["y"], min(cv_gw - 1, x1 + 0.6 * H), stake["y"] + 0.03 * H, glow, width=3 * self.stroke(h, w))
            stk.paint(self, bold=True, base=RADIAL_FG)
            for k in range(3):
                self.put(int(stake["y"] / 4) - 1 - k // 2, int(x1 / 2) + k * 2, "*", self.fg(1.0, True, base=RADIAL_FG))
        if ph == "roar":
            msg = "NOBODY!" if (self.frame // 8) % 2 else "NOBODY HAS BLINDED ME!"
            self.put(1, max(0, (w - len(msg)) // 2) + shake, msg, self.fg(1.0, True, base=RADIAL_FG))
        elif an.beat > 0.5 and ph == "lounge" and not asleep:
            self.put(1, max(0, (w - 10) // 2), "POLYPHEMUS", self.fg(0.9, True, base=RADIAL_FG))

    # ---- convey (the voyage Polyphemus promised: the Earth Shaker sees Odysseus home)
    RAFT = ["    o    ", "   /|\\   ", "~[=====]~"]
    ITHACA = ["         ⌂  ", "    __/‾‾‾\\__", " __/         \\__"]
    CYCLOPS_ISLE = ["    /‾‾‾‾‾\\    ", " __/  (o)  \\__ ", "/             \\"]

    def ship_rows(self, n, oar_frame, wind):
        """The black ship, bow to the left: n companions on deck, oars in one of three positions."""
        deck = "  \\___" + "".join("o___" if i < n else "____" for i in range(6)) + "__/"
        W = len(deck)
        sail_l, sail_r = ("(", ")") if wind else ("|", "|")
        inner = W - 16
        mast = " " * 19 + "|"
        rows = [mast, mast + "\\",
                " " * 7 + "_" * 11 + "|_" + "_" * (inner - 1),
                " " * 7 + sail_l + " " * (inner + 10) + sail_r,
                " " * 7 + sail_l + " " * (inner + 10) + sail_r,
                " " * 7 + sail_l + " " * (inner + 10) + sail_r,
                " " * 7 + "|" + "_" * (inner + 10) + "|",
                mast,
                deck,
                "   \\" + "_" * (W - 6) + "/"]
        oar = "\\|/"[oar_frame]
        rows.append("      " + "".join(f"{oar}   " for i in range(6) if i < n))
        return rows

    def draw_convey(self, h, w):
        an = self.an
        t = self.t
        st = self.state("convey", h, w, lambda: {
            "x": float(w - 44), "n": 6, "raft": False, "god": None, "cool": t + 6, "shake": 0,
            "text": None, "rock": None, "arrived": None, "reset_at": None, "spray": [],
            "stars": np.column_stack([self.rng.random(60) * (w - 1), self.rng.random(60) * max(1, h // 3),
                                      self.rng.random(60)])})
        hz = int(h * 0.32)
        x = np.arange(w - 1)
        amp = 0.5 + an.bass * (h * 0.09) + an.beat * 1.2
        surf = (hz + amp * np.sin(x * 0.16 - t * 1.6) + amp * 0.4 * np.sin(x * 0.37 + t * 2.4)
                + 0.4 * np.sin(x * 0.06 + t * 0.5))
        god = st["god"]
        if god is not None:                                        # his wave rolls east toward the ship
            surf = surf + god["amp"] * np.exp(-((x - god["wave"]) / 7.0) ** 2)
        if an.beat > 0.35:
            st["shake"] = max(st["shake"], 2)
        dx = dy = 0
        if st["shake"] > 0:
            st["shake"] -= 1
            dx, dy = int(self.rng.integers(-1, 2)), int(self.rng.integers(-1, 2))
        # sky and sea, as in the poseidon mode
        for sx, sy, ph in st["stars"]:
            band = int(sx / max(1, w - 1) * (BANDS // 2)) + BANDS // 2
            tw = 0.2 + 0.8 * abs(math.sin(t * 1.5 + ph * 6.28)) * (0.3 + an.level[min(BANDS - 1, band)])
            if sy + dy < surf[min(int(sx), w - 2)] - 1 and tw > 0.45:
                self.put(int(sy) + dy, int(sx) + dx, "✦" if tw > 0.85 else "·", self.fg(tw, tw > 0.85, base=STAR_FG))
        self.sea_moon(h, w, hz)
        rows = np.arange(h - 1)[:, None]
        depth = (rows - surf[None, :]) / max(1.0, (h - 1) - hz)
        under = rows >= surf[None, :]
        self.field(np.clip(0.5 - depth * 0.9 + an.bass * 0.1, 0.0, 0.999), mask=under, base=WATER_BG)
        for xx in range(0, w - 1):
            yy = int(surf[xx])
            if 0 <= yy < h - 1 and surf[xx] <= surf[max(0, xx - 1)] and surf[xx] <= surf[min(w - 2, xx + 1)]:
                self.put(yy + dy, xx + dx, "≈" if an.treble > 0.35 else "~", self.fg(0.9, an.treble > 0.35, base=WAVE_FG))

        def sprite(rows_, px, py, attr_fn, halo=True):
            for i, row in enumerate(rows_):
                yy = py + i
                if not (0 <= yy < h - 1):
                    continue
                first, last = len(row) - len(row.lstrip()), len(row.rstrip())
                if halo and last > first:
                    x0, x1 = max(0, px + first), min(w - 1, px + last)
                    if x1 > x0 and yy >= surf[min(max(px + len(row) // 2, 0), w - 2)] - 1:
                        self.put(yy, x0, " " * (x1 - x0), curses.color_pair(WATER_BG))
                for j, ch in enumerate(row):
                    if ch != " " and 0 <= px + j < w - 1:
                        self.put(yy, px + j, ch, attr_fn(ch))
        # the islands: Ithaca on the western horizon once it is near, the Cyclops's isle astern at the start
        ship_w = 42
        prog = 1 - (st["x"] - 2) / max(1, w - ship_w - 2)          # 0 at the start, 1 at Ithaca
        if prog > 0.55:
            ix = 1 - int((1 - min(1.0, (prog - 0.55) / 0.35)) * 16)
            sprite(self.ITHACA, ix + dx, int(surf[:20].min()) - 3 + dy, lambda ch: self.fg(0.75, ch == "⌂", base=RADIAL_FG))
        if prog < 0.35:
            cx = w - 16 + int(min(1.0, prog / 0.35) * 18)
            sprite(self.CYCLOPS_ISLE, cx + dx, int(surf[-20:].min()) - 3 + dy,
                   lambda ch: self.fg(0.95 if ch in "(o)" else 0.5, ch in "(o)", base=RADIAL_FG))
        # the god: on a big beat he rises ahead of the ship and sends his wave
        if god is None and an.beat > 0.55 and t > st["cool"] and st["arrived"] is None and st["x"] > 30:
            gx = max(2, int(st["x"]) - 30 - int(self.rng.integers(0, 12)))
            st["god"] = god = {"x": gx, "wave": float(gx + 8), "amp": 5 + an.bass * 5, "until": t + 3.5, "hit": False}
            st["text"] = ("MAY THE LORD POSEIDON CONVEY YOU", t + 3)
        if god is not None:
            god["wave"] += 1.1 + an.bass * 0.6
            ship_cx = st["x"] + (4 if st["raft"] else ship_w // 2)
            if not god["hit"] and god["wave"] >= ship_cx:            # the wave takes the ship
                god["hit"] = True
                st["x"] = min(float(w - ship_w - 2), st["x"] + 14 + an.bass * 10)
                st["shake"] = 6
                if st["n"] > 0:
                    st["n"] -= 1
                    if st["n"] == 0:
                        st["raft"] = True
                        st["text"] = ("IN ANOTHER'S SHIP, HAVING LOST ALL COMPANIONS", t + 4)
                st["spray"] = [[ship_cx + self.rng.random() * 30 - 15, surf[min(int(ship_cx), w - 2)] - 6 - self.rng.random() * 6, 1.0]
                               for _ in range(24)]
            if t > god["until"] and god["wave"] > w:
                st["god"] = None
                st["cool"] = t + 5 + self.rng.random() * 8
            elif t < god["until"]:
                gx, gy = god["x"] + dx, int(surf[min(god["x"] + 6, w - 2)]) - 3 + dy
                frame = self.SWIM[(self.frame // 6) % 2]
                for i, row in enumerate(frame):
                    for j, ch in enumerate(row):
                        if ch == " " or not (0 <= gy + i < h - 1 and 0 <= gx + j < w - 1):
                            continue
                        if ch == "Ψ":
                            self.put(gy + i, gx + j, ch, self.fg(0.7 + an.beat, True, base=RADIAL_FG))
                            for k in range(1, gy + i + 1):          # the trident lights the sky
                                zig = gx + j + int(math.sin(k * 1.3 + t * 40) * 2)
                                self.put(gy + i - k, zig, "│" if k % 3 else "╱", self.fg(0.95, True, base=WAVE_FG))
                        elif ch in "òó":
                            self.put(gy + i, gx + j, ch, self.fg(1.0, True, base=RADIAL_FG))
                        else:
                            self.put(gy + i, gx + j, ch, self.fg(0.99, True, base=WAVE_FG))
        # the ship, or the raft, riding the swell
        if st["arrived"] is None:
            speed = (0.05 + an.rms * 0.4) * (0.5 if st["raft"] else 1.0)
            st["x"] -= speed
        cx = min(max(int(st["x"]) + (4 if st["raft"] else ship_w // 2), 0), w - 2)
        if st["raft"]:
            rows_ = self.RAFT
            py = int(surf[cx]) - 2
            sprite(rows_, int(st["x"]) + dx, py + dy,
                   lambda ch: self.fg(0.95, True, base=WAVE_FG) if ch in "o/|\\" else self.fg(0.6, False, base=RADIAL_FG))
        else:
            oar = int(self.frame / max(2, 8 - int(an.rms * 12))) % 3
            rows_ = self.ship_rows(st["n"], oar, an.mid > 0.25)
            py = int(surf[cx]) - 9
            sprite(rows_, int(st["x"]) + dx, py + dy,
                   lambda ch: (self.fg(0.95, True, base=STAR_FG) if ch in "()|" else
                               self.fg(0.98, True, base=WAVE_FG) if ch == "o" else
                               self.fg(0.55, False, base=RADIAL_FG)))
        spray = []
        for sp in st["spray"]:
            sp[1] -= 0.4
            sp[2] -= 0.05
            if sp[2] > 0 and 0 <= sp[1] < h - 1 and 0 <= sp[0] < w - 1:
                self.put(int(sp[1]) + dy, int(sp[0]) + dx, "*" if sp[2] > 0.5 else "·", self.fg(0.9, True, base=WAVE_FG))
                spray.append(sp)
        st["spray"] = spray
        # Ithaca at last; then the Cyclops sees him off again
        if st["arrived"] is None and st["x"] <= 3:
            st["arrived"] = t
            st["text"] = ("ITHACA, AT LAST" + (", ALONE" if st["raft"] else ""), t + 4)
        if st["arrived"] is not None and t - st["arrived"] > 4:
            st.update({"x": float(w - ship_w - 2), "n": 6, "raft": False, "arrived": None, "god": None,
                       "cool": t + 8, "text": ("COME BACK, ODYSSEUS", t + 2.5), "reset_at": t})
            st["rock"] = {"t0": t + 2.5, "x0": float(w - 8), "x1": float(w - ship_w - 12)}
        if st["reset_at"] is not None and 2.5 < t - st["reset_at"] < 5.5 and st["text"] is None:
            st["text"] = ("MY FATHER WILL CONVEY YOU HOME", t + 3)
        rock = st["rock"]
        if rock is not None and t >= rock["t0"]:
            k = (t - rock["t0"]) / 1.6
            if k >= 1:
                st["rock"] = None
                st["shake"] = 4
                st["spray"] = [[rock["x1"] + self.rng.random() * 12 - 6, surf[min(max(int(rock["x1"]), 0), w - 2)] - 4 - self.rng.random() * 5, 1.0]
                               for _ in range(20)]
            else:
                rx = rock["x0"] + (rock["x1"] - rock["x0"]) * k
                ry = surf[min(max(int(rx), 0), w - 2)] - 4 - 14 * math.sin(k * math.pi)
                self.put(int(ry) + dy, int(rx) + dx, "●", self.fg(0.4, True, base=RADIAL_FG))
        # words
        if st["text"] and t < st["text"][1]:
            msg = st["text"][0]
            self.put(1, max(0, (w - len(msg)) // 2) + dx, msg[:w - 1], self.fg(1.0, True, base=RADIAL_FG))
        elif st["text"] and t >= st["text"][1]:
            st["text"] = None
        self.put(h - 2, 1, f"companions {st['n']}  ·  {int(prog * 100)}% of the way home", self.fg(0.5, False, base=WAVE_FG))

    # ---- athena (the grey-eyed goddess, as her owl)
    def draw_athena(self, h, w):
        an = self.an
        t = self.t
        floor = h - 2

        def grow():                                                 # the bough's twigs, fixed for the life of the screen
            twigs, u = [], 0.05
            while u < 0.94:
                if not 0.40 < u < 0.60:                             # nothing sprouts where she stands
                    up = self.rng.random() < 0.55
                    twigs.append({"u": u, "up": up, "L": self.rng.uniform(0.09, 0.14),
                                  "ang": -self.rng.uniform(0.5, 1.0) if up else self.rng.uniform(0.35, 0.75),
                                  "pairs": int(self.rng.integers(2, 4)), "olives": self.rng.random() < 0.5,
                                  "ph": self.rng.uniform(0, 2 * math.pi)})
                u += self.rng.uniform(0.08, 0.13)
            return twigs
        def speckle():                                              # the crown's white spots, fixed for the life of the screen
            spots = []
            for _ in range(400):                                    # a dozen or so; the band is small, so give up gracefully
                u, v = self.rng.uniform(-0.2, 0.2), self.rng.uniform(-0.19, -0.12)
                if (u / 0.22) ** 2 + (v / 0.20) ** 2 < 0.88 and all(abs(u - a) + abs(v - b) > 0.03 for a, b in spots):
                    spots.append((u, v))
                if len(spots) == 14:
                    break
            return spots
        st = self.state("athena", h, w, lambda: {
            "tick": -1, "turn": 0, "quiet": 0.0, "lid": 0.0, "blink": 0, "hoot": 0, "around": 0.0,
            "spread": 0.2, "said": None, "say_until": 0.0, "twigs": grow(), "spots": speckle(),
            "wind": 0.0, "gust": 0.0, "gust_at": 0.0, "bend": 0.0, "bend_v": 0.0,
            "phase": 0.0, "amp": 0.0, "period": 0.5, "last_beat": -9.0, "y": 0.0, "vy": 0.0,
            "spin_at": -99.0, "spin_len": 2.4, "spin_dir": 1, "spin_next": t + 12})
        tick = int(t * 4)
        moved = tick != st["tick"]
        st["tick"] = tick
        st["quiet"] = st["quiet"] + 1 / FPS if an.rms < 0.05 else 0.0
        quiet = st["quiet"] > 3
        if moved:                                                  # an owl's head does not glide
            if an.rms > 0.05:
                loud = int(np.argmax(an.level)) / BANDS
                goal = int(round((loud - 0.5) * 6))
                st["turn"] += int(np.sign(goal - st["turn"])) * (2 if an.beat > 0.3 else 1)
                st["turn"] = max(-3, min(3, st["turn"]))
            if self.rng.random() < 0.05:
                st["blink"] = 2
            if an.beat > 0.45 and st["hoot"] <= 0:
                st["hoot"] = 8
            if st["quiet"] > 10 and st["around"] == 0.0 and self.rng.random() < 0.15:
                st["around"] = t                                   # all the way round, and back
            if quiet and t > st["say_until"]:
                st["said"] = {None: "who?", "who?": "nobody.", "nobody.": None}.get(st["said"])
                st["say_until"] = t + 2.5
        if not quiet:
            st["said"] = None
        st["blink"] = max(0, st["blink"] - 1)
        st["hoot"] = max(0, st["hoot"] - 1)
        if st["around"] and t - st["around"] > 4:
            st["around"] = 0.0
            st["quiet"] = 0.0
        around = bool(st["around"])
        target = 1.0 if an.beat > 0.45 else min(1.0, 0.1 + an.rms * 2.2)
        st["spread"] += (target - st["spread"]) * (0.5 if target > st["spread"] else 0.08)
        spread = st["spread"]
        lid_goal = 0.55 if quiet else 0.0
        st["lid"] += (lid_goal - st["lid"]) * 0.1
        # the dance: the head snaps, the body glides.  A sway locked to the beat, weight from foot
        # to foot; a beat drops her and she springs back up taller; the head lags the shoulders
        # the way an owl holds its gaze still while the body moves underneath it.
        dt = 1 / FPS
        if an.beat > 0.45 and t - st["last_beat"] > 0.2:
            gap = t - st["last_beat"]
            if gap < 1.6:
                st["period"] = st["period"] * 0.7 + gap * 0.3
            st["last_beat"] = t
            st["vy"] += 7 * min(1.0, an.beat)
            if st["amp"] > 0.3 and t > st["spin_next"]:            # well into the dance, now and then: a pirouette
                st["spin_at"], st["spin_len"] = t, min(6.0, max(4.0, 8 * st["period"]))
                st["spin_dir"] *= -1                               # one way, then the other
                st["spin_next"] = t + self.rng.uniform(25, 40)
        st["vy"] += (-90 * st["y"] - 6 * st["vy"]) * dt
        st["y"] += st["vy"] * dt
        dancing = t - st["last_beat"] < 2.5 and not quiet
        amp_goal = min(1.0, 0.25 + an.rms * 2.5) if dancing else 0.0
        st["amp"] += (amp_goal - st["amp"]) * (0.06 if amp_goal > st["amp"] else 0.03)
        if st["amp"] > 0.02:
            st["phase"] += math.pi * dt / max(0.25, st["period"])   # one side per beat, a sway per two
        sway = math.sin(st["phase"]) * st["amp"] * 0.13            # lateral shift per unit of height
        bob = st["y"] * 0.10                                        # down on the beat, in units of H
        stretch = -st["y"] * 0.25                                   # squashed on the dip, tall on the rebound
        # the turn: a goddess does not twirl. Once round on her talons in eight beats, eased in and out, wings
        # held half open like a mantle. Her head holds its gaze on us while the body turns away under it, as an
        # owl's can, then follows round without hurry and is waiting when the body arrives
        ease = lambda x: (lambda c: c * c * (3 - 2 * c))(max(0.0, min(1.0, x)))
        p = (t - st["spin_at"]) / st["spin_len"]
        spinning = 0 < p < 1
        spin = st["spin_dir"] * 2 * math.pi * ease(p) if spinning else 0.0
        head_spin = st["spin_dir"] * 2 * math.pi * ease((p - 0.3) / 0.55) if spinning else 0.0
        cs = math.cos(spin)                                        # her width as we see it: 1 square on, 0 side on, -1 her back
        if spinning:
            spread = st["spread"] = spread + (0.55 - spread) * 0.15
        # geometry
        gw, gh = max(2, (w - 1) * 2), max(4, (h - 1) * 4)
        H = min(floor * 4 - 18, gw * 0.9)
        cx0 = gw / 2
        top = floor * 4 - 12 - 0.96 * H
        feet_v = 0.94                                               # she pivots on her talons
        # the olive bough: rooted off the left edge, thick there and a whip at the tip.  A wind
        # gusts across it, harder when the music is loud; the bough is a cantilever, so it bends
        # most at the tip, springs back past level, and settles; the twigs bend further and the
        # leaves flutter.  When she lands a beat the bough gives under her and the far end dips
        # with it.  Her feet are wherever the bough is: she rides the sway, and dances on top.
        y0 = floor * 4 - 13                                         # over the architrave, the leaves in the sky
        wind_A = 0.15 * H                                           # a full gust lifts the tip this far
        if t >= st["gust_at"]:
            st["gust_at"] = t + self.rng.uniform(1.5, 4.0)
            st["gust"] = self.rng.uniform(-0.4, 1.0) * (0.5 + 0.5 * min(1.0, an.rms * 2.5))
        st["wind"] += (st["gust"] - st["wind"]) * dt / 0.7
        wind = st["wind"]
        st["bend_v"] += (32 * (-wind * wind_A - st["bend"]) - 4 * st["bend_v"]) * dt
        st["bend"] += st["bend_v"] * dt
        load = 0.7 * bob * H                                        # her weight, landing the beat
        perch_u, end_u = 0.5, 0.965

        def bough(u):                                               # (x, y, thickness) of the bough's centreline
            base = y0 + 0.025 * H * math.sin(u * 7.5 + 0.6)
            r = min(u, perch_u) / perch_u
            s = r * r * (3 - r) / 2 if u <= perch_u else 1 + 1.5 * (u - perch_u) / perch_u
            return u * gw, base + st["bend"] * u ** 1.6 + load * s, 4.5 - 3.2 * u
        px_, py_, pth = bough(perch_u)
        feet_y = py_ - pth / 2 - 1

        def P(u, v):
            return cx0 + u * H, top + v * H

        def B(u, v, follow=1.0):                                    # she sways, dips, stretches from the feet up
            lift = feet_v - v
            return (cx0 + u * H * (1 - 0.35 * stretch) + sway * follow * lift * H,
                    feet_y - lift * H * (1 + stretch))
        # the moon, and the Parthenon along the bottom
        mx, my = P(0.36, 0.10)
        self.moon(h, w, mx, my, 0.09 * H, 0.35 + an.treble * 0.6, an.treble > 0.4)
        cols = max(4, (w - 2) // 6)
        for c in range(cols):
            xx = 1 + c * 6
            for r in range(3):
                self.put(floor - 1 - r, xx, "┃", self.fg(0.15, False, base=SPIRAL_FG))
        self.put(floor - 4, 0, "━" * (w - 1), self.fg(0.2, False, base=SPIRAL_FG))
        self.put(floor, 0, "▔" * (w - 1), self.fg(0.2, False, base=SPIRAL_FG))
        # the bough, its twigs, the leaves in pairs the way olive leaves grow, and the olives
        wood = Canvas(h, w)
        leaves = Canvas(h, w)
        bend = st["bend"] / wind_A                                  # -1..1, the tip's lift as a fraction of a full gust
        leaf_col = 0.5 + 0.3 * min(1.0, an.treble * 1.5)
        pts = [bough(end_u * i / 60) for i in range(61)]
        for i, ((xa, ya, wa), (xb, yb, wb)) in enumerate(zip(pts, pts[1:])):
            wood.line(xa, ya, xb, yb, 0.32, width=max(1, int(round((wa + wb) / 2))))
            if i % 3 == 1:                                         # bark, a fleck on the underside
                wood.dot(xa, ya + wa / 2 + 1, 0.2)

        def leaf(x, y, a, L):
            dx, dy = math.cos(a), math.sin(a)
            m, wd = L * 0.45, L * 0.2
            leaves.poly([(x, y), (x + dx * m - dy * wd, y + dy * m + dx * wd), (x + dx * L, y + dy * L),
                         (x + dx * m + dy * wd, y + dy * m - dx * wd)], leaf_col)
        for tw in st["twigs"]:
            x, y, th = bough(tw["u"])
            slope = math.atan2(bough(tw["u"] + 0.01)[1] - y, 0.01 * gw)
            flutter = 0.1 + 0.3 * abs(wind) + 0.15 * an.treble
            a = tw["ang"] + slope - bend * 0.3 + math.sin(t * 4.5 + tw["ph"]) * flutter * 0.4
            L = tw["L"] * H
            sx, sy = x, y + (-th / 2 if tw["up"] else th / 2)
            ex, ey = sx + math.cos(a) * L, sy + math.sin(a) * L
            wood.line(sx, sy, ex, ey, 0.35, width=(2 if L > 16 else 1) * self.stroke(h, w))
            for j in range(tw["pairs"] + 1):
                f = (j + 1) / (tw["pairs"] + 1)
                lx, ly = sx + (ex - sx) * f, sy + (ey - sy) * f
                ll = 0.065 * H * (1 - 0.25 * f)
                if j == tw["pairs"]:                                # the tip leaf carries on the twig's line
                    leaf(lx, ly, a + math.sin(t * 7 + tw["ph"]) * flutter, ll)
                    continue
                for k in (-1, 1):                                  # opposite pairs
                    wob = math.sin(t * 7 + tw["ph"] + j * 1.7 + k) * flutter
                    leaf(lx, ly, a + k * 0.85 + wob, ll)
                if tw["olives"] and j == tw["pairs"] - 1:          # a pair of olives hanging at the node
                    for k in (-1, 1):
                        wood.ellipse(lx + k * 2.5 - bend * 2, ly + 4 + abs(bend), 1.5, 2.2, 0.12)
        wood.paint(self, bold=False, base=RAIN_FG)
        leaves.paint(self, bold=True, base=RAIN_FG)
        # the wings: one feather per band, fanned from the shoulders, long when the band is loud
        wings = Canvas(h, w)
        half = BANDS // 2
        for side in (-1, 1):
            sx, sy = B(side * 0.16 * cs, 0.50)
            sy += side * sway * 0.35 * H                            # the far wing lifts against the lean, a dancer's arms
            for i in range(half):
                band = (half - 1 - i) if side < 0 else (half + i)   # bass at the body, treble at the tips
                lvl = float(an.level[band])
                a = math.radians(95 - spread * (95 - 5) * (i + 1) / half)   # from hanging to horizontal
                L = (0.12 + lvl * 0.45 + spread * 0.10) * H
                ex, ey = sx + side * math.sin(a) * L * cs, sy + math.cos(a) * L
                wings.line(sx, sy, ex, ey, 0.25 + lvl * 0.7, width=2 * self.stroke(h, w))
                wings.dot(ex, ey, 0.95)
        wings.paint(self, bold=an.beat > 0.3, base=WAVE_FG)
        # the goddess: body, head, face, eyes, beak
        body = Canvas(h, w)
        face = Canvas(h, w)
        eyes = Canvas(h, w)
        pale = Canvas(h, w)                                        # the little owl's markings: brows, spots, beak
        pupil = Canvas(h, w)
        dark = Canvas(h, w)
        gleam = Canvas(h, w)                                       # the catchlight, painted last so the pupil cannot cover it
        bx, by = B(0, 0.64)
        tall = 1 + stretch
        body.ellipse(bx, by, 0.21 * H * (1 - 0.35 * stretch), 0.30 * H * tall)
        # the breast: rows of chevrons, set round the ball of her body, so they crowd toward its edges, and as
        # she sways she twists at the waist and they ride round it
        twist = math.sin(st["phase"]) * st["amp"] * 0.2 + spin
        for r in range(5):
            yy = by - 0.10 * H * tall + r * 0.07 * H * tall
            across = 0.2 * H * (1 - 0.35 * stretch) * math.sqrt(max(0.0, 1 - ((yy - by) / (0.30 * H * tall)) ** 2))
            for k in range(-5, 6):
                a = ((k + (0.5 if r % 2 else 0)) * 0.27 + twist + math.pi) % (2 * math.pi) - math.pi
                if abs(a) > 1.15:                                  # round the side, out of sight
                    continue
                xx, half = bx + across * math.sin(a), 0.015 * H * math.cos(a)
                dark.line(xx - half, yy, xx, yy + 0.02 * H, 0.1)
                dark.line(xx, yy + 0.02 * H, xx + half, yy, 0.1)
        hx, hy = B(0, 0.28, follow=0.6)                            # the head holds steadier than the body
        body.ellipse(hx, hy, 0.22 * H, 0.20 * H)
        # she is round, and the moon lights her: each cell of the head and the body takes its light from where
        # it sits on its ball, pale gold facing the moon, burnt orange turned away, a silver rim on the moon's
        # edge. The louder the music, the brighter she shines. Her feathers shimmer: a ripple of light runs
        # over her all the time, deeper with the music, and where it crests on the moonlit side it glints silver
        shine = min(1.0, an.rms * 1.5 + an.beat)
        rim = Canvas(h, w)
        balls = ((hx, hy, 0.22 * H, 0.20 * H), (bx, by, 0.21 * H * (1 - 0.35 * stretch), 0.30 * H * tall))
        for (cy, cx), cell in body.cells.items():
            for ox, oy, rx, ry in balls:                           # the head first: it is in front
                u, v = (cx * 2 + 1 - ox) / rx, (cy * 4 + 2 - oy) / ry
                if u * u + v * v <= 1.1:
                    break
            z2 = max(0.0, 1 - u * u - v * v)
            lit = max(0.0, 0.5 * u - 0.5 * v + 0.7 * math.sqrt(z2))
            ripple = math.sin(t * 5 + cx * 0.7 + cy * 1.1 + spin * 4 + 2.5 * math.sin(cx * 0.45 - cy * 0.8 + t * 1.3))
            cell[1] = 0.1 + (0.5 + 0.3 * shine) * lit + (0.07 + 0.13 * shine) * ripple * (0.3 + lit)
            if (z2 < 0.3 and u - v > 0.9) or (ripple > 0.96 and lit > 0.45):
                rim.cells[(cy, cx)] = [cell[0], 0.5 + 0.4 * shine]
        # the head turns on its neck, it does not slide: the face rides round the ball, so what turns toward
        # the edge closes up and what turns toward us opens
        yaw = st["turn"] * 0.13 + head_spin
        around = around or math.cos(yaw) < 0                       # mid-pirouette, the back of her head
        R = 0.215 * H

        def X(u):                                                  # across the face, in units of H -> (dot column, how squarely it faces us)
            a = math.asin(max(-1.0, min(1.0, u * H / R)))
            return hx + R * math.sin(a + yaw), max(0.3, math.cos(a + yaw) / math.cos(a))

        def seen(u):                                               # not gone round the side
            return math.cos(math.asin(max(-1.0, min(1.0, u * H / R))) + yaw) > 0.12
        turn = X(0)[0] - hx
        if not around:
            sides = [sd for sd in (-1, 1) if seen(sd * 0.095)]
            for side in sides:                                     # the facial discs
                fx, k = X(side * 0.095)
                face.ellipse(fx, hy, 0.10 * H * k, 0.095 * H, 0.55)
            look = (an.rms_lr[1] - an.rms_lr[0]) * 2.0 if an.rms > 0.02 else 0.0
            pup = (0.02 + min(1.0, an.bass * 1.6) * 0.03) * H
            # grey-eyed: the irises are grey at rest and give light with the music, brightest on a beat,
            # and the light falls on the facial discs around them
            glow = 0.62 + 0.33 * shine
            for side in sides:
                (ex, k), ey = X(side * 0.095), hy
                eyes.ellipse(ex, ey, 0.072 * H * k, 0.072 * H, glow)
                if st["blink"] > 0:
                    dark.ellipse(ex, ey, 0.075 * H * k, 0.075 * H, 0.05)
                else:
                    for a in np.linspace(0, 2 * math.pi, int(0.085 * H * 3), endpoint=False):
                        face.dot(ex + math.cos(a) * 0.085 * H * k, ey + math.sin(a) * 0.085 * H, 0.55 + (glow - 0.62) * 0.9)
                    px = ex + look * 0.03 * H * k
                    pupil.ellipse(px, ey, pup * k, pup, 0.0)       # navy, the darkest ink the star ramp has
                    d = math.hypot(mx - px, my - ey) or 1.0        # the catchlight is the moon
                    gleam.dot(px + (mx - px) / d * pup * 0.45, ey + (my - ey) / d * pup * 0.45, 1.0)
                    if st["lid"] > 0.05:                           # heavy lids when the music is gone
                        dark.poly([(ex - 0.08 * H * k, ey - 0.08 * H), (ex + 0.08 * H * k, ey - 0.08 * H),
                                   (ex + 0.08 * H * k, ey - 0.08 * H + st["lid"] * 0.16 * H),
                                   (ex - 0.08 * H * k, ey - 0.08 * H + st["lid"] * 0.16 * H)], 0.28)
            # the little owl's face: pale brows that meet low over the beak and rise outward, the scowl
            # Athene noctua is known for; white spots over the crown; a pale hooked beak with a dark ridge
            sw = self.stroke(h, w)
            for side in sides:
                pale.line(X(side * 0.03)[0], hy - 0.07 * H, X(side * 0.15)[0], hy - 0.13 * H, 0.95, width=2 * sw)
            for u, v in st["spots"]:
                if seen(u):
                    pale.blob(X(u)[0], hy + v * H, 0.9, size=sw)
            kx, ky = hx + turn * 1.15, hy + 0.045 * H               # the beak stands proud of the face, so it leads the turn
            pale.poly([(X(-0.03)[0], ky), (X(0.03)[0], ky), (kx + 0.012 * H, ky + 0.075 * H),
                       (kx - 0.012 * H, ky + 0.075 * H)], 0.9)
            dark.line(kx, ky + 0.03 * H, kx, ky + 0.078 * H, 0.05, width=sw)
        else:                                                      # the back of the head: rings of feathers
            k = max(0.3, abs(math.cos(yaw)))
            for r in (0.06, 0.12, 0.18):
                for a in np.linspace(0, 2 * math.pi, int(r * H * 3), endpoint=False):
                    rx_ = (-R * math.sin(yaw) if math.cos(yaw) < 0 else 0.0) + math.cos(a) * r * H * k
                    if (rx_ / (0.21 * H)) ** 2 + (math.sin(a) * r / 0.19) ** 2 < 1:   # what has not gone round the side
                        face.dot(hx + rx_, hy + math.sin(a) * r * H, 0.4)
        # the talons: three toes forward from each ankle over the bough, each claw hooking under
        # the far side of it, so however it sways she is on it
        claws = Canvas(h, w)
        for side in (-1, 1):
            ax, ay = bx + side * 0.07 * H * cs, feet_y - 0.05 * H
            for k in (-1, 0, 1):
                tx = ax + k * 0.035 * H
                _, ty, tth = bough(min(end_u, max(0.0, tx / gw)))
                claws.line(ax, ay, tx, ty - tth / 2, 0.6, width=2 * self.stroke(h, w))
                claws.line(tx, ty - tth / 2, tx + (1.5 if k >= 0 else -1.5), ty + tth / 2 + 1.5, 0.65, width=2 * self.stroke(h, w))
        for (cy, cx), _ in body.cells.items():
            self.put(cy, cx, " ")
        body.paint(self, bold=False, base=RADIAL_FG)
        rim.paint(self, bold=True, base=MOON_FG)
        face.paint(self, bold=False, base=RADIAL_FG)
        eyes.paint(self, bold=True, base=STAR_FG)
        pale.paint(self, bold=True, base=RADIAL_FG)
        pupil.paint(self, bold=False, base=STAR_FG)
        dark.paint(self, bold=False, base=RADIAL_FG)
        gleam.paint(self, bold=True, base=STAR_FG)
        claws.paint(self, bold=True, base=RADIAL_FG)               # gold feet, not the bough's green
        # words
        if st["hoot"] > 0 and not around:
            self.put(int(hy / 4) + 2, int((hx + turn) / 2) + 8, "hoo" if st["hoot"] > 4 else "hoo-hoo",
                     self.fg(0.9, True, base=STAR_FG))
        if an.beat > 0.5:
            self.put(1, max(0, (w - 6) // 2), "ATHENA", self.fg(1.0, True, base=STAR_FG))
        if st["said"] and t < st["say_until"] and not around:
            self.put(int(hy / 4) + 2, int((hx + turn) / 2) + 8, st["said"], self.fg(0.8, False, base=STAR_FG))

    # ---- althea (the healer, at the hearth in Calydon)
    def draw_althea(self, h, w):
        an = self.an
        t = self.t
        floor = h - 2
        st = self.state("althea", h, w, lambda: {
            "tick": -1, "quiet": 0.0, "heat": 0.0, "mode": "fire", "since": 0.0, "said": None, "say_until": 0.0,
            "blink": 0, "phase": 0.0, "amp": 0.0, "period": 0.5, "last_beat": -9.0, "y": 0.0, "vy": 0.0,
            "hair": 0.0, "hand": None, "palm": None, "scale": 1.0, "sparks": [], "smoke": [], "tap": 0.0})
        dt = 1 / FPS
        tick = int(t * 4)
        moved = tick != st["tick"]
        st["tick"] = tick
        st["quiet"] = st["quiet"] + dt if an.rms < 0.05 else 0.0
        quiet = st["quiet"] > 3
        # the heat of the music: too much of it and she takes the brand out of the fire
        st["heat"] = max(0.0, min(1.6, st["heat"] + (0.45 * an.rms + 0.35 * min(1.0, an.beat) - 0.18) * dt
                                  - (0.35 * dt if st["mode"] == "cool" else 0.0)))
        mode = st["mode"]
        if quiet and mode != "easy":
            mode, st["since"] = "easy", t
            st["said"], st["say_until"] = "easy Jim", t + 4
        elif not quiet and mode == "easy":
            mode, st["since"] = "fire", t
        elif mode == "fire" and st["heat"] > 1.2:
            mode, st["since"] = "cool", t
            st["said"], st["say_until"] = "cool down boy", t + 3
        elif mode == "cool" and st["heat"] < 0.3 and t - st["since"] > 4:
            mode, st["since"] = "fire", t
            st["said"], st["say_until"] = "settle back", t + 2.5
        st["mode"] = mode
        if moved and self.rng.random() < 0.04:
            st["blink"] = 2
        st["blink"] = max(0, st["blink"] - 1)
        # the dance, seated: the owl's sway and spring, hair a beat behind the shoulders
        if an.beat > 0.45 and t - st["last_beat"] > 0.2:
            gap = t - st["last_beat"]
            if gap < 1.6:
                st["period"] = st["period"] * 0.7 + gap * 0.3
            st["last_beat"] = t
            st["vy"] += 6 * min(1.0, an.beat)
            st["tap"] = 1.0
        st["vy"] += (-90 * st["y"] - 6 * st["vy"]) * dt
        st["y"] += st["vy"] * dt
        st["tap"] = max(0.0, st["tap"] - 4 * dt)
        dancing = t - st["last_beat"] < 2.5 and not quiet
        amp_goal = min(1.0, 0.25 + an.rms * 2.5) if dancing else 0.0
        st["amp"] += (amp_goal - st["amp"]) * (0.06 if amp_goal > st["amp"] else 0.03)
        if st["amp"] > 0.02:
            st["phase"] += math.pi * dt / max(0.25, st["period"])
        sway = math.sin(st["phase"]) * st["amp"] * 0.10
        st["hair"] += (sway - st["hair"]) * 0.18
        scale_goal = {"fire": 1.0, "cool": 0.45, "easy": 0.15}[mode]
        st["scale"] += (scale_goal - st["scale"]) * 0.06
        scale = st["scale"]
        # geometry: figure units, (0, 0) top centre, v down; she sits left of centre, the hearth right
        gw, gh = max(2, (w - 1) * 2), max(4, (h - 1) * 4)
        H = min(floor * 4 - 10, gw * 0.9)
        cx0 = gw / 2
        top = floor * 4 - 4 - 0.96 * H
        hips = 0.70

        def P(u, v):
            return cx0 + u * H, top + v * H

        def B(u, v, follow=1.0):                                    # her: sways and nods from the hips up
            lift = max(0.0, hips - v) / hips
            return (cx0 + u * H + sway * follow * lift * hips * H,
                    top + v * H + st["y"] * 0.03 * lift * H)
        # ---- the hollyhocks, her own plant, blooming with the treble
        stalks = Canvas(h, w)
        blooms = Canvas(h, w)
        for k, u in enumerate((-0.47, -0.41, 0.42, 0.48)):
            bend = math.sin(st["phase"] * 0.5 + k) * st["amp"] * 0.03 + math.sin(t * 0.7 + k) * 0.01
            prev = P(u, 0.94)
            for j, v in enumerate(np.linspace(0.94, 0.22, 10)):
                x, y = P(u + bend * (0.94 - v) / 0.72, v)
                stalks.line(prev[0], prev[1], x, y, 0.35, width=2 * self.stroke(h, w))
                if j % 2 == 1 and j < 9:
                    side = -1 if (j // 2 + k) % 2 else 1
                    stalks.line(x, y, x + side * 0.04 * H, y + 0.02 * H, 0.5)
                    r = (0.014 + an.treble * 0.045) * H
                    bx, by = x + side * 0.025 * H, y - 0.01 * H
                    blooms.circle(bx, by, r, 0.75 + an.treble * 0.25)
                    for p in range(5):
                        pa = p * 2 * math.pi / 5 + t * 0.3
                        blooms.dot(bx + math.cos(pa) * r * 0.55, by + math.sin(pa) * r * 0.55, 0.9)
                    blooms.ellipse(bx, by, r * 0.25, r * 0.25, 0.4)
                prev = (x, y)
        # ---- the hearth: a ring of stones, the fire above it, the spectrum as flames
        stones = Canvas(h, w)
        fire = Canvas(h, w)
        f0, f1, fv = 0.12, 0.42, 0.88
        for i in range(9):
            sx, sy = P(f0 - 0.02 + (f1 - f0 + 0.04) * i / 8, 0.92)
            stones.ellipse(sx, sy, 0.03 * H, 0.02 * H, 0.2 + 0.1 * (i % 2))
        for i in range(BANDS):
            lvl = float(an.level[i])
            u = f0 + (f1 - f0) * (i + 0.5) / BANDS
            x0, y0 = P(u, fv)
            L = (0.03 + lvl * 0.36 + min(1.0, an.beat) * 0.08) * H * scale
            wob = math.sin(t * 9 + i * 1.7) * 0.02 * H * scale
            fire.line(x0, y0, x0 + wob, y0 - L, 0.45 + lvl * 0.55, width=2 * self.stroke(h, w))
            fire.line(x0, y0, x0 + wob * 0.5, y0 - L * 0.55, 0.9, width=2 * self.stroke(h, w))
        if mode == "easy":                                          # embers, breathing slowly
            for i in range(0, BANDS, 3):
                x0, y0 = P(f0 + (f1 - f0) * (i + 0.5) / BANDS, fv - 0.01)
                fire.dot(x0, y0, 0.3 + 0.3 * (0.5 + 0.5 * math.sin(t * 1.5 + i)))
        # sparks on the beat, smoke with the mids
        if an.beat > 0.4 and mode == "fire":
            for _ in range(int(3 + an.beat * 8)):
                x0, y0 = P(f0 + (f1 - f0) * self.rng.random(), fv - 0.2 - an.bass * 0.2)
                st["sparks"].append([x0, y0, (self.rng.random() - 0.5) * 1.5, -(1.0 + self.rng.random() * 2.5), 20])
        for s in st["sparks"]:
            s[0] += s[2]
            s[1] += s[3]
            s[3] += 0.03
            s[4] -= 1
            fire.dot(s[0], s[1], 0.6 + 0.4 * s[4] / 20)
        st["sparks"] = [s for s in st["sparks"] if s[4] > 0 and s[1] > 0]
        smoke = Canvas(h, w)
        if len(st["smoke"]) < 14 and self.rng.random() < 0.15 + an.mid * 0.4:
            x0, y0 = P(f0 + (f1 - f0) * (0.3 + 0.4 * self.rng.random()), fv - 0.25 * scale)
            st["smoke"].append([x0, y0, self.rng.random() * 6.3])
        for p in st["smoke"]:
            p[1] -= 0.6 + an.mid * 1.2
            p[0] += math.sin(t * 1.3 + p[2]) * 0.4
            smoke.dot(p[0], p[1], 0.12)
            smoke.dot(p[0] + 1, p[1], 0.12)
        st["smoke"] = [p for p in st["smoke"] if p[1] > 2]
        # ---- Althea: seated, in a long dress, hair down, facing the fire
        skin = Canvas(h, w)
        dress = Canvas(h, w)
        hair = Canvas(h, w)
        dark = Canvas(h, w)
        lw = max(2, int(H / 60))
        hx, hy = B(-0.15, 0.30, follow=0.75)                      # the head, a little steadier than the shoulders
        skin.ellipse(hx, hy, 0.072 * H, 0.085 * H, 0.75)
        hs = (st["hair"] - sway) * 0.7 * H                          # the hair lags the body
        for k in range(-3, 4):                                      # hair: strands over the crown, falling to the shoulders
            a = math.radians(-90 + k * 22)
            x1, y1 = hx + math.cos(a) * 0.085 * H, hy + math.sin(a) * 0.095 * H
            side = -1 if k <= 0 else 1
            hair.line(x1, y1, x1 + side * 0.03 * H + hs, hy + 0.20 * H, 0.35 + abs(k) * 0.06, width=2 * self.stroke(h, w))
        hair.ellipse(hx, hy - 0.05 * H, 0.085 * H, 0.05 * H, 0.4)
        fringe = Canvas(h, w)                                      # over the face, so it is painted after the skin
        arc = [(hx + math.cos(a) * 0.082 * H, hy + math.sin(a) * 0.098 * H)
               for a in np.linspace(math.radians(200), math.radians(340), 15)]
        edge = [(hx + (1 - 2 * f) * 0.077 * H, hy - (0.033 + 0.012 * (2 * f - 1) ** 2) * H)
                for f in np.linspace(0, 1, 7)]
        fringe.poly(arc + edge, 0.4)
        for k in (-2, -1, 0, 1, 2):                                # lighter strands combed down into it
            fringe.line(hx + k * 0.018 * H, hy - 0.09 * H, hx + k * 0.036 * H + 0.01 * H, hy - 0.042 * H,
                        0.5, width=self.stroke(h, w))
        ex, ey = hx + 0.035 * H, hy - 0.005 * H                    # eyes on the fire (or closed for a blink)
        for dx in (-0.045 * H, 0.0):
            if st["blink"] > 0:
                dark.line(ex + dx - 0.012 * H, ey, ex + dx + 0.012 * H, ey, 0.1)
            else:
                dark.ellipse(ex + dx, ey, 0.011 * H, 0.011 * H, 0.05)
        dark.line(hx + 0.005 * H, hy + 0.045 * H, hx + 0.035 * H, hy + 0.04 * H, 0.1)   # a mouth, turned to the fire
        nx, ny = B(-0.15, 0.38, follow=0.85)
        sx2, sy2 = B(-0.15, 0.44)
        skin.line(nx, ny, sx2, sy2, 0.7, width=lw * 2)
        dress.poly([B(-0.27, 0.44), B(-0.03, 0.44), B(-0.06, 0.60), B(0.05, 0.75), P(0.07, 0.94),
                    P(-0.37, 0.94), B(-0.35, 0.75), B(-0.24, 0.60)], 0.35 + an.mid * 0.15)
        dress.line(*B(-0.27, 0.44), *B(-0.03, 0.44), 0.7, width=lw)   # the neckline
        for k in range(1, 4):                                       # folds in the skirt
            fx0, fy0 = B(-0.15 + (k - 2) * 0.06, 0.62)
            fx1, fy1 = P(-0.15 + (k - 2) * 0.11, 0.94)
            dark.line(fx0, fy0, fx1, fy1, 0.15)
        # the right arm holds the brand: in the fire, drawn back to her lap, or stirring the embers
        shoulder = B(-0.05, 0.47)
        if mode == "cool":
            goal = B(-0.10, 0.66)
        elif mode == "easy":
            goal = (P(f0 + 0.02, 0.66)[0] + math.sin(t * 1.4) * 0.05 * H, P(0, 0.64)[1])
        else:
            goal = P(f0 + 0.03, 0.64)
        if st["hand"] is None:
            st["hand"] = list(goal)
        st["hand"][0] += (goal[0] - st["hand"][0]) * 0.1
        st["hand"][1] += (goal[1] - st["hand"][1]) * 0.1
        hand = tuple(st["hand"])
        mid = ((shoulder[0] + hand[0]) / 2, (shoulder[1] + hand[1]) / 2)
        elbow = (mid[0] - 0.02 * H, mid[1] + 0.08 * H)
        skin.line(*shoulder, *elbow, 0.7, width=lw + 1)
        skin.line(*elbow, *hand, 0.7, width=lw)
        skin.ellipse(hand[0], hand[1], 0.018 * H, 0.018 * H, 0.8)
        # the brand: the half-burnt log, its ember end in the fire, or across her lap
        brand = Canvas(h, w)
        if mode == "cool":
            tip = (hand[0] - 0.20 * H, hand[1] - 0.02 * H)
        else:
            tip = (hand[0] + 0.22 * H, hand[1] + 0.20 * H * (1 if mode == "fire" else 1.02))
        brand.line(*hand, *tip, 0.2, width=lw + 2)
        ember = Canvas(h, w)
        glow = 0.5 + min(1.0, an.bass * 1.6) * 0.5
        ember.ellipse(tip[0], tip[1], 0.03 * H, 0.02 * H, glow)
        # the left hand: keeps time on her knee, or comes up, palm out, the healer's hand
        shoulder2 = B(-0.26, 0.47)
        if mode == "cool":
            goal2 = B(-0.36, 0.40)
        else:
            k = B(-0.30, 0.74)
            goal2 = (k[0], k[1] - st["tap"] * 0.05 * H)
        if st["palm"] is None:
            st["palm"] = list(goal2)
        st["palm"][0] += (goal2[0] - st["palm"][0]) * 0.15
        st["palm"][1] += (goal2[1] - st["palm"][1]) * 0.15
        palm = tuple(st["palm"])
        mid2 = ((shoulder2[0] + palm[0]) / 2, (shoulder2[1] + palm[1]) / 2)
        elbow2 = (mid2[0] - 0.06 * H, mid2[1] + (0.02 if mode == "cool" else 0.06) * H)
        skin.line(*shoulder2, *elbow2, 0.7, width=lw + 1)
        skin.line(*elbow2, *palm, 0.7, width=lw)
        skin.ellipse(palm[0], palm[1], 0.02 * H, 0.022 * H, 0.8)
        rings = Canvas(h, w)
        if mode == "cool":                                          # the calm going out from the palm
            for k in range(3):
                r = ((t - st["since"]) * 0.12 + k * 0.08) % 0.24 * H
                rings.circle(palm[0], palm[1], r, 0.9 - r / (0.24 * H) * 0.7)
        # ---- paint: floor, hollyhocks, smoke, hearth and fire, then her in front of the glow
        self.put(floor, 0, "▔" * (w - 1), self.fg(0.25, False, base=RADIAL_FG))
        stalks.paint(self, bold=False, base=RAIN_FG)
        blooms.paint(self, bold=an.treble > 0.35, base=SPIRAL_FG)
        smoke.paint(self, bold=False, base=STAR_FG)
        stones.paint(self, bold=False, base=RADIAL_FG)
        fire.paint(self, bold=an.beat > 0.3 or an.bass > 0.4, base=MAIN_FG)
        for cv in (skin, dress, hair):
            for (cy, cx), _ in cv.cells.items():
                self.put(cy, cx, " ")
        dress.paint(self, bold=False, base=SPIRAL_FG)
        hair.paint(self, bold=False, base=RADIAL_FG)
        skin.paint(self, bold=True, base=RADIAL_FG)
        fringe.paint(self, bold=False, base=RADIAL_FG)
        dark.paint(self, bold=False, base=RADIAL_FG)
        brand.paint(self, bold=False, base=RADIAL_FG)
        ember.paint(self, bold=True, base=MAIN_FG)
        rings.paint(self, bold=True, base=STAR_FG)
        # ---- words
        if an.beat > 0.5:
            self.put(1, max(0, (w - 6) // 2), "ALTHEA", self.fg(1.0, True, base=SPIRAL_FG))
        if st["said"] and t < st["say_until"]:
            self.put(max(2, int(hy / 4) - 1), int(hx / 2) + 6, st["said"], self.fg(0.85, True, base=STAR_FG))

    # ---- shared by the new modes: a text sprite drawn char by char, with an optional halo of sea behind it
    def sprite_at(self, h, w, rows_, px, py, attr_fn, mirror=False, surf=None):
        for i, row in enumerate(rows_):
            yy = py + i
            if not (0 <= yy < h - 1):
                continue
            if mirror:
                row = row[::-1].translate(self.MIRROR)
            if surf is not None:
                first, last = len(row) - len(row.lstrip()), len(row.rstrip())
                x0, x1 = max(0, px + first), min(w - 1, px + last)
                if x1 > x0 and yy >= surf[min(max(px + len(row) // 2, 0), w - 2)] - 1:
                    self.put(yy, x0, " " * (x1 - x0), curses.color_pair(WATER_BG))
            for j, ch in enumerate(row):
                if ch != " " and 0 <= px + j < w - 1:
                    self.put(yy, px + j, ch, attr_fn(ch))

    # ---- circe (Aeaea: the goddess at her loom, the cup, the wand, the sty)
    PIG = [[" ,,___    ", "(oo '   )~", "  ll ll   "], [" ,,___    ", "(oo '   )~", " l l l l  "]]   # facing left, to the sty
    TALLER = [[" o ", "/|\\", " | ", "/ \\"], [" o ", "\\|/", " | ", "/ \\"]]                    # men again, and taller
    ODYSSEUS = [[" o  ", "/|\\ ", "/ \\ "], [" o  ", "/|\\ ", " |  "]]
    SWORD = [" o   ", "/|\\——", "/ \\  "]
    CIRCE_SAYS = {"cup": "SHE GIVES HIM THE CUP", "pig": "THE HEAD AND VOICE AND BRISTLES OF A SWINE, BUT HIS MIND AS BEFORE",
                  "hermes": "HERMES GIVES HIM THE MOLY: BLACK AT THE ROOT, ITS FLOWER LIKE MILK",
                  "holds": "THE MOLY HOLDS", "sword": "HE DRAWS HIS SWORD", "yield": "SHE YIELDS",
                  "taller": "YOUNGER THAN BEFORE, AND TALLER, AND FAR MORE HANDSOME",
                  "feast": "A YEAR OF MEAT AND SWEET WINE", "loom": "SHE SINGS AT HER LOOM, WEAVING AN IMMORTAL WEB"}

    def draw_circe(self, h, w):
        an = self.an
        t = self.t
        dt = 1 / FPS
        floor = h - 3
        st = self.state("circe", h, w, lambda: {
            "stage": "feast", "since": t, "walkers": [], "pigs": 0, "men": 0, "cool": t + 3, "next": t + 1.5,
            "strike": None, "bloom": 0.0, "odysseus": None, "turned": 0, "web": 0.0, "quiet": 0.0, "text": None,
            "y": 0.0, "vy": 0.0, "last_beat": -9.0,
            "trees": [(self.rng.random() * 0.26, 0.35 + self.rng.random() * 0.3) for _ in range(5)]})
        st["quiet"] = st["quiet"] + dt if an.rms < 0.05 else 0.0
        quiet = st["quiet"] > 3
        gw, gh = max(2, (w - 1) * 2), max(4, (h - 1) * 4)
        H = min(floor * 4 * 0.62, gw * 0.5)                         # the goddess, a head taller than a man would be
        fy = floor * 4                                              # the floor, in dots
        table = int(w * 0.44)                                       # where the men stand to drink
        sty0, sty1 = 1, int(w * 0.30)
        pen = max(4, min(10, (sty1 - sty0 - 12) // 2))             # pig to pig in the sty, three to a row
        moly_x = int(w * 0.33)
        if an.beat > 0.45 and t - st["last_beat"] > 0.2:            # she keeps time a little, as Althea does
            st["last_beat"] = t
            st["vy"] += 4 * min(1.0, an.beat)
        st["vy"] += (-90 * st["y"] - 6 * st["vy"]) * dt
        st["y"] += st["vy"] * dt
        sway = math.sin(t * 2.2) * 0.02 * (0.3 + an.rms * 3) if not quiet else math.sin(t * 0.8) * 0.01
        # the web on her loom grows as she weaves, fastest in the quiet
        st["web"] = (st["web"] + dt * (0.02 if quiet else 0.004)) % 1.0
        # the moly blooms with the treble
        st["bloom"] = max(0.0, min(1.0, st["bloom"] + (an.treble - 0.25) * dt * 0.8))
        # ---- the glade behind: a few dark trees, and the stars
        trees = Canvas(h, w)
        for tu, tv in st["trees"]:
            tx, top = tu * gw, fy - tv * fy
            for k in range(4):
                y0 = top + k * (fy - top) * 0.2
                half = (k + 1) * 0.022 * gw
                trees.poly([(tx, y0), (tx + half, y0 + (fy - top) * 0.28), (tx - half, y0 + (fy - top) * 0.28)], 0.02)
        trees.paint(self, bold=False, base=RAIN_FG)
        # ---- the loom: warp threads from the beam, one per band, the web woven down from the top
        loom = Canvas(h, w)
        warp = Canvas(h, w)
        weft = Canvas(h, w)
        lx0, lx1 = gw * 0.76, gw * 0.95
        ly0, ly1 = fy - H * 1.02, fy
        loom.line(lx0, ly0, lx0, ly1, 0.35, width=2 * self.stroke(h, w))
        loom.line(lx1, ly0, lx1, ly1, 0.35, width=2 * self.stroke(h, w))
        loom.line(lx0 - 3, ly0 + 2, lx1 + 3, ly0 + 2, 0.45, width=2 * self.stroke(h, w))
        n = BANDS // 2
        woven = ly0 + 4 + (ly1 - ly0 - 12) * st["web"]
        for i in range(n):
            lvl = float(an.level[i * 2])
            x0 = lx0 + 4 + (lx1 - lx0 - 8) * i / (n - 1)
            wob = math.sin(t * 30 + i) * lvl * 1.2
            warp.line(x0, ly0 + 4, x0 + wob, ly1 - 8, 0.25 + lvl * 0.7)
            warp.ellipse(x0 + wob, ly1 - 6, 1.2, 1.6, 0.3)          # the loom weights
        for k, yy in enumerate(np.arange(ly0 + 5, woven, 2)):      # the web: a pattern in the weft, a meander
            for xx in np.arange(lx0 + 3, lx1 - 3, 1):
                if (int(xx / 3) + int(yy / 4) + (k // 2)) % 3:
                    weft.dot(xx, yy, 0.35 + 0.2 * ((int(xx / 6) + k // 3) % 2))
        loom.paint(self, bold=False, base=RADIAL_FG)
        warp.paint(self, bold=an.treble > 0.35, base=STAR_FG)
        weft.paint(self, bold=False, base=MAIN_FG)                 # the woven part covers the warp
        # ---- the table and the cup of Pramnian wine
        furn = Canvas(h, w)
        tx = table * 2 + 10
        furn.line(tx - 8, fy - 14, tx + 8, fy - 14, 0.5, width=2)
        furn.line(tx - 6, fy - 14, tx - 7, fy, 0.4)
        furn.line(tx + 6, fy - 14, tx + 7, fy, 0.4)
        furn.ellipse(tx, fy - 17, 4, 2.5, 0.8)                     # the krater
        furn.line(tx - 2, fy - 15, tx + 2, fy - 15, 0.8)
        furn.paint(self, bold=False, base=RADIAL_FG)
        # ---- the moly, by the door
        moly = Canvas(h, w)
        milk = Canvas(h, w)
        mx, my = moly_x * 2, fy
        have = st["odysseus"] is not None and st["odysseus"].get("moly")
        moly.line(mx, my, mx, my + 2, 0.02, width=3)               # black at the root
        moly.line(mx, my, mx + math.sin(t) * 1.5, my - 18, 0.15, width=self.stroke(h, w))
        for e in (-1, 1):
            moly.line(mx, my - 8, mx + e * 5, my - 12, 0.25)
        if not have:
            r = 1.5 + st["bloom"] * 4.5
            for p in range(5):
                pa = p * 2 * math.pi / 5 + t * 0.2
                milk.ellipse(mx + math.cos(pa) * r + math.sin(t) * 1.5, my - 19 + math.sin(pa) * r, r * 0.5, r * 0.5, 0.4 + st["bloom"] * 0.6)
        moly.paint(self, bold=False, base=RAIN_FG)
        # ---- the people: men walking in to drink, pigs trotting off to the sty, Odysseus with the moly
        stage = st["stage"]
        speed = 0.3 + an.rms * 1.2
        walkers = st["walkers"]
        men = sorted((wk for wk in walkers if wk["kind"] == "man"), key=lambda wk: -wk["x"])
        if (stage == "feast" and st["pigs"] + len(walkers) < 6 and t > st["next"] and not quiet
                and all(wk["x"] > 6 for wk in men)):
            walkers.append({"x": 0.0, "kind": "man", "at": None})
            st["next"] = t + 2.5 + self.rng.random() * 2
        for i, wk in enumerate(men):                                # they queue at the table, the first one drinks
            goal = float(table - 4 * i)
            if wk["x"] < goal:
                wk["x"] = min(goal, wk["x"] + speed)
            if i == 0 and wk["x"] >= table and wk["at"] is None:
                wk["at"] = t
                st["text"] = (self.CIRCE_SAYS["cup"], t + 2.5)
        for wk in walkers:
            if wk["kind"] == "pig":
                wk["x"] -= speed * 1.4
        def ripe(since, after=1.0):                                 # a big beat, or after a wait a smaller one
            return since is not None and t - since > after and an.beat > 0.5 - min(0.25, (t - since - after) * 0.05)
        # she strikes on a big beat once he has drunk
        drinker = next((wk for wk in walkers if wk["kind"] == "man" and wk["at"] is not None and t - wk["at"] > 1.0), None)
        if drinker and st["strike"] is None and ripe(drinker["at"]) and t > st["cool"]:
            st["strike"] = t
        ody = st["odysseus"]
        if stage == "moly" and ody is not None:
            if not ody.get("moly"):
                ody["x"] = min(float(moly_x - 4), ody["x"] + speed)
                if ody["x"] >= moly_x - 4 and st["bloom"] >= 1.0:   # the flower in full bloom: he takes it and goes in
                    ody["moly"] = True
            elif ody["x"] < table:
                ody["x"] = min(float(table), ody["x"] + speed)
                if ody["x"] >= table:
                    ody["at"] = t
                    st["text"] = (self.CIRCE_SAYS["cup"], t + 2.5)
            elif st["strike"] is None and not ody.get("held") and ripe(ody["at"]) and t > st["cool"]:
                st["strike"] = t
            elif ody.get("held") and not ody.get("sword") and ripe(ody["held"], 1.2):
                ody["sword"] = t
                st["text"] = (self.CIRCE_SAYS["sword"], t + 2)
            elif ody.get("sword") and t - ody["sword"] > 2:
                stage, st["since"], st["turned"] = "yield", t, 0
                st["text"] = (self.CIRCE_SAYS["yield"], t + 2.5)
        if st["strike"] is not None and t - st["strike"] > 0.35:
            st["strike"] = None
            st["cool"] = t + 1.5
            if stage == "feast" and drinker:
                drinker["kind"] = "pig"
                st["text"] = (self.CIRCE_SAYS["pig"], t + 3)
            elif stage == "moly" and ody is not None:
                ody["held"] = t
                st["text"] = (self.CIRCE_SAYS["holds"], t + 2.5)
        for wk in [wk for wk in walkers if wk["kind"] == "pig" and wk["x"] <= sty0 + 2 + (st["pigs"] % 3) * pen]:
            walkers.remove(wk)                                    # into the sty, with the others
            st["pigs"] += 1
        if stage == "feast" and st["pigs"] >= 6 and not walkers:
            stage, st["since"] = "moly", t
            st["odysseus"] = ody = {"x": 0.0, "moly": False, "at": None}
            st["text"] = (self.CIRCE_SAYS["hermes"], t + 4)
        if stage == "yield" and st["turned"] < st["pigs"] and t - st["since"] > 1.5 + st["turned"] * 0.5:
            st["turned"] += 1
            if st["turned"] == st["pigs"]:
                st["text"] = (self.CIRCE_SAYS["taller"], t + 4)
        if stage == "yield" and st["turned"] >= st["pigs"] and t - st["since"] > 1.5 + st["pigs"] * 0.5 + 4:
            stage, st["since"] = "freed", t
            st["text"] = (self.CIRCE_SAYS["feast"], t + 4)
        if stage == "freed" and t - st["since"] > 10:
            st.update({"stage": "feast", "since": t, "walkers": [], "pigs": 0, "odysseus": None, "turned": 0,
                       "next": t + 2, "cool": t + 3, "text": None})
            stage, ody = "feast", None
        st["stage"] = stage
        # ---- Circe of the lovely braids: she faces the door, the wand in her right hand, the cup in her left
        cx0 = gw * 0.60
        top = fy - H

        def P(u, v):
            lift = max(0.0, 0.6 - v) / 0.6
            return cx0 + (u + sway * lift) * H, top + v * H + st["y"] * 0.02 * lift * H
        skin, dress, hair, dark, wand, spark = (Canvas(h, w) for _ in range(6))
        lw = max(2, int(H / 50))
        kneel = 0.08 if stage == "yield" and st["turned"] < st["pigs"] else 0.0
        hx, hy = P(0.0, 0.10 + kneel)
        skin.ellipse(hx, hy, 0.055 * H, 0.068 * H, 0.75)
        for side in (-1, 1):                                        # the braids, down her back, beaded
            prev = (hx + 0.04 * H, hy - 0.02 * H)
            for j in range(1, 9):
                q = j / 8
                p = (hx + (0.05 + side * 0.012 + math.sin(t * 2 + j * 0.7 + side) * 0.006) * H, hy + q * 0.32 * H)
                hair.line(*prev, *p, 0.3, width=self.stroke(h, w) * 2)
                if j % 2 == 0:
                    hair.ellipse(p[0], p[1], 1.2, 1.2, 0.6)
                prev = p
        hair.ellipse(hx + 0.01 * H, hy - 0.04 * H, 0.058 * H, 0.04 * H, 0.35)
        dark.ellipse(hx - 0.03 * H, hy - 0.005 * H, 0.008 * H, 0.008 * H, 0.05)
        sing = 0.003 + (0.012 if quiet else min(1.0, an.mid) * 0.008)
        dark.ellipse(hx - 0.035 * H, hy + 0.035 * H, 0.01 * H, sing * H, 0.05)
        skin.line(*P(0.0, 0.17 + kneel), *P(0.0, 0.22 + kneel), 0.75, width=lw * 2)
        dress.poly([P(-0.09, 0.23 + kneel), P(0.09, 0.23 + kneel), P(0.07, 0.48 + kneel), P(0.15, 1.0), P(-0.17, 1.0), P(-0.08, 0.48 + kneel)],
                   0.12 + an.mid * 0.1)
        dress.line(*P(-0.08, 0.48 + kneel), *P(0.07, 0.48 + kneel), 0.3, width=lw)   # the girdle
        for k in range(3):
            dark.line(*P(-0.05 + k * 0.05, 0.52 + kneel), *P(-0.12 + k * 0.12, 0.98), 0.12)
        # the arms: at the loom in the quiet, the cup out to a man at the table, the wand up and down on a strike
        shoulder_r, shoulder_l = P(-0.07, 0.26 + kneel), P(0.07, 0.26 + kneel)
        strike = st["strike"]
        if quiet:
            hand_r, hand_l = P(0.20, 0.45), P(0.22, 0.38)
        else:
            k = (t - strike) / 0.35 if strike is not None else None
            if k is not None:
                ang = -1.9 + 1.6 * k                                # over her head, then down at him
                hand_r = (shoulder_r[0] + math.cos(ang) * 0.2 * H, shoulder_r[1] + math.sin(ang) * 0.2 * H)
            elif stage == "yield" and st["turned"] < st["pigs"]:
                hand_r = P(-0.16, 0.15 + kneel)                    # hands up: she yields
            else:
                hand_r = P(-0.13, 0.42 + kneel)
            hand_l = P(-0.19, 0.36 + kneel) if (drinker or (ody and ody.get("at") and not ody.get("held"))) else P(0.03, 0.48 + kneel)
        for sh_, hd in ((shoulder_r, hand_r), (shoulder_l, hand_l)):
            el = ((sh_[0] + hd[0]) / 2 + 0.02 * H, (sh_[1] + hd[1]) / 2 + 0.03 * H)
            skin.line(*sh_, *el, 0.72, width=lw)
            skin.line(*el, *hd, 0.72, width=lw)
            skin.ellipse(hd[0], hd[1], 0.012 * H, 0.012 * H, 0.8)
        if not quiet:
            d = (hand_r[0] - shoulder_r[0], hand_r[1] - shoulder_r[1])
            L = math.hypot(*d) or 1.0
            tip = (hand_r[0] + d[0] / L * 0.16 * H, hand_r[1] + d[1] / L * 0.16 * H)
            wand.line(*hand_r, *tip, 0.85, width=self.stroke(h, w))
            if strike is not None or an.beat > 0.5:                 # the wand's tip sparks
                for _ in range(8 if strike is not None else 3):
                    a = self.rng.random() * 6.28
                    rr = self.rng.random() * (6 if strike is not None else 3)
                    spark.dot(tip[0] + math.cos(a) * rr, tip[1] + math.sin(a) * rr, self.rng.random())
            if drinker or (ody and ody.get("at") and not ody.get("held")):
                furn2 = Canvas(h, w)
                furn2.ellipse(hand_l[0] - 2, hand_l[1] - 2, 2.5, 1.5, 0.9)   # the cup, held out
                furn2.paint(self, bold=True, base=RADIAL_FG)
        for cv in (skin, dress, hair):
            for (cy, cx_), _ in cv.cells.items():
                self.put(cy, cx_, " ")
        dress.paint(self, bold=False, base=MAIN_FG)
        hair.paint(self, bold=False, base=RADIAL_FG)
        skin.paint(self, bold=True, base=RADIAL_FG)
        dark.paint(self, bold=False, base=RADIAL_FG)
        wand.paint(self, bold=True, base=RADIAL_FG)
        spark.paint(self, bold=True, base=SPARK_FG)
        milk.paint(self, bold=st["bloom"] > 0.9, base=MOON_FG)
        # ---- the sty: six pigs in two rows behind the rails, or men again, taller, dancing
        rail = self.fg(0.35, False, base=RADIAL_FG)
        bob = int(min(1.0, an.beat) * 1.5)
        for i in range(st["pigs"]):
            row, col = i // 3, i % 3
            px = sty0 + 2 + col * pen
            if stage in ("yield", "freed") and i < st["turned"]:
                fr = self.TALLER[(self.frame // 6 + i) % 2] if stage == "freed" and an.beat > 0.3 else self.TALLER[0]
                py = floor - 4 - row * 3 - (bob if stage == "freed" else 0)
                self.sprite_at(h, w, fr, px + 3, py, lambda ch: self.fg(0.98, True, base=WAVE_FG))
            else:
                py = floor - 3 - row * 3 - (bob if i % 2 else 0)
                self.sprite_at(h, w, self.PIG[(self.frame // 8 + i) % 2], px, py,
                               lambda ch: self.fg(0.75, ch == "o", base=SPIRAL_FG))
        for yy in (floor - 4, floor - 1):
            self.put(yy, sty0, "═" * (sty1 - sty0), rail)
        for xx in range(sty0, sty1 + 1, 6):
            for yy in range(floor - 5, floor):
                self.put(yy, xx, "║", rail)
        if st["pigs"] and an.beat > 0.55 and stage == "feast":
            self.put(floor - 7, sty0 + 4 + int(self.rng.integers(0, max(1, sty1 - 10))), "oink", self.fg(0.8, False, base=SPIRAL_FG))
        for wk in walkers:
            if wk["kind"] == "man":
                self.sprite_at(h, w, self.MAN[(self.frame // 6) % 2] if wk["at"] is None else self.MAN[0], int(wk["x"]), floor - 3,
                               lambda ch: self.fg(0.98, True, base=WAVE_FG))
            else:
                self.sprite_at(h, w, self.PIG[(self.frame // 4) % 2], int(wk["x"]), floor - 3,
                               lambda ch: self.fg(0.75, ch == "o", base=SPIRAL_FG))
        if ody is not None:
            fr = self.SWORD if ody.get("sword") else self.ODYSSEUS[(self.frame // 6) % 2 if ody.get("at") is None else 0]
            ox = int(ody["x"])
            self.sprite_at(h, w, fr, ox, floor - 3, lambda ch: self.fg(1.0, True, base=RADIAL_FG) if ch == "—" else
                           self.fg(1.0, True, base=WAVE_FG))
            if ody.get("moly"):
                self.put(floor - 2, ox + 3, "✿", self.fg(0.95, True, base=MOON_FG))
        self.put(floor, 0, "▔" * (w - 1), self.fg(0.25, False, base=RADIAL_FG))
        # ---- words
        if quiet and st["text"] is None:
            st["text"] = (self.CIRCE_SAYS["loom"], t + 5)
        if st["text"] and t < st["text"][1]:
            msg = st["text"][0]
            self.put(1, max(0, (w - len(msg)) // 2), msg[:w - 1], self.fg(1.0, True, base=RADIAL_FG))
        elif st["text"] and t >= st["text"][1]:
            st["text"] = None
        doing = {"feast": "the feast", "moly": "Odysseus, with the moly", "yield": "she yields", "freed": "men again"}[stage]
        self.put(h - 2, 1, f"pigs {st['pigs'] - st['turned']}  ·  the moly {int(st['bloom'] * 100)}%  ·  {doing}",
                 self.fg(0.5, False, base=WAVE_FG))

    # ---- sirens (Anthemoessa: the two Sirens on their meadow, Odysseus lashed to the mast)
    SIRENS_SING = ["COME HITHER, RENOWNED ODYSSEUS, GREAT GLORY OF THE ACHAEANS",
                   "STAY YOUR SHIP, THAT YOU MAY HEAR OUR VOICE",
                   "NO ONE HAS EVER ROWED PAST US IN HIS BLACK SHIP",
                   "UNTIL HE HAS HEARD THE HONEY-SWEET VOICE FROM OUR LIPS",
                   "WE KNOW ALL THE TOILS AT WIDE TROY",
                   "WE KNOW ALL THINGS THAT COME TO PASS ON THE FRUITFUL EARTH"]
    SIRENS_SAYS = {"fray": "THE ROPES GIVE", "bind": "PERIMEDES AND EURYLOCHUS BIND HIM FASTER",
                   "loose": "ODYSSEUS IS LOOSE", "haul": "HAULED BACK, AND BOUND AGAIN",
                   "past": "PAST THE SIRENS. THE WAX COMES OUT", "silence": "THE SIRENS HAVE A STILL MORE FATAL WEAPON: THEIR SILENCE"}
    COILS = " -=≡"                                                  # the ropes round him, by how many are left

    # The two Sirens traced from Herbert Draper's "Ulysses and the Sirens" (1909): the
    # standing one a back view, head thrown up in song; the reclining one with her arm
    # stretched out toward the ship and her tail trailing down the rock. Units of 1/200 of
    # the standing figure's height (the bears' convention), x from each figure's axis, y up
    # from its base negative; the reclining base is the line her chest rests on. Loops per
    # figure: skin (the silhouette, the face profile in it), arm (the reaching arm where it
    # leaves the torso), hair. In the painting the standing siren's near arm hides behind a
    # crewman; its visible shoulder line is completed into a reach toward the passing ship,
    # since the island has no crew.
    SIREN_STANDING = {
        "skin": [
            (-36.5, -171.0), (-32.0, -165.2), (-30.3, -161.0), (-29.9, -145.2), (-27.8, -126.6),
            (-29.9, -117.0), (-25.7, -110.8), (-19.9, -102.5), (-16.6, -95.4), (-11.6, -87.1),
            (-4.1, -75.9), (2.1, -61.4), (7.5, -41.5), (11.6, -21.6), (17.0, -10.0), (21.0, -2.1),
            (33.0, 0.0), (31.0, -14.0), (35.3, -22.8), (39.4, -45.6), (45.6, -54.8), (53.1, -66.4), (53.9, -78.8),
            (44.0, -95.4), (32.4, -108.7), (27.0, -117.0), (17.4, -128.6), (7.5, -140.2),
            (-3.3, -149.8), (-12.4, -158.5), (-14.5, -161.8), (-25.7, -182.6), (-33.2, -187.5),
            (-37.5, -180.1), (-36.6, -176.8), (-38.5, -174.7), (-36.5, -173.4), (-38.0, -171.8)],
        "arm": [
            (-33.2, -150.2), (-46.5, -132.8), (-62.2, -108.7), (-72.6, -92.1), (-79.7, -86.3),
            (-75.5, -82.2), (-67.2, -87.1), (-55.6, -103.7), (-42.3, -126.1), (-31.1, -143.2)],
        "hair": [
            (-24.1, -200.0), (-8.3, -199.2), (9.1, -193.4), (19.1, -181.7), (27.0, -161.0),
            (32.4, -139.0), (35.3, -118.3), (34.0, -103.7), (27.0, -114.1), (21.6, -134.9),
            (15.8, -153.5), (6.2, -168.1), (-12.4, -161.0), (-27.0, -183.4), (-34.0, -188.8)],
    }
    SIREN_RECLINING = {
        "skin": [
            (-152.7, -42.3), (-143.2, -41.5), (-132.8, -46.5), (-116.2, -51.5), (-91.3, -58.9),
            (-82.2, -59.8), (-58.1, -53.9), (-40.7, -47.3), (-39.8, -63.1), (-42.5, -71.4),
            (-43.2, -76.3), (-39.0, -72.6), (-36.1, -67.2), (-32.4, -62.2), (-28.2, -57.3),
            (-24.1, -46.5), (-25.7, -34.0), (-20.7, -19.5), (-13.3, -7.1), (-6.2, -1.7),
            (0.0, 0.0), (7.5, 14.9), (14.5, 32.4), (31.1, 52.3), (53.9, 63.5), (83.0, 73.0),
            (120.3, 81.3), (157.7, 84.2), (178.4, 84.2), (153.5, 77.2), (120.3, 66.4),
            (91.3, 52.3), (68.5, 39.8), (56.0, 29.0), (47.7, 15.8), (37.3, -2.9), (27.0, -21.6),
            (12.4, -42.3), (-8.3, -49.8), (-27.0, -51.5), (-49.8, -49.8), (-82.2, -53.9),
            (-116.2, -45.6), (-132.8, -41.5), (-143.2, -39.0)],
        "arm": [
            (-21.6, -25.7), (-23.2, 5.4), (-33.2, 19.9), (-39.8, 14.9), (-29.9, 0.0),
            (-27.0, -24.9)],
        "hair": [
            (-21.6, -88.8), (0.8, -85.5), (13.3, -74.7), (17.4, -58.1), (11.6, -45.6),
            (24.1, -24.9), (8.3, -37.3), (-9.1, -46.5), (-26.6, -52.3), (-34.0, -64.7),
            (-38.2, -76.3), (-31.1, -82.9)],
    }
    SIREN_MOUTH = {"standing": (-38.2, -173.9), "reclining": (-39.0, -69.3)}
    SIREN_EYE = {"standing": (-33.0, -181.0), "reclining": (-40.5, -73.5)}
    SIREN_TAIL_CUT = 62.0            # reclining: u + 0.8 v beyond this is her sea-green tail

    def _siren_figs(self, h, w):
        """Both figures' braille layers for this terminal size: per facing (0 west, 1 east)
        the skin at three leans and the hair at five swings, the reclining one's tail split
        off to be painted sea-green. The leans and swings shear with height above the base,
        so a figure leans from her feet and her hair swings the way the song moves her."""
        gw = max(2, (w - 1) * 2)
        top = (int(h * 0.42) - 1.5) * 4
        X = int(w * 0.30) * 2
        bw = w * 0.17 * 2
        sh = max(8, min(top - 12, gw * 0.2))
        sc = sh / 200.0
        vk = min(1.0, 16.0 / (84.2 * sc))        # what hangs below the base stays on the rock face
        figs = {"sh": sh}
        for name, fig, fx, fy in (("standing", self.SIREN_STANDING, X - bw * 0.33, top),
                                  ("reclining", self.SIREN_RECLINING, X + bw * 0.45, top - 2)):
            out = {"fx": fx, "fy": fy, "mouth": self.SIREN_MOUTH[name], "skin": [], "hair": [],
                   "tail": []}
            for F in (0, 1):
                fs = -1.0 if F else 1.0          # Draper's figures face west; F = 1 mirrors them east

                def cv_of(loops, lean, col):
                    cv = Canvas(h, w)
                    for loop in loops:
                        cv.poly([(fx + fs * (u + lean * -v) * sc, fy + (v if v <= 0 else v * vk) * sc)
                                 for u, v in loop], col)
                    return cv
                skins, tails = [], []
                for s in (-0.06, 0.0, 0.06):
                    cv = cv_of([fig["skin"], fig["arm"]], s, 0.75)
                    tl = Canvas(h, w)
                    if name == "reclining":
                        for key in [k for k in cv.cells
                                    if fs * (k[1] * 2 + 1 - fx) / sc
                                    + 0.8 * max((k[0] * 4 + 2 - fy), 0) / (sc * vk)
                                    + 0.8 * min((k[0] * 4 + 2 - fy), 0) / sc
                                    > self.SIREN_TAIL_CUT]:
                            tl.cells[key] = [cv.cells.pop(key)[0], 0.5]
                    skins.append(cv)
                    tails.append(tl)
                out["skin"].append(skins)
                out["tail"].append(tails)
                out["hair"].append([cv_of([fig["hair"]], q * 0.12, 0.12 if name == "standing" else 0.32)
                                    for q in (-1.0, -0.5, 0.0, 0.5, 1.0)])   # dark auburn; the red
            figs[name] = out
        return figs

    def draw_sirens(self, h, w):
        an = self.an
        t = self.t
        dt = 1 / FPS
        ship_w = 42

        def meadow():                                               # flowers and bones, fixed for the life of the screen
            return {"flowers": [(self.rng.random(), self.rng.random(), self.rng.random()) for _ in range(22)],
                    "bones": [(self.rng.random(), self.rng.random(), self.rng.random()) for _ in range(9)]}
        st = self.state("sirens", h, w, lambda: {
            "x": float(w - ship_w - 2), "ropes": 3, "fray": 0.0, "pull": 0.0, "song": 0.0, "cool": t + 3,
            "loose": None, "swim": 0.0, "text": None, "passed": 0, "quiet": 0.0, "notes": [], "phase": 0.0, "hair": 0.0,
            "figs": self._siren_figs(h, w),
            "stars": np.column_stack([self.rng.random(50) * (w - 1), self.rng.random(50) * max(1, h // 3),
                                      self.rng.random(50)]), **meadow()})
        # the island, and how near the ship is to it
        ix = int(w * 0.30)
        cx = int(st["x"]) + ship_w // 2
        prox = math.exp(-((cx - ix) / max(8.0, w * 0.28)) ** 2)
        # the song is the vocal band, low-passed; heard near the island it works on him
        st["song"] += (an.mid - st["song"]) * 0.06
        st["quiet"] = st["quiet"] + dt if an.rms < 0.05 else 0.0
        drive = prox * max(0.0, st["song"] - 0.15) * 2.5
        st["pull"] = max(0.0, min(1.0, st["pull"] + (drive - 0.15) * dt))
        pull = st["pull"]
        # near the island the wind drops and a calm lies on the sea; they furl the sail and row
        hz = int(h * 0.42)
        fore = max(5, int(h * 0.25))                                # the ship is nearer than the island: lower on the sea
        x = np.arange(w - 1)
        amp = (0.5 + an.bass * (h * 0.07) + an.beat * 1.0) * (1 - 0.7 * prox)
        surf = (hz + amp * np.sin(x * 0.16 - t * 1.6) + amp * 0.4 * np.sin(x * 0.37 + t * 2.4)
                + 0.4 * np.sin(x * 0.06 + t * 0.5))
        for sx, sy, ph in st["stars"]:
            band = int(sx / max(1, w - 1) * (BANDS // 2)) + BANDS // 2
            tw = 0.2 + 0.8 * abs(math.sin(t * 1.5 + ph * 6.28)) * (0.3 + an.level[min(BANDS - 1, band)])
            if sy < surf[min(int(sx), w - 2)] - 1 and tw > 0.45:
                self.put(int(sy), int(sx), "✦" if tw > 0.85 else "·", self.fg(tw, tw > 0.85, base=STAR_FG))
        self.sea_moon(h, w, hz)
        rows = np.arange(h - 1)[:, None]
        depth = (rows - surf[None, :]) / max(1.0, (h - 1) - hz)
        under = rows >= surf[None, :]
        self.field(np.clip(0.5 - depth * 0.9 + an.bass * 0.1, 0.0, 0.999), mask=under, base=WATER_BG)
        for xx in range(0, w - 1):
            yy = int(surf[xx])
            if 0 <= yy < h - 1 and surf[xx] <= surf[max(0, xx - 1)] and surf[xx] <= surf[min(w - 2, xx + 1)]:
                self.put(yy, xx, "≈" if an.treble > 0.35 else "~", self.fg(0.9, an.treble > 0.35, base=WAVE_FG))
        # Anthemoessa: a low island on the horizon, the flowery meadow on top, the bones of men at its foot
        gw = max(2, (w - 1) * 2)
        X = ix * 2
        bw = w * 0.17 * 2
        base_y = (hz + 2) * 4
        top = (hz - 1.5) * 4
        rock = Canvas(h, w)
        outline = [(X - bw, base_y), (X - bw * 0.8, top + 0.55 * (base_y - top)), (X - bw * 0.62, top + 0.2 * (base_y - top)),
                   (X - bw * 0.45, top), (X + bw * 0.5, top), (X + bw * 0.66, top + 0.3 * (base_y - top)),
                   (X + bw * 0.85, top + 0.6 * (base_y - top)), (X + bw, base_y)]
        rock.poly(outline, 0.45)
        for (ry, rx), cell in rock.cells.items():                      # grained, as Scylla's rock is
            cell[0] &= self.ROCK_GRAIN[(ry * 3 + rx * 5) % len(self.ROCK_GRAIN)]
            cell[1] = 0.3 + ((ry * 7 + rx * 3) % 5) * 0.06
        grass = Canvas(h, w)
        flowers = Canvas(h, w)
        bones = Canvas(h, w)
        for gx in range(int(X - bw * 0.45), int(X + bw * 0.5)):     # the meadow: tufts of grass along the top
            grass.line(gx, top + 1, gx + ((gx * 7) % 3 - 1), top - 1 - (gx * 5) % 3, 0.4 + ((gx * 3) % 4) * 0.12)
        for fu, fv, fc in st["flowers"]:
            fx, fy = X - bw * 0.45 + fu * bw * 0.95, top - 2 - fv * 3
            flowers.blob(fx, fy, fc, size=2 * self.stroke(h, w) + int(an.treble * 2.5))
        for bu, bv, ba in st["bones"]:                               # a bone: a shaft and a knob at each end
            bx, by = X - bw * 0.95 + bu * bw * 1.9, base_y - 6 - bv * 6
            a = ba * math.pi
            ux, uy = math.cos(a) * 3, math.sin(a) * 1.5
            bones.line(bx - ux, by - uy, bx + ux, by + uy, 0.6)
            for e in (-1, 1):
                bones.dot(bx + e * ux - uy * 0.5, by + e * uy + ux * 0.5, 0.6)
                bones.dot(bx + e * ux + uy * 0.5, by + e * uy - ux * 0.5, 0.6)
        # the two Sirens on the meadow, Draper's figures, each turned to face the ship:
        # the song leans them and swings their hair, and their mouths open with it
        figs = st["figs"]
        sh = figs["sh"]
        sc = sh / 200.0
        if an.beat > 0.45:
            st["phase"] += 0.6
        st["phase"] += dt * (1.5 + st["song"] * 3)
        sway = math.sin(st["phase"]) * min(1.0, 0.25 + st["song"] * 1.2)
        st["hair"] += (sway - st["hair"]) * 0.15
        bi = max(0, min(2, int((sway + 1) * 1.5)))
        hi = max(0, min(4, int((st["hair"] + 1) * 2.5)))
        dark, lyre, strings = Canvas(h, w), Canvas(h, w), Canvas(h, w)
        lw = max(2, int(sh / 30))
        mouths = []
        panels = []                   # she who reaches paints first, the singer in front
        for name in ("reclining", "standing"):
            f = figs[name]
            F = 1 if cx * 2 > f["fx"] else 0
            fs = -1.0 if F else 1.0
            panels += [(f["tail"][F][bi], WAVE_FG, an.treble > 0.35),
                       (f["skin"][F][bi], RADIAL_FG, True), (f["hair"][F][hi], RADIAL_FG, False)]
            mu, mv = f["mouth"]
            mx, my = f["fx"] + fs * (mu + (bi - 1) * 0.06 * -mv) * sc, f["fy"] + mv * sc
            mo = 0.004 + min(1.0, st["song"] * 1.6) * 0.016 if st["quiet"] < 1 else 0.003
            dark.ellipse(mx, my, 0.014 * sh, mo * sh, 0.05)
            mouths.append((mx, my))
            eu, ev = self.SIREN_EYE[name]
            dark.ellipse(f["fx"] + fs * (eu + (bi - 1) * 0.06 * -ev) * sc, f["fy"] + ev * sc,
                         0.012 * sh, 0.012 * sh, 0.05)
            if name == "reclining":   # the lyre stands on the meadow at her side, strung with the treble
                lx, ly = f["fx"] + fs * -72 * sc, f["fy"]
                b0, b1 = (lx - 9 * sc, ly), (lx + 9 * sc, ly)
                lyre.line(*b0, *b1, 0.8, width=lw)
                lyre.line(*b0, lx - 13 * sc, ly - 17 * sc, 0.8, width=lw)
                lyre.line(lx - 13 * sc, ly - 17 * sc, lx - 9 * sc, ly - 34 * sc, 0.8, width=lw)
                lyre.line(*b1, lx + 13 * sc, ly - 17 * sc, 0.8, width=lw)
                lyre.line(lx + 13 * sc, ly - 17 * sc, lx + 9 * sc, ly - 34 * sc, 0.8, width=lw)
                lyre.line(lx - 9 * sc, ly - 28 * sc, lx + 9 * sc, ly - 28 * sc, 0.8, width=lw)
                for j in range(4):
                    q = (j + 1) / 5
                    lvl = float(an.level[BANDS * 2 // 3 + j * (BANDS // 12)])
                    wob = math.sin(t * 40 + j) * lvl * 1.5
                    x0 = b0[0] + (b1[0] - b0[0]) * q
                    strings.line(x0, ly, x0 + wob, ly - 28 * sc, 0.4 + lvl * 0.6)
        # paint the island, then the Sirens in front of it
        rock.paint(self, bold=False, base=RADIAL_FG)
        grass.paint(self, bold=False, base=RAIN_FG)
        flowers.paint(self, bold=an.treble > 0.35, base=SPARK_FG)
        bones.paint(self, bold=False, base=MOON_FG)
        for cv, _base, _bold in panels:
            for (cy, cx_), _ in cv.cells.items():
                self.put(cy, cx_, " ")
        for cv, base, bold in panels:
            cv.paint(self, bold=bold, base=base)
        dark.paint(self, bold=False, base=RADIAL_FG)
        lyre.paint(self, bold=True, base=RADIAL_FG)
        strings.paint(self, bold=an.treble > 0.35, base=STAR_FG)
        # the ship rows west past them; the crew have wax in their ears, so only Odysseus hears
        loose = st["loose"]
        if loose is None:
            st["x"] -= 0.05 + an.rms * 0.4
            if pull > 0.75 and st["ropes"] > 0:                     # held long enough, the song works the ropes loose
                st["fray"] += dt
                if st["fray"] > 2.5:
                    st["fray"] = 0.0
                    st["ropes"] -= 1
                    st["text"] = (self.SIRENS_SAYS["fray"], t + 2)
                    if st["ropes"] == 0:
                        st["loose"] = loose = t
                        st["swim"] = float(int(st["x"]) + 19)
                        st["text"] = (self.SIRENS_SAYS["loose"], t + 3)
            else:
                st["fray"] = max(0.0, st["fray"] - dt)
            if 0 < st["ropes"] < 3 and an.beat > 0.5 and t > st["cool"]:
                st["ropes"] += 1
                st["fray"] = 0.0
                st["cool"] = t + 2
                st["text"] = (self.SIRENS_SAYS["bind"], t + 3)
        mast = int(st["x"]) + 19
        py = int(surf[min(max(cx, 0), w - 2)]) + fore - 9
        oar = int(self.frame / max(2, 8 - int(an.rms * 12))) % 3
        rows_ = self.ship_rows(6, oar if loose is None else 1, an.mid > 0.25 and prox < 0.5)
        if loose is None:                                           # Odysseus, upright in the step of the mast
            c = self.COILS[st["ropes"]]
            strain = pull > 0.5 and (self.frame // 3) % 2
            look = "Ò" if ix < mast else "Ó"
            rows_[7] = " " * 18 + c + (look if strain else "O") + c
        self.sprite_at(h, w, rows_, int(st["x"]), py,
                       lambda ch: (self.fg(0.95, True, base=STAR_FG) if ch in "()|" else
                                   self.fg(1.0, True, base=RADIAL_FG) if ch in "OÒÓ" else
                                   self.fg(0.9, True, base=MOON_FG) if ch in self.COILS else
                                   self.fg(0.98, True, base=WAVE_FG) if ch == "o" else
                                   self.fg(0.55, False, base=RADIAL_FG)), surf=surf + fore)
        # loose: over the side and swimming for the meadow, until the two haul him back on a line
        if loose is not None:
            k = t - loose
            if k < 2.5:
                st["swim"] += max(-0.5, min(0.5, ix - st["swim"]))
            else:
                st["swim"] += (mast - st["swim"]) * 0.12
                for xx in range(int(st["swim"]) + 3, mast, 2):
                    if 0 <= xx < w - 1:
                        self.put(int(surf[min(xx, w - 2)]) + fore - 1, xx, "·", self.fg(0.9, False, base=MOON_FG))
            sx = int(st["swim"])
            yy = int(surf[min(max(sx, 0), w - 2)]) + fore
            self.put(yy, max(0, sx), "\\O/" if (self.frame // 4) % 2 else "_O_", self.fg(1.0, True, base=RADIAL_FG))
            if k > 4:
                st.update({"loose": None, "ropes": 3, "fray": 0.0, "pull": 0.4, "cool": t + 2,
                           "text": (self.SIRENS_SAYS["haul"], t + 3)})
        # the song itself: notes from their mouths, drifting out to the man at the mast
        if st["quiet"] < 1 and len(st["notes"]) < 30 and self.rng.random() < st["song"] * (0.3 + prox):
            mx, my = mouths[int(self.rng.integers(2))]
            st["notes"].append([mx / 2, my / 4, self.rng.random() * 6.3, 1.0, "♪♫"[int(self.rng.integers(2))]])
        notes = []
        for nt in st["notes"]:
            gx, gy = mast - nt[0], (py + 7) - nt[1]
            d = math.hypot(gx, gy) or 1.0
            nt[0] += gx / d * 0.7
            nt[1] += gy / d * 0.35 + math.sin(t * 3 + nt[2]) * 0.15
            nt[3] -= 0.012
            if nt[3] > 0 and d > 1.5 and 0 <= nt[1] < h - 1 and 0 <= nt[0] < w - 1:
                self.put(int(nt[1]), int(nt[0]), nt[4], self.fg(0.5 + nt[3] * 0.5, nt[3] > 0.5, base=SPIRAL_FG))
                notes.append(nt)
        st["notes"] = notes
        if loose is None and pull > 0.6 and (int(t * 4) % 4) < 3:    # he begs them, over the notes
            self.put(max(0, py - 1), max(0, mast - 4), "LOOSE ME!", self.fg(0.9, True, base=STAR_FG))
        # past them at last; round again from the east
        if st["x"] <= 1 and loose is None:
            st["passed"] += 1
            st.update({"x": float(w - ship_w - 2), "ropes": 3, "fray": 0.0, "pull": 0.0, "notes": [],
                       "text": (self.SIRENS_SAYS["past"], t + 4)})
        if st["quiet"] > 3 and prox > 0.4 and st["text"] is None:
            st["text"] = (self.SIRENS_SAYS["silence"], t + 5)
        # words: what happens on row 1, the song on row 2 while it is working on him
        if st["text"] and t < st["text"][1]:
            msg = st["text"][0]
            self.put(1, max(0, (w - len(msg)) // 2), msg[:w - 1], self.fg(1.0, True, base=RADIAL_FG))
        elif st["text"] and t >= st["text"][1]:
            st["text"] = None
        if pull > 0.25 and st["quiet"] < 1:
            line = self.SIRENS_SING[int(t / 4) % len(self.SIRENS_SING)]
            self.put(2, max(0, (w - len(line)) // 2), line[:w - 1], self.fg(0.6 + pull * 0.4, pull > 0.6, base=SPIRAL_FG))
        self.put(h - 2, 1, f"ropes {'●' * st['ropes']}{'○' * (3 - st['ropes'])}  ·  the song {int(pull * 100)}%  ·  "
                           f"wax in their ears  ·  past the Sirens {st['passed']}", self.fg(0.5, False, base=WAVE_FG))

    # ---- scylla (the strait: six heads on one side, the whirlpool on the other)
    ROCK_GRAIN = [0xFF, 0xF7, 0xDF, 0xFE, 0xBF, 0xFB, 0xEF, 0x7F, 0xFD, 0xF6, 0xDB, 0xBE]
    SCYLLA_SAYS = {"take": "SCYLLA TAKES ONE", "drink": "CHARYBDIS DRINKS THE SEA", "spit": "...AND SPITS IT BACK",
                   "through": "THROUGH THE STRAIT", "alone": "THE MAST AND THE KEEL, AND THE FIG TREE"}

    def draw_scylla(self, h, w):
        an = self.an
        t = self.t
        st = self.state("scylla", h, w, lambda: {
            "x": float(w - 44), "n": 6, "raft": False, "heads": [{"reach": 0.0, "target": None, "t0": 0.0, "sway": self.rng.random() * 6.28}
                                                                for _ in range(6)],
            "taken": 0, "cool": t + 4, "suck": 0.0, "swallowed": None, "grace": 0.0, "spin": 0.0, "text": None, "shake": 0, "spray": [],
            "stars": np.column_stack([self.rng.random(50) * (w - 1), self.rng.random(50) * max(1, h // 3),
                                      self.rng.random(50)])})
        hz = int(h * 0.36)
        x = np.arange(w - 1)
        amp = 0.5 + an.bass * (h * 0.08) + an.beat * 1.2
        surf = (hz + amp * np.sin(x * 0.16 - t * 1.6) + amp * 0.4 * np.sin(x * 0.37 + t * 2.4)
                + 0.4 * np.sin(x * 0.06 + t * 0.5))
        # Charybdis: the whirlpool, right of centre, a dip in the surface that deepens with the bass
        wx = int(w * 0.68)
        pull = 0.25 + an.bass * 0.75                                   # 0..1: how hard she drinks
        rad = 4 + pull * min(14, w * 0.12)
        surf = surf + pull * 3.0 * np.exp(-((x - wx) / max(3.0, rad)) ** 2)
        if an.beat > 0.35:
            st["shake"] = max(st["shake"], 2)
        dx = dy = 0
        if st["shake"] > 0:
            st["shake"] -= 1
            dx, dy = int(self.rng.integers(-1, 2)), int(self.rng.integers(-1, 2))
        # sky and sea
        for sx, sy, ph in st["stars"]:
            band = int(sx / max(1, w - 1) * (BANDS // 2)) + BANDS // 2
            tw = 0.2 + 0.8 * abs(math.sin(t * 1.5 + ph * 6.28)) * (0.3 + an.level[min(BANDS - 1, band)])
            if sy + dy < surf[min(int(sx), w - 2)] - 1 and tw > 0.45 and sx > w * 0.26:
                self.put(int(sy) + dy, int(sx) + dx, "✦" if tw > 0.85 else "·", self.fg(tw, tw > 0.85, base=STAR_FG))
        self.sea_moon(h, w, hz)
        rows = np.arange(h - 1)[:, None]
        depth = (rows - surf[None, :]) / max(1.0, (h - 1) - hz)
        under = rows >= surf[None, :]
        self.field(np.clip(0.5 - depth * 0.9 + an.bass * 0.1, 0.0, 0.999), mask=under, base=WATER_BG)
        for xx in range(0, w - 1):
            yy = int(surf[xx])
            if 0 <= yy < h - 1 and surf[xx] <= surf[max(0, xx - 1)] and surf[xx] <= surf[min(w - 2, xx + 1)]:
                self.put(yy + dy, xx + dx, "≈" if an.treble > 0.35 else "~", self.fg(0.9, an.treble > 0.35, base=WAVE_FG))
        # the whirlpool: rings of water turning under the dip, faster and wider the harder she drinks
        wy = int(surf[min(wx, w - 2)])
        spin = t * (1.5 + pull * 6)
        for k in range(1, int(rad / 2) + 2):
            rr = k * 2.0
            for a in np.linspace(0, 2 * math.pi, int(rr * 4) + 8, endpoint=False):
                if (a + spin * (1 + k * 0.15)) % (math.pi / 2) < math.pi / 3:
                    px, py = wx + math.cos(a) * rr * 1.0 + dx, wy + 1 + math.sin(a) * rr * 0.35 + k * 0.5 + dy
                    if 0 <= px < w - 1 and 0 <= py < h - 1 and py >= surf[min(max(int(px), 0), w - 2)]:
                        self.put(int(py), int(px), "≈" if k % 2 else "~", self.fg(0.35 + pull * 0.5 - k * 0.05, k < 3, base=WAVE_FG))
        self.put(wy + 1 + dy, wx + dx, "◎", self.fg(0.99, True, base=WAVE_FG))
        # Scylla's rock: the cliff on the left, from the sky down into the sea, her cave in it
        cw = int(w * 0.24)
        cliff = Canvas(h, w)
        edge = [(cw * 2 + int(math.sin(k * 0.9) * 4), k * 4) for k in range(0, int(surf[:cw].max()) + 2)]
        cliff.poly([(0, 0)] + edge + [(0, edge[-1][1] + 4)], 0.45)
        for (ry, rx), cell in cliff.cells.items():                     # rock, not a slab: a fixed grain in the dots
            cell[0] &= self.ROCK_GRAIN[(ry * 3 + rx * 5) % len(self.ROCK_GRAIN)]
            cell[1] = 0.3 + ((ry * 7 + rx * 3) % 5) * 0.06
        cliff.paint(self, bold=False, base=RADIAL_FG)
        for k in range(0, min(h - 2, int(surf[:cw].max()) + 1)):
            self.put(k, max(0, cw - 6 + int(math.sin(k * 0.9))), "▐", self.fg(0.25, False, base=RADIAL_FG))
        cave_y = max(2, int(h * 0.12))
        self.put(cave_y, max(0, cw - 12), "▄▄▟████▙▄▄", self.fg(0.05, False, base=RADIAL_FG))
        self.put(cave_y + 1, max(0, cw - 12), "▀▀▜████▛▀▀", self.fg(0.05, False, base=RADIAL_FG))
        # the ship, rowing west through the strait; Charybdis slows and spins it when the bass is high
        ship_w = 42
        cx = int(st["x"]) + (4 if st["raft"] else ship_w // 2)
        near = abs(cx - wx) < rad * 2.2
        if st["swallowed"] is not None:
            if t > st["swallowed"] + 3:                                 # spat back, upstream of the maw
                st["swallowed"] = None
                st["x"] = min(float(w - ship_w - 2), st["x"] + 20)   # spat back east, and safe for a while
                st["grace"] = t + 8
                st["text"] = (self.SCYLLA_SAYS["spit"], t + 3)
                st["shake"] = 6
                st["spray"] = [[wx + self.rng.random() * 24 - 12, surf[min(wx, w - 2)] - 4 - self.rng.random() * 8, 1.0]
                               for _ in range(30)]
        else:
            speed = (0.05 + an.rms * 0.4) * (0.5 if st["raft"] else 1.0)
            if near:
                st["suck"] = min(2.5, st["suck"] + pull * (1 / FPS) * 1.0)
                speed *= max(0.1, 1 - pull * 1.1)
                st["spin"] += pull * 0.4
                if pull > 0.72 and st["suck"] > 2.0 and t > st["grace"]:   # only a big, sustained bass drinks the ship
                    st["swallowed"] = t
                    st["suck"] = 0.0
                    st["text"] = (self.SCYLLA_SAYS["drink"], t + 3)
                    st["spray"] = [[wx + self.rng.random() * 16 - 8, surf[min(wx, w - 2)] - 2 - self.rng.random() * 6, 1.0]
                                   for _ in range(24)]
                    if st["n"] > 0:
                        st["n"] -= 1
                        if st["n"] == 0:
                            st["raft"] = True
                            st["text"] = (self.SCYLLA_SAYS["alone"], t + 4)
            else:
                st["suck"] = max(0.0, st["suck"] - 1 / FPS)
            st["x"] -= speed
        # the heads: six necks out of the cave, swaying; in reach of the ship a big beat sends one down
        heads = st["heads"]
        anchor = (max(0, cw - 8) * 2, cave_y * 4 + 4)
        in_reach = st["swallowed"] is None and cw - 4 < cx < w * 0.55
        if in_reach and an.beat > 0.5 and t > st["cool"]:
            idle = [hd for hd in heads if hd["target"] is None]
            if idle:
                hd = idle[int(self.rng.integers(len(idle)))]
                hd["target"], hd["t0"] = (cx, int(surf[min(cx, w - 2)]) - (2 if st["raft"] else 5)), t
                st["cool"] = t + 3 + self.rng.random() * 3
        necks = Canvas(h, w)
        jaws = []
        cv_gw, cv_gh = max(2, (w - 1) * 2), max(4, (h - 1) * 4)
        for i, hd in enumerate(heads):
            base_a = 0.05 + i * 0.17                                     # a fan of resting angles below the horizontal, in radians
            L = min(cv_gw * 0.2, cv_gh * 0.35) * (0.75 + 0.05 * i) * (0.8 + an.mid * 0.4)   # neck length in dots
            sway = math.sin(t * 1.3 + hd["sway"]) * 0.12 + an.treble * 0.1 * math.sin(t * 4 + i)
            rest = (anchor[0] + math.cos(base_a + sway) * L, anchor[1] + math.sin(base_a + sway) * L * 0.6)
            k = 0.0
            if hd["target"] is not None:
                k = (t - hd["t0"]) / 0.9
                if k >= 1:                                            # back in the cave
                    hd["target"], hd["bit"], k = None, False, 0.0
                elif k >= 0.45 and not hd.get("bit"):                 # the jaws reach the deck
                    hd["bit"] = True
                    if st["n"] > 0 and not st["raft"]:
                        st["n"] -= 1
                        st["taken"] += 1
                        st["text"] = (self.SCYLLA_SAYS["take"], t + 2)
                        st["shake"] = 4
                        if st["n"] == 0:
                            st["raft"] = True
                            st["text"] = (self.SCYLLA_SAYS["alone"], t + 4)
            if hd["target"] is not None and k > 0:
                reach = math.sin(min(1.0, k * 2) * math.pi / 2) if k < 0.5 else math.cos((k - 0.5) * math.pi)
                tx, ty = hd["target"][0] * 2, hd["target"][1] * 4
                end = (rest[0] + (tx - rest[0]) * reach, rest[1] + (ty - rest[1]) * reach)
            else:
                end = rest
            # a bowed neck: quadratic curve through a control point above the chord
            ctrl = ((anchor[0] + end[0]) / 2 + 10, min(anchor[1], end[1]) - 12)
            prev = anchor
            for s in np.linspace(0, 1, 14)[1:]:
                px = (1 - s) ** 2 * anchor[0] + 2 * (1 - s) * s * ctrl[0] + s ** 2 * end[0]
                py = (1 - s) ** 2 * anchor[1] + 2 * (1 - s) * s * ctrl[1] + s ** 2 * end[1]
                necks.line(prev[0], prev[1], px, py, 0.5 + (0.45 if hd["target"] is not None else 0.0), width=2 * self.stroke(h, w))
                prev = (px, py)
            jaws.append((int(end[1] / 4), int(end[0] / 2), hd["target"] is not None))
        necks.paint(self, bold=an.beat > 0.3, base=RAIN_FG)
        for jy, jx, biting in jaws:
            if 0 <= jy < h - 1 and 0 <= jx < w - 2:
                self.put(jy, jx, "◖<" if biting else "◖‹", self.fg(0.95 if biting else 0.7, biting, base=RAIN_FG))
        # the ship, or the raft, on the swell; swallowed, it is under the whirlpool
        if st["swallowed"] is None:
            if st["raft"]:
                py = int(surf[min(max(cx, 0), w - 2)]) - 2
                self.sprite_at(h, w, self.RAFT, int(st["x"]) + dx, py + dy,
                               lambda ch: self.fg(0.95, True, base=WAVE_FG) if ch in "o/|\\" else self.fg(0.6, False, base=RADIAL_FG),
                               surf=surf)
            else:
                oar = (int(st["spin"]) if near and pull > 0.4 else int(self.frame / max(2, 8 - int(an.rms * 12)))) % 3
                rows_ = self.ship_rows(st["n"], oar, an.mid > 0.25)
                py = int(surf[min(max(cx, 0), w - 2)]) - 9
                self.sprite_at(h, w, rows_, int(st["x"]) + dx, py + dy,
                               lambda ch: (self.fg(0.95, True, base=STAR_FG) if ch in "()|" else
                                           self.fg(0.98, True, base=WAVE_FG) if ch == "o" else
                                           self.fg(0.55, False, base=RADIAL_FG)), surf=surf)
        else:
            k = (t - st["swallowed"]) / 3
            gy = wy + 3 + int(k * 6)
            if 0 <= gy < h - 1:
                self.put(gy, max(0, wx - 4 + dx), "~\\___/~", self.fg(0.4, False, base=RADIAL_FG))
        spray = []
        for sp in st["spray"]:
            sp[1] -= 0.4
            sp[2] -= 0.05
            if sp[2] > 0 and 0 <= sp[1] < h - 1 and 0 <= sp[0] < w - 1:
                self.put(int(sp[1]) + dy, int(sp[0]) + dx, "*" if sp[2] > 0.5 else "·", self.fg(0.9, True, base=WAVE_FG))
                spray.append(sp)
        st["spray"] = spray
        # through the strait: past the rock, it starts again from the east, six at the oars
        if st["x"] <= 1:
            st["text"] = (self.SCYLLA_SAYS["through"] + (f", {st['n']} LEFT" if st["n"] else ", ALONE"), t + 4)
            st.update({"x": float(w - ship_w - 2), "n": 6, "raft": False, "cool": t + 6, "suck": 0.0, "swallowed": None})
        if st["text"] and t < st["text"][1]:
            msg = st["text"][0]
            self.put(1, max(0, (w - len(msg)) // 2) + dx, msg[:w - 1], self.fg(1.0, True, base=RADIAL_FG))
        elif st["text"] and t >= st["text"][1]:
            st["text"] = None
        self.put(h - 2, 1, f"companions {st['n']}  ·  Scylla has taken {st['taken']}  ·  Charybdis drinks {int(pull * 100)}%",
                 self.fg(0.5, False, base=WAVE_FG))

    # ---- sleestak (the Lost City at night)
    SLEESTAK = [  # the walk, four phases, facing right; O are the eyes; the arms are out in front and swing as it goes
        ["  .-==-. ", " ( O  O )", "  \\ ‾‾ / ", "  _||‾‾> ", "   ||    ", "  / \\    ", " ^   ^   "],
        ["  .-==-. ", " ( O  O )", "  \\ ‾‾ / ", "  _||--> ", "   ||    ", "   ||    ", "   ^^    "],
        ["  .-==-. ", " ( O  O )", "  \\ ‾‾ / ", "  _||__> ", "   ||    ", "  / \\    ", " ^   ^   "],
        ["  .-==-. ", " ( O  O )", "  \\ ‾‾ / ", "  _||--> ", "   ||    ", "   ||    ", "   ^^    "],
    ]
    SLEESTAK_UP = ["  .-==-./", " ( O  O )", "  \\ ‾‾ /|", "  _||  | ", "   ||    ", "  / \\    ", " ^   ^   "]  # an arm up: torch in its face, or a hiss
    WILL = [[" o ", "/|\\", " | ", "/ \\"], [" o ", "/|\\", " | ", " | "]]       # the torch bearer, facing right
    HOLLY = [["=o=", "/|\\", "/ \\"], ["=o=", "/|\\", " | "]]                   # pigtails, behind him
    SLEESTAK_SAYS = ["the Sleestak are cold-blooded; in the cold they sleep", "ssssss", "the Marshalls are in the Lost City",
                     "Enik would not approve", "do not let the torch go out"]
    MARSHALL_SAYS = ["HOLLY, STAY BEHIND ME", "Will!", "keep the torch up", "they're slow, keep moving", "Dad!", "the pylon, Will, get to the pylon"]

    def draw_sleestak(self, h, w):
        an = self.an
        t = self.t
        floor = h - 3
        st = self.state("sleestak", h, w, lambda: {
            "quiet": 0.0, "warm": 0.0, "sleestak": [], "bolts": [], "say": None, "say_until": 0.0, "beat_prev": 0.0,
            "hx": w * 0.5 + 3, "hdir": 1, "hnext": 0.0, "charge_until": 0.0, "hstep": 0, "shout": None, "shout_until": 0.0, "shout_next": 0.0,
            "stars": np.column_stack([self.rng.random(40) * (w - 1), self.rng.random(40) * max(1, h // 2), self.rng.random(40)])})
        dt = 1 / FPS
        st["quiet"] = st["quiet"] + dt if an.rms < 0.05 else 0.0
        quiet = st["quiet"] > 4
        onset = an.beat > 0.4 >= st["beat_prev"]                    # the first frame of a beat
        st["beat_prev"] = an.beat
        # the warmth of the music: cold-blooded, they only move when it is warm
        st["warm"] = max(0.0, min(1.0, st["warm"] + (an.rms * 5.0 + an.beat * 0.5 - 0.25) * dt * 2))   # anything over the quiet line warms them
        warm = st["warm"]
        # the sky: a few stars over the ruins, twinkling with the treble
        for sx, sy, ph in st["stars"]:
            tw = 0.2 + 0.8 * abs(math.sin(t * 1.2 + ph * 6.28)) * (0.3 + an.treble)
            if tw > 0.5 and sy < floor - 12:
                self.put(int(sy), int(sx), "·" if tw < 0.85 else "✦", self.fg(tw, False, base=STAR_FG))
        cols_x = [int(w * f) for f in (0.08, 0.2, 0.8, 0.92)]          # the Lost City's columns; drawn last, everyone passes behind them
        # the torch is in Will's hand, held out toward whichever side is pressing; the flame is the bass, and
        # its light is all that keeps them back
        hx, hdir = st["hx"], st["hdir"]
        tx = int(hx) + (3 if hdir > 0 else -1)
        flame_h = 2 + int(an.bass * 7 + an.beat * 3)
        light = 8 + flame_h * 3
        # the floor: a pool of torch light, dark beyond it
        pool = 0.15 + 0.6 * np.clip(1 - np.abs(np.arange(w - 1) - tx) / light, 0, 1) ** 1.5
        q = (pool * 12).astype(int)
        x0 = 0
        for x1 in range(1, w):
            if x1 == w - 1 or q[x1] != q[x0]:
                self.put(floor, x0, "▔" * (x1 - x0), self.fg(pool[x0], False, base=RADIAL_FG))
                x0 = x1
        # the Sleestak: they come out of the dark on either side, eyes first, and chase the torch at their own pace,
        # each on its own step; cold-blooded, they only step while the music is warm, faster the warmer
        sl = st["sleestak"]
        want = min(2 + int(an.rms * 8), 3 + w // 60)
        if len(sl) < want and self.rng.random() < dt:                       # about one a second while short
            side = -1 if self.rng.random() < 0.5 else 1
            sl.append({"x": float(-2 if side > 0 else w - 8), "dir": side, "ph": 0, "up": 0, "flash": 0, "hiss": 0,
                       "next": t + self.rng.random() * 0.3, "gone": False})
        near = [None, None]                                                 # the closest on the left / right, from the light's edge
        keep = []
        for s_ in sl:
            edge = tx - light - 9 if s_["dir"] > 0 else tx + light          # the sprite is nine wide
            for o in sl:                                                    # the one behind waits for the one ahead
                if o is not s_ and o["dir"] == s_["dir"] and not o["gone"] and (o["x"] - s_["x"]) * s_["dir"] > 0:
                    edge = min(edge, o["x"] - 11) if s_["dir"] > 0 else max(edge, o["x"] + 11)
            inside = (s_["x"] - edge) * s_["dir"]                           # > 0: the light is on it
            if quiet and self.rng.random() < 0.002:                         # cold long enough, they go back into the dark
                s_["gone"] = True
            if s_["gone"]:
                s_["x"] -= s_["dir"] * 0.5
                if -10 <= s_["x"] <= w:
                    keep.append(s_)
                continue
            keep.append(s_)
            side = 0 if s_["dir"] > 0 else 1
            if near[side] is None or -inside < near[side]:
                near[side] = -inside
            if onset and s_["next"] > t + 0.08:                             # a beat lands the step early
                s_["next"] = t
            if t >= s_["next"] and warm > 0.2:                              # cold-blooded: no warmth, no step
                s_["next"] = t + 0.35 - 0.2 * warm
                if inside < -2:                                             # room ahead: a step toward the torch
                    s_["x"] += s_["dir"] * (1 + warm * 2)
                    s_["ph"] = (s_["ph"] + 1) % 4
                elif inside > 1:                                            # the light is in its face: back, arm up
                    s_["x"] -= s_["dir"] * 2
                    s_["ph"] = (s_["ph"] + 1) % 4
                    s_["up"] = 6
                elif self.rng.random() < 0.4:                               # at the edge: it shifts and reaches
                    s_["ph"] = 1 if s_["ph"] == 0 else 0
            if onset and an.beat > 0.45:
                s_["flash"] = 6
                if inside > -8 and self.rng.random() < 0.5:                 # the ones at the light hiss and reach
                    s_["up"] = 7
                    s_["hiss"] = 8
                if an.beat > 0.5 and -5 < inside < 2 and not st["bolts"] and self.rng.random() < 0.35:  # a crossbow bolt
                    st["bolts"].append({"x": s_["x"] + (8 if s_["dir"] > 0 else 0), "y": floor - 4.0, "vx": s_["dir"] * 1.3, "vy": -0.1})
            s_["flash"] = max(0, s_["flash"] - 1)
            s_["up"] = max(0, s_["up"] - 1)
            eyes = s_["flash"] > 0
            lit = max(0.0, 1 - max(0.0, -inside) / (w * 0.3))               # deep in the dark only the eyes show
            frame = self.SLEESTAK_UP if s_["up"] else self.SLEESTAK[s_["ph"]]
            if lit < 0.15:
                frame = ["".join(c if c == "O" else " " for c in row) for row in frame]
            self.sprite_at(h, w, frame, int(s_["x"]), floor - len(frame),
                           lambda ch, eyes=eyes, lit=lit: (self.fg(1.0, True, base=STAR_FG) if ch == "O" and eyes else
                                                           self.fg(0.55 + an.treble * 0.4, an.treble > 0.3, base=STAR_FG) if ch == "O" else
                                                           self.fg(0.2 + lit * 0.5 + warm * 0.2, warm > 0.5 and lit > 0.5, base=RAIN_FG)),
                           mirror=s_["dir"] < 0)
            if s_["hiss"] > 0:
                s_["hiss"] -= 1
                self.put(floor - len(frame) - 1, int(s_["x"]) + 2, self.HISS[(self.frame // 3) % len(self.HISS)], self.fg(0.95, True, base=RAIN_FG))
        st["sleestak"] = keep
        # the bolts: they never hit anything
        bolts = []
        for b in st["bolts"]:
            b["x"] += b["vx"]
            b["vy"] += 0.02
            b["y"] += b["vy"]
            if b["y"] >= floor - 1 or abs(b["x"] - tx) < 3 or not (0 <= b["x"] < w - 2):
                self.put(floor - 1, int(min(max(b["x"], 0), w - 2)), "✧", self.fg(0.9, True, base=RADIAL_FG))
                continue
            self.put(int(b["y"]), int(b["x"]), "─>" if b["vx"] > 0 else "<─", self.fg(0.6, False, base=RADIAL_FG))
            bolts.append(b)
        st["bolts"] = bolts
        # the Marshalls back away from whichever side is pressing, torch out, and the columns pen them in;
        # with nobody pressing they edge back toward the pylon
        lo, hi = cols_x[1] + 6, cols_x[2] - 8
        press_l = near[0] is not None and near[0] < 4
        press_r = near[1] is not None and near[1] < 4
        charging = t < st["charge_until"]                                  # cornered, they wave the torch and push through
        if charging:
            pass
        elif press_l and press_r:
            hdir = -1 if near[0] < near[1] else 1
        elif press_l or press_r:
            hdir = -1 if press_l else 1
        cornered = False
        if t >= st["hnext"] and not quiet:
            st["hnext"] = t + 0.18
            if charging:
                ahead = near[0 if hdir < 0 else 1]
                if (ahead is None or ahead > -4) and lo <= hx + hdir * 2 <= hi:   # up to the Sleestak, not through it
                    hx, st["hstep"] = hx + hdir * 2, st["hstep"] ^ 1
            elif press_l or press_r:
                nx = hx - hdir * 2
                if lo <= nx <= hi:
                    hx, st["hstep"] = nx, st["hstep"] ^ 1
                else:
                    cornered = True
                    st["charge_until"] = t + 2.0
            elif abs(hx - (w * 0.5 + 3)) > 2:
                hx, st["hstep"] = hx + (1 if hx < w * 0.5 + 3 else -1), st["hstep"] ^ 1
        st["hx"], st["hdir"] = hx, hdir
        if cornered and t > st["shout_next"]:
            st["shout"] = self.MARSHALL_SAYS[int(self.rng.integers(len(self.MARSHALL_SAYS)))]
            st["shout_until"], st["shout_next"] = t + 2.5, t + 6
        hx_ = int(hx)
        tx = hx_ + (3 if hdir > 0 else -1)                                 # the torch goes with the turn
        for k in range(flame_h):
            fl = "▲" if k == flame_h - 1 else ("▓" if k > flame_h // 2 else "█")
            self.put(floor - 3 - k, tx + int(math.sin(t * 9 + k) * (1 if k > 1 else 0)), fl,
                     self.fg(0.35 + k / max(1, flame_h) * 0.6, True, base=RADIAL_FG))
        self.put(floor - 2, tx, "|", self.fg(0.5, False, base=RADIAL_FG))
        self.sprite_at(h, w, self.WILL[st["hstep"]], hx_, floor - 4, lambda ch: self.fg(0.75, False, base=RADIAL_FG), mirror=hdir < 0)
        self.sprite_at(h, w, self.HOLLY[st["hstep"]], hx_ - hdir * 4, floor - 3, lambda ch: self.fg(0.65, False, base=RADIAL_FG), mirror=hdir < 0)
        if st["shout"] and t < st["shout_until"]:
            self.put(floor - 9, max(0, hx_ + 1 - len(st["shout"]) // 2), st["shout"], self.fg(0.9, True, base=RADIAL_FG))
        # the Lost City in front of them all: columns, dim, and the pylon off to one side, its crystals lit by the bass
        for cxx in cols_x:
            top = max(1, floor - 10 - int(an.mid * 3))
            self.put(top, cxx - 1, "╔═╗", self.fg(0.25, False, base=RADIAL_FG))
            for yy in range(top + 1, floor):
                self.put(yy, cxx, "║", self.fg(0.18 + 0.1 * (yy % 2), False, base=RADIAL_FG))
        px_ = int(w * 0.14)                                                # in the dark, between the outer columns
        for k in range(6):
            yy = floor - 1 - k
            lit = an.level[min(BANDS - 1, k * 3)] > 0.35
            self.put(yy, px_, "▐" + ("◆" if lit else "◇") + "▌", self.fg(0.9, lit, base=SPARK_FG) if lit else self.fg(0.2, False, base=RADIAL_FG))
        self.put(floor - 7, px_, "▟█▙", self.fg(0.3, False, base=RADIAL_FG))
        if quiet and t > st["say_until"]:
            st["say"] = self.SLEESTAK_SAYS[int(self.rng.integers(len(self.SLEESTAK_SAYS)))] if self.rng.random() < 0.6 else None
            st["say_until"] = t + 6
        if quiet and st["say"]:
            self.put(h - 2, 1, st["say"], self.fg(0.6, False, base=RAIN_FG))
        else:
            self.put(h - 2, 1, f"warmth {int(warm * 100)}%  ·  {len(keep)} Sleestak  ·  torch {flame_h}", self.fg(0.4, False, base=RAIN_FG))

    # ---- grumpy (the Land of the Lost by day: the tyrannosaur, and the cave too small for him)
    CHAKA = [[" @ ", "/#\\", "/ \\"], [" @ ", "\\#/", " | "]]                    # the Pakuni, furry and small
    GRUMPY_SAYS = {"roar": "ROAAARR", "run": "RUN!", "chaka": "GRUMPY!", "cave": "HE CAN'T GET IN!",
                   "leave": "he's going", "sleep": "Grumpy is asleep. Quiet, Holly", "out": "it's safe"}

    def draw_grumpy(self, h, w):
        an = self.an
        t = self.t
        dt = 1 / FPS
        floor = h - 3
        gw, gh = max(2, (w - 1) * 2), max(4, (h - 1) * 4)
        fy = floor * 4                                              # the ground, in dots
        G = min(fy * 0.42, gw * 0.16)                               # his hip height: a big animal
        cave_x = int(w * 0.86)                                      # the mouth of the Marshalls' cave, in cells
        st = self.state("grumpy", h, w, lambda: {
            "x": -G * 1.2, "feet": [-G * 1.4, -G * 0.95], "swing": 0, "from": 0.0, "f": 1.0, "mode": "hunt", "since": t, "step": None, "k": 0, "last_beat": -9.0,
            "jaw": 0.0, "roar": None, "cool": t + 3, "roars": 0, "steps": 0, "shake": 0, "dust": [],
            "family": float(w * 0.52), "hid": False, "say": None, "quiet": 0.0, "back": t,
            "fronds": [(self.rng.random(), self.rng.random()) for _ in range(9)],
            "trees": [(self.rng.random() * 0.75, 0.55 + self.rng.random() * 0.35) for _ in range(6)]})
        st["quiet"] = st["quiet"] + dt if an.rms < 0.05 else 0.0
        quiet = st["quiet"] > 3
        mode = st["mode"]
        # ---- his walk: a step on each beat, or a slower one if the beat goes missing; he lands on the floor hard
        stride = 0.35 * G
        if mode in ("hunt", "leave") and st["step"] is None and not quiet:
            if (an.beat > 0.45 and t - st["last_beat"] > 0.25) or (an.rms > 0.05 and t - st["last_beat"] > 1.2):
                st["step"], st["last_beat"] = t, t
                st["swing"] = st["k"] % 2
                st["from"] = st["feet"][st["swing"]]
        k = 0.0
        lift = 0.0
        if st["step"] is not None:                                  # the hind foot swings past the planted one
            k = min(1.0, (t - st["step"]) / 0.35)
            st["x"] += st["f"] * stride * (1 / 0.35) * dt
            goal = st["x"] + st["f"] * 0.3 * G
            st["feet"][st["swing"]] = st["from"] + (goal - st["from"]) * k
            lift = math.sin(k * math.pi) * 0.18 * G
            if k >= 1.0:                                            # the foot comes down
                st["step"] = None
                st["k"] += 1
                st["steps"] += 1
                st["shake"] = 2 + int(min(1.0, an.bass) * 3)
                foot = st["feet"][st["swing"]]
                st["dust"] += [[foot + (self.rng.random() - 0.5) * 12, fy - self.rng.random() * 3, (self.rng.random() - 0.5) * 1.5, 1.0]
                               for _ in range(10)]
        phase = (st["k"] + k) * math.pi                             # 0..π a step, alternating feet
        # a big beat and he roars
        if st["roar"] is None and an.beat > 0.6 and t > st["cool"] and not quiet and mode != "asleep":
            st["roar"], st["cool"] = t, t + 3 + self.rng.random() * 2
            st["roars"] += 1
            st["say"] = (self.GRUMPY_SAYS["chaka"] if not st["hid"] else self.GRUMPY_SAYS["roar"], t + 1.5, "chaka" if not st["hid"] else "grumpy")
        open_ = 0.0
        if st["roar"] is not None:
            r = (t - st["roar"]) / 1.2
            open_ = math.sin(min(1.0, r) * math.pi) * 0.75
            if r >= 1:
                st["roar"] = None
        if mode == "poke":                                          # snapping at the cave on the beat
            open_ = max(open_, 0.15 + min(1.0, an.beat) * 0.5)
        st["jaw"] += (open_ - st["jaw"]) * 0.4
        # ---- what he and the Marshalls are doing
        snout = st["x"] + st["f"] * 1.15 * G                        # in dots
        if mode == "hunt":
            if not st["hid"] and snout / 2 > st["family"] - 34:      # too close: they run for the cave
                st["family"] = min(float(cave_x), st["family"] + 0.5 + an.rms)
                if st["say"] is None:
                    st["say"] = (self.GRUMPY_SAYS["run"], t + 1.5, "will")
                if st["family"] >= cave_x:
                    st["hid"] = True
            if snout / 2 >= cave_x - 3:
                mode, st["since"] = "poke", t
                st["x"] = (cave_x - 3) * 2 - 1.15 * G
                st["step"] = None
                st["say"] = (self.GRUMPY_SAYS["cave"], t + 2.5, "holly")
        elif mode == "poke" and t - st["since"] > 5:
            mode, st["since"], st["f"] = "leave", t, -1.0
            st["say"] = (self.GRUMPY_SAYS["leave"], t + 2, "will")
        elif mode == "leave" and st["x"] < -G * 1.6:
            mode, st["since"], st["back"] = "away", t, t + 5 + self.rng.random() * 5
        elif mode == "away":
            if st["hid"] and t - st["since"] > 2:
                st["hid"] = False
                st["say"] = (self.GRUMPY_SAYS["out"], t + 2, "will")
            if not st["hid"]:
                st["family"] += (w * 0.52 - st["family"]) * 0.03
            if t > st["back"] and not quiet:
                mode, st["since"], st["f"], st["x"] = "hunt", t, 1.0, -G * 1.2
                st["feet"] = [-G * 1.4, -G * 0.95]
        if quiet and mode in ("hunt", "poke", "leave") and 0 < st["x"] < gw:
            mode, st["since"] = "asleep", t
            st["say"] = (self.GRUMPY_SAYS["sleep"], t + 4, "will")
        elif mode == "asleep" and not quiet:
            mode, st["since"] = "hunt", t
            st["f"] = 1.0
        st["mode"] = mode
        dx = 0
        if st["shake"] > 0:
            st["shake"] -= 1
            dx = int(self.rng.integers(-1, 2))
        # ---- the jungle behind: tree ferns and cycads, dark
        back = Canvas(h, w)
        for tu, tv in st["trees"]:
            tx, top = tu * gw, fy - tv * fy
            back.line(tx, fy, tx + 2, top, 0.12, width=3)
            for j in range(7):
                a = -math.pi / 2 + (j - 3) * 0.45 + math.sin(t * 0.7 + tu * 9) * 0.05
                L = 0.12 * fy
                back.line(tx + 2, top, tx + 2 + math.cos(a) * L * 1.4, top + math.sin(a) * L * 0.5 + L * 0.35 * abs(j - 3) / 3, 0.18)
        back.paint(self, bold=False, base=RAIN_FG)
        # ---- the cliff and the cave on the right
        cliff = Canvas(h, w)
        cx0 = cave_x * 2 - 6
        cliff.poly([(cx0, fy), (cx0 + 4, fy * 0.45), (cx0 + 14, fy * 0.25), (gw, fy * 0.18), (gw, fy)], 0.4)
        for (ry, rx), cell in cliff.cells.items():
            cell[0] &= self.ROCK_GRAIN[(ry * 3 + rx * 5) % len(self.ROCK_GRAIN)]
            cell[1] = 0.3 + ((ry * 7 + rx * 3) % 5) * 0.06
        cliff.paint(self, bold=False, base=RADIAL_FG)
        mouth_h = 5
        for yy in range(floor - mouth_h, floor):
            half = int(4 * math.sqrt(max(0.0, 1 - ((floor - yy) / mouth_h) ** 2))) + 1
            self.put(yy, cave_x - half + 3, " " * (half * 2), 0)
        if st["hid"]:                                               # eyes in the dark of the cave
            for j, ex in enumerate((cave_x + 1, cave_x + 4, cave_x + 6)):
                if (int(t * 3) + j) % 7:
                    self.put(floor - 3 + (j == 2), ex, "o o"[: 3 if j < 2 else 1], self.fg(0.9, True, base=MOON_FG))
        # ---- Grumpy
        f = st["f"]
        hip = (st["x"] + dx * 2, fy - G * (0.55 if mode == "asleep" else 1.0))
        sway = math.sin(phase) * 0.03 * G

        def P(u, v):                                                # body units: u forward of the hip, v up
            return hip[0] + f * u * G, hip[1] - v * G + sway * (1 if v > 0 else 0)
        hide, belly, teeth, eye = (Canvas(h, w) for _ in range(4))
        wag = math.sin(t * 2.5) * 0.06 + (math.sin(phase) * 0.05)
        down = 0.45 if mode == "asleep" else 0.0                     # asleep, the head on the ground
        hide.poly([P(-1.35, 0.15 + wag - down * 0.3), P(-0.7, 0.42), P(-0.1, 0.55), P(0.35, 0.55), P(0.58, 0.72 - down),
                   P(0.72, 0.62 - down), P(0.62, 0.36), P(0.45, 0.02), P(0.05, -0.14), P(-0.35, -0.02), P(-0.7, 0.18)], 0.28)
        belly.poly([P(0.40, 0.04), P(0.05, -0.10), P(-0.25, 0.0), P(-0.1, 0.12), P(0.3, 0.2)], 0.42)
        for j in range(6):                                          # the ridge down his back
            hide.dot(*P(-0.9 + j * 0.25, 0.36 + 0.13 * math.sin(j * 0.6 + 0.4)), 0.65)
        # the head: skull above the hinge, the lower jaw swinging open on the roar
        hinge = P(0.66, 0.68 - down)
        ja = st["jaw"]
        skull = [P(0.56, 0.86 - down), P(0.82, 0.93 - down), P(1.05, 0.85 - down), P(1.18, 0.74 - down), P(1.16, 0.66 - down), P(0.70, 0.66 - down)]
        hide.poly(skull, 0.32)
        jaw_len = 0.45 * G
        ang = -ja * (1 if f > 0 else -1)
        jt = (hinge[0] + f * math.cos(ja) * jaw_len, hinge[1] + math.sin(ja) * jaw_len)
        jb = (hinge[0] + f * math.cos(ja) * jaw_len * 0.9, hinge[1] + math.sin(ja) * jaw_len * 0.9 + 0.08 * G)
        hide.poly([hinge, jt, jb, (hinge[0], hinge[1] + 0.1 * G)], 0.28)
        for j in range(1, 7):                                       # teeth along both jaws
            q = j / 7
            ux, uy = P(0.70 + 0.44 * q, 0.66 - down)
            teeth.line(ux, uy, ux, uy + 2.5, 0.9)
            lx, ly = hinge[0] + (jt[0] - hinge[0]) * q, hinge[1] + (jt[1] - hinge[1]) * q
            teeth.line(lx, ly, lx, ly - 2.0, 0.9)
        ex, ey = P(0.86, 0.82 - down)
        if mode == "asleep":
            eye.line(ex - 2, ey, ex + 2, ey, 0.3)
        else:
            eye.ellipse(ex, ey, 1.6, 1.6, 0.95)
        # the little arms
        for e in (0.0, 0.05):
            sx_, sy_ = P(0.5 + e, 0.32)
            hide.line(sx_, sy_, sx_ + f * 0.12 * G, sy_ + 0.08 * G, 0.5, width=2)
            hide.line(sx_ + f * 0.12 * G, sy_ + 0.08 * G, sx_ + f * 0.16 * G, sy_ + 0.04 * G, 0.5, width=1)
        # the legs: a step swings one foot forward while the other is planted; knees forward, as a bird's
        for side in (0, 1):
            if mode == "asleep":
                foot = (hip[0] + f * (0.3 if side else 0.05) * G, fy)
            else:
                up = lift if st["step"] is not None and st["swing"] == side else 0.0
                foot = (st["feet"][side] + dx * 2, fy - up)
            hp = (hip[0] + f * 0.05 * G * side, hip[1] + 0.05 * G)
            d = math.hypot(foot[0] - hp[0], foot[1] - hp[1]) or 1.0
            a = 0.58 * G
            m = ((hp[0] + foot[0]) / 2, (hp[1] + foot[1]) / 2)
            off = math.sqrt(max(0.0, a * a - (d / 2) ** 2))
            nx, ny = -(foot[1] - hp[1]) / d, (foot[0] - hp[0]) / d
            knee = (m[0] + f * abs(nx) * off * (1 if f * nx >= 0 else -1), m[1] + ny * off * (1 if f * nx >= 0 else -1))
            col = 0.2 if side == 0 else 0.3                        # the far leg a shade darker
            tx_, ty_ = (hp[0] * 0.6 + knee[0] * 0.4, hp[1] * 0.6 + knee[1] * 0.4)
            hide.ellipse(tx_, ty_, 0.17 * G, 0.24 * G, col)           # the drumstick: a tyrant's thigh
            hide.line(*hp, *knee, col, width=max(3, int(G / 9)))
            hide.line(*knee, *foot, col, width=max(2, int(G / 14)))
            for toe in (-0.05, 0.08, 0.2):
                hide.line(*foot, foot[0] + f * toe * G, foot[1] + 1, col, width=2)
        hide.paint(self, bold=False, base=RAIN_FG)
        belly.paint(self, bold=False, base=RAIN_FG)
        teeth.paint(self, bold=True, base=MOON_FG)
        eye.paint(self, bold=True, base=RADIAL_FG)
        if mode == "asleep":
            for j in range(3):
                zz = ((t * 0.6 + j / 3) % 1)
                self.put(int((ey - 6 - zz * 24) / 4), int((ex + 4 + zz * 10) / 2), "zZz"[j], self.fg(0.6 + zz * 0.4, False, base=STAR_FG))
        dust = []
        for p in st["dust"]:                                        # where his foot came down
            p[0] += p[2]
            p[1] -= 0.4
            p[3] -= 0.06
            if p[3] > 0:
                self.put(int(p[1] / 4), int(p[0] / 2), "·" if p[3] < 0.5 else "∙", self.fg(0.3 + p[3] * 0.3, False, base=RADIAL_FG))
                dust.append(p)
        st["dust"] = dust
        # ---- the fronds in front, fluttering with the treble
        fronds = Canvas(h, w)
        for fu, fv in st["fronds"]:
            bx, by = fu * gw, fy + 2
            L = (0.05 + fv * 0.05) * fy
            for j in range(5):
                a = -math.pi / 2 + (j - 2) * 0.35 + math.sin(t * (2 + an.treble * 8) + fu * 20 + j) * (0.03 + an.treble * 0.08)
                prev = (bx, by)
                for q in np.linspace(0.2, 1, 5):
                    p = (bx + math.cos(a) * L * q + (j - 2) * q * q * L * 0.25, by + math.sin(a) * L * q + q * q * L * 0.35)
                    fronds.line(*prev, *p, 0.5 + an.treble * 0.4)
                    prev = p
        fronds.paint(self, bold=an.treble > 0.35, base=RAIN_FG)
        # ---- the Marshalls and Cha-Ka, running for the cave, or hiding in it
        if not st["hid"]:
            fx = int(st["family"]) + dx
            running = mode == "hunt" and st["family"] > w * 0.52 + 0.5
            fr = (self.frame // 3) % 2 if running else 0
            self.sprite_at(h, w, self.CHAKA[fr], fx + 9, floor - 3, lambda ch: self.fg(0.35, True, base=RADIAL_FG))
            self.sprite_at(h, w, self.HOLLY[fr], fx + 5, floor - 3, lambda ch: self.fg(0.95, ch == "=", base=RADIAL_FG))
            self.sprite_at(h, w, self.WILL[fr], fx, floor - 4, lambda ch: self.fg(0.98, True, base=WAVE_FG))
        self.put(floor, 0, "▔" * (w - 1), self.fg(0.25, False, base=RAIN_FG))
        # ---- words
        if st["say"] and t < st["say"][1]:
            msg, _, who = st["say"]
            if who == "grumpy" or (who == "chaka" and st["hid"]):
                self.put(max(1, int(hinge[1] / 4) - 3), max(0, int(hinge[0] / 2) - 3), msg, self.fg(1.0, True, base=RADIAL_FG))
            elif st["hid"]:
                self.put(floor - mouth_h - 1, max(0, cave_x - len(msg) // 2), msg, self.fg(0.9, True, base=MOON_FG))
            else:
                self.put(floor - 5, max(0, int(st["family"]) + (8 if who == "chaka" else 4 if who == "holly" else 0) - len(msg) // 3),
                         msg, self.fg(0.95, True, base=MOON_FG))
            if who == "chaka" and an.beat > 0.6 or st["roar"] is not None:
                self.put(max(1, int(hinge[1] / 4) - 2), max(0, int(jt[0] / 2) + (2 if f > 0 else -9)), self.GRUMPY_SAYS["roar"],
                         self.fg(1.0, True, base=RADIAL_FG))
        elif st["say"]:
            st["say"] = None
        doing = {"hunt": "hunting", "poke": "at the cave", "leave": "going", "away": "away", "asleep": "asleep"}[mode]
        self.put(h - 2, 1, f"Grumpy: {doing}  ·  steps {st['steps']}  ·  roars {st['roars']}", self.fg(0.5, False, base=RAIN_FG))

    # ---- stealie (steal your face)
    # The Stealie in ring units (the ring's radius is 1, y down, origin at its centre), traced from the 1969
    # design: the skull's silhouette, the bolt's outline (vertex 0 is its top, STEALIE_BOLT_BOTTOM its lowest
    # point, so 0..16 is the right edge going down and 16..29 the left edge coming back up), the right eye
    # socket (the left is its mirror), the nasal cavity, where the gaps between the teeth fall, and the disc
    # in the cranium (centre x, centre y, radius). The black outlines of the original become gaps of a
    # stroke's width against the terminal's black.
    STEALIE_SKULL = [(-0.02, -0.95), (0.121, -0.942), (0.256, -0.915), (0.399, -0.862), (0.518, -0.796), (0.631, -0.668),
                     (0.726, -0.457), (0.751, -0.307), (0.731, -0.088), (0.696, 0.018), (0.631, 0.141), (0.601, 0.427),
                     (0.56, 0.485), (0.495, 0.508), (0.48, 0.626), (0.445, 0.691), (0.394, 0.721), (0.296, 0.721),
                     (0.249, 0.802), (0.249, 0.877), (0.188, 0.93), (0.02, 0.95), (-0.191, 0.93), (-0.204, 0.907),
                     (-0.274, 0.892), (-0.271, 0.824), (-0.322, 0.711), (-0.432, 0.706), (-0.518, 0.656), (-0.538, 0.616),
                     (-0.538, 0.543), (-0.638, 0.475), (-0.673, 0.392), (-0.663, 0.279), (-0.714, 0.118), (-0.754, -0.209),
                     (-0.744, -0.394), (-0.698, -0.548), (-0.593, -0.724), (-0.543, -0.779), (-0.472, -0.824),
                     (-0.256, -0.915), (-0.023, -0.947)]
    STEALIE_BOLT = [(0.291, -0.827), (0.302, -0.819), (0.224, -0.658), (0.339, -0.676), (0.151, -0.503), (0.364, -0.482),
                    (0.085, -0.284), (0.317, -0.281), (0.015, -0.095), (0.216, -0.083), (-0.065, 0.068), (-0.065, 0.078),
                    (0.025, 0.106), (-0.178, 0.176), (-0.178, 0.186), (-0.111, 0.221), (-0.319, 0.294), (-0.329, 0.284),
                    (-0.186, 0.015), (-0.324, 0.018), (-0.128, -0.158), (-0.296, -0.161), (0.005, -0.389), (-0.193, -0.382),
                    (0.131, -0.583), (-0.04, -0.608), (0.193, -0.714), (0.209, -0.734), (0.146, -0.751), (0.289, -0.824)]
    STEALIE_BOLT_BOTTOM = 16
    STEALIE_EYE = [(0.23, 0.42), (0.32, 0.42), (0.46, 0.45), (0.53, 0.48), (0.55, 0.50), (0.50, 0.52), (0.45, 0.54),
                   (0.35, 0.545), (0.29, 0.53), (0.07, 0.525), (0.07, 0.495), (0.11, 0.465), (0.17, 0.435)]
    STEALIE_NOSE = [(-0.05, 0.60), (0.035, 0.60), (0.055, 0.73), (0.013, 0.76), (0.0, 0.72), (-0.035, 0.76), (-0.073, 0.71)]
    STEALIE_TEETH = (-0.19, -0.125, -0.05, 0.04, 0.11, 0.18)
    STEALIE_DISC = (0.0, -0.26, 0.66)
    STEALIE_EYE_STEPS = 5

    def _stealie_masks(self, h, w):
        """The Stealie's fixed layers for this terminal size, each a braille canvas: the outer field's two halves,
        the disc's two halves either side of the bolt, the bolt, and the skull's white at each eye width."""
        cv = Canvas(h, w)
        gw, gh = cv.gw, cv.gh
        cx, cy = gw / 2, gh / 2
        R = min(gw / 2, gh / 2) * 0.86
        g = self.stroke(h, w)
        x0, x1 = max(0, int(cx - 1.02 * R)) // 2 * 2, min(gw, int(cx + 1.02 * R) + 2)
        y0, y1 = max(0, int(cy - 1.02 * R)) // 4 * 4, min(gh, int(cy + 1.02 * R) + 4)
        X, Y = np.meshgrid(np.arange(x0, x1), np.arange(y0, y1))
        U, V = (X - cx) / R, (Y - cy) / R
        ring = np.hypot(U, V) <= 1.0
        skull = _parity(U, V, self.STEALIE_SKULL)
        dx, dy, dr = self.STEALIE_DISC
        disc = np.hypot(U - dx, V - dy) <= dr
        bolt = _parity(U, V, self.STEALIE_BOLT) & disc
        left_edge = self.STEALIE_BOLT[self.STEALIE_BOLT_BOTTOM:] + self.STEALIE_BOLT[:1]
        red_side = _parity(U, V, left_edge, closed=False) | (V < self.STEALIE_BOLT[0][1])   # red above the bolt's top too
        field = ring & ~_grow(skull, g + 1)
        inner = disc & ~_grow(bolt, g)
        nose = _parity(U, V, self.STEALIE_NOSE)
        teeth = np.zeros(U.shape, bool)
        for tu in self.STEALIE_TEETH:
            teeth |= (np.abs(U - tu) * R < g / 2 + 0.5) & (V > 0.78)
        white = skull & ~_grow(disc, g) & ~nose & ~teeth

        def layer(m, col):
            c = Canvas(h, w)
            c.mask(m, col, x0, y0)
            return c

        whites = []
        for k in range(self.STEALIE_EYE_STEPS):
            s = 1.0 + 0.5 * k / (self.STEALIE_EYE_STEPS - 1)             # the sockets open with the bass
            eyes = np.zeros(U.shape, bool)
            for sign in (1, -1):
                eyes |= _parity(U, V, [(sign * u, 0.48 + (v - 0.48) * s) for u, v in self.STEALIE_EYE])
            whites.append(layer(white & ~eyes, 0.99))
        return {"flash": 0.0, "spin": 0.0, "peak": np.zeros(13), "say": 0.0, "said": -99.0, "cx": cx, "cy": cy, "R": R,
                "outer_blue": layer(field & (U < 0), 0.78), "outer_red": layer(field & (U >= 0), 0.0),
                "red": layer(inner & red_side, 0.0), "blue": layer(inner & ~red_side, 0.78),
                "bolt": layer(bolt, 0.99), "whites": whites}

    def draw_stealie(self, h, w):
        an = self.an
        t = self.t
        st = self.state("stealie", h, w, lambda: self._stealie_masks(h, w))
        cx, cy, R = st["cx"], st["cy"], st["R"]
        st["flash"] = max(st["flash"] * 0.85, min(1.0, an.beat * 2))
        st["spin"] += (0.15 + an.rms * 1.2) / FPS
        # the thirteen points around the ring: each the peak of a group of bands
        st["peak"] = np.maximum(st["peak"] * 0.92, np.array([an.level[int(i * BANDS / 13):int((i + 1) * BANDS / 13)].max() for i in range(13)]))
        rim = Canvas(h, w)
        for i in range(13):
            a = -math.pi / 2 + i * 2 * math.pi / 13 + st["spin"]
            r0, r1 = R * 1.03, R * (1.06 + 0.16 * st["peak"][i])                # a clock face's tick at rest
            rim.line(cx + math.cos(a) * r0, cy + math.sin(a) * r0, cx + math.cos(a) * r1, cy + math.sin(a) * r1,
                     0.35 + 0.65 * st["peak"][i], width=self.stroke(h, w))
        rim.paint(self, bold=an.treble > 0.3, base=STAR_FG)
        st["outer_blue"].paint(self, attr=self.fg(0.78, False, base=SPARK_FG))
        st["outer_red"].paint(self, attr=self.fg(0.0, False, base=SPARK_FG))
        st["red"].paint(self, attr=self.fg(0.0, an.bass > 0.3, base=SPARK_FG))
        st["blue"].paint(self, attr=self.fg(0.78, an.treble > 0.3, base=SPARK_FG))
        k = min(self.STEALIE_EYE_STEPS - 1, int(an.bass * 2.5 * self.STEALIE_EYE_STEPS))
        st["whites"][k].paint(self, attr=self.fg(0.99, True, base=STAR_FG))
        st["bolt"].paint(self, attr=self.fg(0.99, True, base=STAR_FG) if st["flash"] > 0.3 else self.fg(0.85, False, base=STAR_FG))
        if an.beat > 0.6 and t - st["said"] > 10:
            st["say"], st["said"] = t + 1.5, t
        if t < st["say"]:
            msg = "STEAL YOUR FACE RIGHT OFF YOUR HEAD"
            self.put(h - 2, max(0, (w - len(msg)) // 2), msg[:w - 1], self.fg(0.99, True, base=STAR_FG))

    # ---- bears (the marching bears, traced from the sticker sheet of Bob Thomas's 1973 bears)
    BEAR_POSES = [  # traced from the five bears of the sticker sheet, after Bob Thomas's 1973 back cover for Bear's Choice:
        # per pose the loops of its body and of its ruff, flat (x, y, x, y, ...) in 1/200 of the bear's height,
        # x from the centre, y up from the feet negative; even-odd over a layer's loops gives the layer
        {  # blue
            "body": [
                (-40, -200, -31, -200, -22, -193, -6, -198, 10, -198, 28, -192, 31, -195, 34, -195, 34, -198, 49, -198,
                 53, -193, 53, -184, 46, -176, 40, -173, 39, -165, 34, -158, 30, -152, 25, -151, 19, -142, 12, -136, 6,
                 -134, -3, -135, -9, -140, -12, -152, -28, -157, -34, -173, -42, -179, -46, -191, -45, -195, -40, -199),
                (-39, -197, -42, -193, -42, -185, -35, -178, -32, -178, -31, -180, -25, -188, -25, -192, -31, -197, -38,
                 -197),
                (45, -197, 37, -195, 33, -192, 33, -187, 37, -185, 39, -179, 47, -180, 51, -185, 49, -194, 46, -197),
                (19, -180, 17, -178, 18, -174, 22, -173, 24, -174, 24, -178, 20, -180),
                (-11, -178, -15, -177, -15, -171, -12, -171, -9, -173, -10, -178),
                (1, -173, -5, -170, -5, -164, 5, -164, 10, -164, 12, -166, 12, -171, 9, -173, 2, -173),
                (19, -159, 12, -156, -5, -156, -10, -158, -10, -151, -6, -147, -3, -142, 9, -141, 18, -148, 20, -153, 19,
                 -158),
                (-60, -158, -45, -157, -48, -149, -40, -148, -39, -144, -42, -137, -42, -131, -32, -133, -32, -127, -38,
                 -129, -58, -130, -65, -120, -76, -109, -89, -103, -102, -103, -108, -107, -108, -115, -98, -123, -89,
                 -127, -87, -126, -82, -131, -82, -136, -77, -147, -75, -147, -75, -150, -67, -157, -60, -157),
                (62, -157, 73, -157, 77, -153, 78, -147, 76, -145, 76, -141, 74, -141, 74, -138, 62, -129, 44, -122, 40,
                 -120, 34, -120, 33, -122, 31, -131, 37, -135, 34, -143, 42, -149, 48, -150, 48, -152, 62, -156),
                (67, -155, 55, -150, 55, -148, 45, -142, 44, -136, 49, -137, 63, -137, 73, -141, 74, -150, 68, -155),
                (24, -116, 30, -115, 31, -113, 31, -88, 28, -76, 26, -76, 24, -66, 16, -55, 9, -50, 9, -48, -1, -45, 1,
                 -67, -3, -70, -4, -58, -12, -38, -24, -28, -35, -24, -41, -19, -40, -9, -26, -7, -24, -1, -31, 1, -48,
                 1, -65, -2, -65, -5, -66, -20, -62, -29, -59, -33, -59, -36, -56, -36, -54, -43, -39, -58, -40, -64,
                 -46, -71, -47, -88, -45, -88, -40, -100, -34, -105, -33, -113, -27, -114, -25, -101, -22, -98, -18, -98,
                 -16, -103, -12, -105, -5, -92, -3, -92, -1, -101, 2, -102, 9, -88, 12, -87, 15, -106, 23, -103, 24, -115),
                (32, -71, 39, -70, 40, -67, 53, -63, 53, -60, 58, -60, 73, -53, 81, -52, 97, -58, 106, -57, 109, -53,
                 108, -47, 96, -40, 90, -38, 90, -36, 78, -30, 66, -29, 46, -45, 44, -44, 44, -47, 38, -48, 35, -51, 25,
                 -55, 25, -59, 28, -62, 32, -70),
            ],
            "ruff": [
                (-37, -157, -33, -157, -25, -150, -17, -149, -11, -135, -3, -129, 9, -129, 16, -133, 23, -141, 28, -141,
                 30, -136, 23, -135, 25, -122, 17, -124, 17, -113, 13, -114, 11, -116, 9, -115, 9, -101, 6, -101, 1,
                 -112, -4, -112, -5, -105, -9, -106, -11, -113, -16, -113, -17, -109, -20, -108, -23, -124, -27, -126,
                 -27, -138, -37, -137, -33, -145, -33, -150, -39, -152, -37, -156),
            ],
        },
        {  # green
            "body": [
                (-22, -200, -15, -200, -8, -197, -3, -191, 7, -193, 25, -193, 34, -190, 39, -190, 41, -194, 51, -200, 62,
                 -199, 68, -191, 67, -181, 64, -176, 55, -172, 53, -166, 45, -157, 35, -152, 31, -142, 22, -133, 9, -132,
                 5, -134, -2, -145, -3, -152, -14, -158, -17, -161, -18, -167, -32, -180, -31, -193, -26, -198, -22, -199),
                (51, -194, 43, -189, 43, -185, 52, -176, 53, -177, 57, -177, 61, -182, 62, -189, 58, -194, 52, -194),
                (-23, -193, -28, -189, -28, -181, -22, -174, -18, -174, -17, -176, -9, -189, -16, -193, -22, -193),
                (6, -177, 0, -175, 1, -172, 6, -172, 6, -176),
                (27, -176, 27, -170, 31, -170, 32, -175, 28, -176),
                (15, -169, 9, -166, 9, -162, 17, -161, 23, -161, 23, -166, 16, -169),
                (1, -157, 0, -156, 2, -155, 5, -144, 8, -140, 14, -138, 19, -139, 24, -145, 30, -156, 18, -155, 17, -157,
                 14, -157, 12, -155, 8, -155, 2, -157),
                (-50, -145, -33, -144, -36, -139, -26, -138, -31, -128, -16, -127, -24, -118, -32, -122, -42, -122, -45,
                 -119, -52, -110, -58, -91, -60, -91, -60, -89, -66, -84, -82, -83, -91, -88, -92, -95, -86, -101, -68,
                 -103, -68, -133, -62, -141, -56, -144, -50, -144),
                (-22, -115, -10, -115, -14, -101, -9, -100, -1, -106, 6, -90, 9, -89, 10, -97, 12, -97, 19, -84, 23, -84,
                 24, -102, 36, -95, 40, -97, 36, -77, 23, -58, 19, -57, 18, -67, 16, -73, 12, -75, 11, -50, 5, -38, -9,
                 -26, -14, -25, -20, -16, -20, -12, -17, -10, -3, -8, 0, -3, -2, 1, -36, 1, -40, -2, -41, -9, -39, -22,
                 -30, -41, -30, -48, -27, -49, -27, -53, -36, -72, -36, -85, -30, -102, -22, -114),
                (34, -115, 39, -112, 40, -99, 39, -98, 35, -106, 34, -114),
                (43, -115, 72, -112, 84, -108, 91, -101, 91, -93, 88, -89, 83, -86, 67, -86, 45, -92, 43, -114),
                (70, -106, 55, -103, 55, -98, 69, -92, 82, -92, 85, -97, 85, -102, 83, -105, 72, -106),
                (36, -72, 40, -69, 53, -43, 61, -35, 75, -34, 82, -38, 90, -38, 92, -35, 93, -28, 89, -24, 73, -20, 68,
                 -17, 58, -6, 51, -3, 45, -11, 45, -16, 39, -31, 30, -43, 22, -50, 36, -70),
            ],
            "ruff": [
                (-16, -155, -8, -150, -3, -138, 7, -128, 23, -128, 32, -136, 35, -143, 42, -140, 42, -138, 38, -136, 40,
                 -128, 35, -126, 36, -119, 28, -118, 30, -108, 22, -111, 18, -105, 19, -100, 16, -100, 14, -108, 9, -107,
                 7, -103, 3, -111, -6, -110, -5, -118, -12, -119, -15, -122, -11, -128, -9, -128, -9, -133, -20, -134,
                 -18, -142, -23, -143, -23, -147, -20, -147, -16, -153),
            ],
        },
        {  # yellow
            "body": [
                (40, -200, 48, -200, 55, -197, 58, -191, 58, -185, 51, -176, 44, -174, 44, -166, 41, -159, 34, -152, 24,
                 -148, 24, -144, 15, -132, 9, -128, -6, -131, -11, -136, -15, -147, -20, -150, -31, -161, -40, -165, -47,
                 -172, -47, -186, -41, -193, -31, -194, -20, -185, 6, -191, 24, -188, 31, -195, 40, -199),
                (41, -195, 34, -193, 30, -189, 30, -184, 41, -177, 45, -177, 51, -183, 52, -188, 49, -194, 42, -195),
                (-38, -188, -42, -184, -44, -178, -38, -168, -32, -168, -24, -182, -31, -188, -36, -188),
                (-11, -169, -16, -165, -12, -162, -8, -167, -10, -169),
                (19, -169, 18, -166, 23, -164, 24, -167, 20, -169),
                (5, -166, -3, -161, -2, -157, 5, -159, 8, -157, 12, -158, 11, -164, 6, -166),
                (-10, -151, -10, -145, -1, -135, 6, -134, 15, -141, 18, -151, 15, -149, 3, -150, 1, -148, -10, -150),
                (-38, -126, -34, -126, -38, -117, -27, -116, -30, -105, -24, -107, -22, -106, -22, -103, -31, -95, -32,
                 -90, -18, -88, -10, -82, -8, -72, -12, -66, -19, -62, -36, -66, -47, -72, -57, -85, -57, -100, -55,
                 -108, -50, -116, -43, -123, -38, -125),
                (-10, -101, -6, -97, 0, -84, 6, -86, 12, -76, 15, -77, 15, -83, 18, -83, 24, -78, 25, -85, 31, -84, 31,
                 -69, 25, -57, 22, -57, 22, -61, 15, -70, 18, -61, 18, -44, 6, -19, 7, -11, 9, -9, 19, -8, 22, -2, 18, 1,
                 -11, -2, -19, -6, -22, -10, -20, -26, -10, -41, -19, -47, -28, -58, -10, -61, -5, -67, -3, -77, -11,
                 -89, -17, -92, -25, -93, -25, -95, -20, -100, -18, -100, -17, -97, -10, -100),
                (35, -81, 47, -77, 52, -72, 53, -67, 52, -59, 49, -55, 36, -55, 31, -57, 31, -60, 44, -59, 48, -62, 48,
                 -69, 44, -73, 36, -75, 35, -80),
                (25, -43, 27, -42, 28, -36, 26, -11, 39, -6, 35, 0, 30, 0, 26, -5, 26, -8, 23, -10, 11, -14, 12, -23, 18,
                 -22, 20, -33, 23, -30, 25, -31, 25, -42),
            ],
            "ruff": [
                (-20, -142, -18, -142, -17, -138, -10, -130, 2, -124, 12, -126, 19, -132, 19, -134, 22, -134, 22, -136,
                 28, -132, 27, -126, 31, -123, 31, -119, 28, -118, 31, -106, 26, -103, 28, -93, 22, -92, 20, -89, 17,
                 -92, 12, -92, 12, -90, 10, -90, 5, -98, -1, -95, -8, -108, -14, -106, -16, -114, -23, -114, -22, -122,
                 -28, -123, -28, -130, -34, -130, -35, -133, -25, -136, -25, -141, -20, -141),
            ],
        },
        {  # orange
            "body": [
                (38, -200, 52, -199, 58, -191, 58, -182, 49, -173, 39, -170, 39, -161, 36, -154, 22, -148, 17, -134, 12,
                 -129, 1, -128, -6, -130, -11, -136, -12, -146, -17, -148, -28, -157, -31, -168, -44, -180, -44, -190,
                 -38, -197, -33, -199, -24, -198, -16, -189, -4, -192, 12, -192, 24, -189, 28, -194, 38, -199),
                (42, -196, 33, -192, 28, -188, 28, -186, 39, -174, 46, -177, 53, -186, 52, -191, 48, -194, 43, -196),
                (-32, -193, -38, -189, -39, -182, -34, -174, -27, -173, -19, -186, -26, -192, -31, -193),
                (-9, -171, -13, -170, -13, -164, -8, -167, -9, -170),
                (18, -168, 17, -163, 22, -162, 23, -166, 19, -168),
                (4, -167, -1, -166, -4, -162, -4, -159, 6, -159, 11, -157, 13, -158, 13, -161, 11, -164, 5, -167),
                (-11, -154, -12, -152, -8, -142, -3, -136, 8, -136, 14, -140, 14, -142, 18, -151, 7, -149, 5, -152, -5,
                 -151, -9, -154),
                (32, -126, 42, -124, 44, -121, 44, -114, 41, -109, 31, -101, 8, -93, -8, -90, -22, -92, -25, -90, -28,
                 -103, -32, -101, -34, -102, -33, -112, -22, -112, -15, -117, -2, -113, 15, -113, 24, -121, 32, -124),
                (-42, -109, -38, -107, -35, -93, -39, -89, -44, -77, -58, -70, -72, -70, -75, -70, -78, -73, -79, -80,
                 -77, -84, -65, -96, -42, -108),
                (-49, -97, -67, -88, -73, -82, -72, -77, -69, -77, -61, -77, -47, -93, -48, -97),
                (-32, -92, -29, -92, -26, -84, -22, -81, -18, -81, -18, -87, 3, -88, 7, -77, 1, -78, -4, -81, -7, -81,
                 -5, -78, 35, -59, 49, -49, 56, -49, 61, -56, 72, -64, 79, -62, 79, -56, 72, -44, 67, -22, 65, -19, 56,
                 -17, 43, -23, 25, -37, 6, -46, -13, -51, -24, -58, -35, -71, -35, -84, -32, -91),
                (26, -83, 38, -79, 37, -73, 32, -67, 28, -66, 26, -68, 16, -72, 17, -79, 19, -79, 22, -74, 25, -74, 26,
                 -82),
                (-14, -42, -6, -38, -2, -38, -2, -40, 1, -40, 7, -34, 11, -34, 11, -38, 13, -38, 28, -29, 31, -26, 16,
                 -26, 9, -28, -13, -28, -15, -26, -16, -22, -13, -16, -5, -7, -6, -1, -13, 1, -19, -2, -24, -8, -28, -18,
                 -29, -28, -26, -37, -14, -41),
            ],
            "ruff": [
                (-19, -142, -15, -142, -12, -131, -4, -126, 11, -126, 16, -128, 19, -133, 25, -129, 23, -123, 13, -118,
                 -1, -118, -15, -121, -19, -117, -32, -116, -38, -119, -37, -121, -29, -122, -28, -127, -33, -130, -24,
                 -133, -24, -136, -29, -140, -19, -141),
                (33, -100, 37, -100, 39, -94, 38, -92, 34, -96, 34, -86, 31, -86, 27, -90, 24, -89, 23, -84, 21, -84, 19,
                 -89, 17, -88, 12, -79, 7, -89, 14, -90, 33, -99),
            ],
        },
        {  # pink
            "body": [
                (-30, -200, -20, -198, -12, -189, -4, -191, 14, -191, 30, -184, 34, -186, 43, -193, 50, -194, 57, -192,
                 63, -184, 63, -176, 57, -167, 43, -160, 43, -156, 40, -150, 36, -146, 29, -144, 23, -134, 13, -128, 3,
                 -127, -3, -130, -10, -140, -11, -149, -20, -152, -24, -158, -26, -166, -36, -170, -41, -179, -42, -189,
                 -40, -194, -34, -199, -30, -199),
                (-28, -194, -37, -190, -37, -181, -31, -173, -24, -172, -22, -179, -17, -183, -16, -189, -21, -193, -27,
                 -194),
                (46, -187, 40, -184, 38, -180, 41, -178, 44, -169, 48, -169, 56, -174, 57, -182, 52, -187, 47, -187),
                (-6, -169, -9, -167, -9, -162, -6, -162, -2, -164, -2, -169, -4, -169),
                (23, -166, 21, -162, 26, -160, 28, -160, 28, -163, 24, -166),
                (9, -164, 2, -161, 2, -157, 13, -154, 18, -153, 19, -159, 13, -163, 9, -163),
                (-3, -151, -6, -149, -4, -141, 2, -134, 12, -133, 17, -136, 20, -141, 24, -150, 16, -147, 11, -151, 6,
                 -149, -2, -151),
                (-41, -148, -39, -147, -38, -141, -42, -142, -42, -137, -38, -130, -31, -126, -31, -113, -46, -99, -60,
                 -90, -71, -90, -79, -93, -89, -96, -96, -101, -94, -111, -87, -118, -76, -116, -67, -117, -57, -128,
                 -48, -142, -41, -147),
                (52, -137, 62, -136, 66, -131, 66, -123, 56, -111, 42, -102, 32, -100, 9, -100, -14, -107, -22, -110,
                 -17, -122, -11, -118, -3, -118, -6, -124, -6, -127, -3, -127, 8, -122, 30, -121, 46, -133, 52, -136),
                (-87, -113, -91, -109, -89, -101, -81, -98, -62, -97, -58, -99, -59, -102, -64, -103, -81, -113, -86,
                 -113),
                (88, -110, 94, -110, 97, -104, 87, -86, 82, -68, 74, -67, 69, -70, 58, -71, 34, -64, 10, -52, -11, -52,
                 -21, -57, -27, -62, -30, -72, -30, -87, -28, -93, -27, -102, -24, -103, -20, -97, -17, -97, -16, -101,
                 -11, -96, 1, -90, 3, -91, 1, -98, 23, -97, 12, -91, 7, -84, 27, -93, 41, -93, 67, -87, 78, -96, 82,
                 -104, 88, -109),
                (-28, -52, -13, -41, -11, -41, -12, -47, -1, -43, -1, -40, -21, -22, -21, -16, -14, -12, -4, -11, 1, -7,
                 2, -1, -1, 1, -23, -3, -41, -3, -46, -7, -46, -18, -42, -30, -28, -51),
            ],
            "ruff": [
                (-28, -154, -16, -146, -13, -136, -11, -136, -11, -132, -9, -131, -9, -126, -17, -128, -21, -124, -21,
                 -122, -26, -120, -27, -129, -34, -133, -34, -136, -30, -137, -34, -149, -28, -153),
            ],
        },
    ]
    # each bear in its own colours, body then ruff: (ramp, value) pairs; blue with a yellow ruff, green with a navy one,
    # yellow with sky blue, orange with green, pink with a navy star
    BEAR_COLOURS = [((STAR_FG, 0.12), (RADIAL_FG, 0.76)), ((RAIN_FG, 0.3), (STAR_FG, 0.12)), ((RADIAL_FG, 0.76), (STAR_FG, 0.45)),
                    ((RADIAL_FG, 0.07), (RAIN_FG, 0.3)), ((SPIRAL_FG, 0.78), (STAR_FG, 0.12))]
    BEARS_SAY = ["MARCHING, NOT DANCING", "BEAR'S CHOICE", "THE HIGH-STEPPING MARCH"]

    def _bear_masks(self, H):
        """Each pose's body and ruff as boolean grids H dots tall, 1.1 H wide, feet on the bottom row; once per size."""
        W = int(H * 1.1) // 2 * 2
        V, U = np.mgrid[0:H, 0:W].astype(float)
        u, v = (U + 0.5 - W / 2) / H * 200, (V + 0.5 - H) / H * 200
        masks = []
        for pose in self.BEAR_POSES:
            layers = {}
            for name, loops in pose.items():
                m = np.zeros(U.shape, bool)
                for flat in loops:
                    m ^= _parity(u, v, list(zip(flat[0::2], flat[1::2])))
                layers[name] = m
            masks.append(layers)
        return W, masks

    def draw_bears(self, h, w):
        an = self.an
        t = self.t
        dt = 1 / FPS
        floor = h - 3
        gw = max(2, (w - 1) * 2)
        H = int(min(floor * 4 * 0.85, gw * 0.34)) // 4 * 4         # a whole number of rows, so the feet sit on the floor
        st = self.state("bears", h, w, lambda: {
            "x": 0.0, "step": 0, "last": -9.0, "hop": None, "quiet": 0.0, "said": None, "say_next": t + 20,
            "masks": self._bear_masks(max(8, H))})
        W, masks = st["masks"]
        st["quiet"] = st["quiet"] + dt if an.rms < 0.05 else 0.0
        quiet = st["quiet"] > 3
        # a step on the beat, or every 0.8 s while the music plays: each bear goes on to the next pose, with a hop
        if not quiet and ((an.beat > 0.45 and t - st["last"] > 0.3) or (an.rms > 0.05 and t - st["last"] > 0.8)):
            st["step"] += 1
            st["last"] = t
            st["hop"] = t
        k = min(1.0, (t - st["hop"]) / 0.3) if st["hop"] is not None else 1.0
        if not quiet:
            st["x"] += 0.4 + an.rms * 3                             # the line marches to the right and comes round again
        spacing = W * 1.02
        span = max(gw + W, 5 * spacing)
        groups = np.array_split(an.level, 5)                        # one fifth of the spectrum to each bear, bass to the blue
        for i in range(5):
            lvl = float(groups[i].mean())
            x = (st["x"] + i * spacing) % span - W
            x0 = int(x) // 2 * 2
            hop = 0 if quiet else int(round(math.sin(k * math.pi) * (1 + lvl * 2)))
            y0 = floor * 4 - H - hop * 4
            pose = 2 if quiet else (i + st["step"]) % 5             # standing still, they all take the upright pose
            for name, (ramp, val) in zip(("body", "ruff"), self.BEAR_COLOURS[i]):
                cv = Canvas(h, w)
                cv.mask(masks[pose][name], val, x0, y0)
                cv.paint(self, attr=self.fg(val, lvl > 0.5, base=ramp))
        self.put(floor, 0, "▔" * (w - 1), self.fg(0.25, False, base=RADIAL_FG))
        if an.beat > 0.6 and t > st["say_next"] and not quiet:      # now and then, what Bear said about them
            st["said"], st["say_next"] = (self.BEARS_SAY[int(self.rng.integers(len(self.BEARS_SAY)))], t + 4), t + 30
        if st["said"] and t < st["said"][1]:
            msg = st["said"][0]
            self.put(1, max(0, (w - len(msg)) // 2), msg, self.fg(0.95, True, base=SPIRAL_FG))
        self.put(h - 2, 1, ("the bears wait for the band" if quiet else f"steps {st['step']}"), self.fg(0.5, False, base=SPIRAL_FG))

    # ---- wall (the Wall of Sound, 1974)
    # (label, x as a fraction of the width, columns side by side, cabinets tall, first band, last band, ramp)
    WALL = [("BOB", 0.09, 2, 8, 12, 24, "wave"), ("PHIL", 0.25, 4, 12, 0, 12, "star"), ("VOCALS", 0.50, 3, 14, 18, 36, "radial"),
            ("JERRY", 0.68, 2, 9, 14, 30, "spark"), ("KEITH", 0.83, 2, 6, 8, 30, "spiral"), ("DRUMS", 0.94, 1, 5, 36, 48, "rain")]
    WALL_BASES = {"wave": "WAVE_FG", "star": "STAR_FG", "radial": "RADIAL_FG", "spark": "SPARK_FG", "spiral": "SPIRAL_FG", "rain": "RAIN_FG"}

    def draw_wall(self, h, w):
        an = self.an
        t = self.t
        floor = h - 4                                                  # the labels' row; the stage is under it
        st = self.state("wall", h, w, lambda: {"peak": {}, "shake": 0, "lit": 0})
        if an.beat > 0.45:
            st["shake"] = 2
        dx = 0
        if st["shake"] > 0:
            st["shake"] -= 1
            dx = int(self.rng.integers(-1, 2))
        s = self.stroke(h, w)                                          # a cabinet is 4x2 cells at the reference font, 8x4 at half size
        cw, ch_ = 4 * s, 2 * s
        avail = max(4, (floor - 3) // ch_)                             # cabinet rows that fit
        tallest = max(s_[3] for s_ in self.WALL)
        scale = min(1.0, avail / tallest)
        lit_total = cab_total = 0
        # the scaffold behind the wall
        for yy in range(max(1, floor - int(tallest * scale) * ch_ - 1), floor):
            self.put(yy, 1, "│", self.fg(0.15, False, base=RADIAL_FG))
            self.put(yy, w - 3, "│", self.fg(0.15, False, base=RADIAL_FG))
        box = ["└" + "─" * (cw - 2) + "┘"] + ["│" + " " * (cw - 2) + "│"] * (ch_ - 2) + ["┌" + "─" * (cw - 2) + "┐"]
        for label, xf, ncol, tall, lo, hi, ramp in self.WALL:
            base = globals()[self.WALL_BASES[ramp]]
            rows_ = max(2, int(tall * scale))
            width = ncol * (cw + 1)
            x0 = int(w * xf) - width // 2 + dx
            bands = an.level[lo:hi]
            per = max(1, len(bands) // ncol)
            for c in range(ncol):
                lvl = float(bands[c * per:(c + 1) * per].mean()) if len(bands) else 0.0
                key = (label, c)
                st["peak"][key] = max(lvl, st["peak"].get(key, 0.0) - 0.012)
                filled = lvl * rows_
                peak_row = int(st["peak"][key] * rows_ + 0.5)
                for r in range(rows_):
                    yy = floor - 1 - r * ch_                           # the cabinet's bottom row
                    if yy - ch_ + 1 < 1:
                        break
                    xx = x0 + c * (cw + 1)
                    cab_total += 1
                    lit = r < filled
                    if lit:
                        lit_total += 1
                        col = 0.25 + 0.7 * r / max(1, rows_ - 1)
                        for k in range(ch_):                           # grille on the lower half, solid above
                            top = k >= ch_ // 2
                            self.put(yy - k, xx, "▐" + ("█" if top else "▓") * (cw - 2) + "▌",
                                     self.fg(col, top and r > rows_ * 0.6, base=base))
                    else:
                        attr = self.fg(0.6, False, base=base) if r == peak_row and peak_row > 0 else curses.A_DIM
                        for k in range(ch_):
                            self.put(yy - k, xx, box[k], attr)
            self.put(floor, max(0, x0 + (width - len(label)) // 2), label, self.fg(0.8, an.beat > 0.3, base=base))
        # the stage
        self.put(floor + 1, 0, "▔" * (w - 1), self.fg(0.3 + an.bass * 0.3, False, base=RADIAL_FG))
        st["lit"] = lit_total
        self.put(h - 2, 1, f"the Wall of Sound, 1974  ·  {lit_total} of {cab_total} cabinets lit"
                 + ("  ·  PHIL'S QUAD" if an.bass > 0.6 else ""), self.fg(0.5, False, base=WAVE_FG))

    def next_mode(self, step=1):
        self.mode = MODES[(MODES.index(self.mode) + step) % len(MODES)]

    def run(self, idle_exit=None):
        """Draw until a key is pressed that on_key() does not swallow (Esc, normally). Returns the key (or -1)."""
        self.cap.start()
        self.scr.nodelay(True)
        try:
            curses.curs_set(0)
        except curses.error:
            pass
        frame = 1.0 / FPS
        last = 0
        try:
            while True:
                now = time.time()
                if now - last >= frame:
                    last = now
                    self.t = now - self.t0
                    self.frame += 1
                    self.an.update(self.cap.samples())
                    self.hue = (self.hue + 0.002 + self.an.beat * 0.01) % 1.0
                    h, w = self.scr.getmaxyx()
                    self.scr.erase()
                    getattr(self, "draw_" + self.mode)(h, w)
                    title = self.title_fn()
                    foot = f" {self.mode}  ·  {title}" if title else f" {self.mode}"
                    if self.cap.error:
                        foot = f" {self.cap.error}"
                    self.put(h - 1, 0, foot[:w - 1], curses.A_DIM)
                    self.scr.refresh()
                ch = self.scr.getch()
                if ch == -1:
                    time.sleep(0.005)
                    continue
                if ch == curses.KEY_RESIZE:
                    continue
                if ch in (ord("v"), ord("m")):
                    self.next_mode(1)
                    continue
                if ch in (ord("V"), ord("M")):
                    self.next_mode(-1)
                    continue
                if ch in (curses.KEY_UP, curses.KEY_DOWN):    # which way the waterfall runs
                    self.flow = "up" if ch == curses.KEY_UP else "down"
                    continue
                if ord("0") <= ch <= ord("9"):
                    i = (ch - ord("1")) % 10                  # 1-9 then 0 pick the first ten modes
                    if i < len(MODES):
                        self.mode = MODES[i]
                    continue
                if self.on_key(ch):
                    continue
                break
        finally:                 # a kill (or any other exception) must not orphan parec
            self.cap.stop()
            self.scr.nodelay(False)
        return ch


def main():
    import argparse
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import poseidon                       # here, not at the top: the TUI imports this module for Viz alone
    argv = poseidon.pop_host_flags(sys.argv[1:])
    argparse.ArgumentParser(description="The light show on its own, against whatever is playing (--host NAME: on that box).").parse_args(argv)
    host = poseidon.host()
    where = f"{host.name}'s sink" if host else "the sink here"

    def go(scr):
        curses.use_default_colors()
        Viz(scr, title_fn=lambda: f"deadviz standalone, {where}  (v next mode, V previous, 1-9/0 pick, ↑↓ waterfall direction, Esc quits)",
            host=host).run()
    os.environ.setdefault("ESCDELAY", "25")
    if host:
        try:
            host.ensure()                 # shares a running TUI's master, or opens its own
        except OSError as e:
            sys.exit(str(e))
    try:
        curses.wrapper(go)
    finally:
        if host:
            host.close()


if __name__ == "__main__":
    main()
