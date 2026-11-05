#!/usr/bin/env python3
"""Build the Zovix homepage-redesign preview: exact live-site copy + Gemini-suggested changes."""
import base64, os
from PIL import Image
import io

ASSETS = os.path.expanduser("~/workspace/zovix-site/src/assets")
PREVIEW = os.path.expanduser("~/workspace/zovix-site/preview-assets")
REAL = os.path.join(PREVIEW, "real")
USER = os.path.expanduser("~/workspace/user/files")

def compress_b64(path, max_w=1200, quality=82):
    """Resize + JPEG-compress an image, return a small data URI (fixes huge base64 webp failing in viewers)."""
    im = Image.open(path).convert("RGB")
    if im.width > max_w:
        im = im.resize((max_w, int(im.height * max_w / im.width)), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=quality, optimize=True)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()

def newest(prefix, folder=PREVIEW):
    cands = [f for f in os.listdir(folder) if f.startswith(prefix) and f.endswith(".webp")]
    cands.sort(key=lambda f: os.path.getmtime(os.path.join(folder, f)), reverse=True)
    return os.path.join(folder, cands[0])

IMG = {
    "hero_sensory": compress_b64(os.path.join(REAL, "media-generation-zovix-hero-user.jpg"), 900, 75),
    "texture_macro": compress_b64(newest("media-generation-zovix-texture-macro"), 900, 75),
    "bundle_trio": compress_b64(newest("media-generation-zovix-trio-v3", REAL), 900, 75),
    "in_hand": compress_b64(newest("media-generation-zovix-hand-v3", REAL), 900, 75),
    "box_back": compress_b64(os.path.join(REAL, "media-generation-zovix-slide3-user-fixed.webp"), 900, 75),
    "texture": compress_b64(os.path.join(ASSETS, "zovix-oil-texture.webp"), 900, 75),
    "lifestyle": compress_b64(os.path.join(ASSETS, "zovix-lifestyle.webp"), 900, 75),
    "thumb_hero": compress_b64(os.path.join(REAL, "media-generation-zovix-hero-user.jpg"), 256, 70),
    "thumb_texture": compress_b64(newest("media-generation-zovix-texture-macro"), 256, 70),
    "thumb_box": compress_b64(os.path.join(REAL, "media-generation-zovix-slide3-user-fixed.webp"), 256, 70),
    "thumb_hand": compress_b64(newest("media-generation-zovix-hand-v3", REAL), 256, 70),
}

