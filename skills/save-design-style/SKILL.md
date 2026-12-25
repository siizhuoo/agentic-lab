---
name: "save-design-style"
description: "Save a website's design style and color palette to a personal Design 素材库 (swipe file). Use for \"save this style\", \"收进素材库\", \"I like this site's colors\", or to find or apply a saved style."
---

# Save design style

Turns a site the user is browsing into one entry in their style library: palette, type, shape, depth, and why it works.

## The library

The library is one private Claude artifact with its own database. Each saved site is one document, so saving never rebuilds the page.

- Artifact: "Design 素材库", slug `YOUR_LIBRARY_SLUG`
- Storage: collection `styles`, one document per site. Use the claude-artifacts tools `db_list`, `db_get`, `db_query`, `db_write` (find them with tool search if they are deferred).
- If the slug is still the placeholder or is not found, look for "素材库" with `list_artifacts`. If there is none, offer to create it from `library/index.html` with `publish_files`, title "Design 素材库" and capabilities `{"db": {}}`. Then give the user the new slug to put in this file. Never create a second library silently.

## Save a site

### 1. Look at the page the user is on

Use the Chrome tools in the side panel, or Claude in Chrome. Take a screenshot and run the extractor below. If the user has typed something unsaved on the page, do the browsing in a new tab.

Without a browser tool, ask for a screenshot. Read colors from it, and say in the entry that the hex values are estimates.

### 2. Browse a few more pages

One page misleads: a homepage often hides the dark theme, alternate buttons and neutral grounds. Sample 3 to 4 more pages of **different types** on the same site, chosen from its own links:

- a content or detail page (product, trip, article)
- a landing or feature page
- About or pricing
- blog or docs

On each: wait for it to load, screenshot, run the extractor, and scroll once on long pages. Only follow ordinary links. Do not submit forms, sign in, or open logout, checkout or account links. Then return the tab to the page where the user started.

If the site has a single page, scroll through it instead.

### 3. Extractor

Run as page JavaScript. It returns short strings on purpose, because long ones get cut off.

```js
(() => {
const cx=Object.assign(document.createElement('canvas'),{width:1,height:1}).getContext('2d',{willReadFrequently:true});
const hex=c=>{cx.clearRect(0,0,1,1);cx.fillStyle='#000';cx.fillStyle=c;cx.fillRect(0,0,1,1);const d=cx.getImageData(0,0,1,1).data;return d[3]<128?null:'#'+[...d].slice(0,3).map(v=>v.toString(16).padStart(2,'0')).join('')};
const o={bg:{},text:{},border:{},buttons:{},type:{},radius:{},shadow:{},gradient:{}};const add=(k,v,n=1)=>{if(v)o[k][v]=(o[k][v]||0)+n};
for(const e of [...document.querySelectorAll('body, body *')].slice(0,6000)){const r=e.getBoundingClientRect();if(r.width<2||r.height<2)continue;const s=getComputedStyle(e);if(s.visibility==='hidden')continue;
add('bg',hex(s.backgroundColor),Math.round(r.width*r.height/1000));
const t=[...e.childNodes].filter(n=>n.nodeType===3).map(n=>n.textContent.trim()).join('');
if(t){add('text',hex(s.color),t.length);add('type',[s.fontFamily.split(',')[0].replace(/"/g,''),s.fontSize,s.fontWeight,'ls '+s.letterSpacing].join(' '),t.length)}
if(parseFloat(s.borderTopWidth)>0)add('border',hex(s.borderTopColor));
if(s.borderTopLeftRadius!=='0px')add('radius',s.borderTopLeftRadius);
if(s.boxShadow!=='none')add('shadow',s.boxShadow.split(/,(?![^(]*\))/).map(x=>x.trim()).filter(x=>!/^rgba\(0, 0, 0, 0\)|0px 0px 0px 0px/.test(x)).join(', ').slice(0,160));
if(s.backgroundImage.includes('gradient'))add('gradient',s.backgroundImage.slice(0,300));
if(e.matches('button,a[role=button],a[class*=btn],a[class*=button],input[type=submit]')&&hex(s.backgroundColor))add('buttons',[hex(s.backgroundColor),hex(s.color),s.borderTopLeftRadius,s.padding].join(' / '))}
const out={};for(const k in o)out[k]=Object.entries(o[k]).sort((a,b)=>b[1]-a[1]).slice(0,k==='gradient'?3:k==='shadow'?4:9).map(x=>x[1]+'x '+x[0]);
out.headings=[...document.querySelectorAll('h1,h2,h3')].slice(0,6).map(e=>{const s=getComputedStyle(e);return [e.tagName,s.fontFamily.split(',')[0],s.fontSize,s.fontWeight,s.letterSpacing,hex(s.color)].join(' ')});return out})()
```

