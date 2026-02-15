# Landing Page - Hosted OpenClaw

**Status:** Prototype ready for review  
**Preview:** Open `index.html` in a browser or deploy to Vercel

---

## 🎨 What's Included

- ✅ Responsive design (mobile, tablet, desktop)
- ✅ Hero section with gradient background
- ✅ 3-tier pricing (Personal $19, Professional $99, Enterprise custom)
- ✅ FAQ section
- ✅ Waitlist form
- ✅ Clean, modern UI using Tailwind CSS

---

## 🚀 Quick Deploy Options

### Option 1: Vercel (Recommended - Free)

```bash
# Install Vercel CLI
npm install -g vercel

# Deploy from this directory
cd memory/projects/hosted-openclaw/landing-page
vercel

# Follow prompts:
# - Set up and deploy? Yes
# - Which scope? Your account
# - Link to existing project? No
# - Project name? hosted-openclaw
# - Directory? ./
# - Build settings? No (static site)
```

**Result:** Live URL in ~30 seconds (e.g., `hosted-openclaw.vercel.app`)

---

### Option 2: Netlify (Also Free)

1. Go to [netlify.com](https://netlify.com)
2. Drag and drop the `landing-page/` folder
3. Done!

**Or via CLI:**
```bash
npm install -g netlify-cli
cd memory/projects/hosted-openclaw/landing-page
netlify deploy --prod
```

---

### Option 3: GitHub Pages (Free)

1. Create GitHub repo: `hosted-openclaw-landing`
2. Push this folder
3. Enable GitHub Pages in repo settings (Settings → Pages → Source: main branch)
4. Live at: `yourusername.github.io/hosted-openclaw-landing`

---

### Option 4: Local Preview

```bash
# Simple HTTP server
cd memory/projects/hosted-openclaw/landing-page
python3 -m http.server 8000

# Open browser to: http://localhost:8000
```

---

## 📝 TODO Before Launch

### Required:
- [ ] **Replace waitlist form action** (currently uses Formspree placeholder)
  - Option A: Formspree.io (free, easy)
  - Option B: ConvertKit
  - Option C: Custom endpoint (store in Supabase or Airtable)
- [ ] **Choose domain** and point DNS
- [ ] **Add favicon** (🦞 emoji or custom logo)
- [ ] **Test on mobile** (looks good but verify)

### Nice to Have:
- [ ] Add "How It Works" demo video or screenshots
- [ ] Add social proof / testimonials (after beta users)
- [ ] Add comparison table (vs. self-hosting, vs. competitors)
- [ ] Set up analytics (Plausible or Simple Analytics - privacy-friendly)
- [ ] Add live chat widget (Crisp or Intercom)

---

## 🔧 Customization Guide

### Change Colors

Edit the Tailwind classes in `index.html`:
- **Primary color:** Replace `indigo` with `blue`, `purple`, `emerald`, etc.
- **Gradient:** Change `.gradient-bg` style (line 13-14)

### Update Pricing

Find the pricing section (line ~120) and edit:
- Price amounts
- Features lists
- CTA buttons

### Update Copy

All text is inline in HTML for easy editing. Key sections:
- **Hero headline:** Line ~36
- **Pricing titles:** Lines ~150, ~210, ~270
- **FAQ answers:** Lines ~350+

---

## 📊 Waitlist Form Setup (Formspree)

1. Go to [formspree.io](https://formspree.io)
2. Sign up (free)
3. Create a new form
4. Copy your form endpoint (e.g., `https://formspree.io/f/xpznvqzy`)
5. Replace `YOUR_FORM_ID` in line ~330 of `index.html`

**Done!** Submissions will go to your email.

---

## 🎯 Next Steps

**Tonight/Tomorrow:**
1. Deploy to Vercel (5 min)
2. Set up Formspree waitlist (5 min)
3. Share preview link for feedback
4. Point your purchased domain to Vercel

**This Weekend:**
1. Add "How It Works" section with screenshots
2. Set up analytics
3. Tweet announcement with preview link

---

## 🔗 Domains to Point Here

Once you choose the primary domain from your list, update DNS:

**Vercel Custom Domain Setup:**
```
1. Go to Vercel dashboard → Your project → Settings → Domains
2. Add custom domain (e.g., openclaw.host)
3. Update DNS records at domain registrar:
   - A record: 76.76.21.21
   - CNAME: cname.vercel-dns.com
```

**SSL:** Automatic via Vercel/Netlify (Let's Encrypt)

---

## 📸 Preview

Open `index.html` in your browser to see the full landing page!

**Key sections:**
- Hero with gradient background
- Value props (Zero Setup, Always On, Enterprise Ready)
- Pricing table with 3 tiers
- FAQ section
- Waitlist form
- Footer with links

---

**Ready to ship!** 🚀
