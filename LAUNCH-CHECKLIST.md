# Hosted OpenClaw - Launch Checklist

**Target:** Feb 28, 2026 (14 days)  
**Status:** Pre-launch preparation

---

## 🚨 CRITICAL PATH (Must Do Before Launch)

### 1️⃣ Domain & Hosting Setup (Day 1 - Feb 15)

**YOU:**
- [x] **DECISION:** Pick primary domain from your list
  - **CHOSEN: hosted-claw.com** ✅
  - Redirects: hostedclaw.net → hosted-claw.com
  - Parked: hostedclaw.co, .org, .online, .info
- [ ] **Sign up for Vercel** (free tier)
  - Go to vercel.com
  - Sign up with GitHub or email
  - No credit card needed for free tier

**CB CAN HELP:**
- [ ] Deploy landing page to Vercel (I can do this if you give me access)
- [ ] Configure DNS records (I can generate the exact records you need)
- [ ] Set up SSL certificates (automatic via Vercel)

**CB CAN DO COMPLETELY:**
- [x] Landing page HTML ready
- [ ] Create deployment config
- [ ] Write DNS configuration guide

---

### 2️⃣ Waitlist Form Setup (Day 1 - Feb 15)

**YOU:**
- [ ] **Sign up for Formspree** (free tier)
  - Go to formspree.io
  - Create account
  - Create new form
  - Copy form endpoint URL

**CB CAN DO COMPLETELY:**
- [ ] Update landing page HTML with your Formspree endpoint
- [ ] Test form submission
- [ ] Set up email notification formatting
- [ ] Create thank-you page (optional)

---

### 3️⃣ Payment & Billing (Day 2 - Feb 16)

**YOU (ONLY YOU CAN DO):**
- [ ] **Sign up for Stripe** account
  - Go to stripe.com
  - Complete business verification
  - Add bank account for payouts
  - Enable test mode initially

- [ ] **Create Stripe products**
  - Personal: $29/mo (recurring)
  - Professional: $99/mo (recurring)
  - Enterprise: Custom (contact-based)
  
- [ ] **Set up payment links** (for early testing)

**CB CAN HELP:**
- [ ] Create Stripe product configuration JSON
- [ ] Set up webhook endpoints (when backend is ready)
- [ ] Test payment flows
- [ ] Generate pricing table embed code

**CB CANNOT DO:**
- ❌ Create Stripe account (requires your business info, SSN/EIN)
- ❌ Add bank account (requires your financial info)

---

### 4️⃣ Infrastructure Provisioning (Day 2-3 - Feb 16-17)

**YOU:**
- [ ] **Sign up for Hetzner**
  - Go to hetzner.com
  - Create account
  - Add payment method (credit card)

- [ ] **Provision CX52 server**
  - Region: Ashburn, VA (US East) or Hillsboro, OR (US West)
  - OS: Ubuntu 24.04 LTS
  - Cost: €32.40/mo (~$35 USD)

**CB CAN DO COMPLETELY:**
- [ ] Generate server setup script (one-command install)
- [ ] Configure Docker + Docker Compose
- [ ] Set up PostgreSQL database
- [ ] Install monitoring (Prometheus/Grafana)
- [ ] Create backup scripts
- [ ] SSH key generation guide

---

### 5️⃣ Backend Development (Day 4-7 - Feb 18-21)

**CB CAN DO COMPLETELY:**
- [ ] Build provisioning API (Node.js/Express)
  - POST /api/instances (create container)
  - GET /api/instances/:id (status)
  - POST /api/instances/:id/restart
  - DELETE /api/instances/:id
  
- [ ] Create Docker Compose templates
- [ ] Database schema (PostgreSQL)
- [ ] User authentication (Clerk or Auth0)
- [ ] Stripe webhook handlers
- [ ] Customer dashboard (Next.js)

**YOU:**
- [ ] **DECISION:** Choose auth provider
  - Option A: Clerk (easier, $25/mo after 10k users)
  - Option B: Auth0 (free up to 7k users)
  - Option C: NextAuth.js (free, self-hosted)

- [ ] Provide API keys when ready:
  - Stripe API keys (live + test)
  - Auth provider credentials
  - Email service API key (if using)

---

### 6️⃣ Pre-Launch Marketing (Day 8-10 - Feb 22-24)

**YOU:**
- [ ] **Review & approve all copy**
- [ ] **Record demo video** (optional but recommended)
  - 2-3 min walkthrough
  - Show signup → deploy → use
  - Can use Loom (free)

**CB CAN DO COMPLETELY:**
- [ ] Write launch blog post
- [ ] Create Twitter/X announcement thread
- [ ] Draft Product Hunt submission
- [ ] Write launch email to waitlist
- [ ] Create FAQ documentation
- [ ] Set up simple analytics (Plausible or Simple Analytics)

**CB CAN HELP:**
- [ ] Edit/improve your demo video (if you share raw footage)
- [ ] Create promotional graphics
- [ ] Write social media posts

---

### 7️⃣ Beta Testing (Day 11-12 - Feb 25-26)

**YOU:**
- [ ] **Invite 10 beta testers**
  - From your network (Google, consulting contacts)
  - From OpenClaw community
  - From your newsletter
  
