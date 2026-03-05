# ⚡ Quick Start Guide - Node.js Backend

Your Node.js backend is ready to use! Here's how to run everything:

## Step 1: Install Node.js (First Time Only)

1. Download from: https://nodejs.org/ (choose LTS version)
2. Run the installer and follow the steps
3. Click "Next" repeatedly and finish
4. Restart your computer

To verify installation, open PowerShell and run:
```powershell
node --version
npm --version
```

---

## Step 2: Install Backend Dependencies

Open PowerShell and run:

```powershell
cd C:\Hackthon\backend
npm install
```

Wait for it to complete. You should see:
```
added X packages
```

---

## Step 3: Start Backend Server

In the same PowerShell window, run:

```powershell
npm start
```

You should see:
```
✅ Server running on http://localhost:8000
📚 API Base URL: http://localhost:8000/api/
```

**Keep this terminal open!**

---

## Step 4: Load Sample Data

Open a **new PowerShell window** and run:

```powershell
# Option A: Using PowerShell
Invoke-WebRequest -Uri "http://localhost:8000/api/init-sample-data"

# Option B: Using curl (if available)
curl http://localhost:8000/api/init-sample-data
```

Or simply visit in your browser:
```
http://localhost:8000/api/init-sample-data
```

You should see a JSON response like:
```json
{
  "message": "Sample data loaded successfully"
}
```

---

## Step 5: Start Frontend Server

In a **new PowerShell window**, run:

```powershell
cd C:\Hackthon
python -m http.server 8001
```

You should see:
```
Serving HTTP on [::]:8001 (http://[::]:8001/)
```

**Keep this terminal open!**

---

## Step 6: Open Your Application

Open your browser and go to:
```
http://localhost:8001/timetableclaud.html
```

✅ **Everything should work now!**

---

## 🎯 Testing

### Test Backend API Endpoints:

```powershell
# Get all departments
curl http://localhost:8000/api/departments

# Get all faculty
curl http://localhost:8000/api/faculty

# Get all subjects
curl http://localhost:8000/api/subjects

# Get all rooms
curl http://localhost:8000/api/rooms

# Get all classes
curl http://localhost:8000/api/classes

# Check server status
curl http://localhost:8000/api/health
```

### Test Frontend:

1. Go to http://localhost:8001/timetableclaud.html
2. Check the Dashboard tab
3. Click "Generate Timetable" button
4. Select some subjects and faculty
5. Click "Generate"
6. You should see a generated timetable with scores

---

## 📁 What's Running Where?

| Service | Port | URL |
|---------|------|-----|
| **Backend API** | 8000 | http://localhost:8000/api/ |
| **Frontend** | 8001 | http://localhost:8001/timetableclaud.html |
| **SQLite DB** | (file) | C:\Hackthon\backend\timetable.db |

---

## 🛑 Stopping Services

When you're done:
1. Press `CTRL + C` in each terminal
2. This stops both servers

To start again next time, just repeat Steps 3 and 5.

---

## 🚀 Deploy to Cloud (Completely Free!)

Want to run your backend without a local server? Use **Replit**:

1. Go to https://replit.com and create an account
2. Click "Create" → "New Repl"
3. Choose "Node.js"
4. Copy the files from `C:\Hackthon\backend\` into Replit
5. Click "Run"
6. Get a live URL like: `https://yourproject.yourusername.repl.co`
7. Update `API_BASE_URL` in your HTML to this URL
8. Share the link with anyone!

---

## ❓ FAQs

**Q: Can I stop the backend and frontend?**
A: Yes, press CTRL+C in any terminal. Just restart them when needed.

**Q: Will my data be saved?**
A: Yes! All data is saved in `timetable.db` file in the backend folder.

**Q: Can I share my database with someone?**
A: Yes! Share the `timetable.db` file. They just need to put it in their backend folder.

**Q: How do I add more faculty/subjects/rooms?**
A: Use the UI to add them, or edit `sampleData.js` and reload.

**Q: Can I use MySQL instead of SQLite?**
A: Yes! Ask for MySQL setup guide.

---

## 🆘 Troubleshooting

### Problem: "npm: The term 'npm' is not recognized"
**Solution:** Node.js not installed. Download from nodejs.org and restart your computer.

### Problem: "Error: EADDRINUSE: address already in use :::8000"
**Solution:** Another app is using port 8000. Try:
```powershell
netstat -ano | findstr :8000
taskkill /PID [NUMBER] /F
```

### Problem: Frontend showing "API Error"
**Solution:** 
1. Check backend is running (terminal shows "✅ Server running")
2. Verify API_BASE_URL is 'http://localhost:8000/api'
3. Check browser console for error messages (F12 → Console tab)

### Problem: "Cannot find module 'express'"
**Solution:** 
```powershell
cd C:\Hackthon\backend
npm install
```

### Problem: Database file is corrupted
**Solution:**
```powershell
# Stop backend (CTRL+C)
# Delete the database
del C:\Hackthon\backend\timetable.db

# Start backend again
npm start

# Load sample data again
Invoke-WebRequest http://localhost:8000/api/init-sample-data
```

---

## 📞 Need Help?

- Check the [backend README](./README.md)
- Review API endpoints in server.js
- Check browser console (F12 → Console tab)
- Check PowerShell console for error messages

**Happy scheduling! 🎉**
