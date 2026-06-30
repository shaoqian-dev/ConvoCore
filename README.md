# MaiAgent

Gen AI 自動回覆平台後端系統

[![Built with Cookiecutter Django](https://img.shields.io/badge/built%20with-Cookiecutter%20Django-ff69b4.svg?logo=cookiecutter)](https://github.com/cookiecutter/cookiecutter-django/)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)

## Settings

Moved to [settings](https://cookiecutter-django.readthedocs.io/en/latest/1-getting-started/settings.html).

## Basic Commands

### Setting Up Your Users

- To create a **normal user account**, just go to Sign Up and fill out the form. Once you submit it, you'll see a "Verify Your E-mail Address" page. Go to your console to see a simulated email verification message. Copy the link into your browser. Now the user's email should be verified and ready to go.

- To create a **superuser account**, use this command:

      uv run python manage.py createsuperuser

For convenience, you can keep your normal user logged in on Chrome and your superuser logged in on Firefox (or similar), so that you can see how the site behaves for both kinds of users.

### Type checks

Running type checks with mypy:

    uv run mypy maiagent

### Test coverage

To run the tests, check your test coverage, and generate an HTML coverage report:

    uv run coverage run -m pytest
    uv run coverage html
    uv run open htmlcov/index.html

#### Running tests with pytest

    uv run pytest

### Live reloading and Sass CSS compilation

Moved to [Live reloading and SASS compilation](https://cookiecutter-django.readthedocs.io/en/latest/2-local-development/developing-locally.html#using-webpack-or-gulp).

### Celery

This app comes with Celery.

To run a celery worker:

```bash
cd maiagent
uv run celery -A config.celery_app worker -l info
```

Please note: For Celery's import magic to work, it is important _where_ the celery commands are run. If you are in the same folder with _manage.py_, you should be right.

To run [periodic tasks](https://docs.celeryq.dev/en/stable/userguide/periodic-tasks.html), you'll need to start the celery beat scheduler service. You can start it as a standalone process:

```bash
cd maiagent
uv run celery -A config.celery_app beat
```

or you can embed the beat service inside a worker with the `-B` option (not recommended for production use):

```bash
cd maiagent
uv run celery -A config.celery_app worker -B -l info
```

### Email Server

In development, it is often nice to be able to see emails that are being sent from your application. For that reason local SMTP server [Mailpit](https://github.com/axllent/mailpit) with a web interface is available as docker container.

Container mailpit will start automatically when you will run all docker containers.
Please check [cookiecutter-django Docker documentation](https://cookiecutter-django.readthedocs.io/en/latest/2-local-development/developing-locally-docker.html) for more details how to start all containers.

With Mailpit running, to view messages that are sent by your application, open your browser and go to `http://127.0.0.1:8025`

## Deployment

The following details how to deploy this application.

### Docker

See detailed [cookiecutter-django Docker documentation](https://cookiecutter-django.readthedocs.io/en/latest/3-deployment/deployment-with-docker.html).

## 環境建置

### Conda 虛擬環境

**建立虛擬環境：**

```bash
conda create -p ./venv/maiagent python=3.12
```

**進入虛擬環境：**

```bash
conda activate ./venv/maiagent
```

**退出虛擬環境：**

```bash
conda deactivate
```

### 設置cookiecutter
```bash
pip install cookiecutter
```

**調用cookiecutter-django**
```bash
cookiecutter https://github.com/cookiecutter/cookiecutter-django
```

* project_name: MaiAgent
* project_slug: maiagent
* description: Gen AI 自動回覆平台後端系統
* author_name: Qian
* domain_name: example.com
* email: wood123487@gmail.com
* version: 0.1.0

- open_source_license              → 選 Not open source（私用專案）
- username_type                    → username
- timezone                         → Asia/Taipei
- windows                          → y（你在 Windows 開發）
- editor                           → VSCode
- use_docker                       → y
- postgresql_version               → 18
- cloud_provider                   → None
- mail_service                     → Mailgun（或其他，預設即可，反正先不會真的用到）
- rest_api                         → DRF
- use_async                        → n
- frontend_pipeline                → None（不需要前端建置工具，重點在後端）
- use_celery                       → y
- use_mailpit                      → y（開發測試 email）
- use_sentry                       → n（先不用，列入優化 Ticket）
- use_whitenoise                   → y
- use_heroku                       → n
- ci_tool                          → Github
- keep_local_envs_in_vcs           → y
- debug                            → y

### uv套件管理

**讀取 lock 檔案，把套件實際裝進環境**
```bash
uv sync
```

**新增套件到 pyproject.toml，自動更新 lock，並安裝**
```bash
uv add <套件名稱>
```

**只更新 lock 檔案（計算依賴），不裝套件**
```bash
uv lock
```

### Django建立App

**建立App目錄**
```bash
# python manage.py startapp <app 名稱> <相對路徑>
python manage.py startapp permissions maiagent/permissions

# 使用docker指令調用容器環境建立Django App
docker compose -f docker-compose.local.yml exec django python manage.py startapp permissions maiagent/permissions
```

**預設App內容如下**
  - migrations\
  - __init__.py
  - admin.py
  - apps.py
  - models.py
  - tests.py
  - views.py

**目錄調整**
```bash

# 刪除檔案
docker compose -f docker-compose.local.yml exec django rm maiagent/permissions/tests.py

# 建立測試目錄
docker compose -f docker-compose.local.yml exec django mkdir maiagent/permissions/tests

# 建立測試檔案
docker compose -f docker-compose.local.yml exec django touch maiagent/permissions/tests/__init__.py
docker compose -f docker-compose.local.yml exec django touch maiagent/permissions/tests/test_models.py
```

- 至config/settings/base.py內，將新的App加入到LOCAL_APPS內


## 專案目錄結構：
```markdown
MaiAgent\
├── .devcontainer\                                              # VS Code Dev Container 設定，讓人可以直接用容器化開發環境
|   ├── bash_history
|   ├── bashrc.override.sh
|   └── devcontainer.json
|
├── .envs\                                                      # 環境變數檔案（.local / .production），存 DATABASE_URL、密鑰等
|   ├── .local\
|   |   ├── .django
|   |   └── .postgres
|   |
|   └── .production\
|       ├── .django
|       └── .postgres
|
├── .github\                                                    # GitHub Actions CI 設定（ci.yml）跟 dependabot 自動更新套件設定
|   ├── workflows\
|   |   └── ci.yml
|   |
|   └── dependabot.yml
|
├── .ruff_cache\                                                # ruff 執行後的快取，自動產生，不用管
├── .venv\                                                      # uv 自動建立的虛擬環境
|
├── compose\
|   ├── local\                                                  # 本地開發用的 Dockerfile 跟啟動腳本
|   |   ├── django\                                             # Django 容器設定（含 celery worker、beat、flower 的啟動腳本）
|   |   |   ├── celery\
|   |   |   |   ├── beat\
|   |   |   |   |   └── start
|   |   |   |   |
|   |   |   |   ├── flower\
|   |   |   |   |   └── start
|   |   |   |   |
|   |   |   |   └── worker\
|   |   |   |       └── start
|   |   |   |
|   |   |   ├── Dockerfile
|   |   |   └── start
|   |   |
|   |   └── docs\                                               # 文件用的容器
|   |       ├── Dockerfile
|   |       └── start
|   |
|   └── production\                                             # 正式環境用的設定
|       ├── django\
|       |   ├── celery\
|       |   |   ├── beat\
|       |   |   |   └── start
|       |   |   |
|       |   |   ├── flower\
|       |   |   |   └── start
|       |   |   |
|       |   |   └── worker\
|       |   |       └── start
|       |   |
|       |   ├── Dockerfile
|       |   ├── entrypoint
|       |   └── start
|       |
|       ├── nginx\                                              # 反向代理設定
|       |   ├── default.conf
|       |   └── Dockerfile
|       |
|       ├── postgres\                                           # 含資料庫備份腳本
|       |   ├── maintenance\
|       |   |   ├── _sourced\
|       |   |   |   ├── constants.sh
|       |   |   |   ├── countdown.sh
|       |   |   |   ├── messages.sh
|       |   |   |   └── yes_no.sh
|       |   |   |
|       |   |   ├── backup
|       |   |   ├── backups
|       |   |   ├── restore
|       |   |   └── rmbackup
|       |   |
|       |   └── Dockerfile
|       |
|       └── traefik\                                            # 正式環境的 HTTPS 反向代理
|           ├── Dockerfile
|           └── traefik.yml
|
├── config\
|   ├── settings\
|   |   ├── __init__.py
|   |   ├── base.py                                             # 共用設定
|   |   ├── local.py                                            # 本地開發專用設定
|   |   ├── production.py                                       # 正式環境專用設定
|   |   └── test.py                                             # 測試環境專用設定
|   |
|   ├── __init__.py
|   ├── api_router.py                                           # DRF 的路由總表（你的 API endpoints 會註冊在這裡）
|   ├── celery_app.py                                           # Celery 初始化設定
|   ├── urls.py                                                 # Django 的總路由
|   └── wsgi.py                                                 # WSGI 進入點（部署用）
|
├── core\
|   ├── migrations\
|   |   └── __init__.py
|   |
|   ├── tests\
|   |   ├── __init__.py
|   |   └── test_models.py
|   |
|   ├── __init__.py
|   ├── admin.py
|   ├── apps.py
|   ├── models.py
|   └── views.py
|
├── docs\                                                       # Sphinx 文件系統，產生技術文件用的
|   ├── __init__.py
|   ├── conf.py
|   ├── howto.rst
|   ├── index.rst
|   ├── make.bat
|   ├── Makefile
|   └── users.rst
|
├── locale\                                                     # 多語系翻譯檔案（英文、法文、葡萄牙文）
|   ├── en_US\
|   |   └── LC_MESSAGES\
|   |       └── django.po
|   |
|   ├── fr_FR\
|   |   └── LC_MESSAGES\
|   |       └── django.po
|   |
|   ├── pt_BR\
|   |   └── LC_MESSAGES\
|   |       └── django.po
|   |
|   └── README.md
|
├── maiagent\                                                   # 這是 cookiecutter 用「project_slug」自動產生的主資料夾
|   ├── contrib\
|   |   ├── sites\                                              # Django Sites framework 的客製化
|   |   |   ├── migrations\
|   |   |   |   ├── __init__.py
|   |   |   |   ├── 0001_initial.py
|   |   |   |   ├── 0002_alter_domain_unique.py
|   |   |   |   ├── 0003_set_site_domain_and_name.py
|   |   |   |   └── 0004_alter_options_ordering_domain.py
|   |   |   |
|   |   |   └── __init__.py
|   |   |
|   |   └── __init__.py
|   |
|   ├── core\
|   |   ├── migrations\
|   |   |   └── __init__.py
|   |   |
|   |   ├── tests\
|   |   |   ├── __init__.py
|   |   |   └── test_models.py
|   |   |
|   |   ├── __init__.py
|   |   ├── admin.py
|   |   ├── apps.py
|   |   ├── models.py
|   |   └── views.py
|   |
|   ├── static\                                                 # CSS、JS、圖片等靜態檔案
|   |   ├── css\
|   |   |   └── project.css
|   |   |
|   |   ├── fonts\
|   |   |   └── .gitkeep
|   |   |
|   |   ├── images\
|   |   |   └── favicons\
|   |   |       └── favicon.ico
|   |   |
|   |   └── js\
|   |       └── project.js#
|   |
|   ├── templates\                                              # HTML 模板（allauth 登入頁、首頁、錯誤頁等）
|   |   ├── account\
|   |   |   └── base_manage_password.html
|   |   |
|   |   ├── allauth\
|   |   |   ├── elements\
|   |   |   |   ├── alert.html
|   |   |   |   ├── badge.html
|   |   |   |   ├── button.html
|   |   |   |   ├── field.html
|   |   |   |   ├── fields.html
|   |   |   |   ├── panel.html
|   |   |   |   └── table.html
|   |   |   |
|   |   |   └── layouts\
|   |   |       ├── entrance.html
|   |   |       └── manage.html
|   |   |
|   |   ├── pages\
|   |   |   ├── about.html
|   |   |   └── home.html
|   |   |
|   |   ├── users\
|   |   |   ├── user_detail.html
|   |   |   └── user_form.html
|   |   |
|   |   ├── 403_csrf.html
|   |   ├── 403.html
|   |   ├── 404.html
|   |   ├── 500.html
|   |   └── base.html
|   |
|   ├── users\                                                  # 使用者相關功能（model、API、表單、測試）
|   |   ├── api\
|   |   |   ├── __init__.py
|   |   |   ├── serializers.py
|   |   |   └── views.py
|   |   |
|   |   ├── migrations\
|   |   |   ├── __init__.py
|   |   |   └── 0001_initial.py
|   |   |
|   |   ├── tests\
|   |   |   ├── api\
|   |   |   |   ├── __init__.py
|   |   |   |   ├── test_openapi.py
|   |   |   |   ├── test_urls.py
|   |   |   |   └── test_views.py
|   |   |   |
|   |   |   ├── __init__.py
|   |   |   ├── factories.py
|   |   |   ├── test_admin.py
|   |   |   ├── test_forms.py
|   |   |   ├── test_models.py
|   |   |   ├── test_tasks.py
|   |   |   ├── test_urls.py
|   |   |   └── test_views.py
|   |   |
|   |   ├── __init__.py
|   |   ├── adapters.py
|   |   ├── admin.py
|   |   ├── apps.py
|   |   ├── context_processors.py
|   |   ├── forms.py
|   |   ├── models.py
|   |   ├── tasks.py
|   |   ├── urls.py
|   |   └── views.py
|   |
|   ├── __init__.py
|   └── conftest.py                                             # pytest 的全域共用設定（fixture 等）
|
├── tests\                                                      # 專案層級的測試（目前只有測 dotenv 合併腳本）
|   ├── __init__.py
|   └── test_merge_production_dotenvs_in_dotenv.py
|
├── venv\                                                       # 你自己建的 conda 環境放這裡
|
├── .dockerignore                                               # Docker build 時要忽略的檔案
├── .editorconfig                                               # 跨編輯器的程式碼風格統一設定
├── .gitattributes                                              # Git 的檔案屬性設定（換行符號等）
├── .gitignore                                                  # Git 忽略清單
├── .pre-commit-config.yaml                                     # pre-commit 設定，commit 前自動檢查
├── .python-version                                             # 指定 Python 版本
├── .readthedocs.yml                                            # ReadTheDocs 文件託管設定
├── docker-compose.docs.yml                                     # 文件系統用的容器編排
├── docker-compose.local.yml                                    # 本地開發用的容器編排
├── docker-compose.production.yml                               # 正式環境用的容器編排
├── justfile                                                    # 類似 Makefile，定義常用指令的捷徑
├── manage.py                                                   # Django 管理指令入口
├── merge_production_dotenvs_in_dotenv.py                       # 部署時合併多個 env 檔案的工具腳本
├── pyproject.toml                                              # 專案依賴、ruff/pytest/mypy 設定
├── README.md                                                   # 專案說明
└── uv.lock                                                     # 套件版本鎖定檔
```
