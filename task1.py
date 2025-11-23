import subprocess
import sys
import urllib.request
import re

def get_local_cuda_version():
    try:
        output = subprocess.check_output(["nvidia-smi"], encoding = "utf-8")
    except Exception:
        return None

    match = re.search(r"CUDA Version:\s+(\d+\.\d+)", output)
    return match.group(1) if match else None

def get_latest_cuda_version():
    url = "https://developer.nvidia.com/cuda-toolkit"
    try:
        html = urllib.request.urlopen(url).read().decode("utf-8")
    except Exception:
        return None
    
    versions = re.findall(r"CUDA Toolkit (\d+\.\d+)", html)
    if not versions:
        return None
    
    versions = sorted(versions, key=lambda v: tuple(map(int, v.split("."))))
    return versions[-1]

def main():
    local = get_local_cuda_version()
    latest = get_latest_cuda_version()

    if not local or not latest:
        print("Unable to determine CUDA version. ")
        sys.exit(1)
    
    if tuple(map(int, local.split("."))) >= tuple(map(int, latest.split("."))):
        print("uptodate")
    else:
        print("outdated")

if __name__ == "__main__":
    main()

