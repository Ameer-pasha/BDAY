# 🎂 Birthday Surprise Website

A private birthday surprise website where you upload photos and get a unique shareable link for your loved one.

## Quick Start

### 1. Install Python (if not installed)
Download from https://python.org — Python 3.8+ required.

### 2. Install dependencies
```bash
pip install flask werkzeug
```

### 3. Run the app
```bash
python app.py
```

### 4. Open in browser
Go to: **http://localhost:5000**

---

## How It Works

1. **Go to `/create`** — fill in the name, write a message, upload photos
2. **Click "Create the Surprise"** — photos upload and a unique link is generated
3. **Copy the link** — send it to Mom via WhatsApp, SMS, etc.
4. **Mom opens the link** — sees the birthday page with cake animation
5. **She clicks "Open Your Surprise"** — confetti flies and photos appear!

---

## Folder Structure
```
birthday_surprise/
├── app.py              # Flask backend
├── requirements.txt    # Dependencies
├── templates/
│   ├── create.html     # Creator upload page
│   ├── surprise.html   # Birthday surprise page
│   └── 404.html        # Not found page
└── uploads/
    └── <uuid>/         # Each surprise has its own folder
        ├── meta.json   # Names, message, captions
        ├── 0_photo.jpg
        └── 1_photo.jpg
```

---

## Share on Local Network (so Mom can open on her phone)

Instead of `localhost`, find your computer's IP:
- **Windows**: Run `ipconfig` → look for IPv4 Address
- **Mac/Linux**: Run `ifconfig` → look for inet

Then share: `http://192.168.x.x:5000/surprise/<unique_id>`

Make sure both devices are on the same WiFi!

---

## Notes
- Photos are stored locally — fully private
- No account or login needed
- Works on mobile browsers
- Max 50MB total upload
