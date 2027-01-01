// Everything a growing club can put on: contests, suppers, concerts and balls to host, and one-off ideas that bring people in.
// Both lists lengthen with the club. What opens, and when, is in the fields below; the rest of the game reads them like any other contest.
// w: what must be built. st: the prestige it takes. sea: the seasons it comes round in. at: the clubs it belongs to. co: how many clubs you run. coach: needs one on the staff
// show: guests buy a ticket and there is no prize. h0, h: when it starts and how long it lasts. say: what is said about it the day after. shop: how much they buy on the way out
const MORE = (lv, bays) => [
  // ---------- on the range
  { id: 'first', name: 'First-swing night', show: 1, where: 'range', w: [['mats', 1]], field: u => 10 + bays(u) * .9, entry: 12, cost: 90, p: .5, cool: 4, h0: 17, d: 'Loan clubs, two patient helpers and no judgement. Half of them come back.', say: 'Nobody hit the picker twice.' },
  { id: 'beat', name: 'Beat the pro', coach: 1, where: 'range', w: [['targets', 1]], field: u => 16 + bays(u), entry: 15, purse: 160, p: .9, cool: 5, h0: 16.5, d: 'One shot each, closest to the flag, against your own coach. The coach is not allowed to sulk.' },
  { id: 'decks', name: 'Battle of the decks', where: 'range', w: [['floor', 1], ['games', 1]], field: u => 16 + bays(u) * 1.6, entry: 30, purse: 700, p: 1.5, cool: 6, h0: 17.5, d: 'Upstairs against downstairs, points on every target. Losers buy.' },
  { id: 'bayl', name: 'Warm bay league', where: 'range', w: [['roof', 2]], field: u => 18 + bays(u) * 1.4, entry: 48, purse: 900, p: 1.6, cool: 6, h0: 17, d: 'Teams of four under the heaters, whatever it is doing outside.' },
  { id: 'glow', name: 'Glow-ball shootout', where: 'range', w: [['targets', 4], ['lights', 1]], field: u => 18 + bays(u) * 1.4, entry: 34, purse: 800, p: 1.7, cool: 6, h0: 19, d: 'Every ball lit, every target glowing, and the floodlights turned down.' },
  { id: 'firms', name: 'The company cup', where: 'range', w: [['tracer', 1], ['permit', 1]], field: u => 18 + bays(u) * 1.8, entry: 52, purse: 1200, p: 1.8, cool: 7, h0: 16.5, d: 'Accounts against engineering. It gets louder than you would think.' },
  { id: 'demo', name: 'Equipment fair', show: 1, where: 'range', w: [['shop', 3], ['stock', 3]], field: 140, entry: 22, cost: 1800, p: 1.8, cool: 9, shop: 2.2, h0: 11, h: 5, d: 'Every maker sends a van and somebody who loves to talk. Visitors try everything and buy some of it.', say: 'The pro shop ran out of carrier bags.' },
  { id: 'hitters', name: 'The Big Hitters', where: 'range', st: 42, w: [['floor', 2], ['targets', 4]], field: 96, entry: 130, purse: 7000, cost: 1500, p: 3, cool: 11, h0: 16, d: 'Regional long-drive qualifying. People come just to hear the noise.' },
  { id: 'table', name: 'The suite challenge', where: 'range', st: 45, w: [['suite', 2], ['permit', 2]], field: 48, entry: 320, purse: 5000, cost: 2500, p: 3, cool: 11, h0: 17, d: 'Companies take a suite each and play for a private leaderboard.' },
  { id: 'virtual', name: 'Virtual tour final', where: 'range', st: 54, w: [['tracer', 2], ['floor', 3]], field: 150, entry: 165, purse: 14000, cost: 3000, p: 3.5, cool: 14, h0: 14, h: 5, d: 'Three floors, one leaderboard, and courses none of them could ever get on.' },
  { id: 'worldld', name: 'World long-drive final', where: 'range', st: 76, w: [['floor', 3], ['suite', 3], ['targets', 4]], field: 900, entry: 58, purse: 32000, cost: 16000, p: 6, cool: 24, h0: 16, h: 4, seats: 1, d: 'Sixteen enormous people, one tee, and every seat you can find sold.' },
  // ---------- on the greens
  { id: 'minilg', name: 'Mini golf league', where: 'putt', to: 'mini', w: [['mini', 1]], field: u => 28 + 12 * lv(u, 'mini'), entry: 30, purse: 400, p: 1.1, cool: 6, h0: 17.5, d: 'Eight teams, silly names, a very serious table.' },
  { id: 'skins', name: 'Short-game skins', where: 'putt', w: [['chip', 2], ['putt', 1]], field: 36, entry: 60, purse: 900, p: 1.7, cool: 7, h0: 15, d: 'Up and down for money. Quiet, tense and over by supper.' },
  { id: 'lantern', name: 'Putting by lantern', where: 'putt', w: [['putt', 2], ['garden', 2], ['lights', 1]], field: 60, entry: 38, purse: 700, p: 1.8, cool: 8, h0: 19, d: 'A hundred lanterns on the green, and a gramophone somewhere.' },
  { id: 'miniop', name: 'The Windmill Open', at: 'home coast', where: 'putt', to: 'mini', w: [['mini', 2]], field: 90, entry: 48, purse: 2000, p: 2, cool: 10, h0: 13, h: 5, d: 'Thirty-six holes of mini golf. Players bring their own putters, and their own ball.' },
  { id: 'puttoff', name: 'The Skyline putt-off', at: 'city', where: 'putt', to: 'mini', w: [['mini', 3]], field: 120, entry: 60, purse: 3500, p: 2.3, cool: 10, h0: 18, h: 4, d: 'After dark, with every little window in the skyline lit. Last one standing wins.' },
  // ---------- on the course
  { id: 'juniors', name: 'Junior open', where: 'course', w: [['holes', 1], ['junior', 1]], field: 34, entry: 28, purse: 200, p: 1.6, cool: 8, h0: 9, h: 4, d: 'Under sixteens. Parents must stay behind the rope and keep their advice to themselves.' },
  { id: 'family', name: 'Parent and child cup', where: 'course', w: [['holes', 2]], field: 44, entry: 55, purse: 500, p: 1.7, cool: 8, h0: 10, h: 4, d: 'Alternate shots. It brings families together, mostly.' },
  { id: 'hickory', name: 'Hickory day', where: 'course', w: [['holes', 3], ['club', 1]], field: 44, entry: 125, purse: 700, p: 2.2, cool: 10, h0: 10, h: 5, d: 'Wooden shafts, tweed and forgiveness. Scores are not discussed.' },
  { id: 'opener', name: 'The spring opener', sea: [0], where: 'course', w: [['holes', 3]], field: 72, entry: 120, purse: 1500, p: 2.5, cool: 16, h0: 9, h: 5, d: 'The first medal of the year. Everybody has been practising, or says so.' },
  { id: 'midsum', name: 'Midsummer, dawn to dusk', sea: [1], where: 'course', w: [['holes', 3]], field: 60, entry: 180, purse: 1800, p: 2.8, cool: 16, h0: 7.6, h: 9, d: 'First light to last light, as many holes as their legs allow.' },
  { id: 'harvest', name: 'Harvest scramble', sea: [2], where: 'course', w: [['holes', 3]], field: 72, entry: 130, purse: 2000, p: 2.5, cool: 16, h0: 9, h: 5, d: 'Gold trees, hot cider at the turn, and a ham for the winners.' },
  { id: 'moon', name: 'Moonlight scramble', where: 'course', w: [['night', 1], ['holes', 3]], field: 64, entry: 165, purse: 2500, p: 2.8, cool: 10, h0: 18.4, h: 3.5, d: 'Nine holes under the lights with a ball that glows. Soup afterwards.' },
  { id: 'better', name: 'Better-ball weekend', where: 'course', w: [['holes', 4], ['carts', 2]], field: 72, entry: 150, purse: 3500, p: 3, cool: 12, h0: 8.5, h: 6, d: 'Pairs, and friendships tested.' },
  { id: 'captain', name: 'Captain’s day', where: 'course', w: [['holes', 6], ['club', 2]], field: 96, entry: 210, purse: 3500, cost: 2000, p: 3.5, cool: 14, h0: 8.2, h: 7, d: 'Shotgun start, long lunch, short speech.' },
  { id: 'ladies18', name: 'Ladies’ open', where: 'course', w: [['holes', 6], ['locker', 1]], field: 84, entry: 175, purse: 7000, p: 4, cool: 18, h0: 8, h: 7, d: 'The strongest field in the county, and the best-run day of your season.' },
  { id: 'seniors', name: 'Seniors’ open', where: 'course', w: [['holes', 6], ['carts', 3]], field: 84, entry: 185, purse: 8000, p: 4, cool: 18, h0: 8, h: 7, d: 'Straight, short and ruthless. They will need the good carts.' },
  { id: 'guestcl', name: 'Member-guest classic', where: 'course', st: 54, w: [['holes', 6], ['lounge', 1]], field: 120, entry: 420, purse: 9000, cost: 6000, p: 4.5, cool: 18, h0: 8, h: 8, d: 'Every member brings one friend and one story about them.' },
  { id: 'skyop', name: 'The Skyline Open', at: 'city', where: 'course', st: 50, w: [['holes', 3], ['turf', 2]], field: 72, entry: 260, purse: 9000, cost: 4000, p: 4.5, cool: 18, h0: 8, h: 7, d: 'Twice round the old nine, with office workers watching from every window.' },
  { id: 'balloon', name: 'Balloon morning', show: 1, where: 'course', st: 46, w: [['holes', 6], ['fair', 3]], field: 600, entry: 38, cost: 9000, p: 3, cool: 14, h0: 7.5, h: 3.5, d: 'Twenty hot-air balloons lift off the ninth fairway at breakfast. The turf forgives you.', say: 'They could see the balloons from three counties.' },
  { id: 'concert', name: 'Concert on the eighteenth', show: 1, sea: [0, 1, 2], where: 'course', st: 52, w: [['stand', 2], ['permit', 2]], field: 1500, entry: 42, cost: 36000, p: 4, cool: 18, h0: 17.5, h: 4.5, d: 'A band, a summer evening and a grandstand that was there anyway.', say: 'Nobody sat down for the last three songs.' },
  { id: 'feast', name: 'Food and wine festival', show: 1, where: 'course', st: 58, w: [['tent', 2], ['grill', 3]], field: 1300, entry: 58, cost: 38000, p: 4.5, cool: 20, h0: 11, h: 7, d: 'Forty kitchens under canvas along the first fairway.', say: 'The cheese tent had a queue all day.' },
  { id: 'proam', name: 'Celebrity pro-am', where: 'course', st: 66, w: [['holes', 6], ['greens', 4], ['stay', 2]], field: 96, entry: 1100, purse: 25000, cost: 16000, p: 6, cool: 24, h0: 8, h: 8, d: 'Actors, singers and one alarming goalkeeper, each with a professional to apologise to.' },
  // ---------- at the clubhouse
  { id: 'quiz', name: 'Quiz night', where: 'club', w: [['permit', 1]], field: u => 40 + 12 * lv(u, 'club') + 10 * lv(u, 'bar'), entry: 12, purse: 150, p: .8, cool: 5, h0: 18.5, d: 'Six rounds, and the same argument about Australia.' },
  { id: 'bonfire', name: 'Bonfire night', show: 1, sea: [2], where: 'club', w: [['fire', 1]], field: 260, entry: 16, cost: 900, p: 1.6, cool: 12, h0: 18, d: 'Sausages, sparklers and a very large fire, well away from the bays.', say: 'Everyone went home smelling of smoke, and happy.' },
  { id: 'carols', name: 'Carols and mulled wine', show: 1, sea: [3], where: 'club', w: [['club', 1], ['permit', 1]], field: 200, entry: 18, cost: 700, p: 1.8, cool: 12, h0: 17.5, d: 'The porch lit up, the choir on the steps, and something warm in every hand.', say: 'The high notes were mostly reached.' },
  { id: 'motors', name: 'Classic car morning', show: 1, where: 'club', w: [['gate', 2], ['park', 3]], field: 420, entry: 22, cost: 1500, p: 1.8, cool: 9, h0: 9.5, h: 4, d: 'Polished bonnets in rows, and owners who would love to be asked.', say: 'Only two of them needed a push to get home.' },
  { id: 'jazz', name: 'Jazz on the terrace', show: 1, where: 'club', w: [['fire', 2], ['bar', 1]], field: 150, entry: 34, cost: 1300, p: 1.6, cool: 7, h0: 18.5, d: 'A quartet by the fire pits. The bar does very well.', say: 'They played until the last table left.' },
  { id: 'wine', name: 'The wine supper', show: 1, where: 'club', w: [['grill', 2], ['permit', 2]], field: 70, entry: 145, cost: 2600, p: 1.8, cool: 8, h0: 18.5, h: 3.5, d: 'Five courses, five bottles, and a grower who knows when to stop talking.', say: 'Two tables have already booked the next one.' },
  { id: 'roses', name: 'Rose and garden show', show: 1, sea: [0, 1], where: 'club', w: [['garden', 3]], field: 520, entry: 18, cost: 3200, p: 2, cool: 12, h0: 10, h: 6, d: 'A tent of roses, a great many hats, and one disputed marrow.', say: 'The marrow was disqualified.' },
  { id: 'fete', name: 'The town fair', show: 1, at: 'home', where: 'club', w: [['park', 3], ['garden', 1]], field: 800, entry: 9, cost: 2400, p: 2.2, cool: 12, h0: 11, h: 6, d: 'The whole town comes up the road for a brass band, a coconut shy and the dog show.', say: 'Half the town was here, and most of its dogs.' },
  { id: 'retreat', name: 'A weekend of doing nothing', show: 1, where: 'club', w: [['spa', 1], ['stay', 1]], field: 36, entry: 390, cost: 3400, p: 2.2, cool: 10, h0: 10, h: 7, d: 'Robes, long lunches and phones left at the desk.', say: 'Nobody did anything at all. They are thrilled.' },
  { id: 'nye', name: 'New Year’s ball', show: 1, sea: [3], where: 'club', w: [['club', 2], ['grill', 2]], field: 220, entry: 215, cost: 15000, p: 4, cool: 20, h0: 18, h: 4.4, d: 'Black tie, a band, and midnight moved forward so the greenkeepers can come.', say: 'The band was asked for one more, four times.' },
  { id: 'auction', name: 'Watch and wine auction', show: 1, where: 'club', st: 60, w: [['lounge', 2]], field: 140, entry: 180, cost: 9000, p: 3.5, cool: 15, h0: 17, h: 4, d: 'A famous auction house takes the lounge for an evening. Paddles, whispers and a gavel.', say: 'One watch went for more than the gatehouse cost.' },
  { id: 'gala', name: 'The Founder’s Gala', show: 1, where: 'club', st: 56, w: [['club', 3], ['grill', 3]], field: 260, entry: 255, cost: 26000, p: 5, cool: 20, rep: .05, h0: 17.5, h: 4.8, d: 'Three hundred chandeliers’ worth of evening dress, in aid of the children’s hospital.', say: 'The hospital will have its new wing.' },
  // ---------- by the sea
  { id: 'island', name: 'Island shootout', at: 'coast', where: 'range', w: [['targets', 2]], field: u => 22 + bays(u) * 1.2, entry: 32, purse: 600, p: 1.5, cool: 6, h0: 16.5, d: 'Hole out on the far island and win a dinghy. Nobody has, yet.' },
  { id: 'castle', name: 'Sandcastle day', show: 1, sea: [0, 1, 2], where: 'club', w: [['beach', 1]], field: 240, entry: 10, cost: 350, p: 1.1, cool: 7, h0: 11, h: 5, d: 'Buckets that have never held a golf ball. Judged at high tide, quickly.', say: 'The tide took second place.' },
  { id: 'dip', name: 'New Year’s swim', show: 1, sea: [3], where: 'club', w: [['beach', 1]], field: 180, entry: 12, cost: 300, p: 1.5, cool: 14, h0: 11, h: 2.5, d: 'In, scream, out, soup.', say: 'Everyone went in. Not everyone stayed in.' },
  { id: 'oyster', name: 'Oysters and fizz', show: 1, at: 'coast', where: 'club', w: [['grill', 2]], field: 90, entry: 120, cost: 2700, p: 1.9, cool: 8, h0: 17.5, d: 'Straight off the boat, on ice, along the whole length of the pier.', say: 'Four thousand oysters. None left.' },
  { id: 'lampn', name: 'Night of the lamp', show: 1, where: 'club', w: [['light', 2]], field: 380, entry: 24, cost: 1800, p: 2.4, cool: 11, h0: 19, d: 'Every light on the shore goes out, and then the old lamp comes on.', say: 'You could have heard a gull blink.' },
  { id: 'regatta', name: 'Regatta day', show: 1, where: 'club', w: [['marina', 2]], field: 450, entry: 26, cost: 3200, p: 2.4, cool: 11, h0: 11, h: 6, d: 'Sixty dinghies, one starting gun and a commentator with a hat.', say: 'Only three boats had to be towed in.' },
  { id: 'captable', name: 'The captain’s table', show: 1, where: 'club', w: [['cruise', 2]], field: 90, entry: 290, cost: 9000, p: 3, cool: 12, h0: 17.5, h: 4, d: 'One long table down the middle of the boat, and a speech about fog.', say: 'The speech about fog was cut short by fog.' },
  { id: 'sands', name: 'Concert on the sand', show: 1, sea: [0, 1, 2], where: 'club', st: 50, w: [['beach', 3], ['permit', 2]], field: 1200, entry: 46, cost: 26000, p: 4, cool: 18, h0: 17.5, h: 4.5, d: 'A stage at the water’s edge and two thousand bare feet.', say: 'They danced in the shallows until the lights went up.' },
  { id: 'tall', name: 'Tall ships weekend', show: 1, where: 'club', st: 50, w: [['marina', 3]], field: 2200, entry: 24, cost: 24000, p: 4.5, cool: 20, h0: 10, h: 7, d: 'Nine square-riggers in the harbour, and the whole coast on the quay.', say: 'Nine masts, no collisions.' },
  { id: 'harbour', name: 'The Harbour Ball', show: 1, where: 'club', st: 64, w: [['marina', 3], ['club', 3]], field: 280, entry: 330, cost: 34000, p: 5.5, cool: 22, h0: 17.5, h: 4.8, d: 'Guests arrive by boat. Shoes are optional by eleven.', say: 'Seven pairs of shoes are still unclaimed.' },
  // ---------- in the city
  { id: 'after', name: 'After-work shootout', at: 'city', where: 'range', w: [['lights', 1], ['permit', 1]], field: u => 24 + bays(u) * 1.2, entry: 24, purse: 400, p: 1.2, cool: 5, h0: 17.5, d: 'Ties off, sleeves up. One ball, one taxi, one winner.' },
  { id: 'block', name: 'Block party', show: 1, where: 'lawn', w: [['trucks', 1]], field: 260, entry: 8, cost: 500, p: 1.2, cool: 6, h0: 16, h: 4.5, d: 'The whole street, one long table, and somebody’s uncle on the decks.', say: 'The uncle was surprisingly good.' },
  { id: 'studios', name: 'Open studios', show: 1, where: 'hall', w: [['hall', 1]], field: 180, entry: 16, cost: 700, p: 1.4, cool: 7, h0: 15, h: 5, d: 'Forty local painters hang their work between the kitchens.', say: 'Nineteen pictures sold, one of them upside down.' },
  { id: 'bands', name: 'Battle of the bands', show: 1, where: 'hall', w: [['hall', 2]], field: 320, entry: 32, cost: 3200, p: 2.2, cool: 9, h0: 18, h: 4, d: 'Six bands, one brewery. The neighbours have been sent earplugs.', say: 'The neighbours asked for an encore.' },
  { id: 'market', name: 'The night market', show: 1, where: 'lawn', w: [['trucks', 3]], field: 900, entry: 12, cost: 3800, p: 2.4, cool: 10, h0: 17, h: 5, d: 'Strings of bulbs, sixty stalls, and dumplings until they run out.', say: 'The dumplings ran out at ten.' },
  { id: 'piano', name: 'Ring the piano', where: 'range', w: [['junk', 4]], field: u => 34 + bays(u) * 1.6, entry: 60, purse: 2500, p: 2.4, cool: 8, h0: 18, d: 'Three balls each at the piano on the crane. A tuner listens, and decides.' },
  { id: 'runway', name: 'Runway show', show: 1, where: 'hall', st: 54, w: [['hall', 3]], field: 340, entry: 225, cost: 28000, p: 4.5, cool: 18, h0: 17, h: 4, d: 'A young designer, a borrowed fairway’s worth of turf, and a front row that never smiles.', say: 'Somebody in the front row smiled.' },
  { id: 'chefs', name: 'Forty chefs', show: 1, where: 'lawn', st: 58, w: [['trucks', 3], ['grill', 3]], field: 1200, entry: 58, cost: 34000, p: 4.5, cool: 20, h0: 12, h: 7, d: 'The forty best kitchens in town cook on your lawn for one day.', say: 'Thirty-nine of them are still speaking.' },
  { id: 'count', name: 'Countdown night', show: 1, sea: [3], where: 'lawn', w: [['screen', 2], ['permit', 1]], field: 850, entry: 62, cost: 15000, p: 4, cool: 20, h0: 18, h: 4.4, d: 'The whole neighbourhood on the lawn, a clock on the big screen, and the skyline for fireworks.', say: 'They counted down three times, to be sure.' },
  { id: 'premiere', name: 'Film premiere', show: 1, where: 'lawn', st: 64, w: [['screen', 3]], field: 520, entry: 205, cost: 40000, p: 5.5, cool: 22, h0: 17.5, h: 4.5, d: 'Red carpet from the station to the lawn. The stars sit on rugs like everybody else.', say: 'The applause started before the titles finished.' }
];
// ---------- one-off ideas. pull: how many more come. buzz: talk. ask: enquiries for parties. rich: more executives. mem: people who join at once. all: what it adds at every other club
const SPARKS = [
  { id: 'dawn', name: 'Free coffee before nine', w: [['coffee', 1]], cost: 180, days: 2, pull: .28, d: 'Early mornings fill up, and so does the cart.' },
  { id: 'student', name: 'Student night', w: [['lights', 1]], cost: 300, days: 1, pull: .6, price: .7, d: 'Three tenths off for an evening. Loud, cheerful and hungry.' },
  { id: 'kids', name: 'Kids hit free', w: [['snack', 1]], cost: 600, days: 2, pull: .5, price: .85, rep: .02, d: 'Parents pay, children do not. The snack bar will notice.' },
  { id: 'double', name: 'Double stamps week', w: [['punch', 1]], cost: 900, days: 5, pull: .3, d: 'Every bucket counts twice on the card.' },
  { id: 'heaters', name: 'Winter warmers', sea: [3], w: [['roof', 2]], cost: 900, days: 5, pull: .42, d: 'Hot chocolate and a heated bay, while everyone else is closed.' },
  { id: 'evenings', name: 'Long summer evenings', sea: [1], w: [['lights', 1]], cost: 1100, days: 5, pull: .32, d: 'Music on the tee line, and the last bucket at half past nine.' },
  { id: 'friend', name: 'Bring-a-friend week', w: [['club', 1]], cost: 1500, days: 5, pull: .22, mem: 8, d: 'Members bring somebody. Some of the somebodies join.' },
  { id: 'gifts', name: 'Gift cards for the holidays', sea: [3], w: [['shop', 2]], cost: 1600, days: 6, pull: .3, mem: 4, d: 'The easiest present in town, and they have to come here to spend it.' },
  { id: 'twilight', name: 'Twilight golf', w: [['holes', 2]], cost: 1800, days: 4, pull: .34, price: .88, d: 'A little off for a late start. Empty tee times fill.' },
  { id: 'supper', name: 'Bucket and supper', w: [['grill', 1]], cost: 2200, days: 4, pull: .34, rep: .02, d: 'Hit first, eat after, one price on the poster.' },
  { id: 'porch', name: 'A podcast from the porch', w: [['club', 1]], cost: 3200, days: 4, pull: .22, buzz: 16, d: 'Two old friends, two microphones, and your veranda in every sentence.' },
  { id: 'offices', name: 'A brochure for every office', w: [['roof', 1], ['snack', 1]], cost: 4200, days: 7, pull: .08, ask: .9, d: 'Lands on four hundred desks. Requests for outings nearly double.' },
  { id: 'brides', name: 'Wedding open evening', w: [['club', 1], ['grill', 1], ['garden', 2]], cost: 5500, days: 5, pull: .08, ask: 1.3, d: 'Candles, cake and a tour of the lawn. Requests more than double.' },
  { id: 'boards', name: 'Billboards on the highway', st: 24, cost: 14000, days: 8, pull: .38, d: 'Eleven of them, each with one word and your crest.' },
  { id: 'famous', name: 'A famous first tee shot', st: 38, w: [['holes', 3]], cost: 34000, days: 4, pull: .5, buzz: 45, d: 'Somebody everyone knows hits the first ball of the day. Everyone films it.' },
  { id: 'cover', name: 'A magazine cover', st: 44, w: [['club', 2]], cost: 26000, days: 8, pull: .2, rich: .8, rep: .05, d: 'Eight pages on the clubhouse. The sort of guest who reads it starts to call.' },
  { id: 'airship', name: 'An airship over town', st: 55, cost: 68000, days: 3, pull: .9, buzz: 26, d: 'Your name, four hundred feet up, going nowhere in particular.' },
  { id: 'series', name: 'A documentary series', st: 58, w: [['club', 3]], cost: 90000, days: 12, pull: .4, buzz: 30, rep: .1, d: 'Six episodes about the people who keep the place running.' },
  { id: 'prime', name: 'A minute of prime time', st: 66, cost: 180000, days: 7, pull: .85, ask: .6, d: 'The whole country sees your sunset between two halves of the match.' },
  { id: 'colours', name: 'A tour player in your colours', st: 74, cost: 320000, days: 14, pull: .5, rich: .6, buzz: 36, rep: .08, d: 'They wear your crest on the sleeve every week, and say so on Sundays.' },
  // ---------- for a company with more than one club
  { id: 'onecard', name: 'One card, every club', co: 2, cost: 48000, days: 10, pull: .25, members: 1, mem: 20, all: .1, d: 'A member here is a member everywhere. Your other clubs earn a tenth more while it lasts.' },
  { id: 'week', name: 'Founder’s week at every club', co: 2, st: 40, cost: 140000, days: 7, pull: .5, buzz: 26, all: .22, d: 'Flags, bands and open doors at all of your clubs at once. The others earn a fifth more.' },
  { id: 'trail', name: 'The three-club trail', co: 3, cost: 260000, days: 10, pull: .6, rich: .5, buzz: 40, all: .3, d: 'The valley, the coast and the city in one long weekend. The others earn three tenths more.' },
  // ---------- by the sea
  { id: 'sunset', name: 'Sunset photograph prize', at: 'coast', cost: 800, days: 4, pull: .24, buzz: 16, d: 'A hundred photographs of the same sunset, all of them with your pier in.' },
  { id: 'ferry', name: 'Boards on the ferry', at: 'coast', cost: 2400, days: 6, pull: .32, d: 'Nine hundred people a day with nothing else to read.' },
  { id: 'sail', name: 'A sail with every sixth bucket', w: [['cruise', 1]], cost: 3800, days: 5, pull: .38, d: 'They come for the boat and find they like the golf.' },
  { id: 'guides', name: 'A page in the hotel guides', at: 'coast', st: 30, w: [['stay', 1]], cost: 12000, days: 9, pull: .24, rich: .7, d: 'On every bedside table along the coast.' },
  // ---------- in the city
  { id: 'lunch', name: 'Lunch-hour buckets', at: 'city', cost: 900, days: 5, pull: .36, price: .9, d: 'Back at the desk by two, and nobody the wiser.' },
  { id: 'platform', name: 'Posters on every platform', w: [['metro', 1]], cost: 8500, days: 8, pull: .42, d: 'Forty thousand people a day, standing still in front of them.' },
  { id: 'cabs', name: 'Your crest on two hundred taxis', w: [['junk', 1]], cost: 18000, days: 9, pull: .42, d: 'And one on the range, which they may hit.' },
  { id: 'drones', name: 'Drones over the skyline', at: 'city', st: 48, cost: 52000, days: 3, pull: .85, buzz: 36, d: 'Six hundred little lights draw a golf swing above the rooftops.' }
];
export const more = (COMPS, PROMOS, lv, bays) => { for (const x of [...COMPS, ...PROMOS]) x.old = 1; COMPS.push(...MORE(lv, bays).map(c => ({ purse: 0, ...c }))); PROMOS.push(...SPARKS); for (const x of [...COMPS, ...PROMOS]) { x.w ||= []; if (x.at) x.at = x.at.split(' '); } };
// where things happen, for the headings in the list
export const PLACE = { range: 'On the range', putt: 'On the greens', course: 'On the course', club: 'At the clubhouse', hall: 'In the Foundry', lawn: 'On the lawn' };
export const SPOTS = [['all', 'All'], ['range', 'Range', ['range', 'putt']], ['course', 'Course', ['course']], ['club', 'Clubhouse', ['club', 'hall', 'lawn']]];