html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>ZOVIX — Homepage Redesign Preview (DEMO)</title>
<style>
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:Inter,system-ui,-apple-system,"Segoe UI",sans-serif;color:#2b2118;background:#faf7f1;-webkit-font-smoothing:antialiased}
.serif{font-family:Fraunces,Georgia,"Times New Roman",serif}
.demo-bar{background:#2b2118;color:#fff;text-align:center;padding:10px 16px;font-size:12px;letter-spacing:.06em;position:sticky;top:0;z-index:100}
.demo-bar b{color:#e9c46a}
/* announcement */
.announce{background:#f3ddd3;color:#2b2118;text-align:center;padding:8px 16px;font-size:13px;font-weight:500}
/* navbar */
.nav{position:sticky;top:37px;z-index:90;border-bottom:1px solid #e8dfcd;background:rgba(250,247,241,.95);backdrop-filter:blur(8px)}
.nav-in{max-width:1152px;margin:0 auto;display:grid;grid-template-columns:1fr auto 1fr;align-items:center;height:64px;padding:0 16px}
.nav-links{display:none;gap:24px;font-size:14px;font-weight:500}
.nav-links a{color:#5c4f3d;text-decoration:none}
@media(min-width:768px){.nav-links{display:flex}}
.brand{font-size:24px;font-weight:600;letter-spacing:.18em;color:#b98a2f;text-decoration:none;justify-self:center}
.nav-cta{background:#2b2118;color:#fff;border-radius:999px;padding:8px 18px;font-size:13px;font-weight:600;text-decoration:none;white-space:nowrap;justify-self:end}
/* hero gallery */
.hero{background:#17100a}
.gal{position:relative;overflow:hidden}
.gal-track{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none;-webkit-overflow-scrolling:touch;height:74vh;min-height:540px}
.gal-track::-webkit-scrollbar{display:none}
@media(min-width:768px){.gal-track{height:84vh;min-height:560px}}
.slide{min-width:100%;flex-shrink:0;scroll-snap-align:start;position:relative}
.slide img{width:100%;height:100%;object-fit:cover;display:block}
.scrim{position:absolute;inset:0;background:linear-gradient(to top,rgba(0,0,0,.78) 0%,rgba(0,0,0,.35) 35%,transparent 65%);pointer-events:none}
.badge{position:absolute;z-index:5;padding:10px 16px;border-radius:14px;background:rgba(255,255,255,.14);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);border:1px solid rgba(255,255,255,.35);color:#fff;font-size:12px;font-weight:700;letter-spacing:.04em;box-shadow:0 8px 24px rgba(0,0,0,.25)}
.badge small{display:block;font-size:10px;font-weight:500;opacity:.85;margin-top:2px}
.badge.tr{top:18px;right:18px}
.badge.bl{bottom:18px;left:18px}
.gal-arrow{position:absolute;top:42%;z-index:6;width:44px;height:44px;border-radius:50%;border:1px solid rgba(255,255,255,.4);background:rgba(0,0,0,.35);color:#fff;font-size:20px;cursor:pointer;backdrop-filter:blur(6px)}
.gal-arrow.left{left:12px}.gal-arrow.right{right:12px}
.gal-dots{position:absolute;bottom:18px;left:0;right:0;z-index:6;display:flex;justify-content:center;gap:8px}
.gal-dots button{width:8px;height:8px;border-radius:50%;border:none;background:rgba(255,255,255,.4);cursor:pointer;padding:0}
.gal-dots button.on{background:#e8c877;width:26px;border-radius:99px}
.hero-copy{background:#17100a;padding:28px 24px 36px;text-align:center}
.hero-copy h1{color:#fff;font-size:38px;font-weight:500;line-height:1.05;margin-top:20px}
@media(min-width:768px){.hero-copy h1{font-size:72px}}
.hero-copy .btn{display:inline-block;margin-top:0;background:#e8c877;color:#17100a;border-radius:999px;padding:14px 40px;font-size:12px;font-weight:800;letter-spacing:.25em;text-decoration:none}
.thumbs{display:flex;gap:10px;justify-content:center;padding:14px;background:#17100a}
.thumbs button{width:64px;height:64px;border-radius:12px;overflow:hidden;border:2px solid transparent;cursor:pointer;padding:0;background:none}
.thumbs button.on{border-color:#e8c877}
.thumbs img{width:100%;height:100%;object-fit:cover;display:block}
.slide-cap{position:absolute;z-index:5;left:18px;bottom:196px;color:#fff;font-size:12px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;background:rgba(0,0,0,.45);padding:6px 12px;border-radius:99px;backdrop-filter:blur(6px)}
.eyebrow{max-width:560px;margin:0 auto;padding:32px 16px 40px;text-align:center}
.eyebrow .k{font-size:11px;font-weight:700;letter-spacing:.22em;color:#e8c877;text-transform:uppercase}
.eyebrow p{margin-top:14px;font-size:15px;line-height:1.6;color:rgba(255,255,255,.85)}
/* box-back designed card slide */
.boxcard{width:100%;height:100%;display:flex;align-items:center;justify-content:center;background:radial-gradient(circle at 50% 30%,#3a2c1e,#17100a 75%);padding:24px}
.boxcard-in{max-width:420px;width:100%;background:rgba(255,255,255,.06);border:1px solid rgba(232,200,119,.35);border-radius:20px;padding:28px;color:#fff;backdrop-filter:blur(8px)}
.boxcard-in h3{font-size:20px;color:#e8c877}
.boxcard-in ul{list-style:none;margin-top:14px;display:grid;gap:10px;font-size:14px;color:rgba(255,255,255,.85)}
.boxcard-in li::before{content:"✓ ";color:#e8c877;font-weight:700}
.boxcard-in .fine{margin-top:16px;font-size:11px;color:rgba(255,255,255,.55);line-height:1.5}
/* sections */
section.block{padding:56px 0}
.wrap{max-width:1152px;margin:0 auto;padding:0 16px}
.wrap-n{max-width:768px;margin:0 auto;padding:0 16px}
.kicker{font-size:11px;font-weight:700;text-transform:uppercase;letter-spacing:.2em;color:#8f6a1f}
h2.st{font-size:30px;font-weight:500;margin-top:12px}
@media(min-width:768px){h2.st{font-size:40px}}
.sub{margin-top:12px;font-size:15px;color:#5c4f3d;max-width:560px}
.grid2{display:grid;gap:40px;align-items:center}
@media(min-width:768px){.grid2{grid-template-columns:1fr 1fr}}
.imgcard{overflow:hidden;border-radius:24px;box-shadow:0 18px 40px rgba(0,0,0,.16)}
.imgcard img{width:100%;height:100%;object-fit:cover;display:block}
.ben-grid{margin-top:32px;display:grid;gap:14px;grid-template-columns:1fr 1fr}
.ben{background:#faf7f1;border-radius:16px;padding:20px;box-shadow:0 2px 8px rgba(0,0,0,.05)}
.ben .n{font-size:12px;font-weight:700;color:#b98a2f}
.ben h3{margin-top:4px;font-size:16px}
.ben p{margin-top:8px;font-size:14px;line-height:1.55;color:#5c4f3d}
/* size pills */
.size-row{display:flex;gap:10px;margin-top:22px}
.size-pill{flex:1;max-width:220px;border:2px solid #e8dfcd;background:#fff;border-radius:999px;padding:10px 6px;cursor:pointer;color:#5c4f3d;transition:all .3s}
.size-pill.active{border-color:#b98a2f;background:#2b2118;color:#fff;box-shadow:0 6px 16px rgba(0,0,0,.15)}
.size-pill b{display:block;font-size:15px}
.size-pill small{font-size:11px;opacity:.7}
.nbadge{display:inline-block;margin-left:6px;background:rgba(185,138,47,.15);color:#b98a2f;font-size:10px;font-weight:800;padding:2px 8px;border-radius:99px;vertical-align:2px}
.size-pill.active .nbadge{background:#b98a2f;color:#fff}
/* bundle cards */
.cards{display:grid;gap:14px;margin-top:20px}
@media(min-width:640px){.cards{grid-template-columns:repeat(3,1fr)}}
.card{border-radius:18px;border:1px solid #e8dfcd;background:#faf7f1;padding:24px 18px;text-align:center;transition:all .3s}
.card.hl{border-color:#b98a2f;background:#2b2118;color:#fff;box-shadow:0 14px 30px rgba(0,0,0,.2)}
.tag{display:inline-block;border-radius:999px;padding:4px 12px;font-size:11px;font-weight:700;background:#f3ede1;color:#8f6a1f}
.card.hl .tag{background:#b98a2f;color:#fff}
.card h3{font-size:20px;margin-top:12px}
.card .price{font-size:26px;font-weight:700;color:#b98a2f;margin-top:6px}
.card .note{font-size:13px;color:#5c4f3d;margin-top:4px}
.card.hl .note{color:rgba(255,255,255,.7)}
.order-btn{display:block;margin-top:18px;border-radius:999px;padding:11px;font-size:14px;font-weight:700;background:#2b2118;color:#fff;text-decoration:none;border:none;width:100%;cursor:pointer}
.card.hl .order-btn{background:#b98a2f}
@keyframes price-pop{from{opacity:0;transform:translateY(8px) scale(.97)}to{opacity:1;transform:none}}
.price-pop{animation:price-pop .32s ease}
/* order form */
.oform{margin-top:26px;border-radius:18px;border:1px solid #e8dfcd;background:#fff;padding:24px}
@media(min-width:700px){.oform{padding:30px}}
.fgrid{display:grid;gap:14px}
@media(min-width:640px){.fgrid{grid-template-columns:1fr 1fr}}
input{width:100%;border-radius:12px;border:1px solid #e8dfcd;padding:12px 14px;font-size:15px;color:#2b2118}
input::placeholder{color:#a89a7d}
.total-box{margin-top:22px;display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;border-radius:14px;background:#faf7f1;padding:16px}
.total-box .lbl{font-size:14px;font-weight:700}
.total-box .pr{font-size:26px;font-weight:700;color:#b98a2f}
.total-box .dl{font-size:13px;color:#5c4f3d;margin-top:4px}
.stepper{display:flex;align-items:center;gap:12px}
.stepper button{width:42px;height:42px;border-radius:50%;border:1px solid #e8dfcd;background:#fff;font-size:22px;font-weight:700;cursor:pointer}
.stepper span{width:24px;text-align:center;font-size:18px;font-weight:700}
.confirm{margin-top:22px;width:100%;border-radius:999px;background:#b98a2f;color:#fff;border:none;padding:16px;font-size:17px;font-weight:700;cursor:pointer}
.cod{margin-top:12px;text-align:center;font-size:12px;color:#8f6a1f}
/* faq */
.faq{margin-top:32px;border:1px solid #e8dfcd;border-radius:16px;background:#faf7f1;overflow:hidden}
.faq-item{border-bottom:1px solid #e8dfcd}
.faq-item:last-child{border-bottom:none}
.faq-q{width:100%;display:flex;justify-content:space-between;align-items:center;gap:16px;padding:16px 24px;background:none;border:none;font-size:15px;font-weight:600;text-align:left;cursor:pointer;color:#2b2118}
.faq-x{width:32px;height:32px;flex-shrink:0;border-radius:50%;background:#f3ede1;color:#b98a2f;font-size:18px;display:flex;align-items:center;justify-content:center;transition:transform .3s}
.faq-a{max-height:0;overflow:hidden;transition:max-height .3s ease}
.faq-a p{padding:0 24px 20px;font-size:15px;color:#5c4f3d}
.faq-item.open .faq-x{transform:rotate(45deg)}
/* ingredients */
.ing-grid{margin-top:32px;display:grid;gap:14px}
@media(min-width:768px){.ing-grid{grid-template-columns:repeat(3,1fr)}}
.ing{border-radius:16px;border:1px solid rgba(255,255,255,.1);background:rgba(255,255,255,.05);padding:24px}
.ing h3{font-size:20px;color:#b98a2f}
.ing p{margin-top:8px;font-size:14px;line-height:1.6;color:rgba(255,255,255,.7)}
.quote{margin-top:40px;text-align:center;font-size:20px;font-style:italic;color:rgba(255,255,255,.8)}
.quote-s{margin-top:4px;text-align:center;font-size:11px;letter-spacing:.2em;text-transform:uppercase;color:rgba(255,255,255,.5)}
/* steps */
.step{display:flex;gap:16px;background:#faf7f1;border-radius:16px;padding:20px;box-shadow:0 2px 8px rgba(0,0,0,.05)}
.step .n{font-size:14px;font-weight:700;color:#b98a2f;flex-shrink:0}
/* final cta */
.fbtn{display:inline-block;border-radius:999px;padding:13px 32px;font-weight:700;text-decoration:none;margin:4px}
footer{border-top:1px solid #e8dfcd;background:#faf7f1;padding:32px 0}
/* whatsapp float */
.wa{position:fixed;right:18px;bottom:18px;z-index:80;width:58px;height:58px;border-radius:50%;background:#25d366;display:flex;align-items:center;justify-content:center;box-shadow:0 10px 26px rgba(0,0,0,.3);text-decoration:none}
/* reveal */
.reveal{opacity:0;transform:translateY(26px);transition:opacity .7s ease,transform .7s ease}
.reveal.on{opacity:1;transform:none}
.note-box{margin-top:26px;border:1px dashed #b98a2f;border-radius:14px;padding:16px;font-size:13px;color:#5c4f3d;background:#fff}
</style>
</head>
<body>

<div class="demo-bar">⚠ PREVIEW ONLY — <b>homepage redesign demo</b> · not the live site · nothing here is published</div>

<div class="announce">Rs 250 delivery across Pakistan <span style="margin:0 8px;color:#b98a2f">|</span> <a href="#order" style="color:inherit">Order Now</a></div>

<header class="nav"><div class="nav-in">
  <nav class="nav-links"><a href="#benefits">Benefits</a><a href="#bundles">Bundles</a><a href="#order">Order</a><a href="#faq">FAQs</a></nav>
  <a class="brand serif" href="#top">ZOVIX</a>
  <a class="nav-cta" href="#order">Order Now</a>
</div></header>

<!-- ============ HERO: 4-slide gallery ============ -->
<section class="hero" id="top">
  <div class="gal" id="gal">
    <div class="gal-track" id="galTrack">
      <div class="slide"><img src="__HERO_SENSORY__" alt="ZOVIX bottle and triangular box with botanical ingredients in golden light"></div>
      <div class="slide"><img src="__BOX_BACK__" alt="Ingredients flat-lay — ZOVIX box with botanical ingredients and amber bottle"></div>
    </div>
    <div class="badge tr">100% Cold-Pressed · 100 ml<small>18+ natural oils</small></div>
    <button class="gal-arrow left" id="galPrev" aria-label="Previous">‹</button>
    <button class="gal-arrow right" id="galNext" aria-label="Next">›</button>
    <div class="gal-dots" id="galDots"></div>
  </div>
  <div class="thumbs" id="galThumbs">
    <button data-i="0"><img src="__THUMB_HERO__" alt="thumb 1"></button>
    <button data-i="1"><img src="__THUMB_BOX__" alt="thumb 2"></button>
  </div>
    <div class="hero-copy">
      <a class="btn" href="#order">ORDER NOW</a>
      <h1 class="serif">Not your ordinary formula</h1>
    </div>
  <div class="eyebrow">
    <p class="k">100% Cold-Pressed · 18+ Natural Oils</p>
    <p>Cold-pressed natural power — a special blend of 18+ oils for long, strong, shiny hair.</p>
  </div>
</section>

<!-- ============ BENEFITS ============ -->
<section class="block reveal" id="benefits" style="background:#f3ede1">
  <div class="wrap"><div class="grid2">
    <div>
      <p class="kicker">18+ natural oils &amp; herbs</p>
      <h2 class="st serif">Every drop has a purpose.</h2>
      <p class="sub">A focused formula with clear benefits. No hollow claims — just a consistent hair-care routine.</p>
      <div class="ben-grid">
        <div class="ben"><p class="n serif">01</p><h3>Healthy growth</h3><p>Natural oils nourish the scalp and support a healthy growth routine.</p></div>
        <div class="ben"><p class="n serif">02</p><h3>Strong roots</h3><p>Cold-pressed formula helps protect roots and hair from daily damage.</p></div>
        <div class="ben"><p class="n serif">03</p><h3>Less hair fall</h3><p>Regular massage improves scalp care and strengthens weak hair.</p></div>
        <div class="ben"><p class="n serif">04</p><h3>Natural shine</h3><p>Hair feels soft, manageable and naturally shiny — without stickiness.</p></div>
      </div>
    </div>
    <div class="imgcard"><img src="__TEXTURE__" alt="Cold-pressed golden oil texture"></div>
  </div></div>
</section>

<!-- ============ BUNDLES (new trio image) ============ -->
<section class="block reveal" id="bundles" style="background:#fff">
  <div class="wrap"><div class="grid2" style="grid-template-columns:1fr}">
    <div style="max-width:720px">
      <p class="kicker">Launch bundles</p>
      <h2 class="st serif">Choose your pack.</h2>
      <p class="sub">Rs 250 delivery charges and Cash on Delivery on every pack.</p>
      <div class="size-row" id="bundlePills"></div>
      <div class="cards" id="bundleCards"></div>
    </div>
    <div class="imgcard" style="max-width:720px"><img src="__BUNDLE_TRIO__" alt="ZOVIX bundle — three bottles grouped with premium boxes"></div>
  </div></div>
</section>

<!-- ============ ORDER ============ -->
<section class="block reveal" id="order" style="background:#faf7f1">
  <div class="wrap-n">
    <p class="kicker">To your doorstep</p>
    <h2 class="st serif">Order from the website.</h2>
    <p class="sub">Enter your details once. We&rsquo;ll save your order and contact you to confirm.</p>
    <div class="size-row" id="formPills"></div>
    <p class="sub" id="sizeLine" style="margin-top:10px"></p>
    <p class="sub" style="font-weight:600;color:#4a5d3a;margin-top:4px">Rs 250 delivery charges · Cash on Delivery</p>
    <div class="oform">
      <div class="fgrid"><input placeholder="Your name"><input placeholder="Phone number (03xx-xxxxxxx)"></div>
      <div style="margin-top:14px"><input placeholder="Complete address"></div>
      <div class="fgrid" style="margin-top:14px"><input placeholder="City"><input placeholder="Any special note? (optional)"></div>
      <div class="total-box">
        <div><p class="lbl" id="bLabel"></p><p class="pr serif" id="bPrice"></p><p class="dl" id="bTotal"></p></div>
        <div class="stepper"><button id="qMinus">−</button><span id="qVal">1</span><button id="qPlus">+</button></div>
      </div>
      <button class="confirm">Confirm Order</button>
      <p class="cod">Pay when your parcel arrives — Cash on Delivery</p>
    </div>
    <div class="note-box"><b>Demo note:</b> the Confirm button does nothing here — this preview is frontend only.</div>
  </div>
</section>

<!-- ============ FAQ ============ -->
<section class="block reveal" id="faq" style="background:#fff">
  <div class="wrap-n">
    <p class="kicker">Common questions</p>
    <h2 class="st serif">Know before you order.</h2>
    <p class="sub">For external use only. Patch-test before first use. Stop use if irritation occurs. Results may vary from person to person.</p>
    <div class="faq" id="faqBox"></div>
  </div>
</section>

<!-- ============ INGREDIENTS ============ -->
<section class="block reveal" style="background:#2b2118;color:#fff">
  <div class="wrap">
    <p class="kicker" style="color:#b98a2f">What&rsquo;s inside?</p>
    <h2 class="st serif">18+ oils. One powerful formula.</h2>
    <p class="sub" style="color:rgba(255,255,255,.7)">The ingredients list from the packaging — in three simple groups: growth, strength and scalp nourishment.</p>
    <div class="ing-grid">
      <div class="ing"><h3 class="serif">Growth</h3><p>Natural oils that nourish the scalp and support a healthy growth routine.</p></div>
      <div class="ing"><h3 class="serif">Strength</h3><p>Cold-pressed oils that protect roots and hair from daily damage.</p></div>
      <div class="ing"><h3 class="serif">Scalp nourishment</h3><p>Herbal extracts that soothe the scalp and maintain its natural balance.</p></div>
    </div>
    <p class="quote serif">&ldquo;What&rsquo;s inside matters most.&rdquo;</p>
    <p class="quote-s">The ZOVIX formulation principle</p>
  </div>
</section>

<!-- ============ HOW TO USE ============ -->
<section class="block reveal" style="background:#f3ede1">
  <div class="wrap"><div class="grid2">
    <div class="imgcard"><img src="__LIFESTYLE__" alt="ZOVIX in a warm bathroom ritual setting"></div>
    <div>
      <p class="kicker">How to use</p>
      <h2 class="st serif">Just 3 easy steps.</h2>
      <p class="sub">For best results, make it part of your routine and use regularly. Use within 12 months of opening.</p>
      <div style="margin-top:28px;display:grid;gap:14px">
        <div class="step"><p class="n serif">01</p><div><h3>Warm it slightly</h3><p style="margin-top:4px;font-size:14px;color:#5c4f3d">Take a little oil and warm it slightly — don&rsquo;t overheat it.</p></div></div>
        <div class="step"><p class="n serif">02</p><div><h3>5-minute massage</h3><p style="margin-top:4px;font-size:14px;color:#5c4f3d">Gently massage into the scalp and roots with your fingertips for 5 minutes.</p></div></div>
        <div class="step"><p class="n serif">03</p><div><h3>Leave on for 2+ hours</h3><p style="margin-top:4px;font-size:14px;color:#5c4f3d">Leave on for at least 2 hours or overnight, then wash with your regular shampoo.</p></div></div>
      </div>
    </div>
  </div></div>
</section>

<!-- ============ DELIVERY ============ -->
<section class="block reveal" style="background:#fff">
  <div class="wrap-n" style="text-align:center">
    <p class="kicker">Delivery &amp; return policy — please read</p>
    <h2 class="st serif">Order with confidence.</h2>
    <p class="sub" style="margin-inline:auto">Delivery is Rs 250 across Pakistan and usually arrives in 2–4 working days. Pay in cash when your parcel arrives. If your parcel arrives damaged, send an unboxing video or a clear photo on WhatsApp — replacement is free.</p>
    <p style="margin-top:16px;font-size:14px;font-weight:600;color:#4a5d3a">Rs 250 delivery · Cash on Delivery</p>
  </div>
</section>

<!-- ============ FINAL CTA ============ -->
<section class="block reveal" style="background:#2b2118;color:#fff;text-align:center">
  <div class="wrap-n">
    <p class="kicker" style="color:#b98a2f">Rs 250 delivery · Cash on Delivery</p>
    <h2 class="st serif">Give your hair natural care.</h2>
    <p class="sub" style="color:rgba(255,255,255,.7);margin-inline:auto">ZOVIX Organic Hair Oil — only Rs 1,499, plus Rs 250 delivery.</p>
    <p style="margin-top:6px;font-size:14px;color:rgba(255,255,255,.5)">Tap the button and send your name and address.</p>
    <div style="margin-top:28px"><a class="fbtn" href="#order" style="background:#b98a2f;color:#fff">Order Now — Rs 1,499</a> <a class="fbtn" href="#" style="border:1px solid rgba(255,255,255,.3);color:#fff">WhatsApp: 0305 9014270</a></div>
  </div>
</section>

<footer><div class="wrap" style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:12px;font-size:14px;color:#8f6a1f">
  <p class="serif" style="font-size:18px;font-weight:600;color:#2b2118">Zovix <span style="color:#b98a2f">Organic</span></p>
  <p>© 2026 Zovix Organic · WhatsApp 0305 9014270</p>
</div></footer>

<a class="wa" href="#" aria-label="WhatsApp"><svg width="30" height="30" viewBox="0 0 24 24" fill="#fff"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.4 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.4-.7-2.9-1.2-4.7-4.1-4.9-4.3-.1-.2-1.1-1.5-1.1-2.9s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5s.8 1.9.8 2c.1.1.1.3 0 .5-.3.6-.6.8-.4 1.1.2.3.9 1.5 2 2.4 1.4 1.2 2.5 1.6 2.9 1.8.3.2.5.2.7-.1.2-.3.9-1 1.1-1.4.2-.3.5-.3.8-.2.3.1 2 1 2.4 1.1.4.1.6.2.7.3.1.2.1.7-.1 1.4z"/></svg></a>

<script>
// ---------- gallery ----------
const track=document.getElementById('galTrack'),dotsBox=document.getElementById('galDots'),thumbs=document.getElementById('galThumbs'),gal=document.getElementById('gal');
const N=2;let cur=0,auto=true;
for(let i=0;i<N;i++){const d=document.createElement('button');d.setAttribute('aria-label','Slide '+(i+1));d.onclick=()=>go(i);dotsBox.appendChild(d);}
const dots=[...dotsBox.children],ths=[...thumbs.children];
function mark(i){cur=i;dots.forEach((d,j)=>d.classList.toggle('on',j===cur));ths.forEach((t,j)=>t.classList.toggle('on',j===cur));}
function go(i){const t=(i+N)%N;mark(t);track.children[t].scrollIntoView({behavior:'smooth',inline:'start',block:'nearest'});}
document.getElementById('galPrev').onclick=()=>go(cur-1);
document.getElementById('galNext').onclick=()=>go(cur+1);
ths.forEach(t=>t.onclick=()=>go(+t.dataset.i));
track.addEventListener('scroll',()=>{const i=Math.round(track.scrollLeft/track.clientWidth);if(i!==cur&&i>=0&&i<N)mark(i);},{passive:true});
gal.addEventListener('touchstart',()=>{auto=false;},{passive:true});
setInterval(()=>{if(auto)go(cur+1);},7000);mark(0);
// ---------- size + qty ----------
const PRICES={"100":{1:1499,2:2999,3:4499},"150":{1:1999,2:3999,3:5999}};
const TITLES={1:"1 Bottle",2:"2 Bottles",3:"Family Pack"},NOTES={1:"Single bottle",2:"2 bottles",3:"3 bottles"},TAGS={1:"Launch bundle",2:"Most popular",3:"Launch bundle"};
let size="100",qty=1;const fmt=n=>"Rs "+n.toLocaleString("en-PK");
function pillsHTML(el){document.getElementById(el).innerHTML=["100","150"].map(s=>`<button class="size-pill${s===size?" active":""}" data-s="${s}"><b>100 ml</b><small>${s==="100"?"Classic bottle":"Bigger bottle"}</small></button>`.replace("100 ml",s==="100"?"100 ml":'150 ml <span class="nbadge">NEW</span>')).join("");}
function renderPills(){["bundlePills","formPills"].forEach(pillsHTML);document.querySelectorAll(".size-pill").forEach(b=>b.onclick=()=>{size=b.dataset.s;renderAll();});}
function renderBundles(){document.getElementById("bundleCards").innerHTML=[1,2,3].map(q=>`<div class="card${q===2?" hl":""}"><span class="tag">${TAGS[q]}</span><h3 class="serif">${TITLES[q]} · ${size} ml</h3><p class="price serif price-pop" style="animation:none" data-k="${size}-${q}">${fmt(PRICES[size][q])}</p><p class="note">${NOTES[q]}</p><button class="order-btn" onclick="pick(${q})">Order Now</button></div>`).join("");document.querySelectorAll("#bundleCards .price").forEach(p=>{p.style.animation="";p.classList.add("price-pop");void p.offsetWidth;});}
function renderForm(){document.getElementById("bLabel").textContent=TITLES[qty]+" · "+size+" ml";const pr=document.getElementById("bPrice");pr.textContent=fmt(PRICES[size][qty]);pr.classList.remove("price-pop");void pr.offsetWidth;pr.classList.add("price-pop");document.getElementById("bTotal").textContent="+ Rs 250 delivery = "+fmt(PRICES[size][qty]+250)+" total";document.getElementById("qVal").textContent=qty;document.getElementById("sizeLine").textContent=size+" ml · "+fmt(PRICES[size][1])+" (1 bottle) · see bundles above";}
function renderAll(){renderPills();renderBundles();renderForm();}
function pick(q){qty=q;renderForm();document.getElementById("order").scrollIntoView({behavior:"smooth"});}
document.getElementById("qMinus").onclick=()=>{qty=Math.max(1,qty-1);renderForm();};
document.getElementById("qPlus").onclick=()=>{qty=Math.min(3,qty+1);renderForm();};
renderAll();
// ---------- faq ----------
const FAQS=[["How long does delivery take?","Usually 2–4 working days across Pakistan."],["Is Cash on Delivery available?","Yes. Pay in cash when your parcel arrives."],["Which hair types is it for?","ZOVIX can be used for routine care of all hair types. Always patch-test before first use."],["How do I order?","Tap the WhatsApp order button or enter your details in the website form."],["What if my parcel arrives damaged?","Send an unboxing video or a clear photo — a damaged parcel will be replaced free."]];
document.getElementById("faqBox").innerHTML=FAQS.map((f,i)=>`<div class="faq-item${i===0?" open":""}"><button class="faq-q">${f[0]}<span class="faq-x">+</span></button><div class="faq-a" style="max-height:${i===0?"200px":"0"}"><p>${f[1]}</p></div></div>`).join("");
document.querySelectorAll(".faq-item").forEach(it=>{it.querySelector(".faq-q").onclick=()=>{const a=it.querySelector(".faq-a"),was=it.classList.contains("open");document.querySelectorAll(".faq-item").forEach(o=>{o.classList.remove("open");o.querySelector(".faq-a").style.maxHeight="0";});if(!was){it.classList.add("open");a.style.maxHeight=a.scrollHeight+"px";}};});
// ---------- reveal ----------
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add("on");io.unobserve(e.target);}}),{threshold:.1});
document.querySelectorAll(".reveal").forEach(el=>io.observe(el));
</script>
</body>
</html>"""

for key, val in IMG.items():
    html = html.replace(f"__{key.upper()}__", val)

out = os.path.expanduser("~/workspace/your_files/Zovix_Homepage_Redesign_Preview_Compact.html")
with open(out, "w") as f:
    f.write(html)
print("written:", out, len(html), "bytes")
