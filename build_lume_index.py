# -*- coding: utf-8 -*-
"""Build index.html — LUXE Vending LLC Business Growth Plan 2026."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "index.html"


def T(rows):
    return "\n".join(rows)


VENUES_7A = [
    ("DETROIT", [
        ("Marble Bar", "Eastern Market", "Nightclub", "800+", "Tier 1", "Electronic music venue"),
        ("TV Lounge", "Midtown", "Bar/Lounge", "600+", "Tier 1", "Late night 21+"),
        ("The Apex Bar", "Corktown", "Cocktail Bar", "500+", "Tier 1", "Upscale clientele"),
        ("Deluxx Fluxx", "Downtown", "Bar/Art Space", "700+", "Tier 1", "Young crowd"),
        ("Temple Club", "Downtown", "Nightclub", "1,200+", "Tier 1", "High foot traffic"),
        ("District 142", "Downtown", "Nightclub", "900+", "Tier 1", "Premier nightclub"),
        ("Populux", "Greektown", "Nightclub", "800+", "Tier 1", "Established brand"),
        ("Magic Stick", "Midtown", "Concert Venue", "900+", "Tier 1", "Concerts"),
        ("The Majestic Theatre", "Midtown", "Entertainment", "1,500+", "Tier 1", "Multi-venue"),
        ("El Club", "SW Detroit", "Music Venue", "600+", "Tier 1", "Indie crowd"),
        ("The Shelter", "Downtown", "Concert Venue", "700+", "Tier 1", "Underground"),
        ("Cliff Bell's", "Downtown", "Jazz Bar", "500+", "Tier 1", "Upscale lounge"),
        ("Flood's Bar & Grille", "Midtown", "Bar/Lounge", "600+", "Tier 1", "Late night"),
        ("SkyBar Detroit", "Downtown", "Rooftop Bar", "500+", "Tier 1", "Rooftop"),
        ("Apparatus Room", "Downtown", "Hotel Bar", "400+", "Tier 1", "Foundation Hotel"),
        ("Wright & Co.", "Downtown", "Cocktail Bar", "350+", "Tier 1", "Craft cocktails"),
        ("The Sugar House", "Corktown", "Craft Cocktail", "300+", "Tier 1", "Craft bar"),
        ("PJ's Lager House", "Corktown", "Bar/Music", "400+", "Tier 2", "Live music"),
        ("Checker Bar", "Downtown", "Sports Bar", "500+", "Tier 2", "Sports nights"),
        ("The Whiskey Parlor", "Midtown", "Whiskey Bar", "350+", "Tier 2", "Spirits"),
        ("Firefly Club", "New Center", "Nightclub", "600+", "Tier 2", "Growing"),
        ("Found Sound", "Eastern Market", "Bar/Music", "400+", "Tier 2", "Arts crowd"),
        ("Atwater Brewery Bar", "Rivertown", "Brewery Bar", "500+", "Tier 2", "Tourism"),
        ("Detroit City FC Bar", "Hamtramck", "Sports Bar", "600+", "Tier 2", "Soccer"),
        ("Nemo's Bar", "Corktown", "Sports Bar", "400+", "Tier 2", "Game traffic"),
        ("Anthology", "Midtown", "Cocktail Bar", "300+", "Tier 2", "Cocktails"),
        ("Motor City Wine", "Corktown", "Wine Bar", "250+", "Tier 2", "Wine"),
        ("LoLo's Surf Bar", "Midtown", "Tiki Bar", "350+", "Tier 2", "Late night"),
        ("Lager House", "Corktown", "Bar/Music", "350+", "Tier 2", "Music"),
        ("Rooftop 177", "Downtown", "Rooftop Bar", "400+", "Tier 1", "Hotel bar"),
    ]),
    ("ROYAL OAK & FERNDALE", [
        ("Vinsetta Garage", "Royal Oak", "Bar/Restaurant", "600+", "Tier 1", "High visibility"),
        ("Fifth Avenue Billiards", "Royal Oak", "Bar", "400+", "Tier 2", "Billiards"),
        ("Bastone Brewery", "Royal Oak", "Brewery Bar", "500+", "Tier 2", "Craft beer"),
        ("Duggan's Irish Pub", "Royal Oak", "Irish Bar", "400+", "Tier 2", "Irish pub"),
        ("Memphis Smoke", "Royal Oak", "Bar/Restaurant", "500+", "Tier 2", "BBQ"),
        ("Iron Beer Bar", "Royal Oak", "Craft Beer", "350+", "Tier 2", "Beer"),
        ("Royal Oak Brewery", "Royal Oak", "Brewery", "400+", "Tier 2", "Brewery"),
        ("The Intersection", "Royal Oak", "Music Venue", "600+", "Tier 1", "Concerts"),
        ("One Eyed Betty's", "Ferndale", "Bar", "400+", "Tier 2", "Ferndale"),
        ("Emory", "Ferndale", "Bar/Lounge", "350+", "Tier 2", "Lounge"),
        ("The Loving Touch", "Ferndale", "Music/Bar", "500+", "Tier 2", "Music"),
        ("Otus Supply", "Ferndale", "Bar/Music", "600+", "Tier 1", "Strong turnout"),
        ("PJ's On The Ave", "Royal Oak", "Bar", "300+", "Tier 2", "Local"),
        ("Ronin", "Royal Oak", "Cocktail Bar", "300+", "Tier 2", "Cocktails"),
        ("The Rusty Nail", "Royal Oak", "Bar", "250+", "Tier 2", "Neighborhood"),
    ]),
    ("PLYMOUTH & BIRMINGHAM", [
        ("Old Village Tavern", "Plymouth", "Bar", "350+", "Tier 2", "Downtown"),
        ("Back Alley Bar", "Plymouth", "Bar", "300+", "Tier 2", "Late night"),
        ("Kellogg Park Bar & Grill", "Plymouth", "Bar", "400+", "Tier 2", "Park"),
        ("The Fieldhouse", "Plymouth", "Sports Bar", "500+", "Tier 2", "Sports"),
        ("Beau's Grillhouse", "Plymouth", "Bar/Grill", "400+", "Tier 2", "Grill"),
        ("Bar Louie", "Plymouth", "Bar", "500+", "Tier 2", "National brand"),
        ("220 Merrill", "Birmingham", "Upscale Bar", "400+", "Tier 1", "Premium"),
        ("The Bird Bar", "Birmingham", "Cocktail", "350+", "Tier 2", "Cocktails"),
        ("Birmingham Social", "Birmingham", "Bar/Lounge", "400+", "Tier 2", "Social"),
        ("Whiskey Six", "Birmingham", "Whiskey Bar", "300+", "Tier 2", "Whiskey"),
        ("The Blind Rabbit", "Birmingham", "Speakeasy", "300+", "Tier 2", "Speakeasy"),
    ]),
]

VENUES_7B = [
    ("ANN ARBOR", [
        ("Rick's American Cafe", "Ann Arbor", "Nightclub", "1,000+", "Tier 1", "College bar"),
        ("Necto Nightclub", "Ann Arbor", "Nightclub", "800+", "Tier 1", "Club nights"),
        ("Skeeps", "Ann Arbor", "Bar", "600+", "Tier 1", "Strong turnout"),
        ("Good Time Charley's", "Ann Arbor", "Bar", "500+", "Tier 1", "Tradition"),
        ("The Arena", "Ann Arbor", "Sports Bar", "600+", "Tier 1", "Game days"),
        ("Scorekeepers", "Ann Arbor", "Sports Bar", "700+", "Tier 1", "Weekends"),
    ]),
    ("EAST LANSING & LANSING", [
        ("Harper's Restaurant", "E. Lansing", "Bar/Music", "700+", "Tier 1", "MSU staple"),
        ("Dublin Square", "Lansing", "Irish Pub", "500+", "Tier 1", "Downtown"),
        ("The Exchange", "Lansing", "Nightclub", "600+", "Tier 1", "Nightlife"),
        ("Nuthouse Sports Grill", "E. Lansing", "Sports Bar", "500+", "Tier 1", "Sports"),
        ("Mac's Bar", "Lansing", "Music Venue", "500+", "Tier 2", "Live music"),
        ("Ichiban Nightclub", "Lansing", "Nightclub", "500+", "Tier 1", "Urban"),
        ("Tin Can Bar", "Old Town", "Bar", "400+", "Tier 2", "Old Town"),
        ("Crunchy's", "E. Lansing", "Bar", "500+", "Tier 1", "MSU"),
        ("Small Planet Bar", "E. Lansing", "Bar", "400+", "Tier 2", "Campus"),
    ]),
    ("OHIO — COLUMBUS", [
        ("Oddfellows Liquor Bar", "Short North", "Cocktail", "500+", "Tier 2", "Cocktails"),
        ("The Basement", "Columbus", "Music/Bar", "600+", "Tier 2", "Shows"),
        ("Club 185", "Columbus", "Nightclub", "700+", "Tier 1", "Nightlife"),
        ("Rehab Tavern", "Columbus", "Sports Bar", "600+", "Tier 2", "Sports"),
        ("The Strip", "Columbus", "Bar District", "2,000+", "Tier 1", "District"),
        ("Skullys", "Columbus", "Bar/Music", "600+", "Tier 2", "Music"),
        ("Cafe Istanbul", "Columbus", "Lounge", "300+", "Tier 2", "Lounge"),
        ("Frog Bear & Wild Boar", "Columbus", "Sports Bar", "500+", "Tier 2", "Sports"),
        ("PromoWest Pavilion", "Columbus", "Concert Venue", "1,500+", "Tier 1", "Events"),
        ("The Garage", "Columbus", "Music Venue", "400+", "Tier 2", "Indie"),
    ]),
    ("OHIO — CLEVELAND", [
        ("Lava Lounge", "Cleveland", "Bar", "500+", "Tier 2", "Warehouse Dist."),
        ("The Velvet Dog", "Cleveland", "Nightclub", "600+", "Tier 2", "Club"),
        ("Barley House", "Cleveland", "Bar", "700+", "Tier 1", "Strong turnout"),
        ("Punch Bowl Social", "Cleveland", "Bar/Entertainment", "1,000+", "Tier 1", "Games"),
        ("Music Box Supper Club", "Cleveland", "Music/Dinner", "500+", "Tier 2", "Shows"),
        ("Flannery's Pub", "Cleveland", "Irish Bar", "400+", "Tier 2", "Irish"),
        ("Elevator Brewing", "Cleveland", "Brewery", "400+", "Tier 2", "Beer"),
        ("Brewnuts", "Cleveland", "Bar", "300+", "Tier 2", "Unique"),
    ]),
]

VENUES_7C = [
    ("FLORIDA — MIAMI", [
        ("LIV Miami", "South Beach", "Megaclub", "3,000+", "Tier 1", "Flagship"),
        ("E11EVEN Miami", "Downtown", "24-hr Club", "2,000+", "Tier 1", "24/7"),
        ("Story Nightclub", "South Beach", "Nightclub", "1,500+", "Tier 1", "Club"),
        ("Club Space", "Downtown", "Club", "2,000+", "Tier 1", "After-hours"),
        ("Gramps", "Wynwood", "Bar", "700+", "Tier 1", "Weekends"),
        ("Ball & Chain", "Little Havana", "Bar/Music", "600+", "Tier 1", "Live music"),
        ("Bardot Miami", "Midtown", "Bar", "500+", "Tier 1", "Scene"),
        ("Trade Miami", "Downtown", "Nightclub", "800+", "Tier 1", "Growing"),
        ("Kiki on the River", "Downtown", "Bar", "700+", "Tier 1", "Waterfront"),
        ("Mango's Tropical Cafe", "South Beach", "Club", "1,000+", "Tier 1", "Tourists"),
    ]),
    ("FLORIDA — TAMPA", [
        ("Czar Nightclub", "Ybor City", "Nightclub", "1,000+", "Tier 1", "Top club"),
        ("The Ritz Ybor", "Ybor City", "Music/Club", "1,200+", "Tier 1", "Large venue"),
        ("Coyote Ugly", "Ybor City", "Bar", "700+", "Tier 1", "Energy"),
        ("Gaspar's Grotto", "Ybor City", "Bar", "800+", "Tier 1", "Tradition"),
        ("Crowbar Tampa", "Ybor City", "Music Venue", "600+", "Tier 2", "Music"),
    ]),
    ("FLORIDA — ORLANDO", [
        ("Wall Street Plaza", "Downtown", "Bar District", "2,000+", "Tier 1", "District"),
        ("Tier Nightclub", "Downtown", "Nightclub", "1,000+", "Tier 1", "Club"),
        ("The Beacham", "Downtown", "Music/Club", "800+", "Tier 1", "Shows"),
        ("Celine Orlando", "Downtown", "Nightclub", "800+", "Tier 1", "Premier"),
        ("The Attic", "Downtown", "Rooftop Bar", "500+", "Tier 1", "Rooftop"),
    ]),
]


def tier_badge(tier: str) -> str:
    cls = "tier-1" if "Tier 1" in tier else ("tier-2" if "Tier 2" in tier else "tier-3")
    stars = "★★★★★" if "Tier 1" in tier else ("★★★★" if "Tier 2" in tier else "★★★")
    return f'<span class="{cls}">{stars} {tier}</span>'


def render_venues(groups):
    rows = []
    for header, venues in groups:
        rows.append(f'<tr class="venue-city-header"><td colspan="6">{header}</td></tr>')
        for name, city, typ, guests, tier, notes in venues:
            rows.append(
                "<tr>"
                f"<td>{name}</td><td>{city}</td><td>{typ}</td>"
                f'<td class="guests-col">{guests}</td>'
                f"<td>{tier_badge(tier)}</td>"
                f'<td class="notes-col">{notes}</td>'
                "</tr>"
            )
    return "\n".join(rows)


def count_venues(groups_list):
    n = 0
    for _, vs in groups_list:
        n += len(vs)
    return n


N7A = sum(len(v[1]) for v in VENUES_7A)
N7B = sum(len(v[1]) for v in VENUES_7B)
N7C = sum(len(v[1]) for v in VENUES_7C)
NTOT = N7A + N7B + N7C


def build_html():
    return "".join(
        [
            HEAD,
            sec_cover(),
            sec_summary(),
            sec_machine(),
            sec_products(),
            sec_revenue(),
            sec_five_year(),
            sec_venues_a(),
            sec_venues_b(),
            sec_venues_c(),
            sec_agreement(),
            sec_contract(),
            sec_logos(),
            sec_cards(),
            sec_website(),
            TAIL,
        ]
    )


def sec_cover():
    return f"""
