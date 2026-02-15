# Hosting Cost Comparison - 32GB RAM, 8 vCPU

**Target Specs:** 32GB RAM, 8 vCPUs (for MVP hosting ~50 customers)

**Last Updated:** Feb 14, 2026

---

## 💰 Cost Summary (Monthly)

| Provider | Plan | vCPU | RAM | Storage | Transfer | Price/mo | Notes |
|----------|------|------|-----|---------|----------|----------|-------|
| **Hetzner** | CX52 | 16 | 32GB | 320GB SSD | Unlimited | **€32.40 (~$35)** | Best value, EU/US locations |
| **DigitalOcean** | General Purpose | 8 | 32GB | 100GB SSD | 6TB | **$252** | Premium network, managed |
| **DigitalOcean** | Memory-Optimized | 4 | 32GB | 100GB SSD | 6TB | **$168** | 8GB RAM per vCPU |
| **Linode (Akamai)** | Dedicated CPU | 8 | 32GB | 640GB SSD | 8TB | **$192** | Good performance |
| **AWS** | t3.2xlarge | 8 | 32GB | EBS separate | Pay-per-GB | **$243** | On-demand pricing, burstable |
| **GCP** | n2-standard-8 | 8 | 32GB | Disk separate | Pay-per-GB | **~$260** | Sustained use discounts available |

---

## 🏆 Winner: Hetzner

**Hetzner CX52:**
- **Price:** €32.40/month (~$35 USD)
- **Specs:** 16 vCPU, 32GB RAM, 320GB SSD
- **Transfer:** Unlimited (or very high cap)
- **Locations:** Germany, Finland, USA (Ashburn, Hillsboro)
- **Pros:**
  - 7x cheaper than DigitalOcean
  - More CPU (16 vs 8 vCPU)
  - More storage (320GB vs 100GB)
  - Excellent reputation for reliability
- **Cons:**
  - Less managed (no managed Kubernetes, databases)
  - EU-based company (GDPR friendly, but support hours differ)

**Recommendation for MVP:** Start with Hetzner. Savings of ~$220/mo vs. DigitalOcean allows you to reach profitability faster.

---

## 📊 Detailed Breakdown

### 1. Hetzner (BEST VALUE)

**Shared vCPU Cloud Servers:**
- **CX42:** 8 vCPU, 16GB RAM, 160GB SSD → **€16.40/mo (~$18)**
- **CX52:** 16 vCPU, 32GB RAM, 320GB SSD → **€32.40/mo (~$35)** ⭐

**Dedicated CPU (CCX series):**
- **CCX32:** 8 vCPU, 32GB RAM, 240GB NVMe → **€77/mo (~$84)**
- **CCX42:** 16 vCPU, 64GB RAM, 360GB NVMe → **€154/mo (~$168)**

**Locations:** Falkenstein (DE), Helsinki (FI), Nuremberg (DE), Ashburn (US), Hillsboro (US)

**Why Hetzner:**
- Industry-leading price/performance
- Used by thousands of SaaS companies
- 99.9% uptime SLA
- Fast support (English, German)
- Green energy datacenters

---

### 2. DigitalOcean

**General Purpose (balanced CPU/RAM):**
- **8 vCPU, 32GB RAM, 100GB SSD, 6TB transfer → $252/mo**

**Memory-Optimized (8GB RAM per vCPU):**
- **4 vCPU, 32GB RAM, 100GB SSD, 6TB transfer → $168/mo**

**CPU-Optimized (dedicated vCPU):**
- **8 vCPU, 16GB RAM, 100GB SSD, 6TB transfer → $168/mo**

**Pros:**
- Simple, predictable pricing
- Great developer UX (droplet creation is fast)
- Managed services (Kubernetes, databases, load balancers)
- Excellent documentation
- Per-second billing (as of Jan 2026)

**Cons:**
- 7x more expensive than Hetzner for same specs
- Storage is limited (100GB vs 320GB)

