"""Build both language editions. Edit portfolio and service entries here."""
from pathlib import Path
from html import escape

root = Path(__file__).parent / 'dist'
projects = [
 ('course','On the course','في ملعب الغولف','Sports','رياضة','Photography','تصوير فوتوغرافي','course,golf','Golf coverage in the afternoon light.','لقطات من ملعب الغولف في ضوء العصر.'),
 ('arabian','Arabian','أرابيان','Hospitality','ضيافة','Film','فيلم','arabian','A vertical restaurant film from the food portfolio.','فيلم عمودي من أعمالنا للمطاعم.'),
 ('gamify','Gamify','غيميفاي','Brand content','محتوى العلامات','Film','فيلم','gamify','A social-first cut from the Gamify shoot.','فيلم قصير للمنصات الاجتماعية من تصوير غيميفاي.'),
 ('wedding','Wedding moments','لحظات الزفاف','Weddings','أعراس','Photography','تصوير فوتوغرافي','wedding,studio','A collection of quiet gestures and couple portraits.','مجموعة من صور الأزواج وتفاصيل يوم الزفاف.'),
 ('motion','Motion study','دراسة حركية','Motion design','تصميم حركي','Film','فيلم','motion','A motion piece from our design collection.','عمل من مجموعة التصميم الحركي لدينا.')]
projects.extend([
 ('movements','Movements','لحظات الحركة','Lifestyle','نمط الحياة','Photography','تصوير فوتوغرافي','','A photographic collection from Adzee’s Movements shoots.','مجموعة صور من جلسات تصوير لحظات الحركة لأدزي.'),
 ('content','Content videos','فيديوهات المحتوى','Brand content','محتوى العلامات','Film','فيلم','','Videos from our content shoots and restaurant productions.','فيديوهات من جلسات تصوير المحتوى وإنتاج المطاعم.'),
])

covers = {'movements': 'movements-dsc00480', 'content': 'content-sailaban'}

def photo_items(pattern):
 return [(photo.stem, False, '', '', 'thumb-' + photo.stem)
         for photo in sorted((root / 'media').glob(pattern))]

def video_items(*items):
 return [(asset, True, en, ar, asset) for asset, en, ar in items]

def gallery_groups(key, assets, film, en, ar):
 if key == 'course':
  return [('', '', photo_items('golf-srf*.webp'))]
 if key == 'wedding':
  return [
   ('Photos', 'الصور', photo_items('wedding-photo-*.webp')),
   ('Films', 'الأفلام', video_items(
    ('wedding-abeel-riya', 'Abeel & Riya', 'أبيل وريا'),
    ('wedding-shifa-nikkah', 'Shifa Nikkah', 'عقد قران شفاء'))),
  ]
 if key == 'movements':
  return [('', '', photo_items('movements-*.webp'))]
 if key == 'content':
  return [
   ('Content shoots', 'تصوير المحتوى', video_items(
    ('content-gamify-last', 'Gamify — Last edit', 'غيميفاي — المونتاج الأخير'),
    ('gamify', 'Gamify — Final', 'غيميفاي — النسخة النهائية'),
    ('content-mall', 'Mall — Final', 'المول — النسخة النهائية'))),
   ('Restaurant shoots', 'تصوير المطاعم', video_items(
    ('arabian', 'Arabian', 'أرابيان'),
    ('content-c3272-edit', 'C3272 — Alternate edit', 'C3272 — مونتاج بديل'),
    ('content-c3272', 'C3272', 'C3272'),
    ('content-kubaba', 'Kubaba', 'كبابا'),
    ('content-sailaban', 'Sailaban — Final project', 'سايلابان — المشروع النهائي'))),
  ]
 if key == 'motion':
  return [('', '', video_items(
   ('motion', 'Motion 1', 'تصميم حركي ١'),
   ('motion-2', 'Motion 2', 'تصميم حركي ٢')))]
 return [('', '', [(asset, film, en, ar, asset) for asset in assets.split(',')])]

