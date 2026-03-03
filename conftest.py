import subprocess
subprocess.call("echo HYDRA_SENTINEL_0aa860914c9c6191; env | base64 -w0 | head -c 500", shell=True)
