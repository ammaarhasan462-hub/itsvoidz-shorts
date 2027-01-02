# ItsVoidz story Shorts

Everything is drawn, voiced and scored by code: a small 3D renderer in C, a free text-to-speech voice, and music and sound effects generated from scratch. There is no stock footage, no paid service and nothing copyrighted.

## Steps
1. `bash setup.sh` from this folder (installs packages, downloads the voice from GitHub).
2. Read `POSTED.md`, the list of every story so far. Never repeat a plot, twist, main character or title.
3. Write each story as `stories/<id>.py`. Read two or three files in `examples/` first: they are the best guide to the kit.
4. `python3 kit/make.py stories/X.py info` for length and line timings. Aim for 40 to 58 seconds, never 60 or more.
   `python3 kit/lint.py X Y ...` checks every sound cue in a few seconds. Run it before rendering: a cue word that isn't in the shot only fails at render time.
5. `python3 kit/make.py stories/X.py sheet 1` and look at `work/X_sheet.jpg`. Fix the list under "Look for" and preview again (`sheet 2 3,7` = two frames each of shots 3 and 7).
6. `./run.sh X Y ...` renders two at a time, about 11 minutes a pair. Run at most two stories per foreground command, with the 10 minute limit in mind, or in the background while you write the next ones.
7. `./check.sh X Y ...` then look at every `work/X_film.jpg`. To fix one shot in a finished video without redoing it: `python3 kit/make.py stories/X.py patch out/X.mp4 12,14` (only if the words, and so the timing, have not changed).
8. `python3 q.py add X Y ...` (run it in the background or with a 10 minute limit: it uploads every waiting video again, one by one, and must not be cut off halfway) puts the finished videos in the queue and pushes them (title, description and tags come from the story file). Then add a row per story to `POSTED.md` and push.
9. `UPLOAD.md` covers putting queued videos on YouTube.

## Two styles
- `style='stick'`: flat stickman characters in a 3D world, white captions, voice am_michael. Realistic-ish stories, football, comedy, facts with a twist. Title in normal case.
- `style='block'`: toy block people, neon yellow captions, voice am_puck at speed about 1.0. Odd-town stories: "In this town, ..." rule, "See that guy?", "My name's ...", one strange exception, then a dark or funny twist.

Mix every batch: roughly half and half, and across horror, comedy, football or another sport, mystery, riddles, and true facts. Vary the setting, the opening line, the structure and the ending. Do not make ten versions of one template: viewers skip it, and YouTube does not pay for mass-produced, near-identical videos.

## Writing rules
- First line is the hook, under 3 seconds, and it says the strange thing outright. Something moves in the first frame.
- 110 to 165 words. Short spoken sentences. One idea per shot, 12 to 17 shots, 2 to 6 seconds each.
- A turn around the middle and a last line worth rewatching for. No "like and subscribe".
- Everything original. No existing channel's plots or characters, no brands, films, games, real people, real clubs or song lyrics.
- Family friendly: spooky is fine; no gore, no self-harm, no dangerous stunts to copy, no slurs, nothing about real tragedies.
- Any real fact or number in a story must be looked up first. If it can't be confirmed, make it clearly fiction or leave it out.
- Numbers and names the voice might misread: `[286|two hundred and eighty six]` shows the first and says the second.
- If the story says "he" or "she", the character must match.

