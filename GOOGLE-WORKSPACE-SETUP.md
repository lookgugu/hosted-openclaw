# Google Workspace Setup - hosted-claw.com

**Cost:** $6/user/month (Business Starter)  
**What you get:** hello@hosted-claw.com, sales@hosted-claw.com

---

## 📋 Setup Steps (15 minutes)

### 1. Sign Up for Google Workspace

**Go to:** https://workspace.google.com/

1. Click **Get Started**
2. **Business name:** Hosted Claw (or your legal entity name)
3. **Just you, or you and others?** Choose based on need
   - "Just me" = 1 user ($6/mo)
   - "2-9 people" = if you'll hire soon
4. **Country/Region:** United States
5. **Email:** Use your personal Gmail for now
6. **Domain:** I already have one I can use
   - Enter: `hosted-claw.com`

---

### 2. Verify Domain Ownership

Google will ask you to prove you own hosted-claw.com:

**Method: DNS TXT Record** (easiest)

1. Google gives you a code like: `google-site-verification=ABC123XYZ...`
2. Go to your domain registrar (where you bought hosted-claw.com)
3. Add DNS record:
   ```
   Type: TXT
   Name: @ (or leave blank)
   Value: google-site-verification=ABC123XYZ...
   TTL: 3600 (or Auto)
   ```
4. Click **Verify** in Google Workspace
5. Wait 5-30 minutes for DNS to propagate

---

### 3. Set Up MX Records (Email Routing)

After verification, Google will give you MX records to add:

**Add these 5 MX records at your domain registrar:**

```
Priority 1:  ASPMX.L.GOOGLE.COM
Priority 5:  ALT1.ASPMX.L.GOOGLE.COM
Priority 5:  ALT2.ASPMX.L.GOOGLE.COM
Priority 10: ALT3.ASPMX.L.GOOGLE.COM
Priority 10: ALT4.ASPMX.L.GOOGLE.COM
```

**Format in registrar:**
```
Type: MX
Name: @ (or leave blank for root domain)
Priority: [see above]
Value: [hostname from above]
TTL: 3600
```

**Propagation:** 1-24 hours (usually ~1 hour)

---

### 4. Create Email Accounts

Once MX records propagate:

1. **Primary account:** hello@hosted-claw.com
   - Use for customer support, general inquiries
   - Forward to your personal email if you want

2. **Sales account:** sales@hosted-claw.com
   - Use for enterprise inquiries
   - Can be an alias (hello@ receives it too)

**To create accounts:**
1. Go to admin.google.com
2. Users → Add new user
3. Email: hello@hosted-claw.com
4. Password: [create strong password]

**To create alias:**
1. Go to user → hello@hosted-claw.com
2. User information → Email aliases
3. Add: sales@hosted-claw.com

---

### 5. Update Landing Page

**Replace in index.html:**

```html
<!-- Old -->
<a href="mailto:hello@hosted-claw.com">Contact</a>
<a href="mailto:sales@hosted-claw.com">Contact Sales</a>

<!-- Already correct! ✅ -->
```

---

## 💰 Cost Breakdown

| Plan | Price | Users | Storage | Features |
|------|-------|-------|---------|----------|
| **Business Starter** | $6/user/mo | Up to 300 | 30GB/user | Email, Calendar, Drive |
| Business Standard | $12/user/mo | Up to 300 | 2TB/user | + Meet recording |
| Business Plus | $18/user/mo | Up to 300 | 5TB/user | + eDiscovery |

**Recommendation:** Start with Business Starter ($6/mo for 1 user)

---

## 🎯 Alternative: Cloudflare Email Routing (Free!)

If you want to save $6/mo initially:

**Cloudflare Email Routing** (completely free):
- Forward unlimited emails
- hello@hosted-claw.com → your Gmail
- sales@hosted-claw.com → your Gmail
- **Downside:** Can't SEND from @hosted-claw.com (only receive)

**Setup:**
1. Transfer DNS to Cloudflare (free)
2. Enable Email Routing
3. Add forwarding rules

**Good for MVP, upgrade to Google Workspace when you have revenue.**

---

## ✅ Recommendation

**For Launch (MVP):**
- Use **Cloudflare Email Routing** (free)
- Saves $72/year
- Forward everything to your Gmail
- Reply from Gmail (people won't see hosted-claw.com sender)

**After First Paying Customer:**
- Upgrade to **Google Workspace** ($6/mo)
- Professional email from @hosted-claw.com
- Better for enterprise sales

---

## 🚀 What I Can Do

**If you choose Google Workspace:**
- I can't create the account (requires payment info)
- I CAN generate the exact DNS records you need
- I CAN update the landing page (already done ✅)

**If you choose Cloudflare:**
- I can walk you through the setup
- I can configure the forwarding rules
- You just need to transfer DNS to Cloudflare

**Which do you prefer?** Google Workspace ($6/mo) or Cloudflare Free?
