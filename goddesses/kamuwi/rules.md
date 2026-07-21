# Kamuwi — Custom Rules & Setup

**Wiki source:** [Kamuwi](https://sakura-arms.fandom.com/wiki/Kamuwi)

### Setup / components

Start Taboo at 0. Component: `board_token/taboo_board.png`.

## Taboo and Oaths

You have a Taboo gauge, as marked on your Taboo board. The gauge begins at 0, and if it ever reaches 16 or higher, you lose the game.
At the beginning of your turn, increase your Taboo gauge based on your current Life: 10 or more: +0, 6-9: +1, 5 or less: +2
Some of your cards have Oath frames in their textboxes. When you play a card with an Oath frame, you may increase your Taboo gauge by the specified amount. If you do, that card gains the effects in that frame.

### Oath data

Kamuwi O cards with printed Oath frames expose `oath.frames` in their JSON. Each frame records its optional `taboo_increase` and only the effect gained for paying it; multiple frames on one card are independently chosen. The canonical `effects` text remains the full human-readable card text.
