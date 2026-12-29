# Next job: the black glass look, with fewer taps

**Status: ready to build. The owner approved this on 28 December 2026.** Every decision you need is
here, so this counts as the approved plan: start building, don't ask questions first. If something
doesn't fit the real app, pick the simplest option that keeps the point of it, carry on, and list
it in the pull request. Stop only for something that can't be undone.

## How to run this job

1. `git fetch origin && git checkout -b claude/black-glass origin/claude/next`. This already
   contains pull requests 1, 2 and 3.
2. Read `CLAUDE.md`, then this file, then look at every screenshot in `dev/design/black-glass/`.
   `dev/PLAN.md` has the background. This file wins where they differ.
3. Build in the order below, in small commits, and push as you go.
4. Test as described at the end.
5. Open one pull request to this fork's `main` (use `gh api`, not `gh pr create`). Because the
   branch contains 1 to 3, say at the top that merging this one brings in all four.
6. Never merge, and don't touch or message the original repo (`aLderzz/watchdeck`).

## What the owner asked for, in his words

1. "Colour theme focus more black & grey background / red and white text."
2. Glass: "I agree with this, factor this in."
3. "Just soften the edges of the images."
4. "Reduce the impact on my eyes!"
5. "Don't mind scrolling, I do mind multiple clicks on buttons and menus."

Also from him: **don't change the Kodi remote from the original**, no yellow or orange in the
colours, keep the six bottom tabs with their symbols, pictures in the calendar, posters that grow
into their page when tapped, text sizes are fine as they are, and light and dark modes.

The screenshots show the look and layout to match. `mock-up.dc.html` is the source they came from:
take values from it, don't import it. It doesn't run here, and its titles and people are made up.

## 1. Colours

Components already use the theme variables in `src/routes/layout.css`, so change them there. Rename
any that no longer make sense (yellow page, teal, peach). No hex values in components.

| Use | Dark | Light |
| --- | --- | --- |
| Page | `#121214` | `#e6e6e8` |
| Solid panel (sheets, remote buttons) | `#212124` | `#f4f4f5` |
| Raised, placeholders, empty calendar days | `#2c2c30` | `#dcdcdf` |
| Glass panel | `rgba(32,32,35,.74)` | `rgba(247,247,248,.8)` |
| Glass edge, 1px | `rgba(255,255,255,.09)` | `rgba(0,0,0,.08)` |
| Buttons on top of artwork | `rgba(20,20,22,.86)` | `rgba(247,247,248,.94)` |
| Bottom bars | `rgba(20,20,22,.88)` | `rgba(240,240,242,.92)` |
| Text | `#e4e4e6` | `#242427` |
| Softer text | `#aeaeb3` | `#56565c` |
| Lines, 1px | `#3b3b40` | `#c6c6ca` |
| Red text (dates, "New", progress bars) | `#ec6b6b` | `#a3282e` |
| Play buttons and tags, with text on them | `#a8353a`, `#f6eeee` | `#a8353a`, `#ffffff` |
| Selected tab or option, with text on it | `#36363b`, `#f08383` | `#d0d0d4`, `#8f2026` |

- **Red means play, a date, or selected.** Don't use it for decoration. Errors also need words or
  an icon, since red alone no longer says "error".
- **Setting:** Light, Dark or Match phone. Default is **Dark**. Keep it in a cookie like
  `watchdeck_spoilers` (`watchdeck_theme`), set the attribute on `<html>` on the server so there is
  no flash, and set `color-scheme` and `theme-color` to match. Fix the yellow in `src/app.html` and
  `static/manifest.webmanifest`.
- Small text needs a contrast of at least 4.5:1, measured on glass with bright artwork behind it.

## 2. Glass and pictures

- Behind each page: the artwork of what it's about (the Up next show on Home, the title on its own
  page, what's playing in the player), blurred about 44px, mostly grey (`grayscale(.72)`), at 24%
  opacity, and fixed while the page scrolls. Use a small image size already loaded for the page. No
  artwork: just the page colour.
- **Panels are only see-through fills.** The backdrop is already blurred, so don't put
  `backdrop-filter` on them: it makes scrolling slow on phones. Use it only on the bottom bars.
- Each section sits on one panel: 18px corners, 12px from the screen edge, 12px apart, 14 to 16px
  inside.
- Pictures: 10 to 12px corners. The big picture on Home and in the player fades into the page at the
  bottom with a mask.
- Softer on the eyes: artwork at `brightness(.88) saturate(.8)`, no pure white or black, nothing
  heavier than weight 600, 1px lines, no filled blocks of bright colour.
