# Hosted OpenClaw - Project Overview

**Created:** Feb 14, 2026  
**Status:** Planning → Build (starting Feb 15)  
**Goal:** Launch in 14 days, $100 MRR by end of Feb

---

## 📂 Project Files

- **[landing-page-copy.md](landing-page-copy.md)** — Copy-paste ready content for all 3 tiers
- **[competitive-analysis.md](competitive-analysis.md)** — Market landscape, competitors, positioning strategy
- **[technical-architecture.md](technical-architecture.md)** — System design, Docker orchestration, scaling plan
- **[project-plan.md](project-plan.md)** — 14-day sprint, milestones, budget, risks

---

## 🎯 The Big Idea

**Tagline:** OpenClaw without the terminal.

**Problem:** OpenClaw is powerful but requires Docker, command-line skills, and server management. Most people (consultants, agencies, non-technical users) can't or won't self-host.

**Solution:** Hosted, managed OpenClaw instances. 1-click deploy, zero DevOps, always on.

**Market:** $185B being spent on AI infrastructure. Agents are the next platform. We're selling shovels (managed infrastructure) while everyone else is digging (building agents).

---

## 💰 Business Model

### Pricing Tiers

| Tier | Price | Target Customer | Features |
|------|-------|-----------------|----------|
| **Personal** | $29/mo | Hobbyists, individuals | 1 agent, basic integrations, community support |
| **Professional** | $99/mo | Consultants, agencies, teams | 5 agents, team features, API access, priority support |
| **Enterprise** | $500+/mo | Fortune 500, consulting firms | Unlimited agents, SOC2, white-label, professional services |

*Early Adopter Pricing: Personal tier is $29/mo (regular $39) for first 100 customers*

### Revenue Projections

**Month 1 (Feb):** 10 beta users → 3 paying @ $29 → **$87 MRR**  
**Month 3 (Apr):** 50 users (avg $55/mo) → **$2,750 MRR**  
**Month 6 (Jul):** 100 users + 2 enterprise → **$6.5k MRR** (~$78k ARR)  
**Month 12 (Feb 2027):** 200 users + 5 enterprise → **$18k MRR** (~$216k ARR)

---

## 🏆 Competitive Position

### Direct Competitors
- **MyClaw.ai** — $19-79/mo, infrastructure-focused
- **GetOpenClaw.ai** — $39-149/mo, message-based pricing
- **Vishnu** — Building hosted version, got investor interest on TWiST

### Our Advantages
1. **Enterprise credibility** — Google Cloud background, Fortune 500 experience
2. **Network effects** — BCG/Bain/McKinsey relationships = enterprise pipeline
3. **Multi-tier strategy** — Competitors focus on 1-2 segments, we hit all 3
4. **Professional services** — Implementation, consulting, custom integrations (no competitor offers this)
5. **White-label** — Enable resellers (consultancies can rebrand and sell)

### Market Gaps We Fill
- Enterprise tier (SOC2, SSO, white-label)
- Team collaboration (multi-user workspaces)
- Professional services (consulting, implementation)
- Vertical-specific SKUs (consultant-specific, agency-specific)

---

## 🛠️ Technical Stack

**Frontend:**
- Next.js 15 (React, TypeScript)
- Tailwind CSS
- Clerk/Auth0 (authentication)
- Vercel (hosting)

**Backend:**
- Node.js API (Express or Fastify)
- PostgreSQL (customer data, metadata)
- Docker Compose (MVP) → Kubernetes (scale)
- Railway or Fly.io (hosting)

**Payments:**
- Stripe (subscriptions, metered billing)

**Monitoring:**
- Prometheus + Grafana
- Slack alerts

**Infrastructure:**
- Hetzner dedicated server ($50/mo, 32GB RAM)
- S3/Backblaze B2 (backups)

---

## 📅 Timeline

### Week 1 (Feb 15-21): Foundation
- Customer portal (Next.js)
- Auth & Stripe integration
- Provisioning engine (Docker Compose)
- Database schema

### Week 2 (Feb 22-28): Launch
- Admin dashboard
- Testing (10 test instances)
- Beta user onboarding (10 users)
- Landing page live, announce on Twitter/Product Hunt

### Week 3+ (Mar 1+): Growth
- Product Hunt launch
- Content marketing (case studies, tutorials)
- Enterprise outreach (BCG/Bain/McKinsey network)
- Iterate based on feedback

---

## 💡 Why This Works

**Infrastructure Inversion Context:**
You're currently a **vulnerable tenant** (building on Claude Code/OpenClaw infrastructure). This business moves you toward **defensible tenant** or even **platform** status:

1. **Moat:** Enterprise relationships, professional services expertise
2. **Data:** Usage patterns, customer workflows (proprietary insights)
3. **Network effects:** Consultants become resellers (white-label)
4. **Margin:** 98% gross margin on infrastructure (excluding LLM costs)

**Timing:**
- OpenClaw is exploding (TWiST coverage, Product Hunt #1, media attention)
- Competitors are nascent (MyClaw/GetOpenClaw likely <6 months old)
- Vishnu hasn't launched publicly yet (window is open)
- Enterprise market is untapped (no SOC2 offering exists)

---

## 🚧 Risks & Mitigation

| Risk | Mitigation |
|------|------------|
| Too complex to ship in 14 days | Use Docker Compose (not K8s). Cut scope ruthlessly. |
| No customer demand | Pre-sell via waitlist. 10 beta users validate before GA. |
| Competitor launches first | Speed is the moat. Ship fast, iterate weekly. |
| Infrastructure costs too high | Single server ($50/mo). Scale only when revenue justifies. |
| Support overwhelms you | Hire VA after 50 customers. Self-service docs. |

---

## 🎬 Next Actions (Feb 15)

**Tonight:**
- [ ] Pick primary domain (which one?)
- [ ] Draft tweet announcing project
- [ ] Set up Stripe account

**Tomorrow:**
- [ ] Provision Hetzner server
- [ ] Deploy PostgreSQL
- [ ] Scaffold Next.js landing page
- [ ] Point domains to server

**Sunday:**
- [ ] Landing page live (copy ready ✅)
- [ ] Waitlist form functional
- [ ] Tweet announcement

---

## 📊 Success Metrics

**Week 2 (Feb 28):**
- [ ] 10 beta users signed up
- [ ] 3 paying customers
- [ ] $100 MRR

**Month 3 (Apr 30):**
- [ ] 50 users
- [ ] $2,500 MRR
- [ ] 1 enterprise pilot deal

**Month 6 (Jul 31):**
- [ ] 100 users
- [ ] 2 enterprise customers
- [ ] $6k MRR (~$72k ARR)

**Month 12 (Feb 2027):**
- [ ] 200 users
- [ ] 5 enterprise customers
- [ ] $17k MRR (~$200k ARR)

---

## 🤔 Open Questions

1. **Primary domain?** Which domain should be the main brand?
2. **White-label now or later?** Enterprise feature, or add post-MVP?
3. **Support model?** You solo, or hire VA from Day 1?
4. **API keys?** BYOK (bring your own) or bundled (you provide)?
5. **Kubernetes?** Overkill for MVP, but good learning opportunity?

---

## 🔗 Related Context

- **Infrastructure Inversion framework** (Nate Jones) — Exploring tenant vs. platform position
- **TWiST E2248** — 3 founders building on OpenClaw (Presh, Vishnu, Sean Liu)
- **Google Cloud role** — Enterprise experience = advantage for enterprise sales
- **10-year goal** — Revenue streams locked in, eliminate debt

---

**Let's build this.** 🥜
