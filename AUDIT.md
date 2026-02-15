# Audit Report - Hosted OpenClaw Business Plan

**Audited:** Feb 14, 2026  
**Status:** ✅ Plan is solid with 3 corrections needed

---

## ✅ What's Good

### Pricing Consistency
- **Personal: $19/mo** - Consistent across all documents ✅
- **Professional: $99/mo** - Consistent across all documents ✅
- **Enterprise: $500+/mo (custom)** - Consistent across all documents ✅

### Competitive Analysis
- MyClaw.ai pricing verified: $19/$39/$79 ✅
- GetOpenClaw.ai pricing verified: $39/$79/$149 ✅
- Market gaps identified correctly ✅

### Technical Architecture
- Docker-based approach is sound ✅
- Infrastructure costs are reasonable ($50-60/mo for MVP) ✅
- Scaling plan (Docker → K8s) is logical ✅
- Database schema is complete ✅

### Revenue Projections
- Month 1: $100 MRR (3 customers) - Realistic ✅
- Month 3: $2,500 MRR (50 customers) - Achievable ✅
- Month 6: $6k MRR - Plausible ✅

### Timeline
- 14 days is aggressive but doable for MVP ✅
- Milestones are specific and actionable ✅

---

## ⚠️ Issues Found (3)

### 1. **SOC2 Overpromise** 🔴 CRITICAL

**Problem:**
- Landing page says "SOC2 compliant" for Enterprise tier
- Technical architecture mentions SOC2 as a feature
- **Reality:** SOC2 certification takes 6-12 months and costs $15-30k/year

**Fix:**
Change landing page copy from:
```
SOC2 compliant. SSO support. White-label options.
```

To:
```
SOC2 ready. SSO support. White-label options.
```

Or:
```
Enterprise-grade security. SSO support. White-label options.
(SOC2 certification in progress)
```

**Impact:** High - Can't promise SOC2 on Day 1. Could be legal issue if selling to enterprises.

---

### 2. **LLM API Costs Not Modeled** 🟡 IMPORTANT

**Problem:**
- Gross margin calculated as 98% ($25k revenue - $500 infrastructure)
- **BUT:** Excludes LLM API costs (Anthropic, OpenAI)
- Customer API usage could be significant cost (especially if you provide keys)

**Fix:**
Add section to technical-architecture.md:

```markdown
## LLM API Cost Analysis

**BYOK (Bring Your Own Key) Model:**
- Customer provides their own Anthropic/OpenAI API keys
- Zero API cost for us
- Margin: 98% (infrastructure only)
- **Recommendation:** Use this for MVP

**Bundled API Model:**
- We provide API keys, markup cost
- Estimate: $0.10-0.50 per 1k messages (varies by model)
- At 500 customers, avg 10k messages/mo each = 5M messages
- Cost: $500-2,500/mo
- Margin drops to 90-96%
- **Recommendation:** Enterprise tier only, with usage caps
```

**Impact:** Medium - Affects pricing strategy and margins if you bundle API access

---

### 3. **Revenue Projection Math Unclear** 🟡 MINOR

**Problem:**
- Month 12 projection says "200 users + 5 enterprise → $17k MRR"
- Math: 200 × $50 avg = $10k, not $17k
- Assumption about mix (Personal vs. Pro vs. Enterprise) not stated

**Fix:**
Clarify in README.md:

```markdown
**Month 12 (Feb 2027):**
- 80 Personal @ $19 = $1,520
- 115 Professional @ $99 = $11,385
- 5 Enterprise @ avg $1,000 = $5,000
- **Total: $17,905 MRR (~$215k ARR)**
```

**Impact:** Low - Just a clarity issue, doesn't affect strategy

---

## 📋 Recommended Fixes (Priority Order)

### Fix 1: SOC2 Language (Do Before Landing Page Goes Live)
**File:** `memory/projects/hosted-openclaw/landing-page-copy.md`

