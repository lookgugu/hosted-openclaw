# Domain Setup - hosted-claw.com

**Primary Domain:** hosted-claw.com  
**Status:** Ready to deploy  
**Date:** Feb 14, 2026

---

## ✅ Domain Strategy

**Primary (SEO):** `hosted-claw.com`
- Main website
- All marketing materials
- Best for SEO (exact match domain with hyphen)

**Redirect:** `hostedclaw.net` → `hosted-claw.com`
- Catches users who forget the hyphen
- Prevents lost traffic

**Parked (future use):**
- `hostedclaw.co` — Could use for rebrand or separate product
- `hostedclaw.org` — Community/docs site
- `hostedclaw.online` — Parked
- `hostedclaw.info` — Parked

---

## 🚀 Deployment Steps

### Step 1: Deploy to Vercel (5 minutes)

**Option A: Vercel CLI (fastest)**
```bash
cd /home/beno/clawd-cb/memory/projects/hosted-openclaw/landing-page
npx vercel

# Follow prompts:
# - Set up and deploy? Yes
# - Which scope? [Your Vercel account]
# - Link to existing project? No
# - Project name? hosted-claw
# - Directory? ./ (current)
# - Override settings? No

# Result: Live at https://hosted-claw.vercel.app
```

**Option B: Vercel Web UI (easier for first time)**
1. Go to https://vercel.com/new
2. Sign in with GitHub/GitLab/Email
3. Click "Deploy" or "Import Project"
4. Choose "Continue with Git" → "Or start from a template"
5. Or: drag and drop the `landing-page/` folder
6. Project name: `hosted-claw`
7. Click "Deploy"

**Result:** Live at `https://hosted-claw.vercel.app` in ~30 seconds

---

### Step 2: Add Custom Domain (5 minutes)

**In Vercel Dashboard:**
1. Go to your project → Settings → Domains
2. Add domain: `hosted-claw.com`
3. Vercel will show DNS records you need

**DNS Records (at your domain registrar):**

For **hosted-claw.com:**
```
Type: A
Name: @
Value: 76.76.21.21
TTL: Auto or 3600
```

```
Type: CNAME
Name: www
Value: cname.vercel-dns.com
TTL: Auto or 3600
```

**SSL Certificate:** Automatic (Let's Encrypt via Vercel)

**Propagation:** 5 minutes to 24 hours (usually ~5-30 min)

---

### Step 3: Set Up Redirect (hostedclaw.net → hosted-claw.com)

**Two Options:**

**Option A: Vercel Redirect (recommended)**
1. In Vercel dashboard → Settings → Domains
2. Add domain: `hostedclaw.net`
3. Vercel will detect it's a redirect
4. Configure: Redirect to `hosted-claw.com` (permanent 301)

**Option B: Domain Registrar Redirect**
1. In your domain registrar settings for `hostedclaw.net`
2. Look for "URL Forwarding" or "Domain Forwarding"
3. Forward to: `https://hosted-claw.com`
4. Type: Permanent (301)

---

## 📋 Post-Deployment Checklist

After deploying to Vercel:

- [ ] Test live URL: `https://hosted-claw.vercel.app`
- [ ] Check all sections load correctly
- [ ] Test waitlist form (submit test email)
- [ ] Test on mobile (responsive design)
- [ ] Add custom domain: `hosted-claw.com`
- [ ] Update DNS records at registrar
- [ ] Wait for DNS propagation (5-30 min)
- [ ] Test custom domain: `https://hosted-claw.com`
- [ ] Set up redirect: `hostedclaw.net` → `hosted-claw.com`
- [ ] Test redirect works
- [ ] Update any hardcoded URLs in code (if needed)
- [ ] Set up Formspree form (next step)

---

## 🔧 Vercel Configuration

Create `vercel.json` in landing-page directory (optional):

```json
{
  "cleanUrls": true,
  "trailingSlash": false,
  "redirects": [
    {
      "source": "/signup",
      "destination": "/#waitlist",
      "permanent": false
    }
  ],
  "headers": [
    {
      "source": "/(.*)",
      "headers": [
        {
          "key": "X-Content-Type-Options",
          "value": "nosniff"
        },
        {
          "key": "X-Frame-Options",
          "value": "DENY"
        },
        {
          "key": "X-XSS-Protection",
          "value": "1; mode=block"
        }
      ]
    }
  ]
}
```

---

## 📧 Email Setup

**Set up forwarding (optional but recommended):**

**For:** hello@hosted-claw.com, sales@hosted-claw.com

**Options:**
1. **Domain registrar email forwarding** (free)
   - Forward hello@hosted-claw.com → your Gmail
   - Forward sales@hosted-claw.com → your Gmail

2. **Google Workspace** ($6/user/month)
   - Professional email
   - Custom domain (@hosted-claw.com)
   - Worth it for enterprise customers

3. **Cloudflare Email Routing** (free)
   - Free email forwarding
   - Requires Cloudflare DNS

**For MVP:** Domain registrar forwarding is fine

---

## 🎯 Next Steps After Domain is Live

1. **Set up Formspree** (waitlist form)
2. **Set up analytics** (Plausible or Simple Analytics)
3. **Create Stripe account** (payment processing)
4. **Provision Hetzner server** (backend hosting)
5. **Announce preview** (Twitter, Product Hunt teaser)

---

## 📊 Domain Status Tracker

| Domain | Status | Purpose | Action |
|--------|--------|---------|--------|
| hosted-claw.com | ✅ Ready | Primary site | Deploy to Vercel |
| hostedclaw.net | ✅ Ready | Redirect | Set up 301 redirect |
| hostedclaw.co | 🟡 Parked | Future use | Keep parked |
| hostedclaw.org | 🟡 Parked | Docs/community | Keep parked |
| hostedclaw.online | 🟡 Parked | — | Keep parked |
| hostedclaw.info | 🟡 Parked | — | Keep parked |

---

**Ready to deploy!** 🚀

All files updated with `hosted-claw.com` branding.
Landing page is ready to go live.
