# Python-Selenium-pytest-bdd-project

#structure

indee_playback_test/
│
├── .venv/
│
├── features/
│   └── video_playback.feature
│
├── pages/
│   ├── __init__.py
│   ├── base_page.py
│   ├── login_page.py
│   ├── project_page.py
│   └── video_player_page.py
│
├── screenshot/
│
├── tests/
│   └── test_video_playback.py
│
├── __init__.py
├── conftest.py
├── pytest.ini
├── report.html
└── requirements.txt


1.Install dependencies:
  pip install -r requirements.txt

2.How to Run Tests:
  pytest -v
