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
