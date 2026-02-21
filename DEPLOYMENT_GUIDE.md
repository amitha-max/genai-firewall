# 🚀 DEPLOYMENT GUIDE

## **OPTION 1: Deploy to Render.com (FREE)** ⭐ RECOMMENDED

### **Step 1: Create GitHub Repository**

1. Go to https://github.com
2. Click "New Repository"
3. Name it: `genai-firewall`
4. Click "Create Repository"

### **Step 2: Push Your Code to GitHub**

```bash
cd C:\Users\amith\OneDrive\Desktop\kpr\genai_firewall

git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/genai-firewall.git
git push -u origin main
```

### **Step 3: Deploy on Render**

1. Go to https://render.com
2. Sign up (free account)
3. Click "New +" → "Web Service"
4. Connect your GitHub repository
5. Configure:
   - **Name:** genai-firewall
   - **Environment:** Python 3
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `python src/dashboard_app.py`
6. Click "Create Web Service"

### **Step 4: Access Your Deployed App**

Render will give you a URL like:
```
https://genai-firewall.onrender.com
```

**Login:** admin / admin123

---

## **OPTION 2: Deploy to Heroku (FREE)**

### **Step 1: Install Heroku CLI**

Download from: https://devcenter.heroku.com/articles/heroku-cli

### **Step 2: Login to Heroku**

```bash
heroku login
```

### **Step 3: Create Heroku App**

```bash
cd C:\Users\amith\OneDrive\Desktop\kpr\genai_firewall
heroku create genai-firewall
```

### **Step 4: Deploy**

```bash
git init
git add .
git commit -m "Deploy to Heroku"
git push heroku main
```

### **Step 5: Open Your App**

```bash
heroku open
```

---

## **OPTION 3: Deploy to PythonAnywhere (FREE)**

### **Step 1: Sign Up**

Go to https://www.pythonanywhere.com and create free account

### **Step 2: Upload Your Code**

1. Click "Files"
2. Upload your `genai_firewall` folder
3. Or use Git:
   ```bash
   git clone https://github.com/YOUR_USERNAME/genai-firewall.git
   ```

### **Step 3: Create Web App**

1. Click "Web" tab
2. Click "Add a new web app"
3. Choose "Flask"
4. Set path to: `/home/YOUR_USERNAME/genai_firewall/src/dashboard_app.py`

### **Step 4: Install Dependencies**

Open Bash console:
```bash
cd genai_firewall
pip install -r requirements.txt
```

### **Step 5: Reload Web App**

Click "Reload" button

Your app will be at:
```
https://YOUR_USERNAME.pythonanywhere.com
```

---

## **OPTION 4: Deploy to Railway (FREE)**

### **Step 1: Sign Up**

Go to https://railway.app

### **Step 2: New Project**

1. Click "New Project"
2. Choose "Deploy from GitHub repo"
3. Select your repository

### **Step 3: Configure**

Railway auto-detects Python and deploys!

---

## **OPTION 5: Local Network Deployment**

### **For Hackathon Demo (Show on Projector)**

```bash
# Run on your laptop
python src\dashboard_app.py

# Access from any device on same WiFi
http://YOUR_LAPTOP_IP:5000
```

**Find your IP:**
```bash
# Windows
ipconfig

# Look for IPv4 Address (e.g., 192.168.1.100)
```

**Others can access:**
```
http://192.168.1.100:5000
```

---

## **OPTION 6: Docker Deployment**

### **Step 1: Create Dockerfile**

Already created! (See Dockerfile in project)

### **Step 2: Build Image**

```bash
docker build -t genai-firewall .
```

### **Step 3: Run Container**

```bash
docker run -p 5000:5000 genai-firewall
```

---

## **🎯 RECOMMENDED FOR HACKATHON:**

### **Option A: Local Demo (Easiest)**

Just run on your laptop:
```bash
python src\dashboard_app.py
```

Show on projector: `http://localhost:5000`

### **Option B: Deploy to Render (Most Professional)**

1. Push to GitHub
2. Deploy on Render
3. Share live URL with judges

---

## **📝 DEPLOYMENT CHECKLIST:**

- [ ] Code pushed to GitHub
- [ ] requirements.txt exists
- [ ] Procfile created
- [ ] Environment variables set (if needed)
- [ ] App deployed and accessible
- [ ] Login works (admin/admin123)
- [ ] All pages load correctly

---

## **🔧 TROUBLESHOOTING:**

### **Issue: App crashes on deployment**
**Fix:** Check logs, ensure all dependencies in requirements.txt

### **Issue: Static files not loading**
**Fix:** Ensure `static_folder='../dashboard'` in Flask app

### **Issue: Database errors**
**Fix:** Use file-based storage (already implemented)

---

## **🎬 FOR HACKATHON PRESENTATION:**

### **Best Approach:**

1. **Run locally** on your laptop
2. **Connect to projector**
3. **Show live demo** at http://localhost:5000
4. **Mention:** "This can be deployed to cloud platforms like Render, Heroku, or AWS"

### **Backup Plan:**

1. **Deploy to Render** before hackathon
2. **Have live URL** ready
3. **Show both:** Local + Deployed version

---

## **🚀 QUICK DEPLOY (5 MINUTES):**

```bash
# 1. Push to GitHub
git init
git add .
git commit -m "Deploy"
git remote add origin YOUR_GITHUB_URL
git push -u origin main

# 2. Go to render.com
# 3. Connect GitHub repo
# 4. Click Deploy
# 5. Done!
```

---

**Choose the option that works best for you!** 🎯

**For hackathon: Local demo is perfectly fine!** ✅