<section class="page cover" id="sec-cover">
  <div class="cover-top"></div><div class="cover-bot"></div>
  <div class="orb orb1"></div><div class="orb orb2"></div><div class="orb orb3"></div>
  <div class="grid-bg"></div>
  <div class="content" style="position:relative;z-index:2;">
    <div class="logo-grad">LUXE</div>
    <h1 class="main">Business Growth Plan</h1>
    <p class="sub">LUXE Vending LLC · Automated age-verified retail · Detroit, Michigan · Founded April 2026</p>
    <div class="partners">
      <div class="partner"><div class="n">Adam Shamsedin</div><div class="r">Co-Founder · 50%</div></div>
      <div class="partner"><div class="n">Ibrahem Alrabady</div><div class="r">Co-Founder · 50%</div></div>
    </div>
    <div class="stats">
      <div class="cell"><div class="num">$3,450</div><div class="lbl">Slim Wall (primary)</div></div>
      <div class="cell"><div class="num">$25</div><div class="lbl">Top SKU price (plan)</div></div>
      <div class="cell"><div class="num">42</div><div class="lbl">Year 5 machine goal</div></div>
      <div class="cell"><div class="num">$2.84M</div><div class="lbl">5-yr partner (best)</div></div>
    </div>
    <p style="text-align:center;margin-top:28px;font-size:11px;color:rgba(255,255,255,.35);">Confidential · April 2026</p>
  </div>
</section>
"""


def sec_summary():
    return """
