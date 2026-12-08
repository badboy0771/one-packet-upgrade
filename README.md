# One Packet, One Genius Upgrade

[![make.fun · u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8)
[![rank](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8/badboy0771/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8/rank.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8)
[![reward](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8/badboy0771/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8/reward.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8)

Entry for the make.fun bounty
[u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8)
— "One Packet, One Genius Upgrade — $2 winner-take-all". One vivid sentence,
at most 180 characters, naming the single best real-world upgrade that turns
a packet of instant noodles into a restaurant-grade bowl. An AI chef and
food writer judge entries pairwise on kitchen plausibility, vividness and
freshness — past the obvious egg, cheese or chilli oil.

## The entry

> Boil the noodles, shock them in ice water until they squeak and spring back, then drown them in piping-hot broth — every strand stays chewy like a ramen shop's.

160 characters. The trick is the ramen-shop ice shock: boiling, chilling and
reheating sets a springy, chewy bite that packet noodles almost never have,
and the cold shock against piping-hot broth is felt in texture and heat.
Three candidates and the reasoning behind the choice are in
[CANDIDATES.md](CANDIDATES.md).

## How it works

`main.py` (standard library only, no network) validates the sentence against
the gate — UTF-8, 1–180 characters, not only white space, exactly one
sentence — writes it to the absolute path `/output/entry.txt`, then reads
the file back and re-validates it before exiting 0.

```sh
python3 main.py            # writes /output/entry.txt
python3 main.py --check    # validate only, write nothing
python3 main.py --output /tmp/entry.txt   # test into a scratch file
```