Then run this once, on the home page, for the font sources:

```js
(() => {const f={},walk=(rs,base)=>{for(const x of rs){if(x instanceof CSSFontFaceRule){const n=x.style.getPropertyValue('font-family').replace(/["']/g,''),m=(x.style.getPropertyValue('src').match(/url\(["']?([^"')]+)/)||[])[1];if(!m)continue;let k='embedded';if(!m.startsWith('data:')){const u=new URL(m,base);k=u.hostname+' '+u.pathname.split('/').pop().slice(0,60)}(f[n]=f[n]||new Set).add(x.style.getPropertyValue('font-weight')+' '+k)}else if(x.cssRules)walk(x.cssRules,base)}};let blocked=0;
for(const s of document.styleSheets){try{walk(s.cssRules,s.href||location.href)}catch{blocked++}}
return {faces:Object.entries(f).map(([n,s])=>n+' => '+[...s].slice(0,4).join(' | ')),loaded:[...new Set([...document.fonts].filter(x=>x.status==='loaded').map(x=>x.family+' '+x.weight))],blocked}})()
```

How to read it:

- `bg` is weighted by area and counts nested layers, so large neutrals dominate. The accent is usually small: find it in `buttons` and the screenshots.
- Drop colors that come from photos, image placeholders, cookie banners, chat widgets and embeds.
- Trust measured values over what the screenshot seems to show. If a color shows only in a screenshot, leave it out or mark its use as "estimated".

### 4. Distil

- 6 to 9 colors, most characteristic first. Merge near-duplicates. Each gets a role name and where it is used.
- `why`: 3 to 5 plain sentences on the reasoning, from first principles: what the choice does for the viewer and how the parts depend on each other. Compare pages where they differ. No generic praise.
- `fonts`: one record per font really used for text (skip icon and fallback fonts). Look up each name on the web for its designer or foundry, official page, and whether it is free or paid. Never guess a licence: write "Licence not confirmed" if you can't tell. For a paid or custom font, set `google` to the closest free stand-in. Save the name and link, never the site's font files, which are usually licensed to that site only.
- Tags: 3 to 5 lowercase words for mood, industry and type. Read the existing entries first and reuse their tags.
- Put what the user said they liked in `note`, in their words. Otherwise leave it empty.

### 5. Write the document

Path: `styles/<hostname with dots as hyphens, no www>`, such as `styles/layla-ai`. Check with `db_get` first. If it exists, keep the user's `note`, tell them it is an update, and pass `ifVersion`.

```json
{
  "name": "Site name",
  "url": "https://…",
  "savedAt": "YYYY-MM-DD, the user's local date",
  "headline": "3 to 6 words naming the look",
  "vibe": "One line on the mood",
  "tags": ["…"],
  "pages": ["Home", "About"],
  "palette": [{"hex": "#rrggbb", "token": "accent", "use": "Main button"}],
  "preview": {"bg": "#rrggbb", "ink": "#rrggbb", "accent": "#rrggbb", "onAccent": "#rrggbb", "surface": "#rrggbb"},
  "gradient": "one CSS gradient, or empty",
  "type": {"display": "…", "body": "…", "googleFont": "exact Google Fonts name, or empty", "weight": 700, "tracking": "-0.03em"},
  "fonts": [{"name": "Real font name", "role": "Main headlines", "weights": "700", "google": "Google Fonts name to preview with, or empty", "license": "Free on Google Fonts | Retail font by … | Licence not confirmed", "url": "https://official page"}],
  "radius": {"button": "9999px", "card": "16px"},
  "shadow": "One line",
  "why": ["…"],
  "note": ""
}
```

All hex values are six digits. If the site's font is not on Google Fonts, name the real font in `display` and put the closest match in `googleFont`.

Save style facts only. Never store names, messages, account details or other content from the page, or a URL with a token or private id in it: use the site's home address.

### 6. Reply

Short: the site's name, the 3 or 4 key colors with hex, the single most useful design idea, and the library link.

## Find or use a saved style

- "Show my purple ones", "what have I saved?": read with `db_list` and answer with names, key hexes and the link.
- "Make this in the Layla style": read that entry and apply its palette roles, type, shape and `why`. Take the principles, not the site's logo, text, images or exact layout.
- "Mix A and B": take color from one and type and shape from the other, and say which came from where.