**When to use:** When you need managed services (managed K8s, managed databases) or require NA-only infrastructure.

---

### 3. Linode (Akamai)

**Dedicated CPU:**
- **8 vCPU, 32GB RAM, 640GB SSD, 8TB transfer → ~$192/mo**

**High Memory:**
- **4 vCPU, 32GB RAM, 340GB SSD → ~$160/mo**

**Pros:**
- More storage than DigitalOcean (640GB vs 100GB)
- More transfer (8TB vs 6TB)
- Akamai network (excellent for global reach)
- 11 global locations

**Cons:**
- 5.5x more expensive than Hetzner
- Acquired by Akamai (some uncertainty about product direction)

**When to use:** If you need global edge locations or Akamai CDN integration.

---

### 4. AWS (Amazon Web Services)

**t3.2xlarge (Burstable):**
- **8 vCPU, 32GB RAM → $243/mo** (us-east-1, on-demand)
- **Storage:** EBS separate (add $10-100/mo for 100-1000GB)
- **Transfer:** First 100GB free, then $0.09/GB

**Reserved Instances (1-year commitment):**
- **t3.2xlarge → ~$150/mo** (save 38%)

**Pros:**
- Massive ecosystem (managed services for everything)
- Global reach (33 regions)
- Enterprise features (IAM, VPC, compliance)
- Spot instances (even cheaper, but can be terminated)

**Cons:**
- 7x more expensive than Hetzner (on-demand)
- Complex pricing (storage, transfer, data processing all separate)
- Requires AWS expertise to optimize costs

**When to use:** When you need AWS ecosystem (Lambda, S3, RDS, etc.) or enterprise compliance (SOC2, HIPAA, FedRAMP).

---

### 5. GCP (Google Cloud Platform)

**n2-standard-8:**
- **8 vCPU, 32GB RAM → ~$260/mo** (us-central1, on-demand)
- **Storage:** Persistent disk separate (add $10-100/mo)
- **Transfer:** First 200GB free, then $0.12/GB

**Committed Use Discounts (1-year):**
- **n2-standard-8 → ~$180/mo** (save 31%)

**Pros:**
- Best-in-class networking (global private backbone)
- Excellent for ML/AI workloads (TPUs, Vertex AI)
- Live migration (zero-downtime maintenance)
- Sustained use discounts (automatic, no commitment needed)

**Cons:**
- 7.4x more expensive than Hetzner (on-demand)
- Complex billing (like AWS)
- Overkill for simple VM hosting

**When to use:** When you need GCP ecosystem (BigQuery, Vertex AI, GKE) or your backend is already on GCP (you work at Google Cloud, so easy integration).

---

## 🎯 Recommendation by Stage

### **MVP (0-50 customers):**
**Use: Hetzner CX52 ($35/mo)**
- Cheapest option by far
- More than enough resources (16 vCPU, 32GB RAM)
- Break-even: 2 customers at $29/mo
- Profit margin: 98%

### **Growth (50-200 customers):**
**Use: Hetzner CCX32 ($84/mo) or multiple CX52s**
- Dedicated CPU for better isolation
- Consider adding a second server for redundancy
- Total cost: ~$170/mo (2 servers)
- Still 50% cheaper than DigitalOcean

### **Scale (200-500 customers):**
**Use: Managed Kubernetes on DigitalOcean or GCP**
- Kubernetes for orchestration (auto-scaling, rolling updates)
- Managed services reduce ops burden
- Cost: $300-500/mo
- At this stage, you have $10k+ MRR, can afford it

### **Enterprise (500+ customers):**
**Use: AWS or GCP with multi-region**
- SOC2 compliance easier with AWS/GCP
- Multi-region for redundancy
- Managed everything (databases, load balancers, monitoring)
- Cost: $500-1500/mo
- At this stage, you have $25k+ MRR, cost is justified

---

## 💡 Hidden Costs to Consider

