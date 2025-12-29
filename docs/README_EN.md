# PentaMI - Professional Desktop Application 🚀

**English Version** | [日本語](./README_JA.md) | [Tiếng Việt](./README_VI.md)

---

## 📋 Overview

PentaMI is a professional desktop application developed in Python, combining a modern Pygame GUI with a high-performance FastAPI backend service.

### ✨ Key Features

- 🎮 **Modern Pygame GUI** - User-friendly graphical interface
- 🚀 **High-Performance API** - FastAPI backend with async support
- ⌨️ **Custom Hotkey Support** - Customizable keyboard shortcuts
- 🔄 **State Management** - Robust application state handling
- 📦 **Flexible Configuration** - Easy configuration management
- 🌐 **WebSocket Support** - Real-time communication
- 🪟 **Windows Startup Integration** - Auto-launch feature
- 📦 **Professional Packaging** - Single .exe distribution

---

## 🛠️ System Requirements

- **OS**: Windows 10 or later
- **RAM**: Minimum 2GB
- **Storage**: 500MB free space
- **Python**: 3.11+ (installed automatically)

---

## 📥 Installation

### Step 1: Run Setup
```bash
setup.bat
```

This script will automatically:
- ✓ Check and install Python 3.11 (if needed)
- ✓ Create Virtual Environment
- ✓ Install all dependencies

### Step 2: Run Application
```bash
run.bat
```

The application will ask if you want to auto-launch with Windows startup.

---

## 🚀 Quick Start

### Option 1: Use Main Menu (Recommended)
```bash
START_HERE.bat
```

Menu options:
- `[1]` Install + Run (fastest)
- `[2]` Install only
- `[3]` Run only
- `[4]` Package to .exe
- `[5]` Create distribution
- `[6]` Cleanup
- `[7]` View documentation

### Option 2: Direct Commands
```bash
# First time
setup.bat

# Every time you want to run
run.bat

# Create executable
package.bat
```

### Option 3: Quick Setup All-in-One
```bash
install-all.bat
```

---

## 💻 Usage

### Running the Application
1. Execute `run.bat`
2. Application will ask about Windows startup auto-launch
   - Choose `[1]` to auto-run at Windows boot
   - Choose `[2]` to run just this time

### Configuration
Edit files in the `config/` folder:
- `constants.py` - Application constants
- `settings.py` - Application settings

### Environment Variables
- `PENTAMI_BASE_DIR` - Base directory of the application
- `PENTAMI_ENV` - Execution mode (development/production)

---

## 📁 Project Structure

```
PentaMI/
├── docs/
│   ├── README_EN.md        # This file
│   ├── README_JA.md        # Japanese documentation
│   ├── README_VI.md        # Vietnamese documentation
│   └── DEPLOYMENT_GUIDE.md # Deployment guide
├── config/
│   ├── constants.py        # Constants
│   ├── settings.py         # Settings
│   └── _init_.py
├── core/
│   ├── hotkey.py           # Hotkey management
│   ├── state.py            # State management
│   ├── window.py           # Window management
│   └── _init_.py
├── handlers/
│   ├── app_handler.py      # Application handler
│   ├── event_handler.py    # Event handler
│   ├── hotkey_handler.py   # Hotkey handler
│   └── _init_.py
├── ui/
│   ├── components.py       # UI components
│   ├── renderer.py         # Rendering engine
│   ├── themes.py           # Themes
│   └── _init_.py
├── memory/
│   ├── exe.json            # Executable list
│   ├── hotkey.json         # Hotkey mappings
│   ├── URL.json            # URLs
│   └── _init_.py
├── main.py                 # Main entry point
├── server.py               # FastAPI server
├── requirements.txt        # Python dependencies
└── [Batch Scripts]
    ├── START_HERE.bat
    ├── setup.bat
    ├── run.bat
    ├── package.bat
    ├── install-all.bat
    ├── create-distribution.bat
    └── uninstall.bat
```

---

## 🔧 Development

### Adding Dependencies
```bash
# Activate virtual environment
call venv\Scripts\activate.bat

# Install package
pip install package_name

# Update requirements.txt
pip freeze > requirements.txt
```

### Creating Executable
```bash
package.bat
```

Result: `dist/PentaMI.exe` or `dist/PentaMI/`

### Creating Distribution Package
```bash
create-distribution.bat
```

Result: `distributions/PentaMI_v1.0.0_[timestamp]/`

---

## 🐛 Troubleshooting

### "Python not found"
- Run `setup.bat` to install Python 3.11
- Ensure Python is added to PATH

### "Module not found"
```bash
uninstall.bat  # Clean up
setup.bat      # Reinstall
```

### Application runs slowly
- Close unnecessary applications
- Check system resources
- Restart the application

### Port 8000 already in use
- Close other applications using port 8000
- Or modify the port in `server.py`

---

## 📦 Python Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| pygame | 2.5.3 | GUI & Graphics |
| fastapi | 0.109.0 | Web framework |
| uvicorn | 0.27.0 | ASGI server |
| pydantic | 2.5.3 | Data validation |
| requests | 2.31.0 | HTTP client |
| pyinstaller | 6.1.0 | Executable packaging |

---

## 🔄 Batch Scripts Reference

| Script | Purpose | Usage |
|--------|---------|-------|
| START_HERE.bat | Main menu | `START_HERE.bat` |
| setup.bat | Install dependencies | `setup.bat` |
| run.bat | Run application | `run.bat` |
| package.bat | Create .exe | `package.bat` |
| install-all.bat | Setup + Package | `install-all.bat` |
| create-distribution.bat | Create distribution | `create-distribution.bat` |
| uninstall.bat | Cleanup | `uninstall.bat` |

---

## 📊 Workflow

### First Time (Developer)
```
1. START_HERE.bat → [1] Install + Run
2. Develop code...
3. START_HERE.bat → [4] Package
4. START_HERE.bat → [5] Distribution
5. Share distributions/PentaMI_v1.0.0_xxx/ folder
```

### Regular Updates
```
1. Modify code
2. START_HERE.bat → [4] Package
3. START_HERE.bat → [5] Distribution
4. Share new folder
```

### For End Users
```
1. Receive distributions/PentaMI_v1.0.0_xxx/ folder
2. Run start.bat or PentaMI.exe
3. ✓ Application runs (no Python needed)
```

---

## 🤝 Contributing

We welcome contributions! Please:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

For major changes, please open an issue first to discuss.

---

## 📝 License

This project is licensed under the MIT License - see [LICENSE.txt](../LICENSE.txt) for details.

---

## 📞 Support

- 📧 Email: [support email]
- 🐛 Issues: [GitHub Issues](../../issues)
- 💬 Discussions: [GitHub Discussions](../../discussions)

---

## 👥 Authors

**Development Team**
- Lead Developer: [Name]
- Contributors: [Names]

---

## 🎯 Roadmap

- [ ] v1.1 - Performance optimization
- [ ] v1.2 - Additional themes
- [ ] v2.0 - Web interface
- [ ] v2.1 - Mobile companion app

---

## 📚 Additional Resources

- [Deployment Guide](./DEPLOYMENT_GUIDE.md) - Detailed deployment instructions
- [Quick Start Guide](./QUICKSTART.md) - Quick reference
- [Project Info](./INFO.md) - Project information
- [Contributing Guide](../CONTRIBUTING.md) - How to contribute

---

**Version**: 1.0.0  
**Updated**: 2025-12-30  
**Status**: ✅ Production Ready

---

**⭐ If you find this project helpful, please give it a star!**
