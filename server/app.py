from fastapi import FastAPI
from server.bootstrap import init_app
from utils.env_loader import load_dotenv_file

import utils.transport
import utils.session
load_dotenv_file()

app = FastAPI(title="DevAll Workflow Server", version="1.0.0")
init_app(app)
