<p align="center"><picture><source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/hero-small-en-dark.svg"><source media="(max-width: 600px)" srcset="assets/hero-small-en-light.svg"><source media="(prefers-color-scheme: dark)" srcset="assets/hero-en-dark.svg"><img src="assets/hero-en-light.svg" width="840" alt="digmen, Software Engineer"></picture></p>

<p align="center"><a href="https://t.me/johny_z">Telegram</a> · <a href="mailto:digmen68@gmail.com">Email</a> · <a href="https://t.me/DigmenDevLogs">Dev log</a> · <a href="README.ru.md">Русский</a></p>

Hi, I'm Johny, from Kyrgyzstan. I've been writing software for money for 4+ years. Mostly backend, in Node.js and NestJS, but I also do the frontend, the mobile app and the server if that's what the project needs.

These days it's mostly Mental, an exam prep platform I'm building with another developer. The rest goes into a browser engine in Rust. It's research: plenty of sites still break in it.

<p align="center">
<a href="https://mental.kg"><picture><source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/mental-en-dark.svg"><source media="(max-width: 600px)" srcset="assets/mental-en-light.svg"><source media="(prefers-color-scheme: dark)" srcset="assets/mental-wide-en-dark.svg"><img src="assets/mental-wide-en-light.svg" width="840" alt="Mental"></picture></a>
<a href="https://github.com/digmen/rust-browser"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/browser-en-dark.svg"><img src="assets/browser-en-light.svg" width="417" alt="rust-browser"></picture></a>
<a href="https://github.com/digmen/vpn-stanok"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/vpn-en-dark.svg"><img src="assets/vpn-en-light.svg" width="417" alt="VPNForge"></picture></a>
<a href="https://github.com/digmen/watch-party"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/party-en-dark.svg"><img src="assets/party-en-light.svg" width="417" alt="Watch Party"></picture></a>
<a href="https://www.crazygames.com/game/meeland-io"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/meeland-en-dark.svg"><img src="assets/meeland-en-light.svg" width="417" alt="Meeland.io"></picture></a>
<a href="https://teztam.com"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/teztam-en-dark.svg"><img src="assets/teztam-en-light.svg" width="417" alt="TezTam"></picture></a>
<a href="https://github.com/digmen/pngify-bot"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/pngify-en-dark.svg"><img src="assets/pngify-en-light.svg" width="417" alt="Pngify"></picture></a>
</p>

Smaller things that are out there:

