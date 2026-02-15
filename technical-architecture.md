# Technical Architecture - Hosted OpenClaw Service

## System Overview

**Goal:** Multi-tenant SaaS platform that provisions isolated OpenClaw instances for customers with zero manual intervention.

**Core Components:**
1. **Customer Portal** (web app)
2. **Provisioning Engine** (Docker orchestration)
3. **OpenClaw Instances** (containerized, isolated)
4. **Billing & Usage Tracking**
5. **Monitoring & Support Dashboard**

---

## Architecture Diagram (Conceptual)

```
┌─────────────────────────────────────────────────────────┐
│                    Customer Portal                       │
│   (Next.js + Auth0 + Stripe + Admin Dashboard)          │
└────────────────────┬────────────────────────────────────┘
                     │
                     │ API calls
                     ▼
┌─────────────────────────────────────────────────────────┐
│              Provisioning Engine (Node.js)               │
│  - Creates Docker containers per customer                │
│  - Manages lifecycle (start/stop/restart/delete)         │
│  - Handles upgrades & migrations                         │
└────────────────────┬────────────────────────────────────┘
                     │
                     │ Orchestrates
                     ▼
┌─────────────────────────────────────────────────────────┐
│         Docker Host (or Kubernetes cluster)              │
│                                                          │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  │
│  │ Customer A   │  │ Customer B   │  │ Customer C   │  │
│  │ OpenClaw     │  │ OpenClaw     │  │ OpenClaw     │  │
│  │ Container    │  │ Container    │  │ Container    │  │
│  └──────────────┘  └──────────────┘  └──────────────┘  │
│                                                          │
└─────────────────────────────────────────────────────────┘
                     │
                     │ Logs, metrics
                     ▼
┌─────────────────────────────────────────────────────────┐
│       Monitoring & Logging (Prometheus + Grafana)        │
└─────────────────────────────────────────────────────────┘
```

---

## Component Details

### 1. **Customer Portal (Frontend + API)**

**Tech Stack:**
- **Framework:** Next.js 15 (React, TypeScript)
- **Auth:** Clerk or Auth0 (SSO support for Enterprise)
- **Payments:** Stripe (subscriptions, metered billing)
- **Hosting:** Vercel or Railway

**Features:**
- User signup/login
- Plan selection (Personal/Pro/Enterprise)
- Instance provisioning UI ("Deploy in 60 seconds")
- Configuration dashboard
  - API keys (Telegram, Anthropic, etc.)
  - Skill marketplace
  - Usage metrics
- Billing & invoices
- Support ticket system

**API Endpoints:**
- `POST /api/instances` - Create new OpenClaw instance
- `GET /api/instances/:id` - Get instance status
- `POST /api/instances/:id/restart` - Restart instance
- `DELETE /api/instances/:id` - Delete instance
- `GET /api/usage/:id` - Get usage stats

---

### 2. **Provisioning Engine (Backend)**

**Tech Stack:**
- **Runtime:** Node.js or Go
- **Container Orchestration:** Docker Compose (MVP) → Kubernetes (scale)
- **Database:** PostgreSQL (customer data, metadata)
- **Queue:** BullMQ or RabbitMQ (async jobs)

**Responsibilities:**
1. **Spin up containers** when user subscribes
2. **Inject environment variables** (API keys, configs)
3. **Mount volumes** for persistent data (memory files, session state)
4. **Monitor container health** (restart on crash)
5. **Handle upgrades** (pull latest OpenClaw, migrate data)
6. **Teardown** on cancellation (with grace period)

**Container Template:**
```yaml
version: '3.8'
services:
  openclaw-{customer_id}:
    image: openclaw/openclaw:latest
    environment:
      - ANTHROPIC_API_KEY={customer_key}
      - TELEGRAM_BOT_TOKEN={customer_bot}
      - OPENCLAW_PROFILE={customer_id}
    volumes:
      - /data/{customer_id}:/root/.openclaw
    ports:
      - {dynamic_port}:8080
    restart: unless-stopped
    labels:
      - customer_id={customer_id}
      - tier=personal|pro|enterprise
```

**Scaling Strategy:**
- **MVP:** Single Docker host (up to 50 customers)
- **Growth:** Multiple Docker hosts with load balancer
- **Scale:** Kubernetes cluster (1000+ customers)

---

### 3. **OpenClaw Instances (Containerized)**