<section class="page watermark" id="sec-summary">
  <div class="content">
    <div class="sec-head">
      <div class="eyebrow">Company Overview</div>
      <h2 class="sec-title">Executive Summary</h2>
      <p class="sec-sub">LUXE Vending LLC deploys VapeTM age-verified vending machines in high-traffic hospitality venues across Michigan, with expansion into Ohio (Years 2–3) and Florida (Year 3).</p>
      <div class="grad-line"></div>
    </div>
    <div class="grid2">
      <div class="card">
        <strong>LUXE Vending LLC</strong><br><br>
        <strong>Members:</strong> Adam Shamsedin (50%) · Ibrahem Alrabady (50%)<br>
        <strong>Founded:</strong> April 2026<br>
        <strong>LLC filed &amp; finalized:</strong> April 28, 2026<br>
        <strong>Operating agreement:</strong> Signed April 28, 2026<br>
        <strong>Next priority:</strong> Commercial business address (actively searching)<br>
        <strong>Website:</strong> luxevending.com (in development)<br>
        <strong>Live preview:</strong> boisterous-medovik-075afb.netlify.app
      </div>
      <div class="card">
        <strong>Technology</strong><br><br>
        VapeTM Slim Wall machines · touchscreen · integrated ID scanner (barcode on back of government ID) before payment · VapeTM mobile app for inventory and sales · 1-year warranty.<br><br>
        <strong>Compliance:</strong> Michigan tobacco retail licensing maintained by Operator; venues carry zero sales compliance liability per placement agreement.
      </div>
    </div>
  </div>
</section>
"""


def sec_machine():
    return """
<section class="page watermark" id="sec-machine">
  <div class="content">
    <div class="sec-head">
      <div class="eyebrow">Equipment</div>
      <h2 class="sec-title">Machine Specifications (VapeTM)</h2>
      <p class="sec-sub">Two Slim Wall options — primary vape configuration plus nicotine-pouch-only variant.</p>
      <div class="grad-line"></div>
    </div>
    <div class="grid2">
      <div class="card">
        <strong>Machine A — Slim Wall (Primary)</strong><br>
        Sleek wall-mounted vape vending · touchscreen · slim profile<br><br>
        <strong>Price:</strong> $3,450<br>
        <strong>Dimensions:</strong> W 23.8" × D 10.2" × H 40.6"<br>
        <div style="margin-top:10px;height:90px;background:linear-gradient(145deg,#1e1b4b,#312e81);border-radius:8px;display:flex;align-items:center;justify-content:center;color:#94a3b8;font-size:11px;">Reference: VapeTM Slim Wall product imagery</div>
      </div>
      <div class="card">
        <strong>Machine B — Slim Wall Tin Lift</strong><br>
        America's first nicotine pouch–focused Slim Wall<br><br>
        <strong>Price:</strong> $3,500<br>
        <strong>Dimensions:</strong> W 23.6" × D 10.2" × H 40.5"<br>
        <div style="margin-top:10px;height:90px;background:linear-gradient(145deg,#1e293b,#0f172a);border-radius:8px;display:flex;align-items:center;justify-content:center;color:#94a3b8;font-size:11px;">Reference: VapeTM Tin Lift product imagery</div>
      </div>
    </div>
    <p style="margin:14px 0 8px;"><strong>Coil capacity (Slim &amp; Mega Wall — 360mm coils)</strong></p>
    <div class="table-wrap"><table>
      <thead><tr><th>Coil</th><th>Slots per aisle</th></tr></thead>
      <tbody>
        <tr><td>22mm</td><td>16</td></tr>
        <tr><td>35mm</td><td>10</td></tr>
        <tr><td>45mm</td><td>8</td></tr>
        <tr><td>50mm</td><td>7</td></tr>
        <tr><td>55mm</td><td>6</td></tr>
      </tbody>
    </table></div>
    <div class="formula-box">
      Total startup cost per deployed machine ≈ <strong>$4,700</strong> (e.g. Machine A $3,450 + initial product inventory fill).<br>
      Age verification: ID scanner reads barcode on driver license or government ID before payment. Integrated with VapeTM app for inventory + sales tracking.
    </div>
    <p style="margin-top:12px;"><strong>VapeTM onboarding</strong></p>
    <ol style="margin-left:18px;line-height:1.7;">
      <li>Order machine from VapeTM</li>
      <li>Set up via VapeTM app at <strong>start.vapetm.com</strong></li>
      <li>Install, stock, profit — track sales and inventory on mobile</li>
    </ol>
  </div>
</section>
"""


def sec_products():
    return """
<section class="page watermark" id="sec-products">
  <div class="content">
    <div class="sec-head">
      <div class="eyebrow">Unit Economics</div>
      <h2 class="sec-title">Product Pricing &amp; Net Profit</h2>
      <p class="sec-sub">Master formula: <strong>X = Sale Price × 0.91 − COGS</strong> (6% Michigan sales tax + 3% processing). LUXE Net = X × (1 − venue share). Per partner = LUXE Net ÷ 2.</p>
      <div class="grad-line"></div>
    </div>
    <div class="formula-box">
      STEP 1 — Gross net (X):&nbsp; X = Price × (1 − 0.06 − 0.03) − COGS = Price × 0.91 − COGS<br>
      STEP 2 — After venue share:&nbsp; e.g. 10% venue → multiply X by 0.90 &nbsp;|&nbsp; 7.5% → 0.925 &nbsp;|&nbsp; 15% → 0.85 &nbsp;|&nbsp; 20% → 0.80<br>
      STEP 3 — Per partner:&nbsp; ÷ 2
    </div>
    <div class="table-wrap"><table>
      <thead><tr><th>SKU / Row</th><th>Sell</th><th>Tax 6%</th><th>Proc 3%</th><th>COGS</th><th>X</th><th>LUXE net @10%</th><th>/Partner</th></tr></thead>
      <tbody>
        <tr><td>Zyn rows 1–2</td><td>$10.00</td><td>$0.60</td><td>$0.30</td><td>$3.50</td><td>$5.60</td><td>$5.04</td><td>$2.52</td></tr>
        <tr><td>Breeze Pro rows 3–6</td><td>$20.00</td><td>$1.20</td><td>$0.60</td><td>$7.00</td><td>$11.20</td><td>$10.08</td><td>$5.04</td></tr>
        <tr><td>Breeze Prime rows 7–8</td><td>$25.00</td><td>$1.50</td><td>$0.75</td><td>$11.50</td><td>$11.25</td><td>$10.125→<strong>$10.13</strong></td><td>$5.06</td></tr>
        <tr><td>Geek Bar rows 9–10</td><td>$25.00</td><td>$1.50</td><td>$0.75</td><td>$12.00</td><td>$10.75</td><td>$9.675→<strong>$9.68</strong></td><td>$4.84</td></tr>
      </tbody>
    </table></div>
    <p style="margin:12px 0 6px;"><strong>Venue revenue share tiers (policy)</strong></p>
    <div class="table-wrap"><table>
      <thead><tr><th>Tier</th><th>Traffic</th><th>Venue share</th><th>LUXE keeps</th></tr></thead>
      <tbody>
        <tr><td>Tier 1 — Standard</td><td>Moderate</td><td>7.5% – 10%</td><td>90% – 92.5% of X</td></tr>
        <tr><td>Tier 2 — Mid</td><td>Elevated</td><td>10% – 15%</td><td>85% – 90% of X</td></tr>
        <tr><td>Tier 3 — Premium</td><td>Highest turnover</td><td>15% – 20%</td><td>80% – 85% of X</td></tr>
      </tbody>
    </table></div>
    <p class="sec-sub" style="margin-top:10px;">Rule: keep venue share under <strong>10.5%</strong> except for premium high-turn locations; never exceed <strong>20%</strong>.</p>
    <div class="chart-box"><canvas id="chartProducts" height="200"></canvas></div>
    <div class="chart-box"><canvas id="chartVenueShare" height="180"></canvas></div>
  </div>
</section>
"""


def sec_revenue():
    return """
