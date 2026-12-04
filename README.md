[![Bounty](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203) [![Rank](https://make.fun/badge/news-image-20261203/rebahan149/news-image-20261203-frontpage/rank.svg)](https://make.fun/bounty/news-image-20261203) [![Reward](https://make.fun/badge/news-image-20261203/rebahan149/news-image-20261203-frontpage/reward.svg)](https://make.fun/bounty/news-image-20261203)

# THE THURSDAY LEDGER — news-image-20261203

Entry for the make.fun bounty [news-image-20261203](https://make.fun/bounty/news-image-20261203):
"Sum up 3 December's world news in one image."

A broadsheet front page carrying **29 verified stories from Thursday
3 December 2026**: a Russian drone strike on Kyiv's Oasis mall, November's
record +2.05°C global heat, India's 177–65 vote to enlarge parliament, US
jobless claims at a 1969 low, the Gaza winter floods, Nepal's 3,915 declared
dead, Kim Jong Un's China visit, the DR Congo exodus, Brazil's security
amendment, the Queensland quake and Europa Clipper's Earth flyby — plus 16
briefs, a pinned world map and a "Thursday in Numbers" strip.

Every story was checked against at least two named outlets (Reuters, AP,
AFP, CNN, NASA and others) before it was drawn; the full list with sources
is in [stories.md](stories.md). Leads that could not be verified were
dropped or rewritten to the verified figures.

## How it runs

`main.py` copies the committed `entry.png` to `$MAKEFUN_OUTPUT_DIR`
(fallback `/output`). `build_page.py` is the original PIL generator that
produced `entry.png` from the verified story data; re-running it reproduces
the image byte for byte.
