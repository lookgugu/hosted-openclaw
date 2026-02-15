# Hosted OpenClaw - Project Plan & Tracker

**Goal:** Launch hosted OpenClaw service in 14 days (by Feb 28, 2026)

**Success Metrics:**
- [ ] Landing page live on all domains
- [ ] 10 beta customers signed up
- [ ] 3 paying customers (end of Week 2)
- [ ] $100 MRR by end of Feb

---

## Phase 0: Foundations (Day 1-2, Feb 15-16)

### Business Setup
- [ ] **Choose primary domain** for launch
  - Decision: _____________
- [ ] **Finalize pricing**
  - Personal: $29/mo ✅ (Early Adopter pricing, regular $39)
  - Professional: $99/mo ✅ (between competitors)
  - Enterprise: $500+/mo ✅ (custom)
- [ ] **Set up Stripe account**
  - [ ] Create products (Personal, Pro, Enterprise)
  - [ ] Configure webhooks
  - [ ] Test payment flow
- [ ] **Register business entity** (optional for MVP, but recommended)
  - LLC or sole proprietorship?

### Infrastructure
- [ ] **Provision hosting**
  - [ ] Hetzner dedicated server ($50/mo) OR
  - [ ] DigitalOcean droplet ($40/mo)
- [ ] **Set up domain DNS**
  - [ ] Point all domains to server
  - [ ] SSL certificates (Let's Encrypt)
- [ ] **Deploy PostgreSQL**
  - [ ] Supabase free tier OR
  - [ ] Self-hosted on server

---

## Phase 1: Customer Portal (Day 3-7, Feb 17-21)

### Frontend (Next.js)
- [ ] **Scaffold Next.js app**
  - [ ] TypeScript setup
  - [ ] Tailwind CSS
  - [ ] Deploy to Vercel
- [ ] **Landing page**
  - [ ] Hero section (copy ready ✅)
  - [ ] Pricing table (3 tiers)
  - [ ] FAQ
  - [ ] Waitlist form
- [ ] **Auth flow**
  - [ ] Clerk or Auth0 integration
  - [ ] Signup/login pages
  - [ ] Email verification
- [ ] **Dashboard**
  - [ ] View instances
  - [ ] Deploy new instance button
  - [ ] Configuration form (API keys)
  - [ ] Usage metrics (placeholder)

### Backend API
- [ ] **Node.js API server**
  - [ ] Express or Fastify
  - [ ] Deploy to Railway or Fly.io
- [ ] **Endpoints**
  - [ ] `POST /api/instances` - Create instance
  - [ ] `GET /api/instances/:id` - Get status
  - [ ] `POST /api/instances/:id/restart` - Restart
  - [ ] `DELETE /api/instances/:id` - Delete
  - [ ] `GET /api/usage/:id` - Usage stats
- [ ] **Database schema**
  - [ ] `customers` table
  - [ ] `instances` table
  - [ ] `usage_logs` table

### Stripe Integration
- [ ] **Subscription flow**
  - [ ] Checkout page
  - [ ] Webhook handlers (subscription.created, canceled, etc.)
  - [ ] Sync Stripe customer → database
- [ ] **Billing portal**
  - [ ] Link to Stripe customer portal
  - [ ] View invoices
  - [ ] Cancel subscription

---

## Phase 2: Provisioning Engine (Day 8-10, Feb 22-24)

### Docker Orchestration
- [ ] **OpenClaw Dockerfile**
  - [ ] Base image (Node.js)
  - [ ] Install OpenClaw
  - [ ] Entrypoint script
- [ ] **Docker Compose template**
  - [ ] Environment variable injection
  - [ ] Volume mounts for persistence
  - [ ] Port mapping (dynamic)
- [ ] **Provisioning script**
  - [ ] Node.js script to create containers
  - [ ] Inject customer-specific config
  - [ ] Store container ID in database
- [ ] **Lifecycle management**
  - [ ] Start/stop containers
  - [ ] Auto-restart on crash
  - [ ] Teardown on cancellation

### Testing
- [ ] **Spin up 5 test instances**
  - [ ] Verify isolation (containers can't access each other)
  - [ ] Test resource limits (CPU, RAM)
  - [ ] Verify persistence (data survives restart)
- [ ] **Load test**
  - [ ] 10 concurrent instances
  - [ ] Monitor server resources

---

## Phase 3: Admin & Monitoring (Day 11-12, Feb 25-26)

### Admin Dashboard
- [ ] **View all instances**
  - [ ] Customer name, email, plan
  - [ ] Container status (running, stopped, crashed)
  - [ ] Usage metrics (API calls, storage)
- [ ] **Controls**
  - [ ] Restart instance
  - [ ] View logs
  - [ ] SSH into container (for debugging)
- [ ] **Support**
  - [ ] Ticket system (simple form → email)
  - [ ] Canned responses

### Monitoring
- [ ] **Prometheus setup**
  - [ ] Scrape container metrics (CPU, RAM, uptime)
- [ ] **Grafana dashboard**
  - [ ] Uptime per customer
  - [ ] API call volume
  - [ ] Crash rate
- [ ] **Alerts**
  - [ ] Slack webhook for downtime
  - [ ] Email for high usage

---

## Phase 4: Launch Prep (Day 13-14, Feb 27-28)

### Content & Marketing
- [ ] **Blog post**
  - [ ] "Introducing [Brand Name]: OpenClaw without the DevOps"
  - [ ] Publish on your site
  - [ ] Cross-post to Medium, Dev.to
- [ ] **Demo video**
  - [ ] Screen recording: signup → deploy → use
  - [ ] Upload to YouTube
  - [ ] Embed on landing page
- [ ] **Product Hunt submission**
  - [ ] Draft tagline, description
  - [ ] Gallery images (screenshots)
  - [ ] Schedule launch (avoid weekends)
- [ ] **Twitter/X announcement**
  - [ ] Thread explaining the problem & solution
  - [ ] Tag relevant accounts (OpenClaw, Claude Code community)

### Beta Users
- [ ] **Invite 10 testers**
  - [ ] From your network (Google, consulting contacts)
  - [ ] From OpenClaw Discord/community
  - [ ] From your newsletter subscribers
- [ ] **Offer free trial**
  - [ ] 14 days, no credit card
  - [ ] Ask for feedback after 7 days
- [ ] **Convert to paid**
  - [ ] Offer 20% discount for first 3 months
  - [ ] Target: 3 paying customers by end of Feb

---

## Post-Launch (Week 3+)

### Week 3 (Mar 1-7)
- [ ] **Product Hunt launch**
  - [ ] Monitor comments, respond quickly
  - [ ] Aim for top 5 of the day
- [ ] **Collect feedback**
  - [ ] Survey beta users
  - [ ] Iterate on onboarding flow
- [ ] **Add features**
  - [ ] Skill marketplace UI
  - [ ] Team features (if Pro customers request)

### Week 4 (Mar 8-14)
- [ ] **Content marketing**
  - [ ] Case study from beta user
  - [ ] Tutorial: "5 ways to use hosted OpenClaw"
- [ ] **SEO**
  - [ ] Optimize for "hosted OpenClaw", "OpenClaw cloud"
  - [ ] Backlinks from OpenClaw docs (if possible)
- [ ] **Partnerships**
  - [ ] Reach out to consultants in your network
  - [ ] Offer white-label reseller program

### Month 2 (Mar 15 - Apr 15)
- [ ] **Enterprise sales**
  - [ ] Outbound to BCG/Bain/McKinsey contacts
  - [ ] Offer pilot program (2-3 months, custom pricing)
- [ ] **Raise first funding?**
  - [ ] If traction is strong (50+ users), consider small angel round
  - [ ] Use to hire support/ops help
- [ ] **SOC2 prep**
  - [ ] Start compliance work if enterprise deals in pipeline

---

## Key Milestones

| Milestone | Target Date | Status |
|-----------|-------------|--------|
| Landing page live | Feb 16 | ⬜ |
| Stripe integration complete | Feb 18 | ⬜ |
| First test instance deployed | Feb 20 | ⬜ |
| Customer portal MVP done | Feb 21 | ⬜ |
| Provisioning engine working | Feb 24 | ⬜ |
| Admin dashboard complete | Feb 26 | ⬜ |
| 10 beta users onboarded | Feb 28 | ⬜ |
| Product Hunt launch | Mar 3 | ⬜ |
| First paying customer | Feb 28 | ⬜ |
| $100 MRR | Mar 7 | ⬜ |

---

## Risks & Mitigation

| Risk | Impact | Mitigation |
|------|--------|------------|
| Technical complexity delays launch | High | Use proven tech (Docker Compose, not K8s). Ship MVP fast. |
| No customer demand | High | Pre-sell via waitlist. Validate with 10 beta users before GA. |
| Vishnu or competitor launches first | Medium | Speed is advantage. Ship in 14 days, iterate weekly. |
| Infrastructure costs too high | Medium | Start with single server ($50/mo). Scale only when revenue justifies. |
| Support overwhelms you | Medium | Hire VA after 50 customers. Use Intercom/Crisp for self-service. |
| OpenClaw breaking changes | Low | Pin to stable version. Test updates in staging before prod. |

---

## Budget (First 3 Months)

| Item | Cost | Notes |
|------|------|-------|
| Hetzner server | $150 | $50/mo × 3 |
| Domains | $50 | All purchased ✅ |
| Vercel hosting | $0 | Free tier |
| Supabase DB | $0 | Free tier (upgrade at 100 users) |
| Stripe fees | ~$30 | 2.9% + 30¢ per transaction |
| SSL certs | $0 | Let's Encrypt |
| Monitoring | $0 | Grafana Cloud free tier |
| **Total** | **$230** | ~$77/mo avg |

**Break-even:** 4 Personal customers ($19 × 4 = $76/mo)

---

## Open Questions

1. **Primary domain?** Which one should be the main brand?
2. **Support model?** You handle all support, or hire VA from Day 1?
3. **White-label priority?** Launch feature for Enterprise, or add later?
4. **Kubernetes?** Overkill for MVP, but do you want it for learning?
5. **API keys?** Customers bring their own (Anthropic, OpenAI), or you provide?
   - **Recommendation:** BYOK (bring your own key) for MVP, bundled for Enterprise

---

## Next Actions (Tonight/Tomorrow)

**Tonight (Feb 14):**
- [ ] Pick primary domain
- [ ] Draft tweet announcing the project
- [ ] Set up Stripe account

**Tomorrow (Feb 15):**
- [ ] Provision Hetzner server
- [ ] Deploy PostgreSQL
- [ ] Scaffold Next.js landing page
- [ ] Deploy to Vercel

**Sunday (Feb 16):**
- [ ] Landing page content (copy ready ✅)
- [ ] Pricing table
- [ ] Waitlist form live
- [ ] Tweet announcement