<section class="page watermark" id="sec-revenue">
  <div class="content">
    <div class="sec-head">
      <div class="eyebrow">Forecasts</div>
      <h2 class="sec-title">Revenue Projections</h2>
      <p class="sec-sub">Busy venue — one full machine cycle per week (model). Weekly LUXE net components use 10% venue share on X.</p>
      <div class="grad-line"></div>
    </div>
    <div class="table-wrap"><table>
      <thead><tr><th>Line</th><th>Calc</th><th>Weekly LUXE net</th></tr></thead>
      <tbody>
        <tr><td>Zyns</td><td>40 × $5.04</td><td>$201.60</td></tr>
        <tr><td>Breeze Pro</td><td>64 × $10.08</td><td>$645.12</td></tr>
        <tr><td>Breeze Prime</td><td>10 × $10.13</td><td>$101.30</td></tr>
        <tr><td>Geek Bar</td><td>10 × $9.68</td><td>$96.80</td></tr>
        <tr><td><strong>Total</strong></td><td></td><td><strong>$1,044.82</strong></td></tr>
      </tbody>
    </table></div>
    <p style="margin:12px 0;">Monthly (×4.33): <strong>$4,524.07</strong> LUXE net · <strong>$2,262.04</strong> per partner (HIGH).</p>
    <div class="grid2">
      <div class="card"><strong>LOW</strong> (30% of busy): $1,357.22/mo LUXE net · <strong>$678.61</strong>/partner</div>
      <div class="card"><strong>MID</strong> (60% of busy): $2,714.44/mo LUXE net · <strong>$1,357.22</strong>/partner</div>
    </div>
    <p style="margin:12px 0;"><strong>HIGH</strong>: $4,524.07/mo LUXE net · $2,262.04/partner (per machine).</p>
    <div class="chart-box"><canvas id="chartBreakeven" height="220"></canvas></div>
    <div class="chart-box"><canvas id="chartOneTwo" height="220"></canvas></div>
    <p class="sec-sub">Break-even chart: cumulative LUXE net (MID venue, one machine) vs. $4,700 startup. One-machine vs. two-machine chart assumes same per-machine MID monthly net × months.</p>
    <h3 class="revenue-h3">Year 1 — Monthly projection (MID scenario, 5 machines)</h3>
    <p class="sec-sub">$1,221 per partner per machine per month (10% venue on MID base) · 5 machines = <strong>$6,105</strong> per partner per month · annual <strong>$73,260</strong> (matches 5-year MID Year 1).</p>
    <div class="table-wrap"><table>
      <thead><tr><th>Month</th><th>Per partner (5 machines)</th><th>Cumulative (YTD)</th></tr></thead>
      <tbody>
        <tr><td>Jan</td><td>$6,105</td><td>$6,105</td></tr>
        <tr><td>Feb</td><td>$6,105</td><td>$12,210</td></tr>
        <tr><td>Mar</td><td>$6,105</td><td>$18,315</td></tr>
        <tr><td>Apr</td><td>$6,105</td><td>$24,420</td></tr>
        <tr><td>May</td><td>$6,105</td><td>$30,525</td></tr>
        <tr><td>Jun</td><td>$6,105</td><td>$36,630</td></tr>
        <tr><td>Jul</td><td>$6,105</td><td>$42,735</td></tr>
        <tr><td>Aug</td><td>$6,105</td><td>$48,840</td></tr>
        <tr><td>Sep</td><td>$6,105</td><td>$54,945</td></tr>
        <tr><td>Oct</td><td>$6,105</td><td>$61,050</td></tr>
        <tr><td>Nov</td><td>$6,105</td><td>$67,155</td></tr>
        <tr><td>Dec</td><td>$6,105</td><td>$73,260</td></tr>
      </tbody>
    </table></div>
    <div class="chart-box"><canvas id="chartYear1" height="200"></canvas></div>
    <p class="sec-sub">Assumes five machines operating full month each month (no ramp delay).</p>
  </div>
</section>
"""


def sec_five_year():
    return """
<section class="page watermark" id="sec-5year">
  <div class="content">
    <div class="sec-head">
      <div class="eyebrow">Scale</div>
      <h2 class="sec-title">Five-Year Plan — Annual LUXE Net (Per Partner)</h2>
      <p class="sec-sub">Machines: Y1 5 · Y2 12 · Y3 22 (Florida entry) · Y4 32 (FL + OH) · Y5 42 multi-state. Figures below are <strong>per partner annual</strong> LUXE net.</p>
      <div class="grad-line"></div>
    </div>
    <div class="table-wrap"><table>
      <thead><tr><th>Year</th><th>Machines</th><th>Worst</th><th>Mid</th><th>Best</th></tr></thead>
      <tbody>
        <tr><td>1</td><td>5</td><td>$34,620</td><td>$73,260</td><td>$125,520</td></tr>
        <tr><td>2</td><td>12</td><td>$83,088</td><td>$175,824</td><td>$301,248</td></tr>
        <tr><td>3</td><td>22</td><td>$152,328</td><td>$322,344</td><td>$552,288</td></tr>
        <tr><td>4</td><td>32</td><td>$221,568</td><td>$468,864</td><td>$803,328</td></tr>
        <tr><td>5</td><td>42</td><td>$290,808</td><td>$615,384</td><td>$1,054,368</td></tr>
      </tbody>
    </table></div>
    <div class="formula-box">
      <strong>Worst:</strong> LOW $678.61/partner/mo × 0.85 (15% venue) = $577.32 → × machines × 12.<br>
      <strong>Mid:</strong> $1,357.22 × 0.90 = $1,221.50 → × machines × 12.<br>
      <strong>Best:</strong> $2,262.04 × 0.925 = $2,092.39 → × machines × 12.<br>
      <strong>5-year totals / partner:</strong> Worst <strong>$782,412</strong> · Mid <strong>$1,655,676</strong> · Best <strong>$2,836,752</strong>
    </div>
    <div class="chart-box"><canvas id="chart5yLine" height="240"></canvas></div>
    <div class="chart-box"><canvas id="chart5yBar" height="260"></canvas></div>
    <div class="chart-box"><canvas id="chart5yArea" height="260"></canvas></div>
    <p class="sec-sub"><strong>Expansion:</strong> Ohio Phase 2–3 · Florida Phase 3 (Year 3).</p>
  </div>
</section>
"""


def sec_venues_a():
    return f"""
<section class="page watermark" id="sec-venues-a">
  <div class="content">
    <div class="sec-head">
      <div class="eyebrow">Pipeline</div>
      <h2 class="sec-title">Venue List — Detroit · Royal Oak · Plymouth · Birmingham</h2>
      <p class="sec-sub">Named venues for outreach prioritization ({N7A} locations).</p>
      <div class="grad-line"></div>
    </div>
    <div class="table-wrap venue-database"><table>
      <thead><tr><th>Venue</th><th>City/Area</th><th>Type</th><th>Guests/wk</th><th>Tier</th><th>Notes</th></tr></thead>
      <tbody>{render_venues(VENUES_7A)}</tbody>
    </table></div>
    <div class="summary-strip">{N7A} venues listed · Tier-weighted priority scoring · Dense nightlife &amp; hospitality footprint</div>
  </div>
</section>
"""


def sec_venues_b():
    return f"""
<section class="page watermark" id="sec-venues-b">
  <div class="content">
    <div class="sec-head">
      <div class="eyebrow">Pipeline</div>
      <h2 class="sec-title">Venue List — Ann Arbor · Lansing · Ohio</h2>
      <p class="sec-sub">{N7B} locations ({NTOT} cumulative with Sec 7A &amp; 7C).</p>
      <div class="grad-line"></div>
    </div>
    <div class="table-wrap venue-database"><table>
      <thead><tr><th>Venue</th><th>City/Area</th><th>Type</th><th>Guests/wk</th><th>Tier</th><th>Notes</th></tr></thead>
      <tbody>{render_venues(VENUES_7B)}</tbody>
    </table></div>
    <div class="summary-strip">Ohio rollout Phase 2–3 · Columbus &amp; Cleveland clusters</div>
  </div>
</section>
"""


def sec_venues_c():
    return f"""
<section class="page watermark" id="sec-venues-c">
  <div class="content">
    <div class="sec-head">
      <div class="eyebrow">Pipeline</div>
      <h2 class="sec-title">Venue List — Florida (Phase 3)</h2>
      <p class="sec-sub">{N7C} Florida targets · Year 3 entry · {NTOT} total named venues across all sections.</p>
      <div class="grad-line"></div>
    </div>
    <div class="table-wrap venue-database"><table>
      <thead><tr><th>Venue</th><th>City/Area</th><th>Type</th><th>Guests/wk</th><th>Tier</th><th>Notes</th></tr></thead>
      <tbody>{render_venues(VENUES_7C)}</tbody>
    </table></div>
    <div class="summary-strip"><strong>{NTOT}</strong> total named venues · Miami · Tampa · Orlando</div>
  </div>
</section>
"""


def sec_agreement():
    return """
