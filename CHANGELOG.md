# Changelog

## 3.2.5

- Final pre-submit audit: README updated to current features
  (live converter, TapeOut hub, campaigns, history videos, games,
  TapeAI), stale "calculated offline" converter text corrected,
  repo description refreshed. Full QA pass: all views/tools/games
  at 4x CPU throttle (~60 fps), links/assets verified live.

## 3.2.4

- Deep game-lag fix after extended simulated play of every game:
  Ryan vs Blonskr arena pre-rendered to an offscreen canvas (per
  frame only drawImage + fighters + particles), circular profile-pic
  head sprites cached once, zero shadowBlur in Fight and Run,
  particles capped at 40, fixed-timestep logic with dt clamp for
  Fight and Run, AI decisions throttled to every 3rd tick with
  movement continuation, cached health-bar gradients and blast
  sprite, no per-frame allocations in game loops.
- Ryan BEM Run scenery pre-rendered (sky/moon/pagodas/road), skyline
  as a tiling strip, buildings and obstacles as cached sprites.
  Measured headless (390px, 4x CPU throttle, 20s scripted play):
  Fight 58.9 -> 59.9 fps, Run 42.5 -> 59.2 fps (p95 33.4 -> 16.8ms);
  Circuit Rush, BEM Miner and Quiz steady 60 fps.

## 3.2.3

- Game lag fix + full-site QA: adaptive quality (frame-time
  monitoring drops particles/shadowBlur/background detail on slow
  phones, recovers when fast), cached static gradients, solid fills
  instead of per-frame gradients, particle caps, HUD DOM writes only
  on change, BEM Miner upgrade list rebuilt only when affordability
  changes, canvas contexts cached, games auto-pause when the tab is
  hidden and resume in place, countdown timer skips hidden tabs,
  live-price fetch failure backoff (30s).
- QA fixes: games-hub best scores now actually save for Fight,
  Circuit Rush and Quiz; Miner best reads lifetime correctly;
  remaining cartoon emoji in TapeAI answers, quiz, link checker and
  campaign cards replaced with professional geometric marks.

## 3.2.2