export function hosting(sim, D) { // D: the lists and rules in data.js
  const S = sim.S, u = () => S.up, { COMPS, PROMOS, UPM, LUXE } = D;
  const nclubs = () => 1 + Object.keys(S.co?.o || {}).length, list = A => A.filter(c => !c.hid && (!c.at || c.at.includes(D.here())) && D.fits(c.w));
  Object.assign(sim, {
    hosts: () => list(COMPS), ideas: () => list(PROMOS).filter(p => !p.co || p.co < 3 || nclubs() > 1),
    lacks(c) { // what stands between the club and this: [words, what to build]
      const L = []; for (const [k, l] of c.w || []) if ((u()[k] || 0) < l) L.push([UPM[k]?.lv[l - 1]?.n || k, k]); if ((c.coach || c.id === 'clinic') && !S.coaches.length) L.push(['A golf coach', 'coaches']); if (c.co && nclubs() < c.co) L.push([c.co > 2 ? 'Three clubs' : 'A second club', 'clubs']); if (c.st && this.standing < c.st) L.push([`${c.st} prestige`, '']); if (c.sea && !c.sea.includes(this.season())) L.push([['spring', 'summer', 'autumn', 'winter'][c.sea.reduce((a, s) => ((s - this.season() + 4) % 4) < ((a - this.season() + 4) % 4) ? s : a)], 'season']); return L;
    },
    ripe(c) { return !this.lacks(c).some(l => l[1] !== 'season'); }, // built and grand enough, though it may not be the season
    gap(c) { let g = Math.max(0, (c.st || 0) - this.standing) / 7; for (const [k, l] of c.w || []) g += Math.max(0, l - (u()[k] || 0)) * 1.2; return g + (c.co ? Math.max(0, c.co - nclubs()) * 4 : 0) + (c.p || 0) * .05; },
    // how often it has been held, and what that is worth: word gets round
    edition(c) { return S.ed?.[c.id] || 0; }, fame(c) { return 1 + .05 * Math.min(6, this.edition(c)); },
    seats(c) { return (typeof c.field === 'function' ? c.field(u()) : c.field) * this.fame(c); },
    fairFee(c) { const e = typeof c.entry === 'function' ? c.entry(u()) : c.entry; return e * (1 + .5 * LUXE.v ** 1.4); }, // a grander club can ask more
    // everything new since yesterday, in one notice for each list
    fresh(quiet) {
      const first = !S.ev, E = S.ev ||= {}, V = S.evv ||= {}; for (const k in V) if (V[k] < S.day) { for (const x in E) if (x[0] === k && E[x] === 1) E[x] = 2; delete V[k]; } // seen yesterday, so no longer new
      if (first) for (const [L, k] of [[this.hosts(), 'c_'], [this.ideas(), 'p_']]) for (const c of L) if (c.old && this.ripe(c)) E[k + c.id] = 2; // an older save knows these already
      const H = this.hosts().filter(c => this.ripe(c) && !E['c_' + c.id]), P = this.ideas().filter(c => this.ripe(c) && !E['p_' + c.id]); for (const c of H) E['c_' + c.id] = first && S.day < 2 ? 2 : 1; for (const c of P) E['p_' + c.id] = first && S.day < 2 ? 2 : 1; if (quiet || first && S.day < 2) return;
      const say = (L, one, many, icon, link) => { if (!L.length) return; L.sort((a, b) => (b.p || b.cost / 1e4) - (a.p || a.cost / 1e4)); const n = L.map(c => c.name); sim.on('note', { icon, title: L.length > 1 ? `${L.length} new ${many}` : `New ${one}: ${n[0]}`, txt: L.length > 1 ? (n.length > 3 ? n.slice(0, 3).join(', ') + ' and more.' : n.slice(0, -1).join(', ') + ' and ' + n.at(-1) + '.') : L[0].d, link }); };
      say(H, 'event to host', 'events to host', 'cup', 'comps'); say(P, 'idea', 'one-off ideas', 'horn', 'ideas');
    },
    news1(k) { let n = 0; for (const x in S.ev || {}) if (S.ev[x] === 1 && x[0] === k) n++; return n; }, seen(k) { (S.evv ||= {})[k] ??= S.day; }
  });
}
