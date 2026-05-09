import sys
import json
import requests
from dotenv import dotenv_values

config = dotenv_values(r".env")
print(config.get("github_token"))
#sys.exit(0)
import subprocess

subprocess.run("ls", shell=True)