- Ecosystem project cards now use real X profile pictures
  (docs/assets/projects/*.jpg) instead of letter monograms;
  TapeRelay/TapeXNOME keep monograms (no confirmed handle).
  Home TapeOut Campaign button uses navy-on-cream official logo.
  Cartoon emoji icons removed site-wide (headings, hints, quick
  links, history lead-ins, countdown, game UI).

## 3.2.1

- People of TapeOut now uses the real X profile pictures
  (docs/assets/people/*.jpg, 256px) in large round ringed
  avatars instead of drawn cartoon characters. Ryan BEM Run and
  Ryan vs Blonskr use the same real profile pictures as the
  character heads (Ryan red/gold, Blonskr navy/orange outfits),
  replacing cartoon faces. Gameplay and controls unchanged.

## 3.2.0

- TapeOut view rebuilt as the main hub: live $BEM price card
  (DexScreener), stats, quick links, 5-step how-it-works,
  NAND/LATCH explainer, ecosystem grid (15 projects with category
  tags and X handles), people cards (Blonskr, Martian Ryan,
  BruceBlue, Felix Wu, Kevin, Redwanul) with character avatars,
  and an FAQ accordion. Numbered eyebrow removed. Gate builder
  and emission chart kept. EN/বাংলা/中文 throughout.

## 3.1.0

- Coin converter now uses real official coin logos (color SVG icon
  files in docs/assets/coins/ for BTC, ETH, BNB, SOL, XRP, DOGE,
  ADA, TRX, LINK, USDT, USDC; TapeOut bowtie for BEM) in the coin
  selector, live-price card and result, replacing hand-drawn
  cartoon-style marks. Coin names added under symbols; exchange
  emoji marks replaced with clean monograms.

## 3.0.1

- Coin converter price is now read-only: only the live price
  auto-fills (plus Refresh); manual price typing/MANUAL mode
  removed. If the live fetch fails, an OFFLINE notice shows and
  the last known (or fallback) price stays displayed read-only.
  Amount remains editable. Localized EN/Bangla/Chinese.

## 3.0.0

- Coin converter live upgrade: 12 coins (BEM, BTC, ETH, BNB, SOL,
  XRP, DOGE, ADA, TRX, LINK, USDT, USDC) with brand logos in a grid
  selector; live USD price auto-fills from the CoinGecko public API
  ($BEM via DexScreener's PancakeSwap pair on BNB Chain) with a LIVE
  badge, 24h change and updated time. Manual price editing pauses
  auto-fill until a coin re-tap or Refresh; offline fallback keeps an
  editable price with a clear notice.
- Fee area replaced by an exchange/wallet comparison list (MEXC,
  OKX, Binance, Bybit, KuCoin, PancakeSwap, Trust Wallet, MetaMask
  Swap) sorted cheapest first with typical approximate fees; picking
  one shows the fee amount, what you receive, and how much less than
  the cheapest option. Localized EN/Bangla/Chinese.

## 2.9.0

- Professional upgrade of every tool interior: new gradient logo
  headers with subtitles for Scam-link checker, Coin converter,
  Glossary, Scam checker, Games and Circuit simulator.
- Link checker: reason cards with points, example chips, clear
  button and recent-checks history. Converter: coin selector pills
  (USDT/BTC/ETH/BNB/BEM), swap button, quick amounts, approximate
  example rates. Glossary: A-Z jump bar and difficulty tags.
  Scam checker: tappable red-flag checklist, risk gauge, reason
  cards and safety tips. Games hub: artwork scenes and best-score
  pills. Circuit simulator: animated signal diagram, pro input
  buttons, styled truth table and an in-panel NAND gate builder.
- History: the two non-playing "Watch on X" cards were replaced
  with real videos hosted on the site — TAPELIQUID how-to by
  @AB_geniuss at the TAPELIQUID entry and TapeFly by
  @fruitfly_world at the TapeFly entry. All 4 history videos now
  play in-page (local MP4 + poster, creator credit and source).

## 2.8.2

- History videos are now hosted on the site itself
  (docs/assets/videos/, same domain as the page) with local poster
  images and a native video player, so they visibly load and play
  on phones where the X/Twitter CDN was blocked. Creator credit and
  source links to the original X posts are kept.

## 2.8.1

- History videos now sit inside the timeline story at the matching
  entry (explainer with the protocol, TapeSwarm with TapeSwarm,
  grants and TapeGit posts with their entries) with localized
  lead-in lines; the separate bottom video section was removed.

## 2.8.0

- History videos fixed: the two posts that contain real video
  (Vexora explainer, Blonskr TapeSwarm) now play in-page with a native
  video player (direct MP4 + poster, credit/source kept); the two
  text/image posts clearly open on X instead of a blank embed.
- Ryan BEM Run pro upgrade: countdown, pause, slide-under signs,
  dodge crates, combo multiplier, coin particles, parallax city,
  speed lines, animated lean/bob, game-over panel with best score.
- Ryan vs Blonskr pro upgrade: larger fighters, idle/walk/attack
  animation, impact particles, screen shake, hit flash, combo
  counter, TapeOut Blast special meter + projectile, AI difficulty
  ramp, round intro, health-bar damage ghost, crowd + lantern arena.

## 2.7.0

- TapeOut History page professionally redesigned: removed the
  "04 / HISTORY" eyebrow, added a hero panel with the TapeOut mark and
  a stats strip (21M hard cap, 7,200/day, NAND + LATCH, BNB Chain),
  polished timeline cards with SVG icon nodes (no emoji), all in
  EN/বাংলা/中文.
- Five more verified history entries (13 total): TapeSwarm announced
  Nov 30, 2026 by Blonskr, cross-chain expansion, Fab X mining $FAB
  7,200/day on X Layer, TAPELIQUID (first TapeOut DEX, Accelerate
  winner), and the TapeFly play-to-earn game.
- New "Watch the story" videos section: four real X posts (Vexora's
  TapeOut explainer, Blonskr's TapeSwarm announcement, developer
  grants, TapeGit campaign) as premium play cards. Tapping loads the
  X embed lazily (no autoplay); every card credits its creator with a
  "Source on X" link.

## 2.6.0

- Games hub now has five playable games (no more "Coming soon" slots),
  all original canvas/JS inside the site — no external games or embeds.
  Mobile touch + keyboard, EN/বাংলা/中文 labels, score, game over /
  restart, Back to Games, and games pause when you leave the panel.
- Ryan BEM Run: Temple Run-style endless runner through a Chinese city
  street (lanterns, pagoda roofs, neon signs) — Ryan (rainbow skin,
  white hair with purple streaks, black cat-ear MARS cap, fangs, gold
  chain, TapeOut tee) changes lanes and jumps, collects gold $BEM
  coins and dodges barriers as speed rises. Best score saved.
- Ryan vs Blonskr: 1 vs 1 fighting game — health bars, punch / kick /
  block / jump, simple AI opponent (hooded builder with bowtie logo),
  best-of-three rounds and a winner screen.
- Circuit Rush: timed NAND puzzle — cycle gate types (NAND/AND/OR/XOR)
  so the output matches the target; levels add gates, hints cost points,
  a wrong tape-out costs 5 seconds.
- BEM Miner: tap the circuit chip to mine $BEM, buy NAND / LATCH /
  Circuit NFT miner / TapeOut rig upgrades, orbiting coins show your
  rate, and Tape Out prestige resets the rig for a permanent +50%
  bonus. Progress saved in localStorage.
- Deep links #game-run, #game-fight, #game-circuitrush, #game-miner
  open and start each game directly.

## 2.5.3

- Campaigns page: removed the "03 / CAMPAIGNS" eyebrow; professional
  polish — larger display heading, cleaner intro, Sora card titles,
  refined spacing/hierarchy, pill source buttons, hover lift.

## 2.5.2

- Tools page names: replaced Syne with clean, readable Sora semibold/
  bold, proper size and line-height, no mid-word breaks — names fit
  one or two clean lines. Colorful cards unchanged.

## 2.5.1

- TapeOut Campaign button now uses the other official TapeOut logo:
  navy bowtie mark (#192b53) on a cream rounded square (#f4f3ef),
  the tapeout.net version. The TapeOut button keeps the white/black
  affiliation badge.

## 2.5.0

- Tools page fully redesigned: featured wide Scam-link checker card
  with green/red lights, asymmetric numbered cards (01-06) with
  per-tool accent colors, larger gradient icon tiles, dot patterns
  and Syne display font for tool names. Icon + name only.
- "Quiz game" tool renamed to "Games" (localized EN/বাংলা/中文) with
  a new Games hub: Quiz game card plus three "Coming soon" slots so
  more games can be added later. New gamepad icon.
- TapeAI bubble is ~20% smaller and draggable anywhere on screen
  (touch/mouse, Binance-style): snaps to the nearest edge, position
  remembered in localStorage, tap opens chat, drag does not.

## 2.4.1

- TapeOut Campaign button now uses the original TapeOut logo:
  white rounded square with the black bowtie mark (same as the
  affiliation badge), replacing the navy-on-cream variant.

## 2.4.0

- TapeAI floating agent widget on every view: gold bubble with the
  TapeOut mark (Binance-app style), premium chat panel (bottom sheet
  on mobile), suggestion chips and typing indicator.
- Offline rule-based brain (no external API) answering in the current
  site language (EN/বাংলা/中文): TapeOut, $BEM, Proof of Design,
  NAND/LATCH, mining steps, TapeGit + live campaigns, scam/link
  safety, glossary terms, converter, history, Blonskr/Redwanul.
  No financial advice or price predictions; disclaimer in greeting.

## 2.3.1

- Premium hero typography: larger Bricolage headline with an
  italic Fraunces serif accent on "simply.", a short elegant
  localized tagline (EN/বাংলা/中文) under the headline and a
  small TapeOut-mark ornament. Clean, no clutter.

## 2.3.0

- Home hero now has four premium buttons in a 2x2 grid: TapeOut
  Campaign, TapeOut, Tools (tools logo) and TapeOut History
  (history mark). Tools opens the Tools grid view.
- New TapeOut History view: premium timeline of the TapeOut story
  from Behemoth (Aug 15, 2026) through $BEM launch, the Accelerate
  hackathon, ecosystem growth and the TapeGit Holiday Giveaway to
  upcoming Builder Camp / Hacker House (Jan 2027). Fully localized
  EN/বাংলা/中文, Home button, nav History, #history deep link.

## 2.2.3

- Home page no longer shows the six tool cards (Tools view grid
  unchanged, nav Tools still works). Home is now nav, headline,
  TapeOut Campaign + TapeOut buttons and X/Telegram socials at
  the bottom, with a larger balanced hero so it does not look empty.

## 2.2.2

- Tool card order (home + Tools grid): Scam-link checker first,
  Coin converter second, then Glossary, Scam checker, Quiz game,
  Circuit simulator.

## 2.2.1

- Tools view restructured: tapping Tools now shows only the six
  tool cards (custom SVG icon + name, like the home page) — the
  horizontal tab bar is gone. Tapping a card opens that one tool
  alone with Back to Tools + Home buttons; home cards open the
  tool panel directly. Card names and Back button localized
  EN/বাংলা/中文. Fixed duplicate SVG gradient ids so card icons
  render in every view.

## 2.2.0

- New TapeOut Campaign view: all 18 researched ecosystem campaigns
  (live with countdowns, ongoing, past) with status pills, rewards,
  deadlines, organizers and official source links; All/Live/Ongoing/
  Past filters; UI localized EN/বাংলা/中文. Own design.
- Hero "Try the tools" button replaced by a gold TapeOut Campaign
  button carrying the official tapeout.net navy-on-cream mark;
  X/Telegram social pills moved to the bottom of the home page.

## 2.1.5

- Premium hero typography (Bricolage Grotesque; heavier BN/ZH
  headline weights), larger TapeOut logo beside the wordmark.
- Replaced the byline with X (@RedwanulWeb3) and Telegram
  (@redwanul777) social pill buttons with real brand logos.
- Tool cards now show only a custom SVG icon and the tool name
  (descriptions removed), with Space Grotesk name typography.

## 2.1.4

- Added the real TapeOut bowtie logo beside the "Redwanul."
  wordmark in the top nav/header.

## 2.1.3

- Replaced the generic chip icon on the TapeOut button with the
  real TapeOut logo (official mark from tapeout.net: navy bowtie
  of two outlined chevrons on cream), also shown in the TapeOut
  view header.

## 2.1.2

- Removed the GitHub entry points from the website (hero
  "View on GitHub" button and nav GitHub link) at the owner's
  request — repository links will be shared in his X post instead.
  Footer docs links replaced with plain language text. In place
  of the hero button, a premium TapeOut button with an inline
  chip/circuit SVG logo opens the TapeOut view.

## 2.1.1

- Bug fix: tapping Tools could show a black/blank screen on phones.
  The tools view is ~6000px tall and had a transform/opacity entrance
  animation (nested on view + panel) plus a backdrop-filter nav;
  low-end Android GPUs paint that oversized animated layer black.
  Removed view/panel entrance animations and the nav blur — content
  now paints instantly. showView/showTab hardened.
- Clear **Home / হোম / 主页** button at the top of the Tools and
  TapeOut views, plus a Home link in the nav.

## 2.1.0

- App-like views: HOME (hero + feature cards, fits one screen),
  TOOLS and TAPEOUT are separate views reached by tapping cards/nav;
  the home page no longer scrolls down into everything. Logo returns
  home, active nav is highlighted, #tools / #tapeout deep links work.
- Hero cleaned up: eyebrow badge, subtitle paragraph and stats strip
  removed. Scroll fixed: no global smooth-scroll or snap, native
  touch scroll speed, view switches start at the top.

## 2.0.0

- Website language switcher: a prominent **EN | বাংলা | 中文** pill
  toggle in the sticky nav (visible on mobile). Selecting a language
  switches the entire site to that language only — hero, tools,
  glossary (44 terms per language), quiz, checkers, TapeOut section
  and footer — instead of mixed languages side by side.
- Automatic language on first visit from the browser language
  (`zh*` → 中文, `bn*` → বাংলা, otherwise English); no geo-IP calls.
  A manual toggle choice overrides and is remembered in localStorage.
- Bangla README, TapeOut guide and glossary docs restored; READMEs
  updated to EN / বাংলা / 中文. All tools unchanged in behavior and
  verified in every language.

## 1.9.0

- Project is now English + Simplified Chinese bilingual. Bangla was
  removed everywhere: website UI and glossary display, CLI output,
  glossary/link-checker data fields, and the Bangla README, TapeOut
  guide and glossary docs (deleted). All 44 terms and every tool
  (link checker, scam checker, converter, quiz, gate builder,
  emission chart, NAND/LATCH) are unchanged in behavior.

## 1.8.0

- Web demo returned to the v1.6.1 dark design (the v1.7.0
  fabrication-sheet look was rejected in review) and polished to a
  premium standard: Sora/Inter/JetBrains Mono type system, refined
  hero with grid glow and stats strip, gradient feature cards with
  icon tiles and hover lift, pill buttons, consistent 20px radius
  and soft shadows throughout.
- TapeOut feature area from v1.7.0 kept and restyled into the dark
  design: 5-step process, verified spec grid, NAND gate builder
  with live truth table and signal diagram, $BEM emission/halving
  chart. All tools unchanged and verified.

## 1.7.0

- Web demo design system rebuilt as a "fabrication sheet": warm paper,
  ink and copper, blueprint grid, monospace spec labels, numbered
  sections, a NAND+LATCH chip-die diagram and ruled index rows instead
  of generic cards/gradients/emoji icons. All tools unchanged.
- TapeOut section upgraded into a feature area: 5-step tape-out
  process (design → build → tape out → Circuit NFT → mine $BEM),
  verified spec grid (21M cap, ~7,200/day, ~4yr halving, BNB Chain),
  an interactive gate builder (NOT/AND/OR/XOR wired from NAND only,
  live truth table + signal-path diagram), and a $BEM emission /
  halving chart synced to the emission calculator.

## 1.6.1

- Fixed mobile scrolling on the web demo: removed scroll-reveal hiding
  (tall sections on phones could stay invisible, leaving blank dark
  areas), added scroll offset so the sticky nav no longer overlaps
  anchored sections, and tightened mobile spacing. Content is now
  visible by default; no tool logic changed.

## 1.6.0

- Web demo expanded to a full advanced site: sticky blurred nav,
  animated gradient hero, animated stat counters, feature cards, and
  seven tool tabs — full 44-term glossary search with category filter,
  scam checker, scam-link checker (twin green/red lights, proportional
  bar, big percentage, auto-check on paste), coin converter calculator,
  quiz mini-game, NAND/LATCH circuit simulator, and a TapeOut emission
  calculator. Premium dark theme, mobile responsive, trilingual.

## 1.5.3

- Web demo status design: twin indicator lights side by side — the
  green light glows for a good result, the red light glows (pulsing)
  for a bad one, the other stays dim — plus a proportional fill bar
  (full green when good, red filled by how bad it is, full red at
  worst) and a big percentage number. Applied to both checkers;
  logic and risk scores unchanged.

## 1.5.2

- Web demo: big clear status banner on both checkers — green ✓
  "Looks OK" for score 0, yellow ⚠ "Be careful" for some warning
  signs, glowing red 🚨 "DANGER" for high risk — with English, Bangla
  and Chinese text, so a good result is obvious instead of blank.
  Checking logic and risk scores are unchanged.

## 1.5.1

- Web demo UX fix: the scam checker and scam-link checker now run
  automatically as you paste or type (no button press needed), Enter
  also triggers a check, the result area shows placeholder guidance
  before checking, and explicit checks scroll the result into view on
  mobile. Checking logic and risk scores are unchanged.

## 1.5.0

- New **scam-link checker** (`redwanul-toolkit link-check <url>`): offline
  analysis of a link's address — lookalike/typosquat brand domains,
  punycode and homoglyph hosts, raw IP addresses, URL shorteners,
  suspicious domain endings, brand names hidden in subdomains/paths,
  free-hosting pages, lure words, @ tricks and unusual ports — with a
  0-100 teaching risk score and explanations in English, Bangla and
  Chinese. It never visits the link, and a low score is never a safety
  guarantee.
- Web demo redesigned as polished interactive tabs (Glossary / Scam
  checker / Link checker / Circuit simulator) with animated tab
  indicator, panel transitions, feature cards, scroll reveal, hover
  effects and risk-score meters; the link checker runs in the browser
  with the same rules and scores as the CLI.
- 27 unit tests + doctests.

## 1.4.2

- Professional headline typography: redesigned web-demo hero (Inter +
  Noto Sans Bengali/SC, eyebrow badge, large tight-tracked headline with
  gradient accent, subtitle, CTA buttons, stats row) and centered title
  blocks with badges/tagline across the English, Bangla and Chinese
  READMEs.

## 1.4.1

- Final QA: regenerated all visuals (social preview, architecture, demo
  PNG/GIF, safety poster PNG/PDF) with correct Bengali + Chinese fonts —
  trilingual taglines everywhere, Chinese lines on the safety poster, no
  clipped text or missing glyphs.
- README feature tables converted to lists so they read well on narrow
  phone screens (all three languages).
- Web demo mobile polish; glossary doc title/language links corrected.

## 1.4.0

- Simplified Chinese localization: `README.zh.md`, full Chinese TapeOut
  guide (`docs/tapeout-guide.zh.md`), and Chinese glossary
  (`docs/glossary.zh.md`) generated from code data.
- All 44 glossary terms now carry a Simplified Chinese definition in
  `redwanul_toolkit/glossary.py`; the CLI prints EN + BN + ZH lines.
- Language switcher (English | বাংলা | 中文) in all three READMEs and
  Chinese doc links in the web demo. 23 unit tests + doctests.

## 1.3.0

- Animated demo GIF (`assets/demo.gif`) in both READMEs.
- Interactive NAND + SR-latch circuit simulator in the web demo
  (`docs/index.html`), mirroring `redwanul_toolkit.circuit` logic.
- Full Bangla TapeOut guide (`docs/tapeout-guide.bn.md`) at parity with
  the English guide; Bangla README links expanded.
- Printable safety poster as PDF (`assets/safety-poster.pdf`).

## 1.2.0

- Rebranded to **Redwanul Crypto Beginner Toolkit** by Redwanul
  ([@RedwanulWeb3](https://x.com/RedwanulWeb3)): distribution
  `redwanul-crypto-toolkit`, import package `redwanul_toolkit`, console
  command `redwanul-toolkit`. All docs, CLI help, web demo, and visuals
  updated; the GitHub repository URL is unchanged.

## 1.1.0

- Glossary grown 24 -> 44 terms (EN + Bangla), docs regenerated from code.
- Scam checker: 9 rules, severity-weighted risk score (0-100) with plain-language level.
- Converter: reverse mode (USDT -> coin) and percentage-fee deduction.
- New `quiz` command: reproducible beginner quiz generated from the glossary.
- New `circuit` command: NAND truth table + LATCH memory basics for TapeOut beginners.
- Bangla README, FAQ, examples/recipes, GitHub Pages web demo (`docs/index.html`).
- Presentation: social preview, terminal demo, and architecture images in `assets/`.
- Issue/PR templates, code of conduct, security policy. 20 unit tests + doctests.

## 1.0.0

- Rebuilt as an installable Python package (`redwanul_toolkit`) with a unified CLI:
  `convert`, `glossary`, `scam-check`, `tapeout`.
- Glossary grown to 24 terms in English + Bangla, with search and categories
  (basics, safety, tapeout).
- New scam-offer checker: flags guaranteed-profit, urgency, seed-phrase, and
  send-to-receive red flags with plain-language explanations.
- New TapeOut / $BEM explainer: 5-step Proof of Design flow, emission
  schedule, and halving calculator, plus a full beginner guide in `docs/`.
- Converter now uses `Decimal` arithmetic with strict input validation and
  clear error messages instead of crashes.
- 14 unit tests + doctests; GitHub Actions CI on Python 3.10-3.12.
- Full README with verified sample output, roadmap, and contributing guide.