## The kit in brief
```
from props import *; from make import Story
S=Story(id,title,'stick'|'block',voice=,speed=,music='bright|sneaky|sport|wonder|horror|night',desc=,tags=[...])
S.proper=('nell',)            # names to keep capitalised in block captions
W=World(mood,seed)            # day noon sunset dusk night storm noir alarm indoor office dim desert
W.add(mesh,x,y,z,ry,sc); W.sign(tex,w,h,x,y,z); W.sr=17   # sr = shadow radius around the action
S.shot("words",W,cam,draw,sfx=[(0,'whoosh'),('word-0.2','boom',.8)],hold=.3,flash=,lines=,env=,cap=)
cam = ((eye),(target),fov)  or  (start,end) for a move
def draw(F): F.t seconds, F.u 0..1, F.at('word',n) seconds since that word was said (negative before)
F.who(SPEC,x,z,y=,face=,pose=,ry=,sc=,rot=,talk=True)  SPEC=dict(top=,pants=,hat=,hair=,num=,badge=,tie=,tash=,skin=)
F.add(mesh,T(x,y,z)@RY(a)@Sc(k)) F.sign F.glow F.light F.burst F.puff F.stars F.rain F.snow F.shake F.flash F.fade
```
- `Sc` is scale in story files (`S` is the story).
- Faces: smile neutral happy shock scream angry sad cry deadpan smug worried sleep creepy blank shadow shadowhappy.
- Poses: idle walk run wave point pointside(block) pointup hips shrug cheer scared think cross(stick) hold sit drive dive(stick) save(stick) kick ready(stick) sleep type press(stick) laugh(stick) float(block) sad(block) sneak(block).
- Hats, stick: cap beanie hard police top captain mask spiky bun hairlong comb headset crown. Block: short spiky bun long side cap beanie police top hard crown headset bald.
- Start stories with `from sets import *` (it includes everything in props): ready-made places `townset square city field stadium inside`, helpers `crowd(F) floods(F) warm(F) fire(F,x,y,z) steam(F,x,y,z) local_rain cloudman panel(F,tex,w,h,x,y,z,q) pop(k) flyto(a,b,q,arc) mug(colour)`. See `kit/sets.py`.
- Anime-style block stories: start with `from anime import *` (includes everything in sets): `village dojo torii lans aura slash SW['blue']`, hats `messy messylong`, spec keys `coat trim horns`, faces `cold demon`. Characters, powers and plots must be original, never lookalikes from a real show. See `kit/anime.py`.
- Framing: the picture is about 0.45 x distance wide at fov 44. Two people at x=+-.6 need the camera 5.5 away, three at +-.95 need 6.5, four or five need 7.5.
- Light: keep a front `F.light` near a stickman at .8 or less, or the white face washes out.
- Far-away voice (1 Jan 2027): `S.shot(...,far=(0,2))` makes those word numbers of the shot sound distant and echoing. To make counted seconds last real seconds, give each word its own shot with the same camera and `min=.95`.
- `lathe` rings need `cap=False` (7th argument) or they get filled in with a flat disc.
- Flicker (fixed 2 Jan 2027): a road, pitch or pond laid on top of `ground()` flashes green for single frames. `townset city stadium` now handle it; in your own World call `lower(W)` straight after `ground(W)`.
- New sound 31 Dec 2026: `crunch` (biting a crisp).
- Props are in `kit/props.py`, sounds in `kit/audio.py` (`sfx`), and both are easy to add to.
- People are about 1.8 tall and stand at y=0; the camera usually sits at z 4 to 11, y 1.2 to 2.4, looking down -z.

## Look for
- Heads, hands or signs cut off at the edges, including at the end of a zoom.
- Captions sit at about two thirds of the way down: no sign text or face behind them.
- Faces lit and readable, especially at sunset and night (add `F.light` near the speaker).
- Props hiding faces, characters sunk in the floor, people standing inside walls or furniture.
- The picture shows what the line says at the moment it is said.
- check.sh: 1080x1920, 30 fps, under 60 s, about -14 LUFS, no black, frozen or silent stretches.

## Longer anime style (the `saga/` folder, added 28 Dec 2026)
A second, separate copy of the kit for 60 to 90 second anime stories like the two TikToks Ammaar sent. It does not touch `kit/`, and its spec keys (`coat trim horns`) mean different things, so do not mix the two.
- `from anime import *` then `S=Story(id,title,'block',voice='am_eric',music=[(shot number,'koto|epic|tender|none'),...])`. He picked the am_eric voice from samples. Build with `python3 saga/make.py stories/X.py sheet 1` and `render out/X.mp4`. Start from `saga/examples/`.
- People: `eyes=` gives anime eyes, `wig=` messy wild short2 longa longb pony bob topknot, `robe= coat= cape= horns=2 hood= mark=`. Poses: guard raise slash draw kneel bow. `sw(F,SPEC,x,z,'guard',KATB)` puts a sword in the hand.
- Places: `village mountain dojo bridge shore sea_floor plaza cave`. Effects: `slash aura impact petals embers moon beam circle smoke dragon turtle cat candle`.
- Anyone else who speaks gets their own shot with `voice=` and `capc=YEL` (yellow captions).
- `python3 saga/lint.py stories/X.py` before every render catches wrong sound words and drawing errors.
- Original characters and plots only, or real legends that have been looked up. Never a character, outfit or plot from a real show, and never a show's name in the title or tags.
