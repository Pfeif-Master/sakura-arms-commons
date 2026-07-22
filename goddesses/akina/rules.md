# Akina — Custom Rules & Setup

**Wiki source:** [Akina](https://sakura-arms.fandom.com/wiki/Akina)

### Setup / components

Start Market Rate at 2 and Flow at 0. Components: `board_token/market_board.png`, `board_token/market_token.png`.

## The Market and Flow

You have a Market board, which is split into the Market Gauge (top) and your Flow (bottom).
The Market Gauge starts at 2, and ranges from 1-4. The value indicates what you can exchange Sakura tokens in your Flow for at a given time.
The Market Gauge decreases by 1 each time you take 0 or more damage to your Life, excluding reshuffle damage.

The Market Gauge increases by 1 each time your opponent takes 0 or more damage to their Life, excluding reshuffle damage.
Investing and Divesting also affects the Market Gauge. See Investment-Slip and Divest below for details.
Some of your Specials have a Flare Cost of "MR", short for "Market Rate". This value is always equal to the value of the Market Gauge and cannot be modified by other effects.
(For example, if the Market Gauge is at 2 and you have a Devoted "Windbeast Reincarnation", the Flare Cost of "Hostile Takeover" is still 2.)
Your Flow holds up to 5 Sakura tokens, which can be traded by Investing and Divesting. Card effects can also move Sakura tokens to and from this zone, similarly to other zones such as Aura and Flare.

## Funds

Your funds are equal to the total number of Sakura tokens on Your Aura, Your Flare, and Your Flow.

(A player who is not playing Akina is always considered to have 0 Flow.)

## Investment-Slip

Investment-Slip is a card keyword that allows you to turn the card face-down to gain Flow. You may use the effect of the keyword at the following timings:
Immediately before you reshuffle your deck.
At the beginning of your main phase, if you haven't yet Divested during the current phase.
When you do so, you must move the Investment-Slip card from your played pile to your discard pile if it's Normal, or turn the card face-down if it's Special. Then, move a Sakura token to your Flow from the zone indicated by the Market Gauge:
Shadow
Your Aura
Your Flare
Your Life
Finally, if you moved a Sakura token due to this effect, increase the Market Gauge by 1.
If you have multiple cards with Investment-Slip available, you may use any number of them in a row. (They cannot be split up before/after other effect triggers.)

## Divest

Divest is a passive ability that allows you to spend Flow to steal resources. You may Divest once when your main phase begins, or any time a card effect allows you to.
To Divest, you must move a Sakura token from your Flow to Shadow. Then, move a Sakura token to your Aura from the zone indicated by the Market Gauge (If your Aura is full, the token moves to Shadow instead):
Shadow
Opponent's Aura
Opponent's Flare
Opponent's Life
Finally, if you moved a Sakura token due to this effect, decrease the Market Gauge by 2.
