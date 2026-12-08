# BMGIA App Security & Verification Module

**প্রতিষ্ঠান:** বাগাডাঙ্গা মধুরকুল জি আই একাডেমি (BMGIA)  
**ভার্সন:** 1.0 (GitHub-Ready Final Release)

এই রিপোজিটরিতে স্কুল অ্যাপের প্রতিটি **PDF ডকুমেন্ট** এবং **আর্থিক লেনদেনের SMS**-এর জন্য ডুয়েল ভেরিফিকেশন ও অ্যাডমিন-এক্সক্লুসিভ সিকিউরিটি সিস্টেমের সমস্ত ফাইল, টেমপ্লেট ও কোড যুক্ত আছে।

---

## মূল সুরক্ষা বৈশিষ্ট্য (Key Security Features)
1. **Blank Signature + Physical Wet Stamp:** কোনো ডিজিটাল সই বা সিল অ্যাপে সংরক্ষিত থাকবে না; প্রতিটি PDF-এ ৪৫ মিমি ফাঁকা বক্স থাকবে।
2. **Secret School Authorization Code:** ফরম্যাট `BMGIA-YYMM-TYPE-XXXX` (HMAC-SHA256 ভিত্তিক)।
3. **PDF ও আর্থিক SMS ম্যাচিং:** প্রতিটি আর্থিক লেনদেনে PDF রসিদ ও SMS-এ হুবহু একই `Auth Code` যাবে।
4. **Master Audit Log:** প্রতিটি জেনারেট হওয়া কোড স্থানীয় অডিট লগে (`audit_log.json`) সংরক্ষিত থাকবে (GitHub-এ পুশ হবে না)।

---

## ফোল্ডার কাঠামো (Repository Structure)

```text
BMGIA-App-Security-Final/
├── README.md                                  # প্রজেক্ট ডকুমেন্টেশন
├── .gitignore                                 # গোপন ফাইল ও লগ GitHub থেকে আড়াল রাখার নিয়ম
├── .env.example                               # সিক্রেট কী সেটআপের উদাহরণ
├── docs/
│   ├── 01_Security_Policy_and_Admin_Controls.md
│   ├── 02_Agent_Instructions_and_Protocol.md
│   └── 03_Chief_Agent_CrossCheck_Report.md
├── templates/
│   ├── pdf_footer_and_stamp.html              # ৪৫ মিমি ওয়েট স্ট্যাম্প ও Auth Code ফুটার
│   └── sms_templates.json                     # আর্থিক লেনদেনের SMS টেমপ্লেট
└── src/
    └── auth_code_generator.py                 # Auth Code জেনারেটর ও ভেরিফিকেশন মডিউল
```

---

## GitHub-এ আপলোড ও ব্যবহারের নিয়ম (Quick Start)

1. এই ZIP ফাইলটি আনজিপ (Extract) করুন।
2. `.env.example` ফাইলটি কপি করে `.env` নামে সেভ করুন এবং নিজের গোপন কী (`BMGIA_ADMIN_SECRET_KEY`) বসান।
   > **সতর্কতা:** `.env` এবং `audit_log.json` কখনোই পাবলিক GitHub-এ আপলোড করবেন না (`.gitignore`-এ এগুলো আগে থেকেই ব্লক করা আছে)।
3. GitHub-এ পুশ করতে টার্মিনালে চালান:
   ```bash
   git init
   git add .
   git commit -m "Initial commit: BMGIA App Security & Verification Module v1.0"
   git branch -M main
   git remote add origin <your-github-repo-url>
   git push -u origin main
   ```
