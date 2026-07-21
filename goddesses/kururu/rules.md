# Kururu — Custom Rules & Setup

**Wiki source:** [Kururu](https://sakura-arms.fandom.com/wiki/Kururu)

### Setup / components

A1 Discovery uses set-aside cards introduced by its card effects; keep those out of deck construction until instructed.

## Mechanism

In order to resolve a Mechanism effect, you must have cards with the specified types/subtypes face-up among your played pile, Enhancements in play, and Devoted Special cards.
(The card with the Mechanism effect itself does not count, nor do sealed cards.)

### Socket legend

Each visible gear-frame is an independently checked Mechanism effect. Its colored sockets specify the cards that must complete **that frame**; cog size is visual layout only.

| Socket color | JSON value | Required card type/subtype |
|---|---|---|
| red | `ATK` | Attack |
| blue | `ACT` | Action |
| green | `ENH` | Enhancement |
| pink | `REA` | Reaction |
| purple | `THR` | Throughout |

Kururu JSON records this in `mechanism.frames`: each frame has its exact `requirements` in socket order and only the effect text gated by that frame. `always_on_effects`, when present, is explicitly outside every Mechanism frame. A1 N3 (Dowsing) has dynamic requirements sourced from its selected card's main type and subtype.

Expansion 6 (Season 7) introduced the concept of checking which cards "completed" a Mechanism, meaning which specific cards were used to provide the appropriate types/subtypes. Specifically, two of Kururu-A2's cards check to see if their Mechanisms were completed using only non-Kururu Megami cards: A2 N1 (Blaster) and A2 S4 (Connecdive). Their affected frames carry an explicit `completion_constraint`; A2 N2 (Railgun) does not have that restriction.

## Discovery of the Century (Kururu-A1)

When you make the discovery of the century, look at your opponent's Special cards, then choose either yourself or your opponent. Add to your Special cards 5 of that player's Special cards that were not chosen during deck construction, face-down. Remove your "Last Research" from the game, and add your set aside "Grand Gulliver" to your Special cards, face-down.
1: If a player who is not playing Yukihi gains "Gentle Snow" or "Swaying Flame", they may not play it as they don't have an umbrella card to reference.
2: If a card effect references a component that the player does not have available, that part of the effect fails. For example, unless they are playing the appropriate Megami, a player cannot enact Plans, their Wind and Thunder God Gauges are treated as 0, cannot use Artificial Sakura tokens, and will simply have a deck of 0 cards if they cause the end to be nigh.
