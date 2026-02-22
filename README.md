# Windows Automation Bot (Multi-App Workflow)

## Purpose
This project is an advanced **Windows GUI automation system** built using Python and PyAutoGUI.  
It demonstrates a **multi-application workflow automation**, where multiple Windows applications are controlled sequentially within a single structured process.

The project showcases real-world automation capability suitable for portfolio and professional demonstration.

---

## Features
- Automatically create a dated report folder
- Open and control Windows Notepad
- Write custom or default text
- Save the file with a timestamped filename
- Open Browsers 
- Perform automated web search
- Capture desktop screenshot
- Structured logging of workflow steps
- Execution time measurement
- Command-line interface (CLI) support

---

## Run Instructions

### 1. Clone the repository
```bash
git clone https://github.com/your-username/windows-automation-bot-multi.git
cd windows-automation-bot-multi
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
python main.py --text "Multi-app automation demo" --browser firefox
```
```bash
python main.py --text "Multi-app automation demo" --browser chrome
```
```bash
python main.py --text "Multi-app automation demo" --browser edge
```

The workflow will:
1. Create a report folder  
2. Open Notepad and write text  
3. Save the file  
4. Open Browser and perform a search  
5. Take a screenshot  
6. Generate execution logs

### 5. Check outputs
- **Saved file:** Inside `Report_<date>` folder  
- **Screenshot:** `screenshots/` folder  
- **Logs:** `logs/automation.log`

---

