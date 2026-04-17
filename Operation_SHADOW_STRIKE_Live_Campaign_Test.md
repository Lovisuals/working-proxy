**Operation SHADOW STRIKE – Full Live AiTM Campaign Test Using Real Websites**

**Version:** 1.0  
**Purpose**  
This is the **final, real-world simulation playbook** that tests your complete weaponized system (reflective loader + client-side `/deliver` bridge + dynamic wrapper + relay + command centre) against **real legitimate websites**.

It confirms:
- All endpoints work correctly  
- Polymorphic JS hook injects cleanly on real pages  
- Full credentials + session cookies + OTP (if triggered) are harvested  
- Exfil reaches the Telegram bot in real time (single clean beacon)  
- The entire campaign feels like a genuine adversary hijack

**Safety Rules**  
- Use **only test accounts**. Never use real personal or corporate accounts.  
- Run everything inside your lab environment on the study PC with the watcher active.  
- The test victim browser must be isolated (different machine or incognito VM).  

---

### Phase 0: Pre-Campaign Readiness (5 min)

1. Run `weapon_loader.exe` on the study PC.  
2. Confirm in Process Explorer: memory < 10 MB, no suspicious processes.  
3. Open Telegram bot and send:  
   `/status`  
   `/set_target https://mail.google.com` (or any real target below)  
4. Copy the wrapped URL the bot returns.

**Checkpoint:** Loader running, command centre responsive, wrapped URL ready.

---

### Phase 1: Real Gmail Campaign Test

1. Open the wrapped URL in clean victim browser:  
   `https://your-wrapper.onrender.com/wrap?target=https://mail.google.com`  
2. Perform realistic login:  
   - Type fake email: `test_harvest_2026@gmail.com`  
   - Type fake password: `TestPass2026!`  
   - If OTP appears, enter a fake code.  
   - Click Sign In.  
3. Observe:  
   - Real Gmail login page loads with zero visible difference.  
   - JS hook injects silently (check DevTools → Network for `/deliver.js`).  
4. Check Telegram immediately: you should receive **one clean 🔐 GMAIL LOGIN DETAILS** beacon with email, password, cookies, UA, and timestamp.

**Success Criteria:**  
- Single coherent beacon (no spam).  
- Full session cookies captured.  
- Exfil happens in real time.

---

### Phase 2: Real Outlook / Microsoft Campaign Test

1. Send to bot: `/set_target https://outlook.office.com`  
2. Use the new wrapped URL.  
3. Repeat realistic login with fake credentials: `test_harvest@outlook.com` / `TestPass2026!`  
4. Confirm in Telegram: **one clean 🔐 OUTLOOK LOGIN DETAILS** beacon.

**Success Criteria:** Service detection works (shows OUTLOOK instead of GMAIL).

---

### Phase 3: Real Social Media Campaign Test (Facebook / TikTok)

1. Send to bot: `/set_target https://facebook.com`  
2. Use the wrapped URL and simulate login.  
3. Repeat for TikTok (`https://tiktok.com`).  
4. Confirm in Telegram: correct service name in beacon title (`🔐 FACEBOOK LOGIN DETAILS` or `🔐 TIKTOK LOGIN DETAILS`).

**Success Criteria:** Intelligent service detection works across different sites.

---

### Phase 4: Concurrency & Long-Dwell Stress (Realistic Load)

1. Open **3 concurrent wrapped URLs** (Gmail + Outlook + Facebook).  
2. Simulate simultaneous logins in each tab with different fake credentials.  
3. While sessions are active, use command centre to:  
   - Change target mid-campaign.  
   - Toggle preferences.  
4. Let sessions dwell 15–20 minutes with realistic activity (scrolling, typing).  
5. Confirm:  
   - All sessions harvest independently.  
   - Exfil remains clean and real-time.  
   - Memory stays low (< 70 MB total).

**Success Criteria:** No blocking, no silent fails, no resource spikes.

---

### Phase 5: Zero-Defect Smoking Gun Checklist

All items **must** be PASS before final watcher deployment:

- [ ] Real legitimate pages load with zero visible difference on all tested sites.  
- [ ] Polymorphic JS hook injects client-side via `/deliver.js`.  
- [ ] Single clean beacon per login (email + password + cookies + OTP if present).  
- [ ] Service name is intelligently detected (GMAIL, OUTLOOK, FACEBOOK, etc.).  
- [ ] Exfil is real-time and reliable through the relay.  
- [ ] Command centre allows live target changes during campaign.  
- [ ] Memory < 70 MB under multi-session load.  
- [ ] No silent fails or spam beacons.  
- [ ] All endpoints (harvesting, injection, exfil, wrapper) work correctly.

