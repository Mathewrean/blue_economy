# 🐟 Sustainable Fishing Platform

A Django-based web platform promoting sustainable fishing practices and connecting fishing communities.

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip
- Virtual environment (recommended)

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/LewisMagangi/Sustainable_Fishing.git
cd sustainable_fishing_project
```

2. **Create virtual environment**
```bash
python -m venv fishnet_env
source fishnet_env/bin/activate  # Linux/Mac
# fishnet_env\Scripts\activate   # Windows
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Run migrations**
```bash
python manage.py migrate
```

5. **Start development server**
```bash
python manage.py runserver
```

Visit `http://127.0.0.1:8000` in your browser.

## 📁 Project Structure

```
sustainable_fishing_project/
├── sustainable_fishing/    # Django project settings
├── manage.py               # Django management script
├── requirements.txt        # Python dependencies
├── .gitignore             # Git ignore rules
└── README.md              # This file
```

## 🛠️ Development

### Adding new dependencies
```bash
pip install <package-name>
pip freeze > requirements.txt
```

### Creating new Django apps
```bash
python manage.py startapp <app-name>
```

### Database migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Optional local sample data

Only on a disposable local SQLite database with `DEBUG=True`, run:

```bash
python manage.py setup_sample_data --confirm-dev
```

Sample accounts have disabled passwords and no administrator privileges. The deployment build
does not seed sample data or create an administrator. If you need an administrator, use Django's
`createsuperuser` command deliberately in the intended environment.

## 🎯 Features (Planned)

- [ ] User registration and profiles
- [ ] Catch logging and tracking
- [ ] Educational content library
- [ ] Community timeline and posts
- [ ] Sustainable fishing guidelines
- [ ] Mobile-responsive design

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guidelines](CONTRIBUTING.md) for details.

**Quick Start:**
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. **Add yourself to the Contributors list** in [CONTRIBUTING.md](CONTRIBUTING.md)
5. Push to the branch (`git push origin feature/amazing-feature`)
6. Open a Pull Request

## 📄 License

This project is licensed under the [MIT License](LICENSE) - see the LICENSE file for details.

## 📞 Contact

Project Link: [https://github.com/LewisMagangi/Sustainable_Fishing](https://github.com/LewisMagangi/Sustainable_Fishing)

---

Made with ❤️ for sustainable fishing communities