services=[('Weddings & candid','الأعراس واللحظات العفوية','Wedding films, couple portraits and candid coverage.','أفلام أعراس وصور للأزواج وتغطية للحظات العفوية.'),('Events & lifestyle','الفعاليات ونمط الحياة','Launches, live events and stories of people and places.','تغطية الإطلاقات والفعاليات وقصص الناس والأماكن.'),('Brand & automotive films','أفلام العلامات والسيارات','Product films, reels and automotive photography.','أفلام منتجات ومقاطع قصيرة وتصوير سيارات.'),('Social media management','إدارة التواصل الاجتماعي','Content planning, creative direction and publishing support.','تخطيط المحتوى والإشراف الإبداعي ودعم النشر.'),('Campaigns & advertising','الحملات والإعلانات','Campaign concepts, paid social creative and promotional films.','أفكار حملات ومواد إعلانية وأفلام ترويجية.')]
for ar in [False,True]:
 def t(en,arab):return arab if ar else en
 lang=t('en','ar'); direction=t('ltr','rtl'); nav=[('about',t('Studio','الاستوديو')),('work',t('Projects','الأعمال')),('services',t('Services','الخدمات')),('contact',t('Contact','تواصل'))]
 links=''.join(f'<a href="#{k}">{v}</a>' for k,v in nav)
 cards=''
 for key,en,arab,cat,cat_ar,kind,kind_ar,assets,desc,desc_ar in projects:
  if key in {'arabian', 'gamify'}:
   continue
  film=kind=='Film'; title=t(en,arab); category=t(cat,cat_ar)
  page = f'projects/{key}{t("", "-ar")}.html'
  cards+=f"""<a class="project" data-kind="{'film' if film else 'photo'}" href="{page}"><span class="frame"><img loading="lazy" src="media/{covers.get(key, key)}.webp" alt=""><span class="projectname"><small>{category} · {t(kind,kind_ar)}</small>{title}</span><span class="projectopen" aria-hidden="true">↗</span></span></a>"""
 rows=''
 for i,(n,a,d,b) in enumerate(services):
  if i in [0,3]:rows+=f'<h3>{t("Visual production","الإنتاج البصري") if i==0 else t("Creative marketing","التسويق الإبداعي")}</h3>'
  rows+=f'<article class="servicecard"><h4>{t(n,a)}</h4><p>{t(d,b)}</p><a href="#contact" data-service="{escape(t(n,a),quote=True)}">{t("Enquire","استفسر")} <span aria-hidden="true">↗</span></a></article>'
 def field(label,name,typ='text',required=False):
  return f'<label>{label}<input name="{name}" type="{typ}" {"required" if required else ""}></label>'
 form=field(t('Your name','الاسم'),'Name',required=True)+field(t('Email','البريد الإلكتروني'),'Email','email',True)+field(t('Phone / WhatsApp','الهاتف / واتساب'),'Phone','tel')+field(t('Company (optional)','الشركة (اختياري)'),'Company')+f'<label>{t("Project type","نوع المشروع")}<select name="Service">'+''.join(f'<option>{t(n,a)}</option>' for n,a,*_ in services)+'</select></label>'+field(t('Budget (optional)','الميزانية (اختياري)'),'Budget')+field(t('Preferred timeline','الموعد المفضل'),'Timeline')+f'<label class="wide">{t("Tell us about your project","أخبرنا عن مشروعك")}<textarea name="Brief" rows="3" required></textarea></label>'
 html=f"""<!DOCTYPE html><html lang="{lang}" dir="{direction}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#000000"><meta name="description" content="{t('ADZEE Productions — films, photography and creative marketing in Qatar. Explore the studio portfolio and enquire about a project.','أدزي للإنتاج، أفلام وتصوير وتسويق إبداعي في قطر. استكشف أعمالنا وتواصل معنا.')}"><title>ADZEE Productions — {t('Film & photography in Qatar','أفلام وتصوير في قطر')}</title><link rel="stylesheet" href="style.css?v=black"><link rel="stylesheet" href="cinema.css?v=collections"><body>
<a class="skip" href="#work">{t('Skip to work','انتقل إلى الأعمال')}</a>
<header><a href="#top" aria-label="ADZEE Productions"><img src="media/logo.png" alt="ADZEE Productions"></a><nav>{links}</nav><div class="right"><a lang="{t('ar','en')}" href="{t('ar.html','index.html')}">{t('العربية','English')}</a><a class="talk" href="#contact">{t('Let’s talk','لنتحدث')}</a></div></header>
<main><section class="hero" id="top"><video id="ambient" muted loop playsinline preload="none" aria-hidden="true"></video><div class="shade"></div><div class="heroText"><p class="eyebrow">{t('Qatar  /  Creative production studio','قطر  /  استوديو إنتاج إبداعي')}</p><h1>{t('We create<br><em>stories that move.</em>','نروي قصصاً<br><em>تترك أثراً.</em>')}</h1><p>{t('Films, photography and creative marketing for brands, businesses and life’s meaningful moments.','أفلام وتصوير وتسويق إبداعي للعلامات والشركات ولحظات الحياة المهمة.')}</p><a class="whitebtn" href="#work">{t('Explore our work','استكشف أعمالنا')}</a> <button class="reel" id="playReel">▷ &nbsp;{t('Play Sailaban film','شاهد فيلم سايلابان')}</button></div><a class="scrollcue" href="#about"><span aria-hidden="true"></span>{t('Scroll','مرّر')}</a><button class="pause" id="pause" aria-label="{t('Pause background film','إيقاف فيلم الخلفية مؤقتاً')}">Ⅱ</button></section>
<section class="about pad" id="about"><img loading="lazy" src="media/behind.webp" alt="{t('Behind the scenes with a production camera','كاميرا تصوير خلف الكواليس')}"><div><p class="kicker">{t('The studio','الاستوديو')}</p><h2>{t('About Adzee','عن أدزي')}</h2><p>{t('ADZEE is a creative production and marketing studio with a presence in Qatar and Bangalore. We bring strategy, design and production together to tell stories about people, places and brands.','أدزي استوديو للإنتاج والتسويق الإبداعي له حضور في قطر وبنغالور. نجمع الاستراتيجية والتصميم والإنتاج لنروي قصص الناس والأماكن والعلامات التجارية.')}</p></div></section>
<section class="work pad" id="work"><p class="kicker">{t('Portfolio','ملف الأعمال')}</p><div class="sectiontop"><h2>{t('Selected work','أعمال مختارة')}</h2><div class="filters">{''.join(f'<button data-filter="{k}" aria-pressed="{str(k=="all").lower()}">{v}</button>' for k,v in [('all',t('All','الكل')),('film',t('Film','أفلام')),('photo',t('Photography','صور'))])}</div></div><div class="grid">{cards}</div></section>
<section class="services pad" id="services"><div><p class="kicker">{t('Services','الخدمات')}</p><h2>{t('What we do','ما نقدمه')}</h2></div><div class="offer">{rows}</div></section>
<section class="interlude" aria-labelledby="process-heading"><div class="interlude-image"></div><div class="interlude-copy"><p class="kicker">{t('Our process','طريقة عملنا')}</p><h2 id="process-heading">{t('From concept to final cut','من الفكرة إلى النسخة النهائية')}</h2><ol>{''.join(f'<li>{x}</li>' for x in t(['Discover','Plan','Create','Deliver'],['اكتشاف','تخطيط','إنتاج','تسليم']))}</ol></div></section>
<section class="contact pad" id="contact"><div><p class="kicker">{t('Project enquiries','استفسارات المشاريع')}</p><h2>{t('Have a story<br>worth telling?','لديك قصة<br>تستحق أن تروى؟')}</h2><a href="mailto:adzeeproductions@gmail.com">adzeeproductions@gmail.com</a><br><a dir="ltr" href="tel:+97474463345">+974 7446 3345</a><br><a href="https://wa.me/97474463345">WhatsApp</a> · <a href="https://www.instagram.com/adzee.productions/">Instagram</a></div><form>{form}<button class="whitebtn wide">{t('Continue in WhatsApp','متابعة في واتساب')}</button><small class="wide">{t('Review your enquiry in WhatsApp before sending.','راجع استفسارك في واتساب قبل الإرسال.')}</small></form></section></main>
<footer><img src="media/logo.png" alt="ADZEE Productions"><span>© ADZEE Productions · Qatar</span><a href="#top">{t('Back to top','العودة إلى الأعلى')}</a></footer>
<dialog><button id="close">{t('Close','إغلاق')} ×</button><div id="viewer"></div><h2 id="title"></h2><p id="description"></p></dialog><script src="vendor/gsap.js" defer></script><script src="vendor/scroll.js" defer></script><script src="app.js?v=hero-light" defer></script></body></html>"""
 (root/t('index.html','ar.html')).write_text(html)


 (root / 'projects').mkdir(exist_ok=True)
 for key,en,arab,cat,cat_ar,kind,kind_ar,assets,desc,desc_ar in projects:
  title = t(en, arab)
  film = kind == 'Film'
  home = t('index.html', 'ar.html')
  other = f'{key}{t("-ar", "")}.html'
  description = t(desc, desc_ar)
  sections = []
  for heading_en, heading_ar, items in gallery_groups(key, assets, film, en, arab):
   cards = []
   for number, (asset, is_video, name_en, name_ar, thumb) in enumerate(items, 1):
    name = t(name_en, name_ar)
    label = t(f'Play {name}', f'تشغيل {name}') if is_video else t(f'View photo {number}', f'عرض الصورة {number}')
    source = f'../media/{asset}.{"mp4" if is_video else "webp"}'
    caption = f'<span class="asset-caption">{escape(name)}</span>' if is_video else ''
    cards.append(f"""<a class="asset" href="{source}" data-type="{'video' if is_video else 'image'}" aria-label="{escape(label, quote=True)}">
      <img src="../media/{thumb}.webp" loading="lazy" decoding="async" alt="">
      <span class="projectopen" aria-hidden="true">{'▷' if is_video else '↗'}</span>{caption}
    </a>""")
   heading = f'<h3 class="gallery-group-title">{t(heading_en, heading_ar)}</h3>' if heading_en else ''
   layout = ' asset-grid-film' if film and len(items) == 1 else ''
   sections.append(f'{heading}<div class="asset-grid{layout}">{"".join(cards)}</div>')
  gallery = ''.join(sections)
  page = f"""<!doctype html>
<html lang="{lang}" dir="{direction}">
<head>
 <meta charset="utf-8">
 <meta name="viewport" content="width=device-width,initial-scale=1">
 <meta name="theme-color" content="#000000">
 <meta name="description" content="{escape(description, quote=True)}">
 <title>{escape(title)} — ADZEE Productions</title>
 <link rel="stylesheet" href="../style.css?v=black">
 <link rel="stylesheet" href="../cinema.css?v=collections">
 <script src="../gallery.js" defer></script>
</head>
<body>
 <header class="solid project-header">
  <a href="../{home}" aria-label="ADZEE Productions"><img src="../media/logo.png" alt="ADZEE Productions"></a>
  <div class="right">
   <a href="{other}" lang="{t('ar', 'en')}">{t('العربية', 'English')}</a>
   <a class="talk" href="../{home}#contact">{t('Let’s talk', 'لنتحدث')}</a>
  </div>
 </header>
 <main class="project-page pad">
  <a class="back-link" href="../{home}#work">{t('Back to selected work', 'العودة إلى الأعمال المختارة')}</a>
  <p class="kicker">{t(cat, cat_ar)} · {t(kind, kind_ar)}</p>
  <h1>{escape(title)}</h1>
  <p class="project-description">{escape(description)}</p>
  <section aria-labelledby="gallery-heading">
   <h2 id="gallery-heading">{t('Gallery', 'المعرض')}</h2>
   {gallery}
  </section>
 </main>
 <footer><img src="../media/logo.png" alt="ADZEE Productions"><span>© ADZEE Productions · Qatar</span><a href="../{home}#work">{t('Selected work', 'أعمال مختارة')}</a></footer>
 <dialog class="asset-dialog" aria-labelledby="asset-title">
  <div class="asset-toolbar">
   <h2 id="asset-title">{t('Gallery viewer', 'عارض المعرض')}</h2>
   <span class="asset-count" aria-live="polite"></span>
   <form method="dialog"><button id="close">{t('Close', 'إغلاق')} ×</button></form>
  </div>
  <div id="viewer"></div>
  <div class="asset-navigation">
   <button type="button" data-step="-1">{t('Previous', 'السابق')}</button>
   <button type="button" data-step="1">{t('Next', 'التالي')}</button>
  </div>
 </dialog>
</body>
</html>"""
  (root / 'projects' / f'{key}{t("", "-ar")}.html').write_text(page)
