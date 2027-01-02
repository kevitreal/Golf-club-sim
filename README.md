# Driving Range Sim

A golf club business game for the phone and the iPad, seen from above in 3D. You start with $40,000 and a tired six-bay driving range. You finish, if all goes well, with a three-floor range, private suites, a colonial clubhouse, a grill room, a pro shop, eighteen holes and a tour event.

![The club on opening day, in the middle game and at the top](docs/shots.jpg)

![The second club by the sea, by day and by night](docs/coast.jpg)

![The third club, on an old course in the middle of the city](docs/city.jpg)

**Play:** https://kevitreal.github.io/Golf-club-sim/

On an iPhone, tap Share, then Add to Home Screen, for an icon that opens it full screen.

## Play

To run your own copy, any web server will do. There is no build step.

    python3 -m http.server 8000

Then open `http://localhost:8000` on a phone, or in a narrow browser window for the phone layout. Drag to move, pinch to zoom, twist to turn. Tap a guest to hear what they think, tap a building to see its next upgrade.

## What is in it

- **Prices** for almost everything: buckets, tracers, lessons, food, drinks, green fees, carts, shop goods, four levels of membership. Guests compare each price with the quality they see.
- **On an iPad**, or any wide window: the same club and the same save, with the whole map in view, a status bar, buttons for every part of the club, a flat club map, labels that show money, busyness and mood over each building, and an office with a dashboard, linked trends, an item table, an hourly heat map, a calendar and a price board.
- **Upgrades**: bays, mats, targets, turf, a roof and heaters, floodlights, ball tracers, two wings, up to five floors joined by a great hall with escalators, glass elevators and a spiral slide, a glass elevator and a bar on each, private suites, an academy, putting and chipping greens, a clubhouse in three stages, vending, snack bar, liquor permit, grill, bar, a pop-up shop that grows into a pro shop, land, eighteen holes, snack huts and roaming snack carts, push carts and three kinds of golf cart, night golf, a car park that grows into a garage and then underground, with valets.
- **The range building**: a brick and column country club front with a dome, a bar on every floor, a sports bar on the fifth, a second store on the ground floor, and a ball waterfall that runs in clear tubes down to the dispensers. Car parks fill and empty by lanes, and walks are paved where people really go.
- **The course**: after eighteen holes, fairways, bunkers, tee boxes and greens in six levels each, all drawn on the ground itself, then grandstands, hospitality tents and television towers.
- **Championships**: a ladder of nine, from the Valley Cup to three majors. You set ticket prices, the purse, the title sponsor and the television deal, then follow a live leaderboard. Every player, brand and championship is invented.
- **Busy hours**: charge more when the bays are full and less when they stand empty. A week of mornings, afternoons and evenings, each moved by one per cent at a time, by you or by your manager.
- **Season passes**: golfers pay up front for a season of contests, course tournaments or championships, and you promise how many there will be.
- **Your brand**: design a crest from six shapes, eight emblems and ten colours, then sell it on balls, caps, towels, polos, umbrellas, quarter-zips, bags and blazers in three qualities, in the shop and online. It flies over the clubhouse and guests wear it.
- **Homes along the fairways**: two streets, twenty-seven lots. Sell a bare lot or build a cottage, a villa or a manor, set the asking price by one per cent at a time, and watch the housing market. Families move in, pay yearly dues and tell everyone what they think of them.
- **Sponsors**: six places for a name, each at a rate you set.
- **A second club, by the sea**: buy the land, name it, and open as a beach shack, a boathouse, a pier or a flagship. Guests hit from the sea wall at floating greens, ball boats fetch the balls, and there is a beach, a marina, sunset cruises and a lighthouse to build. Travel between the two clubs at any time. Both keep earning.
- **More ways to earn**: coffee cart, junior clinics, a loyalty card, scored target games with a weekly leaderboard, mini golf, a fire-pit terrace with live music, club repairs, a spa, a members' lounge, and guest cottages for stay-and-play weekends.
- **Costs**: wages, upkeep, the lease, stock, marketing, loan interest and building time.
- **Loans**: the bank lends against what you earn, at a fair rate. A second lender goes further and charges for it.
- **Reports** read like a stock chart: 1 day, 1 week, 1 season, 1 year, everything or any dates, held against the time before. Slide along the line to read a moment, or along the strip to move in time.
- **Staff**: range hands, greenkeepers, cooks, caddies and more. A manager can hold prices at a level you choose, chase event requests and fill the golf diary.
- **Balls and greenkeeping** look after themselves. A range hand, a picker cart and later robot pickers keep up with demand; you decide when to buy the next one.
- **Events**: birthday parties, corporate outings, weddings, charity nights and golf days arrive by letter and you quote a price. You can also host club fitting days, contests, sim golf tournaments and championships.
- **Weather and seasons**, with covered and heated bays to keep the lights on in winter.
- **Regulars and VIPs**, each with their own wishes.
- **Stagmoor**, the club across the valley. They build, they post about it, and they will challenge you to a match.
- **A trophy room** with 32 pieces.

The game saves by itself. Settings has a save code for moving a club between devices.

## How it is put together

| Folder | What it holds |
| --- | --- |
| `js/sim` | The business: prices, guests, staff, events, story. No graphics, so it also runs in Node |
| `js/world` | The 3D view: ground, village, people, cars, ball flight, light and weather |
| `js/ui` | The scorecard, menus, letters, icons and sound |
| `art` | Python scripts that model everything in Blender (`pip install bpy`) and lay out the land |
| `assets` | What those scripts produce, and the postcards of the second club |
| `tests` | `node tests/bot.mjs 60 1` plays 60 days by itself and prints the books; `world.html` shows any stage of the club |

To rebuild the models, run the scripts in `art`, then `python art/squeeze.py` to compress them.

## Credits

3D by [three.js](https://threejs.org) (MIT). Typefaces: Libre Caslon Display, Libre Caslon Text and Pinyon Script (SIL Open Font License, texts in `fonts`). Golfer bodies come from MakeHuman (CC0), by way of Range Picker. Every building, bay, cart, car and tree was modelled for this game. The clubs and people in it are made up.