<section class="page watermark" id="sec-agreement">
  <div class="content">
    <div class="sec-head">
      <div class="eyebrow">Governance</div>
      <h2 class="sec-title">Operating Agreement Summary</h2>
      <p class="sec-sub">Key terms reflected from the members' operating agreement (executed April 28, 2026).</p>
      <div class="grad-line"></div>
    </div>
    <div class="table-wrap"><table>
      <thead><tr><th>Topic</th><th>Summary</th></tr></thead>
      <tbody>
        <tr><td>Entity</td><td>LUXE Vending LLC — Michigan LLC</td></tr>
        <tr><td>Members</td><td>Adam Shamsedin 50% · Ibrahem Alrabady 50%</td></tr>
        <tr><td>Purpose</td><td>Automated retail vending operations</td></tr>
        <tr><td>Duration</td><td>Perpetual unless dissolved</td></tr>
        <tr><td>Distributions</td><td>50/50 of net cash after expenses and reserves</td></tr>
        <tr><td>Additional capital</td><td>Equal contributions required; non-contributing member may face dilution per agreement</td></tr>
        <tr><td>Roles</td><td>Ibrahem Alrabady: financial record-keeping · Adam Shamsedin: social media, website development &amp; maintenance</td></tr>
        <tr><td>Transfer</td><td>No transfer without unanimous written consent</td></tr>
        <tr><td>ROFR</td><td>Existing members — 30-day window</td></tr>
        <tr><td>Death / beneficiary</td><td>Interest to designated beneficiary; surviving member 90-day buyout option</td></tr>
        <tr><td>Trade secrets</td><td>Location lists, route data, automation workflows</td></tr>
        <tr><td>Confidentiality</td><td>Perpetual after involvement</td></tr>
        <tr><td>IP</td><td>All intellectual property owned by LLC</td></tr>
        <tr><td>Voting / deadlock</td><td>50/50 — mediation for impasse</td></tr>
        <tr><td>Indemnification</td><td>Company indemnifies members as stated in agreement</td></tr>
        <tr><td>Dissolution</td><td>Unanimous consent required</td></tr>
        <tr><td>Non-compete</td><td>No competing vending business in same markets during membership</td></tr>
      </tbody>
    </table></div>
    <div class="grid2" style="margin-top:28px;">
      <div class="card">
        <div style="border-bottom:1px solid #333;padding-bottom:40px;margin-bottom:8px;"></div>
        <strong>Adam Shamsedin</strong><br>
        Co-Founder &amp; Partner<br><br>
        Date: ____________________
      </div>
      <div class="card">
        <div style="border-bottom:1px solid #333;padding-bottom:40px;margin-bottom:8px;"></div>
        <strong>Ibrahem Alrabady</strong><br>
        Co-Founder &amp; Partner<br><br>
        Date: ____________________
      </div>
    </div>
  </div>
</section>
"""


def sec_contract():
    return """
<section class="page contract-page" id="sec-contract">
  <div class="content">
    <div class="contract-head">
      <div class="contract-logo">LUXE</div>
      <div style="text-align:right;font-size:10px;color:#555;">LUXE Vending LLC<br>Michigan LLC</div>
    </div>
    <h2>Vending Machine Placement Agreement</h2>
    <p>This Vending Machine Placement Agreement ("Agreement") is entered into as of _______________, 2026, between:</p>
    <p><strong>OPERATOR:</strong> LUXE Vending LLC, a Michigan Limited Liability Company ("Operator"), and<br><br>
    <strong>VENUE:</strong> _________________________________________________ ("Venue")<br>
    located at _________________________________________________</p>
    <div class="clause"><strong>1. PLACEMENT &amp; EQUIPMENT</strong><br>
    Operator shall install one (1) age-verified vending machine ("Machine") at Venue's location. The Machine remains the sole property of Operator at all times.</div>
    <div class="clause"><strong>2. VENUE OBLIGATIONS</strong><br>
    Venue agrees to: (a) minimum 2ft × 2ft floor or wall space; (b) standard 110V outlet; (c) reasonable access for restocking and maintenance; (d) not obstruct, tamper with, or relocate the Machine.</div>
    <div class="clause"><strong>3. REVENUE SHARE</strong><br>
    Venue shall receive ______% of gross machine sales, paid monthly by the 5th of the following month. Operator provides monthly revenue report.<br><br>
    Revenue share tier (check one):<br>
    ☐ Standard (7.5%–10%) · ☐ Mid-Tier (10%–15%) · ☐ Premium (15%–20%)</div>
    <div class="clause"><strong>4. AGE VERIFICATION &amp; COMPLIANCE</strong><br>
    Machine includes integrated ID verification (government ID barcode scan) before purchase. Operator maintains Michigan tobacco retail licensing. Venue bears zero liability for machine sales compliance.</div>
    <div class="clause"><strong>5. TERM &amp; TERMINATION</strong><br>
    Initial term 12 months from deployment. Either party may terminate with 30 days written notice. Operator removes Machine within 15 days.</div>
    <div class="clause"><strong>6. PROPERTY &amp; ASSIGNMENT</strong><br>
    Machine and inventory remain Operator property. Operator may assign to successor if terms unchanged.</div>
    <div class="clause"><strong>7. INSURANCE</strong><br>
    Operator maintains ≥ $1,000,000 general liability, Venue as additional insured.</div>
    <div class="clause"><strong>8. INDEMNIFICATION</strong><br>
    Each party indemnifies the other for claims arising from its own negligence or misconduct.</div>
    <div class="clause"><strong>9. GOVERNING LAW</strong><br>
    State of Michigan.</div>
    <div class="clause"><strong>10. SIGNATURES</strong></div>
    <p><strong>FOR LUXE VENDING LLC (OPERATOR)</strong></p>
    <div class="sig">
      <div>Signature: __________________________ &nbsp; Date: _________<br>Printed: Adam Shamsedin · Co-Founder &amp; Partner</div>
      <div>Signature: __________________________ &nbsp; Date: _________<br>Printed: Ibrahem Alrabady · Co-Founder &amp; Partner</div>
    </div>
    <p style="margin-top:28px;"><strong>FOR VENUE</strong></p>
    <p>Signature: __________________________ &nbsp; Date: _________<br>
    Printed: __________________________ &nbsp; Title: __________________________</p>
  </div>
</section>
"""


def sec_logos():
    return """
<section class="page watermark" id="sec-logos">
  <div class="content">
    <div class="sec-head">
      <div class="eyebrow">Brand</div>
      <h2 class="sec-title">Logo Variations</h2>
      <p class="sec-sub">Five approved marks · Hex: #A855F7 · #38BDF8 · #4ADE80 · #09090F · #FFFFFF</p>
      <div class="grad-line"></div>
    </div>
    <div class="logo-showcase">
      <div class="logo-card">
        <h4>1 — Primary horizontal</h4>
        <p style="font-size:10px;color:#64748b;margin-bottom:8px;">Use: website header, decks · Dark bg</p>
        <div class="demo-area" style="background:#09090F;">
          <svg width="220" height="48" viewBox="0 0 220 48" xmlns="http://www.w3.org/2000/svg">
            <defs><linearGradient id="g1" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="#A855F7"/><stop offset="50%" stop-color="#38BDF8"/><stop offset="100%" stop-color="#4ADE80"/></linearGradient></defs>
            <text x="0" y="36" font-family="Syne,Arial,sans-serif" font-weight="800" font-size="36" fill="url(#g1)">LUXE</text>
            <rect x="118" y="10" width="1" height="26" fill="rgba(255,255,255,.25)"/>
            <text x="128" y="30" font-family="Arial,sans-serif" font-size="10" fill="rgba(255,255,255,.45)" letter-spacing="3">VENDING</text>
          </svg>
        </div>
      </div>
      <div class="logo-card">
        <h4>2 — Stacked</h4>
        <p style="font-size:10px;color:#64748b;">Use: poster · Dark bg</p>
        <div class="demo-area" style="background:#09090F;flex-direction:column;">
          <svg width="120" height="72" viewBox="0 0 120 72"><defs><linearGradient id="g2" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stop-color="#A855F7"/><stop offset="100%" stop-color="#38BDF8"/></linearGradient></defs>
          <rect x="20" y="0" width="80" height="3" fill="url(#g2)"/>
          <text x="60" y="44" text-anchor="middle" font-family="Syne,Arial,sans-serif" font-weight="800" font-size="28" fill="url(#g2)">LUXE</text>
          <text x="60" y="64" text-anchor="middle" font-family="Arial,sans-serif" font-size="9" fill="rgba(255,255,255,.4)" letter-spacing="4">VENDING</text></svg>
        </div>
      </div>
      <div class="logo-card">
        <h4>3 — Lettermark</h4>
        <p style="font-size:10px;color:#64748b;">Use: app icon · favicon</p>
        <div class="demo-area" style="background:#09090F;">
          <svg width="80" height="80" viewBox="0 0 80 80"><defs><linearGradient id="g3" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="#A855F7"/><stop offset="100%" stop-color="#4ADE80"/></linearGradient></defs>
          <polygon points="40,4 76,22 76,58 40,76 4,58 4,22" fill="none" stroke="url(#g3)" stroke-width="2"/>
          <text x="40" y="50" text-anchor="middle" font-family="Syne,Arial,sans-serif" font-weight="800" font-size="32" fill="url(#g3)">L</text></svg>
        </div>
      </div>
      <div class="logo-card">
        <h4>4 — Minimal white</h4>
        <p style="font-size:10px;color:#64748b;">Use: dark UI · photography overlays</p>
        <div class="demo-area" style="background:#111;">
          <svg width="160" height="44" viewBox="0 0 160 44" aria-label="LUXE wordmark white">
            <text x="80" y="34" text-anchor="middle" font-family="Syne,Arial,sans-serif" font-weight="800" font-size="32" fill="#FFFFFF">LUXE</text>
          </svg>
        </div>
      </div>
      <div class="logo-card">
        <h4>5 — Light mode</h4>
        <p style="font-size:10px;color:#64748b;">Use: print on white · contracts</p>
        <div class="demo-area" style="background:#fff;border:1px solid #e2e8f0;">
          <svg width="180" height="40"><defs><linearGradient id="g5" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stop-color="#7C3AED"/><stop offset="100%" stop-color="#0EA5E9"/></linearGradient></defs>
          <text x="0" y="32" font-family="Syne,Arial,sans-serif" font-weight="800" font-size="32" fill="url(#g5)">LUXE</text></svg>
        </div>
      </div>
    </div>
  </div>