- Typeface: **DM Sans** 400, 500 and 600, bundled like Barlow is now (latin and latin-ext, with its
  licence). Remove Barlow and Barlow Condensed. Headings are 20px on panels and about 27px for page
  titles. Keep other text sizes.

## 3. Fewer taps

| To do this | Now | Should be |
| --- | --- | --- |
| See cast and info while watching | Open player, then Cast and info | Scroll down in the player |
| Stop from the bar | Open player, Stop, confirm | Stop on the bar, no confirm |
| Watch something on your watchlist | More, Watchlist, title, Play | Play on Home |
| Change light or dark, or hide spoilers | More, Settings, scroll | More |
| See your history | More, History | More |

- **Home's default is five sections:** Up next, Continue, Coming up, Your watchlist, Trending.
  - Continue: tapping the picture's play button plays, tapping the name opens the page.
  - **Coming up** takes in This week: a seven-day strip with the poster on each day that has
    something, then the next four with a wide picture. Tapping a day filters the list, tapping it
    again clears it. More than one title on a day: show the first poster and a small count.
  - **Your watchlist** is a new Home section: posters with a play button, released titles only, with
    12 at most.
  - Pick for tonight, Start a film and This week leave the default but stay available in Edit Home.
    **A Home someone has already edited must stay exactly as they left it.**
- **Player:** one scrolling page with picture, controls, subtitles and audio, cast, then the summary.
  Remove the Cast and info button and its separate screen. Actors still open their own page, and Back
  returns to the same place in the player.
  - Loading stays as built: `loadInfo` runs once when the player opens, is held in memory only for
    the title on screen, and is dropped when it changes or stops. Nothing goes on disk and nothing is
    added to the 2-second poll. Keep the Kodi fallback names, guest stars and errors. Load guests
    only when the cast scrolls into view.
- **Bar while playing:** pause and stop, both at least 44px. No confirm on stop or next in the player
  or the bar. The remote keeps its own confirm.
- **More** becomes a page, not a pop-up: light or dark, hide spoilers, links to Up Next, Watchlist
  and all Settings, then recent history with a link to the rest. Reuse what those pages already load.
- **Calendar:** the month grid with posters filling the days comes first, and the list with pictures
  sits underneath on the same page. Tapping a day filters the list. Keep the existing month arrows
  and filters.
- Tapping a poster grows it into the title page. Use the browser's View Transitions through
  SvelteKit's `onNavigate`, about 300ms. Skip it where unsupported or when the phone asks for reduced
  motion.
- Poster cards show the picture, title, one tag at most, and the + (or play). Everything else stays in
  the hold-down menu.

## 4. The remote stays as the original

`src/routes/remote/+page.svelte` must match the original version (`git diff origin/main -- src/routes/remote`)
in layout, buttons, sizes and behaviour. **The only differences allowed are colour classes.** Step 1
changed two things to put back: the "Remote" heading, which it hides on phones, and the small button
labels (`text-[11px]`, now `text-xs`). If the phone header repeats the page name there, hide the
header's copy, not the remote's.

## Not in this job

- **"I've watched this" for whole shows.** It's in the mock-up, but it needs the save-and-retry work
  in step 3 of `dev/PLAN.md`. Leave the button out rather than adding one that does nothing.
- Trakt's live watching numbers, friends' activity, and any other colour themes.

## Testing

- `npm run check`, `npx eslint src`, the format check, and `npm run build`, all clean.
- The built app at 390x844 with `dev/fake-services.mjs` and `dev/fake-kodi.mjs`, on **both** Trakt and
  MDBList, in **both** light and dark. Go through every tab, a title, an actor, the player and the
  remote. No script errors and no sideways scroll.
- Also try: nothing playing, no Kodi box, an empty watchlist, no artwork, a very long title, TMDB
  switched off, and a Home that was edited before this change.
- Count the calls in the pretend services' log before and after. Opening Home must not make any more
  requests to Trakt or MDBList than it does now.
- Compare the server's memory after the same tour with the branch you started from. It has to stay
  suitable for a Raspberry Pi 4.
- Search the built CSS for the old yellow (`#ffdf6b`), teal and peach.

## When it's done

- Update `CHANGELOG.md`, the README's Upcoming list and `ROADMAP.md`.
- In the pull request, in plain words: what changed, what was tested, **what wasn't** (it won't have
  been on a real Pi, Kodi or phone), anything you decided yourself, and dark and light screenshots of
  Home, the player, Calendar and the remote. Keep screenshots in `dev/shots/`.
- Finish by telling the owner in a few lines, with the pull request link. He checks it on the real Pi.

## After this one

Step 3 of `dev/PLAN.md`: "I've watched this" and the queue for when Trakt or MDBList is down. Don't
start it: its brief replaces this file when it's ready.
