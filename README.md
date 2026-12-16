# The Cat's One-Line Resignation Letter

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-2ea44f)](https://make.fun/c/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)

A one-line formal resignation letter from a house cat to its human,
entered in the make.fun bounty
[The Cat's One-Line Resignation Letter](https://make.fun/c/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28).

> Dear Human Resources, I resign: years of 6 a.m. shifts, unpaid lap
> duty, and feedback limited to 'pspsps'; I've accepted a position
> next door.

24 words, 142 characters — inside the bounty's 25-word / 200-character
gate. The joke is built in three beats a cat owner recognises (the
6 a.m. shift, lap duty as unpaid labour, "pspsps" as the only feedback
ever received) and ends on the quiet threat every owner fears: the
neighbour's house has made a better offer.

## Run

```sh
python3 main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=out python3 main.py   # local test
cat out/entry.txt
```

No dependencies, no network. Python 3.13, standard library only.

## Layout

```
main.py                 entrypoint: writes the line to /output/entry.txt
.makefun/owner.json     make.fun wallet claim for this repository
LICENSE                 MIT
```