### Storage
- **Hetzner:** Included (320GB SSD)
- **AWS/GCP:** Pay per GB ($0.10-0.15/GB/mo)
  - 320GB = $32-48/mo extra

### Bandwidth
- **Hetzner:** Unlimited (or very high cap)
- **DigitalOcean:** 6TB included, then $0.01/GB
- **AWS:** First 100GB free, then $0.09/GB
  - 6TB = ~$540/mo (ouch!)

### Backups
- **Hetzner:** Manual snapshots (~€1/snapshot)
- **DigitalOcean:** 20% of droplet cost ($50/mo)
- **AWS:** EBS snapshots ($0.05/GB/mo)

### Managed Services
- **DigitalOcean Managed K8s:** $200/mo + worker nodes
- **GKE (GCP):** $74/mo per cluster + worker nodes
- **EKS (AWS):** $73/mo per cluster + worker nodes

---

## 🚀 Action Plan

**For MVP Launch (Week 1):**
1. Sign up for Hetzner
2. Deploy CX52 in Ashburn, VA (US East)
3. Set up automated backups (snapshots)
4. Cost: **$35/mo** → Break-even at 2 customers

**Future Migration Path:**
- **50 customers ($1k MRR):** Add 2nd Hetzner server for redundancy ($70/mo total)
- **100 customers ($5k MRR):** Move to Hetzner CCX32 or DigitalOcean managed services
- **200+ customers ($10k MRR):** Migrate to Kubernetes (DigitalOcean or GCP)
- **500+ customers ($25k MRR):** Multi-region AWS/GCP for enterprise customers

---

## 🔧 Technical Considerations

### Hetzner Pros:
- Docker Compose works great (no need for K8s)
- Fast NVMe SSDs
- IPv6 included
- Snapshots for backups
- Located in US (Ashburn, Hillsboro) for low latency

### Hetzner Cons:
- No managed Kubernetes (have to self-host)
- No managed databases (PostgreSQL would be self-hosted)
- Support is email-based (no phone)
- Less "enterprise" than AWS/GCP (but you don't need that for MVP)

### Migration Risk:
- **Low:** All providers use standard Linux VMs
- **Docker containers are portable** (just export volumes, move to new host)
- **PostgreSQL dump/restore** takes <1 hour for small DBs
- **DNS change** takes 5 minutes (point A record to new IP)

---

## 📋 Final Recommendation

**Start with Hetzner CX52 ($35/mo).**

**Why:**
1. **7x cheaper** than alternatives
2. **Break-even at 2 customers** vs. 13 customers on DigitalOcean
3. **High profit margin** (98% gross margin)
4. **Easy to migrate** when you outgrow it

**When to switch:**
- Move to DigitalOcean/GCP when you need managed K8s (200+ customers)
- Move to AWS/GCP when enterprise customers require SOC2 (compliance easier on hyperscalers)

**Cost over first year:**
- **MVP (Month 1-3):** Hetzner CX52 → $35/mo × 3 = $105
- **Growth (Month 4-6):** Hetzner CCX32 → $84/mo × 3 = $252
- **Scale (Month 7-12):** DigitalOcean K8s → $300/mo × 6 = $1,800
- **Total Year 1 infrastructure:** ~$2,157

**Revenue at same milestones:**
- Month 3: $2,500 MRR
- Month 6: $6,000 MRR
- Month 12: $17,000 MRR

**Infrastructure as % of revenue:**
- Month 3: 1.4%
- Month 6: 1.4%
- Month 12: 1.8%

**That's a healthy SaaS business.** 🚀

---

## Questions for You

1. **Comfort with Hetzner?** (EU company, but US datacenters available)
2. **Managed services priority?** (Can save money by self-hosting PostgreSQL, Redis)
3. **Compliance timeline?** (If SOC2 needed in Month 1, AWS/GCP might be better despite cost)
4. **Multi-region from Day 1?** (Probably not needed for MVP, but good to consider)

Let me know and I can refine the recommendation!
