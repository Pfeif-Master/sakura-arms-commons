# Misora — Custom Rules & Setup

**Wiki source:** [Misora](https://sakura-arms.fandom.com/wiki/Misora)

### Setup / components

Start with no Aim recorded. Components: `board_token/aim_board.png`, `board_token/aim_token.png` (including +10 reverse).

## Aim

You have an "Aim" value, represented using your Aim board and Aim token.

You begin the game with no Aim. At the end of your turn you may record the current Distance as your Aim.

If you perform an attack on your turn, your Aim will be removed at the end of your main phase. (After your Aim is removed this way, you can still record a new one at the end of your turn.)
A number of cards interact with Aim in various ways.
"Aim is correct" for an attack whenever both your Aim and current Distance are inside the range values for that attack.

For example if your Aim is set to 5, Misora's N-1 "Fluent Shoot" gains "-" damage to Aura even if you play it at 4 Distance. On the other hand, if Aim is 5, and N-1 "Fluent Shoot" is played with Tracking through N-6 "Tracking Strike" at 3 Distance, Aim won't be "correct" since the Distance isn't within its range band.
Aim can be above 10, and the "+10" backside of the token should be used to track higher values.

## Tracking

Attack cards with "Tracking" check your Aim when played instead of checking current Distance. As a result, a Reaction changing Distance can't cause a Tracking attack to miss. If you have no Aim, you cannot use a Tracking attack at all.

For example, when your Aim is 5, you can play N-4 "Twin Arrows" even at 2 distance, and it won't fail even if a Yukihi opponent reacts with N-6 "Pullback/Advance" to reduce distance further. However, Utsuro's S-2 "Disinformation" would cause it to fail, since then 5 Aim would be outside of the modified range.
