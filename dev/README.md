# Test tools and design reference

- `fake-kodi.mjs`: a pretend Kodi box with no dependencies. `node dev/fake-kodi.mjs`, then add 127.0.0.1:8080 (kodi / kodi) in Settings.
- `fake-services.mjs`: pretend Trakt, MDBList and TMDB, with made-up titles. Each can be switched off, and every call is logged. Usage is at the top of the file.
- `pov_contract_test.py`: checks Watchdeck's play links and assumptions against POV's real code, with Kodi and the network stubbed. Nothing is scraped or streamed. Usage is at the top of the file.
- `NEXT.md`: the next approved job. `PLAN.md`: the whole plan.
- `shots/`: the black glass look as built, dark and light, at 390x844. Everything in them is made up (`fake-services.mjs`).
- `design/black-glass/`: the approved look, as screenshots at 390x844, plus the mock-up they came from (`mock-up.dc.html`). It is a reference, not code to import, and doesn't run here. Shows, people and numbers are made up.
