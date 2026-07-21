# Innealra — Custom Rules & Setup

**Wiki source:** [Innealra](https://sakura-arms.fandom.com/wiki/Innealra)

### Setup / components

Choose one sister (O1 Inuru, O2 Mahiru, or O3 Akuru), combine her cards with shared O cards, and place her four Fate cards at their printed Past/Present/Future/Unseen starts. Component: `board_token/fate_board.png`; O3 Lost starts at 0 and is shared in a mirror.

## Resonate

Innealra has a Fate board with 4 locations, and 4 Fate cards assigned along those locations.

The locations are "Past", "Present", "Future", and "Unseen". Each card indicates its starting location by the lit-up light on the lower right side of the card.
Each Innealra sister has a different set of Fate cards, and her Resonance activates a different location.

Inuru is linked to the Past, Mahiru is linked to the Present, and Akuru is linked to the Future.
Resonating can be activated through some card effects or Innealra's passive ability. Their ability triggers Resonance when you have exactly 3 cards in hand when your main phase begins, but this doesn't happen on your first turn. (Importantly, Resonance is not optional!)
When Resonating, the effect on the Fate card in the linked location is activated, then after it resolves the Fate card moves to Unseen. Other Fate cards are pushed along the cycle to make room as needed.
When a Fate card moves it displaces the card in the location it's moving to, causing more movement until there are no empty locations on the board. The order of displacement is a clockwise cycle of Future > Present > Past > Unseen > Future.
In this way each sister creates a different movement pattern. Inuru's Resonance cycles the whole board, Mahiru's cycles everything but the Past, and Akuru's only swaps Future and Unseen.

## Interference

Whenever Innealra's opponent uses a card with Throughout or Reaction subtype through standard timing rules, after it resolves the opponent may cause "Interference" and move the Fate card from Past to Unseen. (This timing is during their own main phase, and does not apply to playing as a reaction or through the effect of another card.)

## Entwined

When a player's Fate is "led into Entwined Fate", all of that player's Fate cards are flipped to their Entwined side. When this effect is no longer active, all of the player's Fate cards return to their normal side.

## Lost

Akuru creates an area called "Lost", where Sakura tokens can be stored (starting at 0). This can only be interacted with by card effects that specify it.

Lost isn't player-tied, so there will still only be one Lost if both players harbor Akuru.

## Sister Variants

Innealra has three sisters — each replaces the O deck's N2/N3/N4/N6 and S1/S2/S3 with her own set, and brings four unique Fate cards.

### O1 — Inuru
**Deck replacements:** N:2, N:3, N:4, N:6, S:1, S:2, S:3
**Fate cards (set-aside):** F:1–F:4 + F_AZ:1–F_AZ:4

### O2 — Mahiru
**Deck replacements:** N:2, N:3, N:4, N:6, S:1, S:2, S:3
**Fate cards (set-aside):** F:1–F:4 + F_AZ:1–F_AZ:4

### O3 — Akuru
**Deck replacements:** N:2, N:3, N:4, N:6, S:1, S:2, S:3
**Fate cards (set-aside):** F:1–F:4 + F_AZ:1–F_AZ:4

See `O1.json`, `O2.json`, `O3.json` for exact card listings. Fate cards start at their printed Past/Present/Future/Unseen positions on the Fate board.