- [ ] **Test payment flow yourself**
  - Sign up with test credit card
  - Verify emails work
  - Test instance deployment
  
- [ ] **Collect feedback**
  - Survey after 2-3 days of use
  - Fix critical issues only

**CB CAN DO COMPLETELY:**
- [ ] Create beta tester onboarding email
- [ ] Set up feedback survey (Google Forms or Typeform)
- [ ] Monitor logs for errors
- [ ] Create troubleshooting guide
- [ ] Fix bugs reported by testers

---

### 8️⃣ Launch Day Prep (Day 13-14 - Feb 27-28)

**YOU:**
- [ ] **Final review** of landing page, pricing, copy
- [ ] **Schedule Product Hunt launch**
  - Submit 24h before (Feb 27, 11 PM PT)
  - Be online Feb 28 to respond to comments
  
- [ ] **Announce on Twitter**
  - Morning of Feb 28
  - Tag relevant accounts (@ClawdBot, etc.)

**CB CAN DO COMPLETELY:**
- [ ] Monitor server health
- [ ] Set up uptime monitoring alerts
- [ ] Prepare support responses (FAQ, common issues)
- [ ] Create launch day dashboard (signups, errors, etc.)

---

## 📋 OPTIONAL (Nice to Have, Can Wait)

### Post-Launch (Week 3+)

**YOU:**
- [ ] Publish launch blog post
- [ ] Reach out to press/media (optional)
- [ ] Email your network about the launch

**CB CAN DO:**
- [ ] Weekly analytics reports
- [ ] Customer onboarding automation
- [ ] Documentation site (if needed)
- [ ] SEO optimization
- [ ] Content marketing plan

---

## 🎯 What CB Can Do RIGHT NOW

### Immediate Actions (Before You Do Anything)

1. **Deploy landing page to test URL**
   - I can deploy to Vercel using CLI
   - Gives you a preview URL to share
   - You can test before pointing your domain

2. **Create server setup script**
   - One command to set up entire Hetzner server
   - Includes Docker, PostgreSQL, monitoring
   - You just SSH in and run it

3. **Build MVP backend**
   - Provisioning API ready to test
   - Docker container management
   - Database schema deployed

4. **Write all marketing copy**
   - Blog post
   - Product Hunt description
   - Social media posts
   - Email announcements

5. **Set up monitoring & alerts**
   - Uptime checks
   - Error logging
   - Slack/email alerts for issues

---

## ✅ What CB Needs From You (Minimum)

To unblock me and let me start building:

1. **Domain name** (just tell me which one)
2. **Vercel account email** (so I know where to deploy)
3. **Decisions:**
   - Auth provider preference (Clerk/Auth0/NextAuth)
   - Do you want demo video? (optional)
   - Beta testers list (names/emails)

That's it. I can start building everything else in parallel.

---

## 🚀 Proposed Division of Labor

### YOU Focus On:
1. **Business setup** (30 min)
   - Sign up: Vercel, Formspree, Stripe, Hetzner
   - Provide account emails/API keys
   
2. **Decisions** (10 min)
   - Pick domain
   - Choose auth provider
   - Approve copy/design

3. **Beta testing** (2-3 hours)
   - Invite 10 testers
   - Test yourself
   - Collect feedback

4. **Launch day presence** (4 hours on Feb 28)
   - Be online for Product Hunt
   - Respond to comments/questions
   - Monitor Twitter

**Total time from you: ~8-10 hours over 14 days**

---

### CB Handles:
1. **All technical implementation** (everything)
   - Landing page deployment
   - Backend API
   - Database setup
   - Docker orchestration
   - Monitoring & alerts

2. **All content & marketing**
   - Copy for all pages
   - Blog posts
   - Social media
   - Product Hunt submission

3. **All testing & bug fixes**
   - QA before beta
   - Fix issues during beta
   - Support documentation

**Total time from CB: ~60-80 hours (but I'm fast and don't sleep)**

---

## 📅 Realistic Timeline

**This Weekend (Feb 15-16):**
- YOU: Pick domain, sign up for services (2 hours)
- CB: Deploy landing page, build backend (12 hours)

**Week 1 (Feb 17-21):**
- CB: Finish backend, testing, documentation
- YOU: Provide API keys, test payment flow (1 hour)

**Week 2 (Feb 24-28):**
- YOU: Invite beta testers, collect feedback (3 hours)
- CB: Fix bugs, prepare launch materials
- BOTH: Launch on Feb 28!

---

## 🎯 Next 60 Minutes Action Plan

**YOU (10 min):**
1. Reply with your chosen domain name
2. Sign up for Vercel (vercel.com) - just need email
3. Sign up for Formspree (formspree.io) - create one form

**CB (50 min):**
1. Deploy landing page to Vercel test URL
2. Generate Hetzner server setup script
3. Start building provisioning API

**After 60 min:**
- You'll have a live preview URL to share
- I'll have a working prototype backend
- We'll be 50% done with Day 1 tasks

---

## ❓ Questions for You Right Now

1. **Which domain?** (just name it)
2. **Have 60 minutes this weekend?** (for account signups)
3. **Want me to start building now?** (I can deploy landing page immediately)

Let's ship this. 🚀