</section>
"""


def sec_cards():
    return """
<section class="page watermark" id="sec-cards">
  <div class="content">
    <div class="sec-head">
      <div class="eyebrow">Collateral</div>
      <h2 class="sec-title">Business Card Concepts</h2>
      <p class="sec-sub">3.5" × 2" · 0.125" bleed all sides · 300 DPI minimum for print</p>
      <div class="grad-line"></div>
    </div>
    <p style="margin-bottom:16px;font-size:11px;color:#64748b;"><strong>Send to print:</strong> CMYK where possible · outline fonts · include bleed 0.125" · minimum 300 DPI · PDF/X preferred.</p>
    <div class="cards-row">
      <div>
        <div class="label">Card 1 — Dark luxury · Front</div>
        <div class="biz-card" style="background:#09090F;display:flex;">
          <div style="width:38%;display:flex;align-items:center;justify-content:center;border-right:1px solid rgba(255,255,255,.1);">
            <span style="font-family:Syne,sans-serif;font-weight:800;font-size:14px;background:linear-gradient(90deg,#A855F7,#38BDF8,#4ADE80);-webkit-background-clip:text;background-clip:text;color:transparent;">LUXE</span>
          </div>
          <div style="flex:1;padding:12px;">
            <div style="color:#fff;font-family:Syne,sans-serif;font-weight:800;font-size:14px;">Adam Shamsedin</div>
            <div style="color:#A855F7;font-size:9px;letter-spacing:2px;">CO-FOUNDER</div>
            <div style="color:#666;font-size:10px;margin-top:8px;">hello@luxevending.com</div>
          </div>
        </div>
        <div class="label" style="margin-top:28px;">Card 1 — Back</div>
        <div class="biz-card" style="background:linear-gradient(135deg,#7C3AED,#0EA5E9,#4ADE80);display:flex;align-items:center;justify-content:center;">
          <div style="text-align:center;color:#fff;font-family:Syne,sans-serif;font-weight:800;font-size:36px;">L</div>
        </div>
      </div>
      <div>
        <div class="label">Card 2 — Minimal · Front</div>
        <div class="biz-card" style="background:#fff;border:1px solid #e2e8f0;">
          <div style="height:3px;background:linear-gradient(90deg,#7C3AED,#0EA5E9);"></div>
          <div style="padding:12px;">
            <div style="font-family:Syne,sans-serif;font-weight:800;font-size:16px;background:linear-gradient(90deg,#7C3AED,#0EA5E9);-webkit-background-clip:text;background-clip:text;color:transparent;">LUXE VENDING</div>
            <div style="margin-top:8px;font-size:11px;color:#0f172a;">Ibrahem Alrabady</div>
            <div style="font-size:10px;color:#64748b;">Co-Founder</div>
          </div>
        </div>
        <div class="label" style="margin-top:28px;">Card 2 — Back</div>
        <div class="biz-card" style="background:#09090F;display:flex;align-items:center;justify-content:center;color:#fff;font-family:Syne,sans-serif;font-weight:800;">LUXE</div>
      </div>
      <div>
        <div class="label">Card 3 — Split · Front</div>
        <div class="biz-card" style="display:flex;padding:0;">
          <div style="width:50%;background:#09090F;color:#fff;padding:12px;display:flex;align-items:center;font-family:Syne,sans-serif;font-weight:800;font-size:13px;">LUXE</div>
          <div style="width:50%;background:linear-gradient(180deg,#7C3AED,#0EA5E9);"></div>
        </div>
        <div class="label" style="margin-top:28px;">Card 3 — Back</div>
        <div class="biz-card" style="background:#f8fafc;border:1px solid #e2e8f0;padding:12px;font-size:10px;">luxevending.com · Detroit, MI</div>
      </div>
    </div>
  </div>
</section>
"""


def sec_website():
    return """
<section class="page watermark" id="sec-website">
  <div class="content">
    <div class="sec-head">
      <div class="eyebrow">Digital</div>
      <h2 class="sec-title">Website Overview</h2>
      <p class="sec-sub">Production stack &amp; deployment</p>
      <div class="grad-line"></div>
    </div>
    <div class="card">
      <div style="height:160px;background:linear-gradient(180deg,#e0e7ff,#f8fafc);border-radius:8px;display:flex;align-items:center;justify-content:center;border:1px solid var(--border);margin-bottom:12px;">
        <span style="color:#64748b;font-size:12px;">luxevending.com — mockup / hero</span>
      </div>
      <p><strong>Structure:</strong> Home · About · Pricing · Partner With Us · Contact</p>
      <p style="margin-top:8px;"><strong>Tech:</strong> React · Vite · Framer Motion · hosted on Netlify</p>
      <p style="margin-top:8px;"><strong>Features:</strong> Age-verified partner application · animated machine narrative · counters · responsive layout · custom motion</p>
      <p style="margin-top:8px;"><strong>Status LIVE:</strong> <a href="https://boisterous-medovik-075afb.netlify.app" target="_blank" rel="noopener">boisterous-medovik-075afb.netlify.app</a></p>
      <p style="margin-top:8px;"><strong>Custom domain:</strong> luxevending.com (to be connected)</p>
      <p style="margin-top:8px;"><strong>Source:</strong> Full production codebase maintained on GitHub (private/org per team policy).</p>
    </div>
  </div>