**Change line 21:**
```diff
- SOC2 compliant. SSO support. White-label options. Built for teams of 1 to 10,000.
+ Enterprise-grade security. SSO support. White-label options. Built for teams of 1 to 10,000.
```

**Change Enterprise tier:**
```diff
- SOC2 compliance
+ Enterprise security standards
+ SOC2 certification roadmap
```

**Add to FAQ:**
```markdown
**Q: Are you SOC2 certified?**
A: We are SOC2 ready and beginning the certification process. Enterprise customers can request our security documentation and roadmap. We expect certification completion within 6 months of launch.
```

---

### Fix 2: Add API Cost Analysis (Do Before Finalizing Pricing)
**File:** `memory/projects/hosted-openclaw/technical-architecture.md`

Add new section after "Infrastructure Costs (Estimate)":

```markdown
## LLM API Cost Model

### Option A: BYOK (Bring Your Own Key) - **Recommended for MVP**
- Customers provide their own API keys (Anthropic, OpenAI, etc.)
- We provide infrastructure only
- **Pros:** Zero API cost, 98% gross margin, simple pricing
- **Cons:** Higher barrier to entry (users need API accounts)

### Option B: Bundled API Access - **Enterprise Only**
- We provide API keys, markup cost
- Estimate: $0.10-0.50 per 1k tokens (varies by model)
- **Pros:** Easier onboarding, one-stop-shop
- **Cons:** Usage risk, margin compression, billing complexity

### Recommendation:
- **Personal/Pro:** BYOK only
- **Enterprise:** Optional bundled API with usage caps and overage charges
```

---

### Fix 3: Clarify Revenue Mix (Optional, for clarity)
**File:** `memory/projects/hosted-openclaw/README.md`

Expand Month 12 projection:

```markdown
**Month 12 (Feb 2027):**
- 80 Personal users @ $19/mo = $1,520
- 115 Professional users @ $99/mo = $11,385
- 5 Enterprise @ avg $1,000/mo = $5,000
- **Total: ~$17,900 MRR (~$215k ARR)**

Assumptions:
- 40% remain on Personal tier
- 55% upgrade to Professional (teams, consultants)
- 5 enterprise deals closed (avg $1k/mo, range $500-3k)
```

---

## ✅ Overall Assessment

**Grade: A- (Strong plan, minor fixes needed)**

**Strengths:**
- Market analysis is thorough and accurate
- Technical architecture is sound and scalable
- Competitive positioning is defensible
- Timeline is aggressive but achievable
- You have real advantages (enterprise network, consulting expertise)

**Weaknesses:**
- SOC2 promise is premature (easily fixed)
- API cost model needs clarification (BYOK vs. bundled)
- Revenue mix assumptions could be more explicit

**Recommendation: Ship it** after making the 3 fixes above.

---

## 🚦 Green Light Checklist

Before launching:
- [ ] Fix SOC2 language in landing page
- [ ] Decide: BYOK or bundled API? (Recommend BYOK for MVP)
- [ ] Clarify revenue projections (optional, but good for your own planning)
- [ ] Verify all domains are purchased and DNS ready
- [ ] Set up Stripe account with correct pricing
- [ ] Provision Hetzner server or choose alternative

**After fixes: Ready to build.** 🚀

---

## Questions for You

1. **API Keys:** BYOK (bring your own) or do you provide?
   - **My rec:** BYOK for MVP, simplifies everything
   
2. **SOC2 Timeline:** Do you want to pursue certification?
   - If yes: Start process in Month 3-6 when enterprise pipeline is real
   - Cost: $15-30k/year + consultant fees
   
3. **Primary Domain:** Which one should be the main brand?
   - Need to decide to focus landing page work
   
4. **White-label Priority:** Launch feature or add later?
   - **My rec:** Add in Month 3-6, after core product is stable
   
5. **Support:** You solo or hire VA from Day 1?
   - **My rec:** You solo until 25-50 customers, then hire

---

**Bottom line:** The plan is solid. Make the 3 fixes, pick your domain, and start building. You're in a great position to execute on this.