- [Paper Glide](https://www.roblox.com/games/74598742899396/Paper-Glide), a Roblox game where you throw a paper plane as far as you can
- [MineFun.io](https://poki.com/en/g/minefun-io) on Poki, I worked on the server and the client
- [Tab Vault](https://chromewebstore.google.com/detail/tab-vault/mnianldkcdejcfndhdeocdpojagijbhe) and [QA Autofill](https://chromewebstore.google.com/detail/kdimadojgknhnhflokfiokjnbpcelaai), two Chrome extensions
- [Video Cutter](https://github.com/digmen/video-cutter), a Telegram bot that cuts videos up to 2 GB without re-encoding

<p align="center"><picture><source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/activity-small-en-dark.svg"><source media="(max-width: 600px)" srcset="assets/activity-small-en-light.svg"><source media="(prefers-color-scheme: dark)" srcset="assets/activity-en-dark.svg"><img src="assets/activity-en-light.svg" width="840" alt="Activity graph"></picture></p>

### Client work

The code is private, so just what I did:

- split an old monolith of an online school into NestJS modules, fixed double charges in recurring payments, and cut background requests about 15× by moving from polling to WebSockets
- got a multiplayer game from around 40 to a steady 60 FPS, with 16 players in a room
- connected a company's CRM to 1C, which now produces about 300 documents a month nobody has to type in
- led teams of 4–5 people

### What I use

TypeScript, Node.js, NestJS, PostgreSQL and Redis most of the time. React, Next.js, Vue and React Native for interfaces. Python with FastAPI on Mental, Rust for the engine. PlayCanvas, Colyseus and Roblox for games. Docker, Nginx and plain Linux servers.

### Tic-tac-toe

<!-- game -->
You play X, the bot plays O. Click an empty cell and press Create on the page that opens. The board updates in about half a minute, then refresh.

<p align="center">
<a href="https://github.com/digmen/digmen/issues/new?title=ttt%3A%201&amp;body=Just%20press%20Create%2C%20the%20bot%20will%20do%20the%20rest."><picture><source media="(prefers-color-scheme: dark)" srcset="game/empty-dark.svg"><img src="game/empty-light.svg" width="96" alt="cell 1"></picture></a>
<a href="https://github.com/digmen/digmen/issues/new?title=ttt%3A%202&amp;body=Just%20press%20Create%2C%20the%20bot%20will%20do%20the%20rest."><picture><source media="(prefers-color-scheme: dark)" srcset="game/empty-dark.svg"><img src="game/empty-light.svg" width="96" alt="cell 2"></picture></a>
<a href="https://github.com/digmen/digmen/issues/new?title=ttt%3A%203&amp;body=Just%20press%20Create%2C%20the%20bot%20will%20do%20the%20rest."><picture><source media="(prefers-color-scheme: dark)" srcset="game/empty-dark.svg"><img src="game/empty-light.svg" width="96" alt="cell 3"></picture></a><br>
<a href="https://github.com/digmen/digmen/issues/new?title=ttt%3A%204&amp;body=Just%20press%20Create%2C%20the%20bot%20will%20do%20the%20rest."><picture><source media="(prefers-color-scheme: dark)" srcset="game/empty-dark.svg"><img src="game/empty-light.svg" width="96" alt="cell 4"></picture></a>
<a href="https://github.com/digmen/digmen/issues/new?title=ttt%3A%205&amp;body=Just%20press%20Create%2C%20the%20bot%20will%20do%20the%20rest."><picture><source media="(prefers-color-scheme: dark)" srcset="game/empty-dark.svg"><img src="game/empty-light.svg" width="96" alt="cell 5"></picture></a>
<a href="https://github.com/digmen/digmen/issues/new?title=ttt%3A%206&amp;body=Just%20press%20Create%2C%20the%20bot%20will%20do%20the%20rest."><picture><source media="(prefers-color-scheme: dark)" srcset="game/empty-dark.svg"><img src="game/empty-light.svg" width="96" alt="cell 6"></picture></a><br>
<a href="https://github.com/digmen/digmen/issues/new?title=ttt%3A%207&amp;body=Just%20press%20Create%2C%20the%20bot%20will%20do%20the%20rest."><picture><source media="(prefers-color-scheme: dark)" srcset="game/empty-dark.svg"><img src="game/empty-light.svg" width="96" alt="cell 7"></picture></a>
<a href="https://github.com/digmen/digmen/issues/new?title=ttt%3A%208&amp;body=Just%20press%20Create%2C%20the%20bot%20will%20do%20the%20rest."><picture><source media="(prefers-color-scheme: dark)" srcset="game/empty-dark.svg"><img src="game/empty-light.svg" width="96" alt="cell 8"></picture></a>
<a href="https://github.com/digmen/digmen/issues/new?title=ttt%3A%209&amp;body=Just%20press%20Create%2C%20the%20bot%20will%20do%20the%20rest."><picture><source media="(prefers-color-scheme: dark)" srcset="game/empty-dark.svg"><img src="game/empty-light.svg" width="96" alt="cell 9"></picture></a>
</p>

<p align="center">Visitors 0 · Bot 1 · Draws 0 · last move by <a href="https://github.com/digmen">digmen</a></p>
<!-- /game -->

Want to work together or just ask something? [Telegram](https://t.me/johny_z) is the fastest, [email](mailto:digmen68@gmail.com) works too.
