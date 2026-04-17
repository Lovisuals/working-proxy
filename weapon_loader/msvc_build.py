import os
import subprocess
import sys

VSDEVCMD = r"C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools\Common7\Tools\VsDevCmd.bat"
MSVC_PATH = r"C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools\VC\Tools\MSVC\14.44.35207\bin\Hostx64\x64"
CL = os.path.join(MSVC_PATH, "cl.exe")

def run_msvc(cmd_after_init):
    full = 'cmd /c ""' + VSDEVCMD + '" -arch=x64 -no_logo > nul 2>&1 && ' + cmd_after_init + '"'
    print(f"[*] Running MSVC command...")
    process = subprocess.run(full, shell=True, capture_output=True, text=True)
    if process.returncode != 0:
        print(f"[!] STDOUT: {process.stdout}")
        print(f"[!] STDERR: {process.stderr}")
        return False
    if process.stdout.strip():
        print(f"[+] {process.stdout.strip()}")
    return True

def run_cmd(cmd):
    print(f"[*] Running: {cmd}")
    process = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if process.returncode != 0:
        print(f"[!] Error: {process.stderr}")
        return False
    print(process.stdout)
    return True

def cleanup():
    temp_files = ["core_payload.exp", "core_payload.lib", "core_payload.obj", "loader.obj"]
    for f in temp_files:
        try:
            if os.path.exists(f):
                os.remove(f)
        except:
            pass

def main():
    print("[*] Starting MSVC Build Process...")

    cl_dll = f'"{CL}" /LD /O2 /nologo /GS- /D BUILDING_DLL core_payload.c /Fe:core_payload.dll /link winhttp.lib user32.lib kernel32.lib shell32.lib'
    if not run_msvc(cl_dll):
        print("[!] DLL build FAILED.")
        return
    print("[+] core_payload.dll built successfully.")

    if not run_cmd("python build_orch.py"):
        return

    cl_exe = f'"{CL}" /O2 /nologo /GS- /D TEST loader.c /Fe:weapon_loader.exe /link user32.lib kernel32.lib gdi32.lib psapi.lib shell32.lib'
    if not run_msvc(cl_exe):
        print("[!] EXE build FAILED.")
        return
    print("[+] weapon_loader.exe built successfully.")
    cleanup()

    print("\n[SUCCESS] Build complete. Temp artifacts cleaned.")

if __name__ == "__main__":
    main()