</section>
"""


HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>LUXE Vending — Business Growth Plan 2026</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:ital,wght@0,300;0,400;0,500;0,700;1,400&family=Syne:wght@700;800&display=swap" rel="stylesheet">
<script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.1/dist/chart.umd.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/html2pdf.js/0.10.1/html2pdf.bundle.min.js"></script>
<style>
*{box-sizing:border-box;margin:0;padding:0;-webkit-print-color-adjust:exact!important;print-color-adjust:exact!important;}
:root{--purple:#7C3AED;--blue:#38BDF8;--green:#4ADE80;--dark:#09090F;--surface:#F8F7FF;--border:#E2E0F0;--text:#1a1a2e;--muted:#6B7280;}
body{font-family:'DM Sans',sans-serif;background:#eef0f8;color:var(--text);font-size:13px;line-height:1.5;}
#printNav{position:sticky;top:0;z-index:10000;background:rgba(9,9,15,.96);backdrop-filter:blur(12px);padding:10px 14px;display:flex;flex-wrap:wrap;align-items:center;gap:8px;border-bottom:2px solid var(--purple);}
#printNav button{font-family:'Syne',sans-serif;font-size:10px;font-weight:800;letter-spacing:1px;text-transform:uppercase;border:none;border-radius:999px;padding:8px 14px;cursor:pointer;}
#printNav .btn-pdf{background:linear-gradient(135deg,var(--purple),#0EA5E9);color:#fff;}
#printNav .btn-print{background:#fff;color:var(--dark);border:1px solid var(--border);}
#printNav a.jump{color:#c4b5fd;text-decoration:none;padding:6px 8px;font-size:11px;font-weight:700;}
#printNav span{color:#888;font-size:10px;}
#plan{max-width:920px;margin:0 auto;padding:16px;}
.page{position:relative;max-width:900px;margin:0 auto 20px;background:#fff;padding:40px 44px 48px;border-radius:12px;box-shadow:0 12px 40px rgba(9,9,15,.08);page-break-after:always;}
.page.watermark::before{content:"LUXE VENDING";position:absolute;top:45%;left:50%;transform:translate(-50%,-50%) rotate(-45deg);font-family:'Syne',sans-serif;font-size:72px;font-weight:800;color:#94a3b8;opacity:.025;pointer-events:none;z-index:0;}
.content{position:relative;z-index:2;}
.eyebrow{font-family:'Syne',sans-serif;font-size:10px;font-weight:700;letter-spacing:3px;text-transform:uppercase;color:var(--purple);margin-bottom:6px;}
.sec-title{font-family:'Syne',sans-serif;font-size:28px;font-weight:800;color:var(--dark);}
.sec-sub{font-size:13px;font-weight:300;color:var(--muted);margin-top:6px;}
.sec-head{margin-bottom:18px;}
.revenue-h3{font-family:'Syne',sans-serif;font-size:15px;font-weight:800;color:var(--dark);margin:18px 0 8px;}
.grad-line{height:3px;width:120px;background:linear-gradient(90deg,var(--purple),var(--blue),var(--green));border-radius:99px;margin-top:12px;}
.table-wrap{border:1px solid var(--border);border-radius:10px;overflow:hidden;margin:12px 0;}
table{width:100%;border-collapse:collapse;font-size:10.5px;}
th{background:#09090F;color:#fff;padding:8px 10px;font-size:9px;text-transform:uppercase;letter-spacing:.5px;}
td{padding:8px 10px;border-bottom:1px solid #f0eef8;}
tr:nth-child(even) td{background:#FAFAFE;}
.card{background:var(--surface);border:1px solid var(--border);border-radius:10px;padding:14px;border-left:4px solid var(--purple);}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:14px;}
.chart-box{border:1px solid var(--border);border-radius:10px;padding:12px;margin:12px 0;min-height:200px;}
.cover{position:relative;background:var(--dark)!important;color:#f8fafc;padding:36px 44px;min-height:11in;overflow:hidden;}
.cover .orb{position:absolute;border-radius:50%;filter:blur(60px);opacity:.35;pointer-events:none;}
.cover .orb1{width:640px;height:640px;background:radial-gradient(circle,rgba(168,85,247,.5),transparent 70%);top:-200px;left:-180px;}
.cover .orb2{width:560px;height:560px;background:radial-gradient(circle,rgba(56,189,248,.4),transparent 70%);bottom:-160px;right:-140px;}
.cover .orb3{width:280px;height:280px;background:radial-gradient(circle,rgba(74,222,128,.25),transparent 70%);top:38%;right:12%;}
.cover .grid-bg{position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.03) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.03) 1px,transparent 1px);background-size:40px 40px;}
.cover-top,.cover-bot{position:absolute;left:0;right:0;height:3px;}
.cover-top{top:0;background:linear-gradient(90deg,#A855F7,#38BDF8,#4ADE80);}
.cover-bot{bottom:0;background:linear-gradient(90deg,#4ADE80,#38BDF8,#A855F7);}
.logo-grad{font-family:'Syne',sans-serif;font-weight:800;font-size:clamp(40px,8vw,56px);text-align:center;background:linear-gradient(90deg,#A855F7,#38BDF8,#4ADE80);-webkit-background-clip:text;background-clip:text;color:transparent;margin:20px 0;}
.cover h1.main{font-family:'Syne',sans-serif;font-weight:800;color:#fff;font-size:clamp(32px,6vw,46px);text-align:center;}
.cover .sub{color:rgba(255,255,255,.45);text-align:center;font-size:14px;max-width:560px;margin:0 auto 24px;}
.cover .partners{display:flex;justify-content:center;gap:16px;flex-wrap:wrap;margin:24px 0;}
.cover .partner{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.12);border-radius:10px;padding:14px 22px;text-align:center;}
.cover .partner .n{font-family:'Syne',sans-serif;font-weight:700;color:#fff;}
.cover .partner .r{font-size:9px;letter-spacing:2px;text-transform:uppercase;color:rgba(255,255,255,.4);margin-top:4px;}
.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin-top:20px;}
.stats .cell{background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.1);border-radius:10px;padding:14px;text-align:center;}
.stats .num{font-family:'Syne',sans-serif;font-weight:800;font-size:22px;color:#fff;}
.stats .lbl{font-size:9px;text-transform:uppercase;letter-spacing:1px;color:rgba(255,255,255,.35);margin-top:4px;}
.venue-database td{font-size:10px;}
.venue-city-header td{background:#09090F!important;color:#fff!important;font-family:'Syne',sans-serif;font-weight:700;font-size:10px;letter-spacing:2px;text-transform:uppercase;}
.guests-col{text-align:right;color:#16A34A;font-weight:700;}
.notes-col{color:#9CA3AF;font-style:italic;font-size:10px;}
.tier-1,.tier-2,.tier-3{font-size:8px;font-weight:700;padding:2px 7px;border-radius:10px;white-space:nowrap;}
.tier-1{background:#EDE9FE;color:#7C3AED;}
.tier-2{background:#E0F2FE;color:#0369A1;}
.tier-3{background:#F0FDF4;color:#15803D;}
.summary-strip{margin-top:12px;background:#09090F;color:#fff;padding:12px;border-radius:10px;font-size:11px;border-top:2px solid transparent;border-image:linear-gradient(90deg,#A855F7,#38BDF8) 1;}
.contract-page{background:#fafafa;font-family:Georgia,'Times New Roman',serif;font-size:11px;padding:36px!important;}
.contract-head{display:flex;justify-content:space-between;border-bottom:3px double #333;padding-bottom:14px;margin-bottom:18px;}
.contract-logo{font-family:'Syne',sans-serif;font-weight:800;font-size:22px;background:linear-gradient(90deg,#7C3AED,#0EA5E9);-webkit-background-clip:text;background-clip:text;color:transparent;}
.contract h2{text-align:center;font-size:14px;letter-spacing:2px;margin:16px 0;}
.contract .clause{margin:10px 0;padding:12px;background:#f3f4f6;border-radius:6px;border-left:3px solid var(--purple);}
.contract .sig{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-top:16px;font-size:11px;}
.formula-box{background:#f5f3ff;border-left:4px solid var(--purple);padding:12px;margin:12px 0;font-family:ui-monospace,monospace;font-size:11px;}
.logo-showcase{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:14px;}
.logo-card{background:var(--surface);border:1px solid var(--border);border-radius:12px;padding:14px;}
.logo-card .demo-area{border-radius:8px;padding:16px;margin:8px 0;min-height:90px;display:flex;align-items:center;justify-content:center;}
.cards-row{display:flex;flex-wrap:wrap;gap:20px;justify-content:flex-start;}
.biz-card{width:3.5in;height:2in;border-radius:8px;box-shadow:0 8px 24px rgba(0,0,0,.12);position:relative;margin-bottom:8px;}
.biz-card .label{font-size:10px;font-weight:700;color:var(--muted);margin-bottom:4px;}
@media print{@page{size:Letter portrait;margin:0.4in;}#printNav{display:none!important;}body{background:#fff;}.page{box-shadow:none;border-radius:0;}}
</style>
</head>
<body>
<nav id="printNav" class="no-print">
  <button type="button" class="btn-pdf" id="btnPdf" disabled>Loading charts…</button>
  <button type="button" class="btn-print" id="btnPrintSection">Print This Section</button>
  <span>Jump:</span>
  <a class="jump" href="#sec-cover">Cover</a>
  <a class="jump" href="#sec-summary">Summary</a>
  <a class="jump" href="#sec-machine">Machine</a>
  <a class="jump" href="#sec-products">Products</a>
  <a class="jump" href="#sec-revenue">Revenue</a>
  <a class="jump" href="#sec-5year">5-Year</a>
  <a class="jump" href="#sec-venues-a">Venues A</a>
  <a class="jump" href="#sec-venues-b">Venues B</a>
  <a class="jump" href="#sec-venues-c">Venues C</a>
  <a class="jump" href="#sec-agreement">Agreement</a>
  <a class="jump" href="#sec-contract">Contract</a>
  <a class="jump" href="#sec-logos">Logos</a>
  <a class="jump" href="#sec-cards">Cards</a>
  <a class="jump" href="#sec-website">Website</a>
</nav>
<div id="plan">
"""