**Isolation:**
- Each customer gets **dedicated container**
- **Resource limits** based on tier (CPU, RAM from pricing)
- **Network isolation** (containers can't talk to each other)

**Persistence:**
- **Volume mounts** for:
  - `~/.openclaw` (state, config)
  - `memory/` (user's memory files, logs)
- **Daily backups** to S3/Backblaze B2

**Updates:**
- **Automatic** (pull latest OpenClaw image weekly)
- **Manual override** for Enterprise (controlled rollout)

**Skills:**
- Pre-installed skill library (top 20)
- Skill marketplace (install via web UI)

---

### 4. **Billing & Usage Tracking**

**Stripe Integration:**
- **Subscriptions** (monthly recurring)
- **Metered billing** (optional for API calls, messages)
- **Webhooks** for subscription events (new, canceled, failed payment)

**Usage Tracking:**
- **API calls** to LLM providers (Anthropic, OpenAI)
- **Message count** (if using message-based pricing)
- **Storage** (disk usage per customer)

**Database Schema:**
```sql
CREATE TABLE customers (
  id UUID PRIMARY KEY,
  email VARCHAR(255),
  stripe_customer_id VARCHAR(255),
  plan VARCHAR(50), -- personal, pro, enterprise
  created_at TIMESTAMP,
  status VARCHAR(50) -- active, canceled, suspended
);

CREATE TABLE instances (
  id UUID PRIMARY KEY,
  customer_id UUID REFERENCES customers(id),
  container_id VARCHAR(255),
  tier VARCHAR(50),
  api_calls_month INT,
  storage_gb FLOAT,
  last_active TIMESTAMP
);

CREATE TABLE usage_logs (
  id UUID PRIMARY KEY,
  customer_id UUID REFERENCES customers(id),
  event_type VARCHAR(100), -- api_call, message, skill_install
  timestamp TIMESTAMP,
  metadata JSONB
);
```

---

### 5. **Monitoring & Support Dashboard**

**Monitoring:**
- **Prometheus** for metrics (CPU, RAM, uptime)
- **Grafana** for dashboards
- **Alerts** (Slack, PagerDuty for downtime)

**Support Dashboard:**
- View customer instances (logs, status)
- SSH into containers for debugging
- Trigger manual restarts, migrations
- Review usage patterns

**Metrics to Track:**
- Uptime per customer
- API call volume (cost tracking)
- Container crash rate
- Support ticket volume

---

## MVP Implementation Plan (2 Weeks)

### Week 1: Foundation
**Day 1-2: Customer Portal**
- [ ] Next.js scaffold
- [ ] Auth (Clerk)
- [ ] Stripe subscription flow
- [ ] Deploy to Vercel

**Day 3-4: Provisioning Engine**
- [ ] Node.js API server
- [ ] Docker Compose templates
- [ ] Endpoint: `POST /api/instances` (creates container)
- [ ] Database (PostgreSQL on Railway or Supabase)

**Day 5-7: OpenClaw Container**
- [ ] Dockerfile for OpenClaw
- [ ] Environment variable injection
- [ ] Volume mounts for persistence
- [ ] Test: Spin up 5 test instances

### Week 2: Polish & Launch
**Day 8-10: Admin Dashboard**
- [ ] View all instances
- [ ] Restart/delete controls
- [ ] Usage metrics display

**Day 11-12: Testing**
- [ ] End-to-end user flow (signup → deploy → use)
- [ ] Load test (10 concurrent instances)
- [ ] Backup/restore test

**Day 13-14: Launch Prep**
- [ ] Landing page live
- [ ] Stripe products configured
- [ ] First 10 beta testers invited
- [ ] Product Hunt submission draft

---

## Infrastructure Costs (Estimate)

**MVP (0-50 customers):**
- **Hosting:** Hetzner dedicated server ($50/mo, 32GB RAM, 8 cores)
- **Database:** Supabase free tier or Railway ($5/mo)
- **Monitoring:** Grafana Cloud free tier
- **CDN/Portal:** Vercel free tier
- **Total:** ~$60/mo

**At Scale (500 customers):**
- **Kubernetes cluster:** $300-500/mo (managed GKE or DigitalOcean)
- **Database:** $100/mo (dedicated PostgreSQL)
- **Object storage:** $20/mo (S3 for backups)
- **Monitoring:** $50/mo
- **Total:** ~$500/mo

**Margins:**
- Revenue at 500 customers (avg $50/mo): **$25,000/mo**
- Infrastructure cost: **$500/mo**
- **Gross margin: 98%** (excluding LLM API costs)

---

## Security & Compliance

**Data Isolation:**
- Containers use separate volumes (no cross-customer access)
- Firewall rules (only necessary ports exposed)

**Encryption:**
- TLS for all customer connections
- Encrypted volumes (LUKS or cloud provider encryption)

**SOC2 Compliance (Enterprise tier):**
- Audit logs (all actions logged)
- Access controls (RBAC)
- Penetration testing (annual)
- Third-party audit ($15-30k/year)

**Backups:**
- Daily snapshots to S3
- 30-day retention
- Point-in-time restore

---

## Scalability Plan

**Phase 1 (0-100 customers):** Single Docker host
**Phase 2 (100-500 customers):** Multi-host with HAProxy
**Phase 3 (500+ customers):** Kubernetes cluster with auto-scaling

**Bottlenecks to Watch:**
- **CPU/RAM per instance** (OpenClaw is lightweight, ~500MB RAM)
- **Disk I/O** (memory files, logs)
- **Network** (LLM API calls)

---

## Next Steps

**Immediate (This Weekend):**
1. Spin up Hetzner server ($50/mo)
2. Deploy test OpenClaw container
3. Build provisioning script (Docker Compose)
4. Create PostgreSQL schema

**Week 1:**
1. Build customer portal (Next.js)
2. Stripe integration
3. API endpoints (create/delete instance)

**Week 2:**
1. Admin dashboard
2. Beta user onboarding
3. Launch!

---

## Questions for You

1. **Preferred cloud provider?** (Hetzner, DigitalOcean, AWS, GCP)
2. **Do we need Kubernetes from Day 1?** (Probably not, Docker Compose is fine for MVP)
3. **White-label priority?** (Could add complexity, better as post-MVP feature)
4. **Who handles support?** (You, or hire VA after 50 customers?)
