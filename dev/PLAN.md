# Fork plan

The agreed plan for this fork of `aLderzz/watchdeck` (MIT, forked at 0.10.0, 9a2b24a). `CLAUDE.md` applies, including one feature per session, a branch per feature, and asking before merging. Where the two differ, this file wins: this fork's owner tracks with **Trakt**.

Steps 0 and 1 are approved to build. For later steps, propose a short plan first.

## The setup
- Target: a Raspberry Pi 4 or 5 on LibreELEC. **Support and test for both.** **Everything must work on both Trakt and MDBList.** Where a service can't supply something, hide it.
- Leave the original repo alone. Before any release, give the fork its own add-on ID and repository, or an official update could overwrite it. The ID also appears in `service.py` and `HELPER_ID` in `server/kodi.ts`.
- The owner does the final check on the real Pi, and approves every merge.

## Design
"TV guide": see `dev/design/` for Home (Guide), Now playing, Cast and info (Info) and Actor.
- Yellow #ffdf6b, navy #1b1f4b, pink #ff6f82, teal #8fd0c6. Barlow Condensed 700 for headings, Barlow for text. Bundle the fonts with the app.
- Colours are hard-coded (red in 30 files, zinc 550+ times). Move them to theme variables in `layout.css` first.
- Tabs: keep Home, Discover, Search, Calendar, Remote and More, with their symbols (the owner's decision after seeing step 1; the mock-ups show words). Remote is in Now playing too.
- Keep Edit Home working. "Coming up for you" is new on Home.

## Build order
0. **Memory fix.** Already on the branch `claude/clear-expired-titles`: expired TMDB titles were never freed. Run the checks on it, then open a pull request to this fork's `main`.
1. **New look and one-tap +.** On every poster: + adds to the watchlist and turns into a tick at once, with Undo. A show already being followed shows a tick, not a +.
2. **Cast and info while watching.**
   - Real time only: nothing on disk, and hold only the title on screen. Drop it when the show changes or playback stops.
   - `/api/kodi/now` already calls `getTitle` for the poster, and that answer has the summary and top 15 cast. Reuse it: no extra call. Don't add cast to the 2-second poll; load it on tap.
   - Without an in-memory copy of the current title, the poll would call TMDB every 2 seconds.
   - Tapping an actor makes one live call (`person/{id}` with `combined_credits`), not kept after the page closes. "You've seen them in" comes from watched IDs already loaded.
   - Guest stars cost one call per episode. No TMDB ID from Kodi: hide the button. Show the series summary, not the episode's (spoilers).
3. **"I've watched this" for shows**, as a backup when tracking fails: whole show, up to a season, or latest episode. Trakt then puts new episodes in the calendar itself; don't add watched shows to the watchlist, as Trakt removes them again.
   - **Outage queue**, also used by +: save the change on the Pi first ("Saved, waiting for Trakt"), and retry while the app is in use.
   - Keep the time it was tapped. `episodes-watched` has no `watchedAt` today, so add one.
   - Check whether it's already recorded before resending. `send()` is deliberately never retried, to avoid double plays.
   - Queue per account, with no keys or tokens in the file. Write only on a change.
   - Check: can Trakt and MDBList supply an episode list when TMDB is down?
   - **Proposed safety net (ask the owner before building):** POV marks an episode watched at 80%, tries Trakt once, and swallows a failure. The server could notice an episode pass 80%, check a few minutes later that the tracker has it, and queue it if not. Check first, or it doubles up with POV or the Trakt add-on. MDBList keys live only in the phone's cookie, so that case waits until the app is open.
4. **Later:** Trakt's "watching now" numbers (sent with trending, currently discarded), then friends' activity if Trakt's API and limits allow it.

## Testing
- `npm run check`, `npx eslint src`, `npm run build`, then the built app at 390x844.
- `dev/fake-kodi.mjs` is a pretend Kodi with no dependencies: play, pause, seek, subtitles, stop, no TMDB ID, and box down. Usage is at the top of the file.
- `dev/pov_contract_test.py` runs POV's real code (6.12.16, https://github.com/kodifitzwell/repo) with Kodi and the network stubbed; nothing is scraped or streamed. 4 of 4 pass: play links are accepted by the add-on and POV; an episode reaches Kodi with the show's TMDB ID, season, episode and cast; a film with its ID; and a failed Trakt save is tried once and lost. It needs the links from `povQuery` as JSON. Rerun it when POV updates.
- POV gives Kodi the cast (names and roles, no TMDB person IDs), so `Player.GetItem` with `cast` should work as a fallback list when TMDB is down. Confirm on a real Kodi. Those names can't open an actor page.
- Still to build: stand-ins for Trakt, MDBList and TMDB that can be switched off, and a memory and disk-write run on a GitHub ARM machine with the 192 MB limit.
- **Pi 4 and Pi 5:** both should use the same 64-bit ARM build on LibreELEC 12, so one ARM run covers whether it works. The Pi 4 is slower, so repeat the run with the processor throttled and treat that as the pass mark. Neither run proves real Pi speed, video playback or POV.
- Tested so far, outside the app: its own `server/kodi.ts` against the pretend Kodi (5 of 5 pass); the memory fix (300 expired titles went from 53 MB held to nearly none, and the library fallback still works). **Not yet run:** type check, lint, build, or anything on a Pi.

## Small thing spotted
Settings says the library is kept for 15 minutes. Since 0.9.0 it's a day, with a change check every 5 minutes.
