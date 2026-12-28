# Putting queued videos on YouTube

Channel: ItsVoidz (@itsvoidzz), id UCYLJR00AZNC4i2pUU2zV4EQ. Use the built-in browser in the Claude desktop app, which is signed in to it. Other chats also upload to this channel: never edit, delete or publish a video or draft that is not in `queue.json`.

1. `python3 q.py status` lists what is waiting in posting order: the newest day's ten first, then older leftovers. Each day's ten fresh videos take the 12:00 to 21:00 slots. Leftovers only go in extra slots after that.
2. Open https://studio.youtube.com/channel/UCYLJR00AZNC4i2pUU2zV4EQ/videos/short and check the channel is ItsVoidz. If it asks for a sign-in, stop and tell Ammaar.
3. Create, Upload videos. The box contains `input[type=file][name=Filedata]`.
4. `python3 q.py js N` prints two scripts. Run the first in the page (it loads the files from the `videos` branch), wait until `done` equals N, then run the second to hand them to the upload box.
5. Watch `document.querySelector('ytcp-multi-progress-monitor').innerText`. Studio uploads them one by one as drafts, and each file name becomes the title.
6. "Daily upload limit reached" is YouTube's own limit for the channel (about 11 in 24 hours in December 2026, shared with every other upload). Do not try to get around it. Finish the ones that made it and leave the rest waiting.
7. For each draft: Edit draft. Check the title. Type the description and up to three hashtags including #shorts. Audience: "No, it's not Made for Kids" (Ammaar's choice). Leave paid promotion alone. Open the Visibility step, expand Schedule, set the date and time (London time), take a screenshot to check them, then press Schedule. If the slot has already passed, use Public instead.
8. After each one: `python3 q.py mark ID scheduled "2026-12-24 12:00" YOUTUBE_ID` (the id is in the video link).
9. Reload the Shorts list and check every one shows Scheduled or Public, not Draft.

## Videos marked FIRST
`q.py add --first 2026-12-29 ID` puts a video ahead of everything, not to go out before that day; `q.py status` shows it as "FIRST". On 28 Dec 2026 Ammaar asked for seven anime-style videos to go out ahead of the others: they are already on YouTube, scheduled for 29 Dec at 12:00 to 18:00. So on 29 Dec only 19:00, 20:00 and 21:00 are free of the main ten slots, then 22:00 and 23:00. Always look at `queue.json` for slots already taken before choosing one.

## Notes from 28 Dec 2026
- 22 videos went up in one day with no limit message, so the limit is not always about 11. If YouTube shows the message, stop as described above.
- Studio takes full stops out of titles made from file names: retype the title in the draft.
- The time box is a list. Click it, then click the time in the list. Typing a time and pressing Enter puts it back to 00:00.
