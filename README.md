# Windows Automation Bot (Single-App)

## Purpose
This project is a **Windows GUI automation bot** built using Python and PyAutoGUI.  
It automates **Notepad** by opening it, typing text, saving the file, and taking a screenshot.  
This project demonstrates **basic automation skills** and a structured workflow.

---

## Features
- Open Windows Notepad automatically
- Type custom or default text
- Save the file with a timestamped name
- Take a screenshot of the desktop
- Structured logging of execution steps
- Execution timer to measure performance
- Command-line interface (CLI) support for custom text

---

## Run Instructions

### 1. Clone the repository
```bash
git clone https://github.com/BipronathSaha12/windows-automation-bot-pro.git
cd windows-automation-bot-pro
```

### 2. Create virtual environment (optional)
```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the automation
```bash
python main.py --text "Hello! This is a single-app automation demo."
```

The bot will:
1. Open Notepad  
2. Type the given text  
3. Save the file automatically  
4. Take a screenshot

### 5. Check outputs
- **Saved file:** Inside `Report_<date>` folder (created automatically)  
- **Screenshot:** `screenshots/` folder  
- **Logs:** `logs/automation.log`

---

## Screenshots
**Notepad automation:**  
![Notepad Automation](screenshots/screenshot_example.png)

**Execution log:**  
![Execution Log](screenshots/log_example.png)