TAIL = """
</div>
<script>
(function(){
  var chartsReady = 0;
  function done(){ chartsReady++; if (chartsReady >= 8) { var b = document.getElementById('btnPdf'); b.disabled = false; b.textContent = 'Download Full PDF'; } }
  Chart.defaults.font.family = "'DM Sans', sans-serif";
  Chart.defaults.color = '#475569';
  var fmt = function(v){ return '$' + Math.round(v).toLocaleString(); };

  new Chart(document.getElementById('chartProducts'), {
    type: 'bar',
    data: { labels: ['Zyn', 'Breeze Pro', 'Breeze Prime', 'Geek Bar'],
      datasets: [{ data: [5.04, 10.08, 10.13, 9.68], backgroundColor: ['#16A34A','#7C3AED','#0EA5E9','#D97706'] }] },
    options: { indexAxis: 'y', animation: { duration: 800, onComplete: done }, plugins: { legend: { display: false } } }
  });

  new Chart(document.getElementById('chartVenueShare'), {
    type: 'bar',
    data: { labels: ['7.5%', '10%', '15%', '20%'],
      datasets: [{ label: 'Retention of X', data: [0.925, 0.90, 0.85, 0.80], backgroundColor: '#7C3AED' }] },
    options: { animation: { duration: 800, onComplete: done }, plugins: { tooltip: { callbacks: { label: function(c){ return (c.raw * 100).toFixed(1) + '% of X'; } } } } }
  });

  var months = [1,2,3,4,5,6,7,8,9,10,11,12];
  var monthlyMid = 2714.44;
  new Chart(document.getElementById('chartBreakeven'), {
    type: 'line',
    data: {
      labels: months,
      datasets: [
        { label: 'Cumulative LUXE net (MID)', data: months.map(function(m){ return monthlyMid * m; }), borderColor: '#7C3AED', tension: 0.2 },
        { label: '$4,700 startup', data: months.map(function(){ return 4700; }), borderColor: '#16A34A', borderDash: [6,4], pointRadius: 0 }
      ]
    },
    options: { animation: { duration: 800, onComplete: done }, plugins: { tooltip: { callbacks: { label: function(c){ return fmt(c.parsed.y); } } } } }
  });

  new Chart(document.getElementById('chartOneTwo'), {
    type: 'line',
    data: {
      labels: months,
      datasets: [
        { label: '1 machine', data: months.map(function(m){ return monthlyMid * m; }), borderColor: '#7C3AED', tension: 0.15 },
        { label: '2 machines', data: months.map(function(m){ return monthlyMid * 2 * m; }), borderColor: '#0EA5E9', tension: 0.15 }
      ]
    },
    options: { animation: { duration: 800, onComplete: done } }
  });

  var moLab = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
  var y1Partner = Array(12).fill(6105);
  new Chart(document.getElementById('chartYear1'), {
    type: 'bar',
    data: {
      labels: moLab,
      datasets: [{ label: 'Per partner (MID, 5 machines)', data: y1Partner, backgroundColor: 'rgba(124,58,237,.75)' }]
    },
    options: { animation: { duration: 800, onComplete: done }, plugins: { legend: { display: false } }, scales: { y: { ticks: { callback: function(v){ return '$' + v.toLocaleString(); } } } } }
  });

  var years = ['Y1','Y2','Y3','Y4','Y5'];
  var worstY = [34620, 83088, 152328, 221568, 290808];
  var midY = [73260, 175824, 322344, 468864, 615384];
  var bestY = [125520, 301248, 552288, 803328, 1054368];

  new Chart(document.getElementById('chart5yLine'), {
    type: 'line',
    data: {
      labels: years,
      datasets: [
        { label: 'Worst', data: worstY, borderColor: '#E11D48', tension: 0.2 },
        { label: 'Mid', data: midY, borderColor: '#D97706', tension: 0.2 },
        { label: 'Best', data: bestY, borderColor: '#16A34A', tension: 0.2 }
      ]
    },
    options: { animation: { duration: 800, onComplete: done }, plugins: { tooltip: { callbacks: { label: function(c){ return c.dataset.label + ': ' + fmt(c.parsed.y); } } } } }
  });

  new Chart(document.getElementById('chart5yBar'), {
    type: 'bar',
    data: {
      labels: years,
      datasets: [
        { label: 'Worst', data: worstY, backgroundColor: 'rgba(225,29,72,.75)' },
        { label: 'Mid', data: midY, backgroundColor: 'rgba(217,119,6,.75)' },
        { label: 'Best', data: bestY, backgroundColor: 'rgba(22,163,74,.75)' }
      ]
    },
    options: { animation: { duration: 800, onComplete: done } }
  });

  var m60 = []; for (var i = 1; i <= 60; i++) m60.push(i);
  function cum(series) {
    var monthly = series.map(function(y){ return y / 12; });
    var out = [], t = 0;
    for (var mi = 0; mi < 60; mi++) { t += monthly[Math.floor(mi / 12)]; out.push(Math.round(t)); }
    return out;
  }
  new Chart(document.getElementById('chart5yArea'), {
    type: 'line',
    data: {
      labels: m60,
      datasets: [
        { label: 'Worst cumulative', data: cum(worstY), fill: true, backgroundColor: 'rgba(225,29,72,.1)', borderColor: '#E11D48', tension: 0.1, pointRadius: 0 },
        { label: 'Mid cumulative', data: cum(midY), fill: true, backgroundColor: 'rgba(217,119,6,.1)', borderColor: '#D97706', tension: 0.1, pointRadius: 0 },
        { label: 'Best cumulative', data: cum(bestY), fill: true, backgroundColor: 'rgba(22,163,74,.1)', borderColor: '#16A34A', tension: 0.1, pointRadius: 0 }
      ]
    },
    options: { animation: { duration: 800, onComplete: done }, scales: { x: { max: 60 } } }
  });

  document.getElementById('btnPdf').addEventListener('click', async function () {
    var btn = this; var prev = btn.textContent; btn.textContent = 'Generating…'; btn.disabled = true;
    try {
      await html2pdf().set({
        margin: [10,10,10,10],
        filename: 'LUXE-Vending-Business-Plan-2026.pdf',
        image: { type: 'jpeg', quality: 0.98 },
        html2canvas: { scale: 2, useCORS: true, letterRendering: true, logging: false, backgroundColor: '#ffffff',
          onclone: function(doc){ var s = doc.createElement('style'); s.textContent = '*{-webkit-print-color-adjust:exact!important;}'; doc.head.appendChild(s); } },
        jsPDF: { unit: 'mm', format: 'letter', orientation: 'portrait', compress: true },
        pagebreak: { mode: ['css','legacy'] }
      }).from(document.getElementById('plan')).save();
    } catch (e) { alert('PDF failed — use Chrome'); }
    btn.textContent = prev; btn.disabled = false;
  });

  document.getElementById('btnPrintSection').addEventListener('click', function () {
    var id = prompt('Section id (e.g. sec-cover):', 'sec-cover');
    if (!id) return;
    var sec = document.getElementById(id);
    if (!sec) { alert('Not found'); return; }
    document.querySelectorAll('#plan > section').forEach(function (s) { s.style.display = (s.id === id) ? '' : 'none'; });
    window.print();
    document.querySelectorAll('#plan > section').forEach(function (s) { s.style.display = ''; });
  });
})();
</script>
</body>
</html>
"""


if __name__ == "__main__":
    html = build_html()
    OUT.write_text(html, encoding="utf-8")
    print("Wrote", OUT, len(html), "chars")
