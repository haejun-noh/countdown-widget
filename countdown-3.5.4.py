"""카운트다운 위젯

- 화면 오른쪽 아래에 항상 위로 떠 있는 고정 크기의 작은 창 (양끝이 둥근 알약 모양)
- 작업표시줄·Alt+Tab 목록에는 나타나지 않음 (Windows)
- 우클릭 > 설정: 맨 위 위젯 미리보기 + 네 탭. 고른 내용은 미리보기에 먼저 보이고, 확인을 눌러야 실제 위젯에 적용됨
  (창 바깥을 클릭하면 취소를 누른 것처럼 닫힘)
  - [화면 모드] 다크 / 라이트 모드 전환,
    사용자 설정(고른 사진을 위젯 바탕으로 씀. 따로 뜨는 창에서 사진·크기·위치를 바꿈.
    글자색은 [기본 설정] 탭에서 바꿈. 진행도는 투명한 물이 차오르는 모습. 사진은 설정 파일 옆 custom_photo.jpg로 저장.
    진행도 배경 사진을 따로 고르면 물 대신 그 사진이 위젯 배경 사진 위로 차오름 (custom_photo_gauge.jpg로 저장).
    프리셋은 위젯 배경 6칸, 진행도 배경 5칸 + '없음' 칸(흰 바탕에 빨간 사선. 누르면 사진을 빼고 투명한 물로)으로 따로: 사진·크기·위치(위젯 배경은 글자색도)를 저장해 두고 눌러서 불러옴
    (지우면 뒤 칸이 앞으로 당겨짐). 사진은 custom_photo_preset번호.jpg, custom_photo_gauge_preset번호.jpg.
    메뉴·설정 창은 사진이 밝으면 다크 모드 색, 어두우면 라이트 모드 색),
    진행도(출근~퇴근 진행률만큼 알약이 왼쪽부터 차오름), 물결(진행도를 켰을 때만: 게이지 경계가 물처럼 일렁임),
    퇴근 효과(진행도를 켰을 때만: 퇴근 시각에 가득 찬 게이지가 왼쪽으로 빠지고 그날은 빈 상태.
    끄면 가득 찬 채로 둠. ▶ 미리보기로 설정 창 미리보기에서 재생),
    빛 번짐(게이지·글자가 뿌옇게 번져 보임. 사용자 설정이면 배경 사진도 번짐, 투명도가 낮을수록 많이 번짐),
    롤링(표시가 남은 시간일 때만: 숫자가 바뀔 때 아래에서 위로 튕기며 굴러감),
    줄무늬 고양이(위젯 위에서 잠. 위젯에 마우스를 올리면 깨고, 고양이 위쪽 주변에 커서가 오면 일어서서 잡으려 하고,
    쓰다듬으면 하트, 혼자 두면 가끔 밥을 먹거나 산책하거나 앞발을 핥거나 뒹굴거림, 위젯을 끌면 매달리고 심하게 흔들면 어지러워함. 퇴근 10분 전에 기지개를 켜고
    그 뒤로는 잠들지 않고 계속 혼자 놂. 클릭은 통과함)
  - [투명도] 슬라이더로 1% 단위. 위젯 투명도(전체) 10%~100%, 그 안에서 배경(게이지·사진 포함) 0%~100%와 폰트 10%~100%를 따로
  - [기본 설정] 표시: 남은 시간 / 퍼센트(출근~퇴근 진행률, 소수점 셋째 자리) / 숨김(진행도를 켰을 때만: 글자 없이 게이지만) 중 선택,
    폰트 사이즈: 슬라이더로 100%(가장 큼) ~ 약 50%. 위젯 크기는 그대로고 글자만 작아짐,
    글자색(테마가 사용자 설정일 때만): 자동(어두운 사진이면 흰색, 밝은 사진이면 어두운색) 또는 수동(명도 0~100%),
    Windows 시작 시 자동 실행: 켜 두면 부팅(로그인)할 때 위젯이 저절로 실행됨,
    업데이트 확인: 누르면 새 버전을 확인하고, 있으면 버튼이 [업데이트]로 바뀜 (누르면 바뀐 점을 보여 주고 받음),
    프로그램 제거: 확인 창에서 [제거]를 누르면 자동 실행 해제 + 종료 + 프로그램 폴더를 열어 줌 (폴더는 직접 삭제)
  - [시간 변경] 월~금 요일마다 출근·퇴근 시간을 따로 설정 (토·일은 '주말' 표시).
    시간 칸을 클릭한 뒤 그 위에서 휠을 굴리면 10분씩 바뀜 (클릭하지 않은 칸 위에서는 화면만 스크롤)
    위젯을 더블클릭하면 이 탭으로 바로 열림
- 왼쪽 드래그: 위치 이동 (다음 실행 때 마지막 위치에서 시작)
- 위젯 위에서 마우스 휠: 투명도 바로 조절 (설정 창을 거치지 않고 즉시 적용. 설정 창이 열려 있는 동안은 안 바뀜)
- 우클릭 > 잠금: 좌클릭/휠이 위젯을 통과해 아래 창으로 전달됨 (우클릭은 계속 위젯 메뉴, 다음 실행 때도 유지). 잠겨 있으면 메뉴의 잠금 앞에 자물쇠 표시
- 우클릭 > 종료
- 온라인 업데이트: 설정 창을 열 때(와 [업데이트 확인]을 누를 때) 인터넷에서 새 버전을 확인함. 있으면 업데이트 창을 띄우고 창 왼쪽 아래에도 표시. 받으면 다시 켜짐 (updater.py)
- 에러가 나면 설정 파일과 같은 폴더의 error.log에 기록 (시작 중에 꺼지면 안내 창도 띄움)
"""
import json
import math
import os
import random
import re
import time
import sys
import threading
import traceback
import tkinter as tk
import tkinter.font as tkfont
from datetime import datetime, timedelta

import updater

if getattr(sys, "frozen", False):
    # PyInstaller로 만든 exe로 실행 중
    APP_DIR = os.path.dirname(sys.executable)        # exe가 있는 폴더 (설정 저장 위치)
    RES_DIR = getattr(sys, "_MEIPASS", APP_DIR)      # exe 안에 묶인 파일이 풀리는 임시 폴더
else:
    APP_DIR = RES_DIR = os.path.dirname(os.path.abspath(__file__))

CONFIG_PATH = os.path.join(APP_DIR, "config.json")
FONT_PATH = os.path.join(RES_DIR, "Pretendard-Regular.otf")
LOG_PATH = os.path.join(APP_DIR, "error.log")
LOG_MAX_BYTES = 512 * 1024   # 로그가 이보다 커지면 뒤쪽 절반만 남기고 이어서 씀

_logged = set()   # 이번 실행에서 이미 기록한 에러 (매 프레임 나는 그리기 에러가 로그를 도배하지 않게)


_fast_timer_users = set()   # 정밀 타이머(1ms)를 켜 달라고 한 곳들 ("widget", "preview")


def fast_timer(user, on):
    """Windows 기본 타이머는 약 15.6ms 단위라 after(16)이 31ms로 밀려 프레임이 끊긴다.
    애니메이션(퇴근 효과) 중에만 1ms 단위로 바꾸고, 쓰는 곳이 없어지면 되돌린다 (전력 절약)."""
    if os.name != "nt" or (user in _fast_timer_users) == on:
        return
    was = bool(_fast_timer_users)
    (_fast_timer_users.add if on else _fast_timer_users.discard)(user)
    try:
        import ctypes
        if not was and _fast_timer_users:
            ctypes.windll.winmm.timeBeginPeriod(1)
        elif was and not _fast_timer_users:
            ctypes.windll.winmm.timeEndPeriod(1)
    except Exception:
        pass


def protect_internal():
    """exe(폴더 형태 빌드)로 실행 중이면 _internal 폴더를 숨긴다.
    친구에게 폴더째 보냈을 때 실수로 지우거나 고쳐서 실행이 안 되는 일을 줄이려는 것 (완벽한 잠금은 아님).
    zip을 풀면 속성이 사라지므로 실행할 때 확인해서 숨김이 아니면 건다.
    ※ 안의 파일 수백 개를 읽기 전용으로 바꾸는 것은 하지 않는다: 파일을 한꺼번에 건드리는 동작이
      랜섬웨어처럼 보여 회사 보안 프로그램이 exe 실행 자체를 막았음 (2026-12-22)."""
    if os.name != "nt" or not getattr(sys, "frozen", False):
        return
    internal = os.path.normpath(RES_DIR)
    if os.path.dirname(internal) != os.path.normpath(APP_DIR):   # 파일 하나짜리 exe(임시 폴더)면 할 일 없음
        return
    import ctypes
    from ctypes import wintypes
    k32 = ctypes.WinDLL("kernel32")
    k32.GetFileAttributesW.restype = wintypes.DWORD   # 실패값 0xFFFFFFFF를 음수 아닌 그대로 받으려고
    k32.GetFileAttributesW.argtypes = (wintypes.LPCWSTR,)
    k32.SetFileAttributesW.argtypes = (wintypes.LPCWSTR, wintypes.DWORD)
    HIDDEN, INVALID = 0x2, 0xFFFFFFFF
    attrs = k32.GetFileAttributesW(internal)
    if attrs == INVALID or attrs & HIDDEN:
        return
    k32.SetFileAttributesW(internal, attrs | HIDDEN)


def log_error(where, exc=None):
    """에러를 error.log에 남긴다. pythonw·exe는 에러가 화면에 안 보이고 조용히 꺼지기 때문.
    같은 곳에서 같은 에러가 반복되면 처음 한 번만 기록한다. 기록 실패는 무시 (위젯이 멈추면 안 됨)."""
    try:
        if exc is None:
            exc = sys.exc_info()[1]
        tb = "".join(traceback.format_exception(type(exc), exc, exc.__traceback__)) if exc else ""
        key = (where, tb)
        if key in _logged:
            return
        _logged.add(key)
        if os.path.exists(LOG_PATH) and os.path.getsize(LOG_PATH) > LOG_MAX_BYTES:
            with open(LOG_PATH, "rb") as f:
                f.seek(-LOG_MAX_BYTES // 2, os.SEEK_END)
                tail = f.read()
            with open(LOG_PATH, "wb") as f:
                f.write(tail)
        with open(LOG_PATH, "a", encoding="utf-8") as f:
            f.write(f"[{datetime.now():%Y-%m-%d %H:%M:%S}] {where}\n{tb}\n")
    except Exception:
        pass


def show_fatal_error():
    """시작 중에 죽었을 때 안내 창. 아무 반응 없이 사라지면 원인을 알 수 없으므로."""
    try:
        from tkinter import messagebox
        r = tk.Tk()
        r.withdraw()
        messagebox.showerror("카운트다운", f"위젯을 실행하지 못했어요.\n자세한 내용은 아래 파일에 남겼어요.\n\n{LOG_PATH}")
        r.destroy()
    except Exception:
        pass


def load_private_font(path):
    """폰트 파일을 이 프로그램에서만 쓰도록 임시로 불러온다 (설치 X, 종료하면 사라짐).

    프리텐다드가 설치되지 않은 PC에서도 같은 글꼴로 보이게 하기 위함.
    파일이 없거나 불러오기에 실패하면 Tk 기본 글꼴로 대체된다.
    """
    if os.name != "nt" or not os.path.exists(path):
        return False
    try:
        import ctypes
        FR_PRIVATE = 0x10
        return ctypes.windll.gdi32.AddFontResourceExW(path, FR_PRIVATE, 0) > 0
    except (OSError, AttributeError):
        return False


# ---------- Windows 시작 시 자동 실행 ----------
# 현재 사용자의 Run 레지스트리 키에 실행 명령을 등록한다 (관리자 권한 불필요, 이 사용자에게만 적용)
RUN_KEY = r"Software\Microsoft\Windows\CurrentVersion\Run"
RUN_VALUE = "CountdownWidget"


def startup_command():
    """부팅 때 실행할 명령. exe면 exe 경로, .py로 실행 중이면 콘솔 없는 pythonw로 스크립트 실행."""
    if getattr(sys, "frozen", False):
        return f'"{sys.executable}"'
    exe = sys.executable
    pythonw = os.path.join(os.path.dirname(exe), "pythonw.exe")
    if os.path.exists(pythonw):
        exe = pythonw
    return f'"{exe}" "{os.path.abspath(__file__)}"'


def autostart_target(cmd):
    """자동 실행 명령에서 실제로 실행되는 프로그램 파일 경로 (pythonw면 스크립트 경로)."""
    import shlex
    try:
        parts = shlex.split(cmd, posix=False)
    except ValueError:
        return None
    parts = [p.strip('"') for p in parts]
    if not parts:
        return None
    if os.path.basename(parts[0]).lower() in ("pythonw.exe", "python.exe") and len(parts) > 1:
        return parts[1]
    return parts[0]


def is_my_autostart(cmd):
    """등록된 자동 실행이 지금 실행 중인 이 위젯(이 exe 또는 이 countdown.py)인지.
    소스 실행과 배포 exe가 같은 등록 이름을 쓰므로, 체크 표시는 '내 것이 등록됐을 때'만 켠다."""
    if not cmd:
        return False
    norm = lambda s: os.path.normcase(os.path.normpath(s.strip().strip('"')))
    target = autostart_target(cmd)
    mine = autostart_target(startup_command())
    return target is not None and mine is not None and norm(target) == norm(mine)


def autostart_label(cmd):
    """설정 창 안내용: 등록된 자동 실행이 무엇인지 짧게 (예: '카운트다운\\실행.exe')."""
    target = autostart_target(cmd) or cmd
    parent = os.path.basename(os.path.dirname(target))
    return os.path.join(parent, os.path.basename(target)) if parent else os.path.basename(target)


def get_autostart():
    """등록된 자동 실행 명령 (등록 안 돼 있으면 None)."""
    if os.name != "nt":
        return None
    try:
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, RUN_KEY) as key:
            return winreg.QueryValueEx(key, RUN_VALUE)[0]
    except OSError:
        return None


def set_autostart(enabled):
    """자동 실행 등록/해제. 실패하면 OSError."""
    import winreg
    with winreg.OpenKey(winreg.HKEY_CURRENT_USER, RUN_KEY, 0, winreg.KEY_SET_VALUE) as key:
        if enabled:
            winreg.SetValueEx(key, RUN_VALUE, 0, winreg.REG_SZ, startup_command())
        else:
            try:
                winreg.DeleteValue(key, RUN_VALUE)
            except FileNotFoundError:
                pass


DEFAULT_TIME = "18:00"
DEFAULT_START_TIME = "09:00"
WEEKDAYS = ("월", "화", "수", "목", "금")   # 시간을 따로 정하는 요일 (토·일은 '주말'로 표시)
WEEKEND_TEXT = "주말"
MUTEX_NAME = "Local\\OffWorkCountdownWidget_SingleInstance" + os.environ.get("COUNTDOWN_TEST_MUTEX", "")   # 환경 변수는 시험용

# 프로그램 버전 (설정 창 왼쪽 아래에 표시). 올리는 규칙:
#   버그·문구·색 수정 → 끝자리 (1.0.0 → 1.0.1), 새 기능 → 가운데 (→ 1.1.0), 크게 갈아엎음 → 앞자리 (→ 2.0.0)
#   가운데 자리는 9까지. 10이 될 차례면 앞자리를 올리고 나머지는 0으로 (2.9.x → 3.0.0)
VERSION = "3.5.4"


def acquire_single_instance():
    """Windows 전용: 위젯이 이미 실행 중이면 False를 돌려준다 (중복 실행 방지).

    이름 붙은 뮤텍스는 한 프로세스만 처음 만들 수 있고, 프로그램이 종료되면
    (비정상 종료 포함) Windows가 자동으로 정리하므로 별도 해제가 필요 없다.
    """
    global _instance_mutex
    if os.name != "nt":
        return True
    try:
        import ctypes
        from ctypes import wintypes
        ERROR_ALREADY_EXISTS = 183
        kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
        kernel32.CreateMutexW.argtypes = (ctypes.c_void_p, wintypes.BOOL, wintypes.LPCWSTR)
        kernel32.CreateMutexW.restype = wintypes.HANDLE
        _instance_mutex = kernel32.CreateMutexW(None, False, MUTEX_NAME)   # 종료 때까지 핸들 유지
        return ctypes.get_last_error() != ERROR_ALREADY_EXISTS
    except (OSError, AttributeError):
        return True   # 확인에 실패하면 실행은 막지 않음


def restart():
    """프로그램을 새로 켠다 (지금 것은 부른 쪽에서 곧바로 끝낼 것)."""
    import subprocess
    if os.name == "nt" and globals().get("_instance_mutex"):   # 새로 켜는 쪽이 중복 실행으로 보고 꺼지지 않게 먼저 놓음
        import ctypes
        from ctypes import wintypes
        ctypes.windll.kernel32.CloseHandle(wintypes.HANDLE(_instance_mutex))
    frozen = getattr(sys, "frozen", False)
    subprocess.Popen([sys.executable] if frozen else [sys.executable, os.path.abspath(__file__)], cwd=APP_DIR, close_fds=True)


def hide_from_taskbar(hwnd):
    """Windows 전용: 창을 '도구 창'으로 바꿔 작업표시줄과 Alt+Tab 목록에서 숨긴다."""
    try:
        import ctypes
        from ctypes import wintypes
        GWL_EXSTYLE = -20
        WS_EX_TOOLWINDOW, WS_EX_APPWINDOW = 0x80, 0x40000
        SW_HIDE, SW_SHOWNOACTIVATE = 0, 4
        user32 = ctypes.windll.user32
        user32.GetWindowLongW.argtypes = (wintypes.HWND, ctypes.c_int)
        user32.GetWindowLongW.restype = ctypes.c_long
        user32.SetWindowLongW.argtypes = (wintypes.HWND, ctypes.c_int, ctypes.c_long)
        style = user32.GetWindowLongW(hwnd, GWL_EXSTYLE)
        style = (style | WS_EX_TOOLWINDOW) & ~WS_EX_APPWINDOW
        user32.SetWindowLongW(hwnd, GWL_EXSTYLE, style)
        user32.ShowWindow(hwnd, SW_HIDE)
        user32.ShowWindow(hwnd, SW_SHOWNOACTIVATE)
    except (OSError, AttributeError):
        pass


WS_EX_TRANSPARENT = 0x20   # 마우스 입력이 창을 통과해 아래 창으로 감


def set_ex_style(hwnd, add=0, remove=0):
    """Windows 전용: 창의 확장 스타일(GWL_EXSTYLE)에 비트를 더하거나 뺀다."""
    try:
        import ctypes
        from ctypes import wintypes
        u = ctypes.windll.user32
        u.GetWindowLongW.argtypes = (wintypes.HWND, ctypes.c_int)
        u.GetWindowLongW.restype = ctypes.c_long
        u.SetWindowLongW.argtypes = (wintypes.HWND, ctypes.c_int, ctypes.c_long)
        style = u.GetWindowLongW(hwnd, -20)   # -20 = GWL_EXSTYLE
        u.SetWindowLongW(hwnd, -20, (style | add) & ~remove)
    except (OSError, AttributeError):
        pass


def capture_window(hwnd, w, h):
    """Windows 전용: 창 모습을 PIL 그림(RGB)으로 찍는다. 실패하면 None.

    PrintWindow(PW_RENDERFULLCONTENT)는 창이 투명(-alpha 0)이거나 다른 창에 가려져 있어도
    창 자체의 그림을 돌려줘서, 설정 창이 열리기 전에 미리 찍어 둘 수 있다 (열기/닫기 애니메이션용).
    """
    try:
        import ctypes
        from ctypes import wintypes
        from PIL import Image
        u, g = ctypes.windll.user32, ctypes.windll.gdi32
        for f in (u.GetWindowDC, g.CreateCompatibleDC, g.CreateCompatibleBitmap, g.SelectObject):
            f.restype = ctypes.c_void_p
        u.GetWindowDC.argtypes = (wintypes.HWND,)
        g.CreateCompatibleDC.argtypes = (ctypes.c_void_p,)
        g.CreateCompatibleBitmap.argtypes = (ctypes.c_void_p, ctypes.c_int, ctypes.c_int)
        g.SelectObject.argtypes = (ctypes.c_void_p, ctypes.c_void_p)
        u.PrintWindow.argtypes = (wintypes.HWND, ctypes.c_void_p, wintypes.UINT)
        g.GetDIBits.argtypes = (ctypes.c_void_p, ctypes.c_void_p, wintypes.UINT, wintypes.UINT,
                                ctypes.c_void_p, ctypes.c_void_p, wintypes.UINT)
        g.DeleteObject.argtypes = (ctypes.c_void_p,)
        g.DeleteDC.argtypes = (ctypes.c_void_p,)
        u.ReleaseDC.argtypes = (wintypes.HWND, ctypes.c_void_p)

        class BITMAPINFOHEADER(ctypes.Structure):
            _fields_ = [("biSize", wintypes.DWORD), ("biWidth", wintypes.LONG),
                        ("biHeight", wintypes.LONG), ("biPlanes", wintypes.WORD),
                        ("biBitCount", wintypes.WORD), ("biCompression", wintypes.DWORD),
                        ("biSizeImage", wintypes.DWORD), ("biXPelsPerMeter", wintypes.LONG),
                        ("biYPelsPerMeter", wintypes.LONG), ("biClrUsed", wintypes.DWORD),
                        ("biClrImportant", wintypes.DWORD)]

        hdc = u.GetWindowDC(hwnd)
        mdc = g.CreateCompatibleDC(hdc)
        bmp = g.CreateCompatibleBitmap(hdc, w, h)
        old = g.SelectObject(mdc, bmp)
        try:
            if not u.PrintWindow(hwnd, mdc, 2):   # 2 = PW_RENDERFULLCONTENT
                return None
            bi = BITMAPINFOHEADER(ctypes.sizeof(BITMAPINFOHEADER), w, -h, 1, 32, 0, 0, 0, 0, 0, 0)
            buf = ctypes.create_string_buffer(w * h * 4)
            g.SelectObject(mdc, old)
            if not g.GetDIBits(mdc, bmp, 0, h, buf, ctypes.byref(bi), 0):
                return None
            return Image.frombuffer("RGB", (w, h), buf, "raw", "BGRX", 0, 1)
        finally:
            g.DeleteObject(bmp)
            g.DeleteDC(mdc)
            u.ReleaseDC(hwnd, hdc)
    except Exception:
        return None


def force_foreground(hwnd):
    """Windows 전용: 창을 포그라운드(활성) 창으로 만든다.

    다른 프로그램이 포그라운드일 때는 SetForegroundWindow가 막히므로,
    잠시 그 창의 입력 스레드에 붙었다가(AttachThreadInput) 떨어지는 방법을 쓴다.
    """
    try:
        import ctypes
        from ctypes import wintypes
        u, kernel32 = ctypes.windll.user32, ctypes.windll.kernel32
        u.GetForegroundWindow.restype = wintypes.HWND
        u.GetWindowThreadProcessId.argtypes = (wintypes.HWND, ctypes.c_void_p)
        u.SetForegroundWindow.argtypes = (wintypes.HWND,)
        fg = u.GetForegroundWindow()
        if fg == hwnd:
            return
        my_tid = kernel32.GetCurrentThreadId()
        fg_tid = u.GetWindowThreadProcessId(fg, None) if fg else 0
        attached = bool(fg_tid and fg_tid != my_tid and u.AttachThreadInput(fg_tid, my_tid, True))
        try:
            u.SetForegroundWindow(hwnd)
        finally:
            if attached:
                u.AttachThreadInput(fg_tid, my_tid, False)
    except (OSError, AttributeError):
        pass


class WindowGuard:
    """Windows 전용: 위젯이 안 보이게 된 경우를 찾아 다시 보이게 하는 도우미.

    - Win+D(바탕화면 보기) 등으로 최소화되거나 숨겨진 경우 → 다시 표시
    - 전체화면 앱·다른 '항상 위' 창 때문에 맨 위 순서가 밀린 경우 → 다시 맨 위로
    작업표시줄에 버튼이 없어서 사용자가 직접 되살릴 방법이 없기 때문에 필요하다.
    """
    HWND_TOPMOST = -1
    SWP_NOSIZE, SWP_NOMOVE, SWP_NOACTIVATE, SWP_NOOWNERZORDER = 0x1, 0x2, 0x10, 0x200
    SW_SHOWNOACTIVATE = 4

    def __init__(self, hwnd):
        import ctypes
        from ctypes import wintypes
        self.hwnd = hwnd
        u = self.user32 = ctypes.windll.user32
        u.IsIconic.argtypes = (wintypes.HWND,)
        u.IsWindowVisible.argtypes = (wintypes.HWND,)
        u.ShowWindow.argtypes = (wintypes.HWND, ctypes.c_int)
        u.SetWindowPos.argtypes = (wintypes.HWND, wintypes.HWND, ctypes.c_int, ctypes.c_int,
                                   ctypes.c_int, ctypes.c_int, ctypes.c_uint)

    def restore(self):
        """최소화·숨김 상태면 다시 보이게 하고, 항상 위 순서를 다시 지정한다 (포커스는 뺏지 않음)."""
        u = self.user32
        if u.IsIconic(self.hwnd) or not u.IsWindowVisible(self.hwnd):
            u.ShowWindow(self.hwnd, self.SW_SHOWNOACTIVATE)
        u.SetWindowPos(self.hwnd, self.HWND_TOPMOST, 0, 0, 0, 0,
                       self.SWP_NOSIZE | self.SWP_NOMOVE | self.SWP_NOACTIVATE
                       | self.SWP_NOOWNERZORDER)


class ClickThrough:
    """Windows 전용: 창을 '클릭 통과' 상태로 만들고, 그 위의 우클릭만 가로채는 도우미.

    - 창에 WS_EX_TRANSPARENT를 주면 모든 마우스 입력이 아래 창으로 넘어간다.
    - 그러면 우클릭도 넘어가 버리므로, 저수준 마우스 훅(WH_MOUSE_LL)으로
      위젯 영역 안의 우클릭만 가로채서 아래 창에는 전달하지 않고 on_right_click을 호출한다.
    """
    WH_MOUSE_LL = 14
    WM_RBUTTONDOWN, WM_RBUTTONUP = 0x0204, 0x0205
    GWL_EXSTYLE = -20
    WS_EX_TRANSPARENT, WS_EX_LAYERED = 0x20, 0x80000
    LWA_ALPHA = 0x2

    def __init__(self, hwnd):
        import ctypes
        from ctypes import wintypes
        self.ctypes, self.wintypes = ctypes, wintypes
        self.hwnd = hwnd
        self.user32 = ctypes.windll.user32
        self._hook = None
        self._pending_click = False
        self.use_layered_alpha = True   # 창 전체 투명도를 SetLayeredWindowAttributes로 줄지 여부

        LRESULT = ctypes.c_ssize_t
        self._HOOKPROC = ctypes.WINFUNCTYPE(LRESULT, ctypes.c_int, wintypes.WPARAM, wintypes.LPARAM)
        u = self.user32
        u.SetWindowsHookExW.argtypes = (ctypes.c_int, self._HOOKPROC, wintypes.HINSTANCE, wintypes.DWORD)
        u.SetWindowsHookExW.restype = ctypes.c_void_p
        u.CallNextHookEx.argtypes = (ctypes.c_void_p, ctypes.c_int, wintypes.WPARAM, wintypes.LPARAM)
        u.CallNextHookEx.restype = LRESULT
        u.UnhookWindowsHookEx.argtypes = (ctypes.c_void_p,)
        u.GetWindowLongW.argtypes = (wintypes.HWND, ctypes.c_int)
        u.GetWindowLongW.restype = ctypes.c_long
        u.SetWindowLongW.argtypes = (wintypes.HWND, ctypes.c_int, ctypes.c_long)
        u.SetLayeredWindowAttributes.argtypes = (wintypes.HWND, wintypes.COLORREF, wintypes.BYTE, wintypes.DWORD)
        self._proc = self._HOOKPROC(self._hook_proc)

    def enable(self, alpha):
        style = self.user32.GetWindowLongW(self.hwnd, self.GWL_EXSTYLE)
        self.user32.SetWindowLongW(self.hwnd, self.GWL_EXSTYLE,
                                   style | self.WS_EX_TRANSPARENT | self.WS_EX_LAYERED)
        if self.use_layered_alpha:
            # PillRenderer(UpdateLayeredWindow)로 그리는 창에 이걸 호출하면 그림이 사라지므로 건너뜀
            self.user32.SetLayeredWindowAttributes(self.hwnd, 0, int(alpha * 255), self.LWA_ALPHA)
        if self._hook is None:
            kernel32 = self.ctypes.windll.kernel32
            kernel32.GetModuleHandleW.restype = self.wintypes.HMODULE
            self._hook = self.user32.SetWindowsHookExW(
                self.WH_MOUSE_LL, self._proc, kernel32.GetModuleHandleW(None), 0)

    def disable(self):
        style = self.user32.GetWindowLongW(self.hwnd, self.GWL_EXSTYLE)
        self.user32.SetWindowLongW(self.hwnd, self.GWL_EXSTYLE, style & ~self.WS_EX_TRANSPARENT)
        if self._hook:
            self.user32.UnhookWindowsHookEx(self._hook)
            self._hook = None

    def bring_to_front(self):
        """위젯 창을 포그라운드(활성) 창으로 만든다.

        Windows 팝업 메뉴는 소유 창이 포그라운드여야 바깥을 클릭했을 때 닫힌다.
        잠금 중에는 우클릭을 훅이 가로채 위젯이 활성화되지 않으므로 직접 활성화해야 한다.
        다른 프로그램이 포그라운드일 때는 SetForegroundWindow가 막히므로,
        잠시 그 창의 입력 스레드에 붙었다가(AttachThreadInput) 떨어지는 방법을 쓴다.
        """
        force_foreground(self.hwnd)

    def take_click(self):
        """훅이 잡아둔 우클릭이 있으면 True를 돌려주고 초기화."""
        clicked, self._pending_click = self._pending_click, False
        return clicked

    def _cursor_inside(self):
        pt, rect = self.wintypes.POINT(), self.wintypes.RECT()
        byref = self.ctypes.byref
        self.user32.GetCursorPos(byref(pt))
        self.user32.GetWindowRect(self.hwnd, byref(rect))
        return rect.left <= pt.x < rect.right and rect.top <= pt.y < rect.bottom

    def _hook_proc(self, n_code, w_param, l_param):
        try:
            if n_code == 0 and w_param in (self.WM_RBUTTONDOWN, self.WM_RBUTTONUP) \
                    and self._cursor_inside():
                if w_param == self.WM_RBUTTONDOWN:
                    self._pending_click = True
                return 1
        except Exception:
            pass
        return self.user32.CallNextHookEx(None, n_code, w_param, l_param)


def is_windows11():
    return os.name == "nt" and sys.getwindowsversion().build >= 22000


def monitor_workarea(root, x, y):
    """(x, y)가 있는 모니터의 작업 영역(작업표시줄 제외) (left, top, right, bottom)."""
    if os.name == "nt":
        try:
            import ctypes
            from ctypes import wintypes

            class MONITORINFO(ctypes.Structure):
                _fields_ = [("cbSize", wintypes.DWORD), ("rcMonitor", wintypes.RECT),
                            ("rcWork", wintypes.RECT), ("dwFlags", wintypes.DWORD)]

            MONITOR_DEFAULTTONEAREST = 2
            user32 = ctypes.windll.user32
            user32.MonitorFromPoint.argtypes = (wintypes.POINT, wintypes.DWORD)
            user32.MonitorFromPoint.restype = wintypes.HMONITOR
            user32.GetMonitorInfoW.argtypes = (wintypes.HMONITOR, ctypes.POINTER(MONITORINFO))
            info = MONITORINFO()
            info.cbSize = ctypes.sizeof(MONITORINFO)
            hmon = user32.MonitorFromPoint(wintypes.POINT(x, y), MONITOR_DEFAULTTONEAREST)
            if user32.GetMonitorInfoW(hmon, ctypes.byref(info)):
                r = info.rcWork
                return r.left, r.top, r.right, r.bottom
        except (OSError, AttributeError):
            pass
    return 0, 0, root.winfo_screenwidth(), root.winfo_screenheight()


def style_popup_window(hwnd, border_hex):
    """Windows 11 전용: 창 모서리를 둥글게 하고 테두리 색을 지정한다 (Windows 10에서는 아무 일도 안 함)."""
    try:
        import ctypes
        DWMWA_WINDOW_CORNER_PREFERENCE, DWMWA_BORDER_COLOR = 33, 34
        DWMWCP_ROUNDSMALL = 3
        r, g, b = (int(border_hex[i:i + 2], 16) for i in (1, 3, 5))
        pref = ctypes.c_int(DWMWCP_ROUNDSMALL)
        color = ctypes.c_uint(r | (g << 8) | (b << 16))   # COLORREF = 0x00BBGGRR
        dwm, handle = ctypes.windll.dwmapi, ctypes.c_void_p(hwnd)
        dwm.DwmSetWindowAttribute(handle, DWMWA_WINDOW_CORNER_PREFERENCE, ctypes.byref(pref), 4)
        dwm.DwmSetWindowAttribute(handle, DWMWA_BORDER_COLOR, ctypes.byref(color), 4)
    except (OSError, AttributeError):
        pass


# 우클릭 메뉴·설정 창이 함께 쓰는 테마별 색
UI_COLORS = {
    "dark": {"bg": "#2E323A", "hover": "#3F4450", "fg": "#F1F2F4", "dim": "#8B919C",
             "border": "#464C58", "input": "#24272E", "button": "#3A3F49",
             "button_hover": "#4A505C", "accent": "#FFFFFF", "accent_hover": "#DCDFE4",
             "accent_fg": "#282C34",   # 확인 버튼: 다크 모드는 흰 바탕 + 검은 글자
             "error": "#FF7A7A", "select_bg": "#FFFFFF", "select_fg": "#282C34"},
    "light": {"bg": "#FFFFFF", "hover": "#ECEFF3", "fg": "#282C34", "dim": "#959AA3",
              "border": "#D2D6DC", "input": "#F6F7F9", "button": "#EEF0F3",
              "button_hover": "#E1E5EA", "accent": "#282C34", "accent_hover": "#40454F",
              "accent_fg": "#FFFFFF",   # 확인 버튼: 라이트 모드는 검은 바탕 + 흰 글자
              "error": "#D33B3B", "select_bg": "#282C34", "select_fg": "#FFFFFF"},
}
# 사진 테마일 때는 사진 밝기에 따라 둘 중 하나를 씀 (CountdownWidget.ui_theme)


def flat_button(parent, text, command, colors, font, primary=False):
    """테마 색을 쓰는 납작한 버튼 (tk.Button은 Windows에서 옛날 모양으로 보여서 Label로 만든다).
    primary=True면 진한 색. 만든 뒤에도 b.set_primary(True/False)로 바꿀 수 있다.
    b.set_enabled(False)면 흐리게 보이고 눌러도 아무 일이 없다."""
    state = {"primary": primary, "hover": False, "enabled": True}
    b = tk.Label(parent, text=text, font=font, padx=18, pady=5, cursor="hand2")

    def paint():
        if not state["enabled"]:
            bg, fg = colors["button"], colors["dim"]
        elif state["primary"]:
            bg = colors["accent_hover"] if state["hover"] else colors["accent"]
            fg = colors["accent_fg"]
        else:
            bg = colors["button_hover"] if state["hover"] else colors["button"]
            fg = colors["fg"]
        b.configure(bg=bg, fg=fg)

    def set_hover(on):
        state["hover"] = on
        paint()

    def set_primary(on):
        if bool(on) != state["primary"]:
            state["primary"] = bool(on)
            paint()

    def set_enabled(on):
        if bool(on) != state["enabled"]:
            state["enabled"] = bool(on)
            b.configure(cursor="hand2" if on else "")
            paint()

    b.set_primary = set_primary
    b.set_enabled = set_enabled
    paint()
    b.bind("<Enter>", lambda e: set_hover(True))
    b.bind("<Leave>", lambda e: set_hover(False))
    # 누른 채로 버튼 밖에서 떼면 취소
    b.bind("<ButtonRelease-1>",
           lambda e: command() if state["enabled"] and b.winfo_containing(e.x_root, e.y_root) is b else None)
    return b


def set_pill_region(hwnd, w, h):
    """Windows 전용: 창 모양을 양끝이 반원인 알약 모양으로 자른다 (Windows 10/11 공통)."""
    try:
        import ctypes
        from ctypes import wintypes
        gdi32, user32 = ctypes.windll.gdi32, ctypes.windll.user32
        gdi32.CreateRoundRectRgn.restype = ctypes.c_void_p
        user32.SetWindowRgn.argtypes = (wintypes.HWND, ctypes.c_void_p, wintypes.BOOL)
        rgn = gdi32.CreateRoundRectRgn(0, 0, w + 1, h + 1, h, h)
        user32.SetWindowRgn(hwnd, rgn, True)   # 성공하면 이 영역 핸들은 Windows가 관리 (해제 불필요)
    except (OSError, AttributeError):
        pass


def photo_path():
    """사용자 설정 테마의 사진 파일 (설정 파일과 같은 폴더)."""
    return os.path.join(os.path.dirname(CONFIG_PATH), "custom_photo.jpg")


def gauge_path():
    """사용자 설정 테마의 진행도 배경 사진 파일. 파일이 없으면 진행도 배경 사진을 안 쓰는 것 (투명한 물이 참)."""
    return os.path.join(os.path.dirname(CONFIG_PATH), "custom_photo_gauge.jpg")


def preset_path(name):
    """프리셋 사진 파일(name: 파일 이름)의 경로."""
    return os.path.join(os.path.dirname(CONFIG_PATH), name)


# 프리셋 종류(위젯 배경 "photo", 진행도 배경 "gauge") → 사진 파일 이름의 앞부분 (뒤에 번호.jpg가 붙음)
PRESET_FILES = {"photo": "custom_photo_preset", "gauge": "custom_photo_gauge_preset"}


def read_presets(data, limit, kind="photo"):
    """설정 파일의 프리셋 목록 → [{"file", 그리고 read_photo_look에서 kind로 시작하는 값들}] (칸 순서대로, 빈칸 없이).
    v1.12.2까지는 {"칸 번호": {...}} 형식에 파일 이름이 칸 번호를 따랐다 → 읽으면서 앞으로 당긴다."""
    if isinstance(data, dict):
        data = [dict(data[str(i)], file=f"custom_photo_preset{i + 1}.jpg") for i in range(limit)
                if isinstance(data.get(str(i)), dict)]
    presets = []
    for item in data if isinstance(data, list) else []:
        name = item.get("file") if isinstance(item, dict) else None
        # 프리셋 사진이 아닌 파일을 가리키면(지울 때 엉뚱한 파일이 지워짐) 무시
        if (isinstance(name, str) and re.fullmatch(PRESET_FILES[kind] + r"\d+\.jpg", name)
                and name not in [p["file"] for p in presets]):
            look = {k: v for k, v in read_photo_look(item).items() if k.startswith(kind)}
            presets.append(dict(look, file=name))
    return presets[:limit]


def load_photo(path):
    """사진을 위젯에 쓰기 좋은 크기의 RGB 그림으로 읽는다. 못 읽으면 예외."""
    from PIL import Image, ImageOps
    with Image.open(path) as f:
        f.draft("RGB", (1200, 1200))      # 큰 JPEG은 줄여서 읽음 (빠르게)
        img = ImageOps.exif_transpose(f)  # 휴대폰 사진의 회전 정보 반영
        img.thumbnail((1200, 1200))
        img = img.convert("RGBA")         # 투명한 부분은 흰색으로
    base = Image.new("RGBA", img.size, "#ffffff")
    base.alpha_composite(img)
    return base.convert("RGB")


PHOTO_MAX_ZOOM = 4.0   # 사진 크기: 1(위젯을 꽉 채우는 가장 작은 크기) ~ 4배


def photo_box(size, w, h, pos, zoom):
    """사진(size)에서 w:h 비율 위젯에 보일 네모 (왼쪽, 위, 오른쪽, 아래).
    pos: 가로·세로 위치 0~1 (0.5가 가운데), zoom: 클수록 좁은 부분이 크게 보임."""
    iw, ih = size
    cw = min(iw, ih * w / h) / zoom
    ch = cw * h / w
    left, top = (iw - cw) * pos[0], (ih - ch) * pos[1]
    return left, top, min(iw, left + cw), min(ih, top + ch)


def read_photo_look(data):
    """설정 파일에서 읽은 dict의 사진 위치·크기(위젯 배경 photo_, 진행도 배경 gauge_)와 글자 명도.
    없거나 이상한 값은 기본값(가운데·100%·자동)으로."""
    look = {}
    for name in ("photo", "gauge"):
        try:
            x, y = data.get(name + "_pos")
            x, y = float(x), float(y)
            pos = ((min(1.0, max(0.0, x)), min(1.0, max(0.0, y))) if math.isfinite(x) and math.isfinite(y)
                   else (0.5, 0.5))
        except (TypeError, ValueError):
            pos = (0.5, 0.5)
        try:
            zoom = float(data.get(name + "_zoom", 1.0))
            zoom = min(PHOTO_MAX_ZOOM, max(1.0, zoom)) if math.isfinite(zoom) else 1.0
        except (TypeError, ValueError):
            zoom = 1.0
        look.update({name + "_pos": pos, name + "_zoom": zoom})
    tone = data.get("photo_tone")   # 글자 명도 0~100 (없으면 자동)
    look["photo_tone"] = (min(100, max(0, round(tone))) if isinstance(tone, (int, float))
                          and not isinstance(tone, bool) and math.isfinite(tone) else None)
    return look


def save_photo(img, path=None):
    """path(없으면 위젯에 쓰는 사진 파일)에 저장한다. 임시 파일에 다 쓴 뒤 바꿔치기 (쓰는 도중 꺼져도 사진이 깨지지 않게)."""
    path = path or photo_path()
    tmp = path + ".tmp"
    img.save(tmp, "JPEG", quality=92)
    os.replace(tmp, path)


class DigitRoller:
    """롤링: 글자가 바뀐 자리마다 '옛 숫자 → 새 숫자' 애니메이션이 얼마나 진행됐는지 계산한다.
    그리기는 PillRenderer._roll_mask가 한다. 위젯과 설정 창 미리보기가 하나씩 따로 가진다."""
    ROLL_SEC = 0.45   # 숫자 하나가 굴러가는 시간
    BOUNCE = 1.6      # 튕김 세기 (0이면 튕김 없음)

    def __init__(self):
        self.reset()

    def reset(self):
        self.shape = None     # 숫자가 아닌 글자(: . %)의 자리. 달라지면 표시 방식이 바뀐 것이라 굴리지 않음
        self.cells = {}       # 오른쪽부터 센 자리 → {"new", "old", "t0" 시작 시각, "sec" 길이}
        self.moving = False   # 지난 update 때 굴러가는 중인 숫자가 있었는지 (있으면 계속 다시 그려야 함)

    def update(self, text, now=None):
        """지금 글자를 알려 주고 왼쪽부터 [(옛 글자, 새 글자, 진행도)]를 받는다. 진행도 None은 멈춘 글자.
        진행도는 0 → 1을 살짝 지나침 → 1. 숫자가 없는 글자('주말' 등)면 None."""
        now = time.monotonic() if now is None else now
        n = len(text)
        shape = {n - 1 - i: ch for i, ch in enumerate(text) if ch not in "0123456789"}
        if len(shape) == n:
            self.reset()
            return None
        if shape != self.shape:
            self.reset()
            self.shape = shape
        first = not self.cells
        self.cells = {k: v for k, v in self.cells.items() if k < n}   # 자릿수가 줄었으면 버림
        self.moving = False
        out = []
        for i, ch in enumerate(text):
            pos = n - 1 - i
            cell = self.cells.get(pos)
            if cell is None:   # 처음이면 그냥 놓고, 자릿수가 늘어난 것(9 → 10)이면 빈 칸에서 굴러 나옴
                cell = self.cells[pos] = {"new": ch, "old": "", "t0": None if first else now,
                                          "sec": self.ROLL_SEC}
            elif cell["new"] != ch:
                sec = self.ROLL_SEC
                if cell["t0"] is not None:   # 자주 바뀌는 자리(퍼센트 끝자리)는 다음 숫자 전에 끝나게 짧게
                    sec = min(sec, max(0.1, (now - cell["t0"]) * 0.9))
                cell.update(new=ch, old=cell["new"], t0=now, sec=sec)
            e = None
            if cell["t0"] is not None and now - cell["t0"] < cell["sec"]:
                u, k = (now - cell["t0"]) / cell["sec"] - 1, self.BOUNCE
                e = 1 + (k + 1) * u ** 3 + k * u ** 2   # easeOutBack
                self.moving = True
            out.append((cell["old"], ch, e))
        return out


class PillRenderer:
    """Windows 전용: 위젯을 양끝이 둥근 알약 모양 그림으로 그려 창에 직접 올린다.

    창 모양 자르기(SetWindowRgn)는 픽셀 단위로 잘라서 곡선이 계단처럼 울퉁불퉁해진다.
    대신 픽셀마다 투명도를 줄 수 있는 레이어드 창(UpdateLayeredWindow)에
    가장자리를 부드럽게(안티앨리어싱) 그린 그림을 올린다. 글자도 같은 그림에 그린다
    (이 방식에서는 Tk가 그린 화면은 보이지 않는다). 투명한 귀퉁이는 클릭도 통과한다.
    """
    SS = 4   # 가장자리를 부드럽게 하려고 4배 크기로 그린 뒤 줄인다

    def __init__(self, hwnd, w, h, font_path, font_px):
        import ctypes
        from ctypes import wintypes
        from PIL import Image, ImageDraw, ImageFilter, ImageFont
        self.Image, self.ImageDraw, self.ImageFilter = Image, ImageDraw, ImageFilter
        self.ctypes, self.wintypes = ctypes, wintypes
        self.hwnd, self.w, self.h = hwnd, w, h
        self.font = ImageFont.truetype(font_path, font_px)   # 가장 큰(100%) 글꼴
        self._fonts = {font_px: self.font}   # 글자 크기(px) → 글꼴
        self._backgrounds = {}

        u, g = ctypes.windll.user32, ctypes.windll.gdi32
        self.user32, self.gdi32 = u, g
        HANDLE = ctypes.c_void_p
        u.GetDC.restype = HANDLE
        u.GetDC.argtypes = (HANDLE,)
        u.ReleaseDC.argtypes = (HANDLE, HANDLE)
        g.CreateCompatibleDC.restype = HANDLE
        g.CreateCompatibleDC.argtypes = (HANDLE,)
        g.CreateDIBSection.restype = HANDLE
        g.CreateDIBSection.argtypes = (HANDLE, ctypes.c_void_p, ctypes.c_uint,
                                       ctypes.POINTER(ctypes.c_void_p), HANDLE, ctypes.c_uint)
        g.SelectObject.restype = HANDLE
        g.SelectObject.argtypes = (HANDLE, HANDLE)
        g.DeleteObject.argtypes = (HANDLE,)
        g.DeleteDC.argtypes = (HANDLE,)
        u.UpdateLayeredWindow.argtypes = (wintypes.HWND, HANDLE, ctypes.c_void_p, ctypes.c_void_p,
                                          HANDLE, ctypes.c_void_p, wintypes.COLORREF,
                                          ctypes.c_void_p, wintypes.DWORD)

        # 창을 '새' 레이어드 창으로 만든다 (Tk가 -alpha로 SetLayeredWindowAttributes를 쓴 상태면
        # UpdateLayeredWindow가 먹지 않으므로, 레이어드 속성을 껐다 켜서 초기화)
        GWL_EXSTYLE, WS_EX_LAYERED = -20, 0x80000
        u.GetWindowLongW.argtypes = (wintypes.HWND, ctypes.c_int)
        u.GetWindowLongW.restype = ctypes.c_long
        u.SetWindowLongW.argtypes = (wintypes.HWND, ctypes.c_int, ctypes.c_long)
        style = u.GetWindowLongW(hwnd, GWL_EXSTYLE)
        u.SetWindowLongW(hwnd, GWL_EXSTYLE, style & ~WS_EX_LAYERED)
        u.SetWindowLongW(hwnd, GWL_EXSTYLE, style | WS_EX_LAYERED)

    def font_at(self, size):
        """폰트 사이즈(size: 1이 100%)에 맞는 글꼴. Pillow가 정수 px만 받아서 1px 단위로 바뀐다."""
        px = max(1, round(self.font.size * size))
        if px not in self._fonts:
            self._fonts[px] = self.font.font_variant(size=px)
        return self._fonts[px]

    def _background(self, color):
        """부드러운 가장자리의 알약 모양 바탕 (색별로 한 번만 만들어 둠)."""
        if color not in self._backgrounds:
            ss, w, h = self.SS, self.w, self.h
            big = self.Image.new("RGBA", (w * ss, h * ss), (0, 0, 0, 0))
            self.ImageDraw.Draw(big).rounded_rectangle((0, 0, w * ss - 1, h * ss - 1),
                                                       radius=h * ss // 2, fill=color)
            self._backgrounds[color] = big.resize((w, h), self.Image.LANCZOS)
        return self._backgrounds[color]

    PHOTO_BRIGHT = 140   # 사진 테마: 보이는 부분의 평균 밝기(0~255)가 이보다 높으면 어두운 글자
    PHOTO_DARK_TEXT, PHOTO_LIGHT_TEXT = "#282C34", "#ffffff"

    def photo_layers(self, img, pos, zoom=1.0, tone=None, gauge=None):
        """사진 테마의 바탕을 만든다. pos·zoom: 사진에서 보일 위치와 크기 (photo_box 참고).
        tone: 글자 명도 0(검정)~100(흰색). None이면 사진 밝기에 맞춰 자동으로 정함.
        gauge: 진행도 배경 사진 (사진, 위치, 크기). None이면 투명한 물이 참.
        돌려주는 값: {"full" 사진 알약, "liquid" 물 테두리에 비치는 빛의 세기(L), "text" 글자색, "halo" 글자 둘레 색,
        "bright" 밝은 사진인지(글자색을 수동으로 골라도 사진만 보고 정함),
        "soft" 빛 번짐 세기별로 번지게 한 사진 알약(_soft_photo가 채움),
        "gauge" 진행도 배경 사진으로 만든 같은 형식의 값 (없으면 None)}"""
        Image = self.Image
        photo = img.resize((self.w, self.h), Image.LANCZOS, box=photo_box(img.size, self.w, self.h, pos, zoom))
        # 글자가 놓이는 가운데 부분의 밝기로 글자색을 정함
        mid = photo.convert("L").crop((self.w // 8, self.h // 6, self.w * 7 // 8, self.h * 5 // 6))
        level = sum(mid.getdata()) / (mid.width * mid.height)
        bright = level > self.PHOTO_BRIGHT
        shape = self._background("#ffffff").getchannel("A")
        photo.putalpha(shape)
        # 물은 완전히 투명하고 알약 테두리를 따라서만 가는 빛이 비침 (위가 가장 밝고 옆은 은은하게)
        from PIL import ImageChops
        w, h = self.w, self.h
        pad = Image.new("L", (w + 4, h + 4), 0)   # 그림 끝에 닿은 위아래 테두리도 잡히게 여백을 둠
        pad.paste(shape, (2, 2))
        inner = pad.filter(self.ImageFilter.MinFilter(3)).crop((2, 2, w + 2, h + 2))
        light = Image.new("L", (1, h))
        for y in range(h):
            t = (y + 0.5) / h
            light.putpixel((0, y), round(255 * (0.25 + 0.4 * max(0.0, 1 - t / 0.4) + 0.2 * max(0.0, (t - 0.7) / 0.3))))
        liquid = ImageChops.multiply(ImageChops.subtract(shape, inner), light.resize((w, h)))
        if tone is None:
            text, dark = (self.PHOTO_DARK_TEXT, True) if bright else (self.PHOTO_LIGHT_TEXT, False)
        else:
            # 둘레 색은 배경과 견줘서 정함 (밝은 사진의 회색 글자에 검은 그림자가 깔리면 뭉개져 보임)
            text, dark = "#" + "%02x" % round(tone * 2.55) * 3, tone * 2.55 < level
        return {"full": photo, "liquid": liquid, "text": text, "halo": "#ffffff" if dark else "#000000",
                "bright": bright, "soft": {},
                "gauge": self.photo_layers(*gauge, tone=tone) if gauge else None}

    def _soft_photo(self, photo, glow):
        """빛 번짐을 켰을 때의 사진 알약. 매 프레임 다시 흐리지 않게 세기(glow)별로 만들어 둔다."""
        cache = photo["soft"]
        if glow not in cache:
            if len(cache) > 8:   # 투명도를 바꾸는 동안 값마다 쌓이지 않게
                cache.clear()
            blur = self.ImageFilter.GaussianBlur(self.GLOW_RADIUS)
            src = state = photo["full"].convert("RGB")   # 알약 밖에도 사진이 이어져 있어 가장자리가 어두워지지 않음
            for _ in range(self.GLOW_STEPS):
                state = self.Image.blend(state.filter(blur), src, glow)
            state.putalpha(photo["full"].getchannel("A"))
            cache[glow] = state
        return cache[glow]

    GAUGE_PHOTO_LIGHT = 0.6   # 진행도 배경 사진에 비치는 빛의 세기 (투명한 물일 때가 1)

    def _draw_liquid(self, photo, gauge, glow):
        """사진 위에 투명한 물(게이지)을 그린다. 물속은 사진 그대로, 테두리와 물결 경계에만 빛이 비친다.
        진행도 배경 사진이 있으면 물속에 그 사진이 보인다 (빛은 GAUGE_PHOTO_LIGHT만큼 약하게).
        glow: 빛 번짐 세기 (compose 참고). None이 아니면 사진을 번지게 하고 반사광도 부드럽게."""
        Image = self.Image
        full = photo["full"] if glow is None else self._soft_photo(photo, glow)
        if photo["liquid"] is None:   # 진행도를 껐으면 사진만
            return full.copy()
        over = photo["gauge"]
        if over is not None:
            if glow is None:
                full = Image.composite(over["full"], full, gauge)
            else:   # 두 사진의 경계도 번지게
                full = Image.composite(self._soft_photo(over, glow), full,
                                       gauge.filter(self.ImageFilter.GaussianBlur(self.GLOW_RADIUS)))

        def shifted(px):
            m = Image.new("L", gauge.size, 0)
            m.paste(gauge, (px, 0))
            if px > 0:   # 왼쪽 끝은 원래 값으로 채움 (밀려서 빈 곳이 생기지 않게)
                m.paste(gauge.crop((0, 0, px, gauge.height)), (0, 0))
            else:
                m.paste(gauge.crop((gauge.width + px, 0, gauge.width, gauge.height)), (gauge.width + px, 0))
            return m

        from PIL import ImageChops
        rim = ImageChops.subtract(gauge, shifted(-1))      # 경계 바로 안쪽: 빛이 맺히는 가는 선
        shade = ImageChops.subtract(shifted(2), gauge)     # 경계 바로 바깥: 물이 드리운 옅은 그림자
        if glow is not None:
            blur = self.ImageFilter.GaussianBlur(1)
            rim, shade = rim.filter(blur), shade.filter(blur)
        img = full.copy()
        img.paste("#000000", (0, 0), shade.point(lambda v: round(v * 0.22)))
        light = 1.0 if over is None else self.GAUGE_PHOTO_LIGHT
        img.paste("#ffffff", (0, 0), ImageChops.multiply(photo["liquid"], gauge).point(lambda v: round(v * light)))
        img.paste("#ffffff", (0, 0), rim.point(lambda v: round(v * 0.6 * light)))
        img.putalpha(full.getchannel("A"))
        return img

    WAVE_TILT = 1.6     # 출렁임: 경계 위·아래 끝이 서로 반대로 기우는 폭 (px)
    WAVE_RIPPLE = 1.0   # 잔물결: 경계를 따라 위로 흘러가는 작은 물결의 폭 (px)

    def _wave_mask(self, edge, phase, wave=True, tilt=None, ripple=None):
        """게이지 범위 마스크. 경계선이 물처럼 움직인다.

        - 출렁임: 경계 전체가 천천히 앞뒤로 기운다 (그릇 속 물이 흔들리듯 위가 나오면 아래는 빠짐)
        - 잔물결: 그 위로 작은 물결이 위쪽으로 흘러간다
        곡선이 매끄럽도록 세로·가로 4배로 촘촘히 계산한 뒤 줄인다.
        wave=False면 물결 없이 곧은 경계.
        tilt·ripple(px)을 주면 기본 물결 대신 그 값을 그대로 쓴다 (퇴근 효과용, 0%·100% 근처에서도 줄이지 않음).
        """
        Image, w, h, ss = self.Image, self.w, self.h, self.SS
        if tilt is None:
            reach = self.WAVE_TILT + self.WAVE_RIPPLE * 1.4   # 경계가 가장 멀리 움직이는 거리
        else:
            reach = abs(tilt) + ripple * 1.4
        if edge <= -reach:
            return Image.new("L", (w, h), 0)
        if edge >= w + reach:
            return Image.new("L", (w, h), 255)
        if tilt is None:
            if edge <= 0:
                return Image.new("L", (w, h), 0)
            # 시작·끝 근처에서는 물결을 줄여 0%·100%에서 자연스럽게 잔잔해지게
            calm = min(1.0, edge / (2 * reach), max(0.0, w - edge) / (2 * reach)) if wave else 0.0
            tilt = self.WAVE_TILT * math.sin(phase * 0.55) * calm
            ripple = self.WAVE_RIPPLE * calm
        k = 2 * math.pi / h
        w4, h4 = w * ss, h * ss
        data = bytearray()
        for yy in range(h4):
            y = (yy + 0.5) / ss
            e = (edge + tilt * (2 * y / h - 1)
                 + ripple * (math.sin(1.5 * k * y + phase * 1.3) + 0.4 * math.sin(3.1 * k * y - phase * 0.9)))
            e *= ss
            # 경계 왼쪽은 꽉 참(255), 오른쪽은 빔(0), 경계 걸친 한 픽셀만 비율 계산 (빠르게)
            full = min(w4, max(0, int(e)))
            data += b"\xff" * full
            if full < w4:
                data.append(int(255 * (e - full)) if e > full else 0)
                data += b"\x00" * (w4 - full - 1)
        return Image.frombytes("L", (w4, h4), bytes(data)).resize((w, h), Image.BOX)

    GLOW_RADIUS = 3   # 빛 번짐: 한 번에 흐리는 정도 (px)
    GLOW_STEPS = 16   # 빛 번짐: 흐리고 겹치기를 반복하는 횟수 (많을수록 멀리 번짐)
    GLOW_PHOTO_TEXT_SHARP = 0.7   # 사진 테마에서는 배경이 복잡해 글자를 더 선명하게
    GLOW_TEXT_SHARP = 0.3   # 빛 번짐: 글자는 이 비율만큼 덜 번지고 선명하게 남음 (0이면 게이지와 똑같이 번짐)

    def render(self, text, bg, fg, alpha, progress=0.0, phase=0.0, wave=True, glow=None, fx=None,
               roll=None, photo=None, size=1.0, bg_alpha=1.0, font_alpha=1.0):
        """알약 + 글자를 그려 창에 올린다. 실패하면 False. 인자는 compose 참고."""
        return self.show(self.compose(text, bg, fg, progress, phase, wave, glow, fx, roll, photo, size,
                                      bg_alpha, font_alpha), alpha)

    def show(self, img, alpha):
        """그림(RGBA)을 창에 올린다. 실패하면 False."""
        # UpdateLayeredWindow는 '알파를 미리 곱한(premultiplied) BGRA' 형식을 받는다
        r, g, b, a = img.convert("RGBa").split()
        data = self.Image.merge("RGBA", (b, g, r, a)).tobytes()
        return self._update(data, alpha)

    ROLL_TRAVEL = 1.1   # 롤링: 굴러가는 거리 (글자 크기의 배수)

    def _roll_mask(self, roll, font):
        """롤링 중인 글자 모양 마스크. roll은 DigitRoller.update가 준 목록.
        숫자 칸 너비를 모두 같게 해서 굴러가는 동안 옆 글자가 좌우로 흔들리지 않게 한다."""
        mask = self.Image.new("L", (self.w, self.h), 0)
        d = self.ImageDraw.Draw(mask)
        digit_w = max(font.getlength(ch) for ch in "0123456789")
        widths = [digit_w if new.isdigit() else font.getlength(new) for _, new, _ in roll]
        x, y, travel = (self.w - sum(widths)) / 2, self.h / 2, self.ROLL_TRAVEL * font.size
        for (old, new, e), cell_w in zip(roll, widths):
            cx = x + cell_w / 2
            if e is None:
                d.text((cx, y), new, font=font, fill=255, anchor="mm")
            else:   # 옛 숫자는 위로 올라가며 흐려지고, 새 숫자는 아래에서 올라오며 진해짐
                show = min(1.0, max(0.0, e))
                if old and show < 1:
                    d.text((cx, y - travel * e), old, font=font, fill=round(255 * (1 - show)), anchor="mm")
                d.text((cx, y + travel * (1 - e)), new, font=font, fill=round(255 * show), anchor="mm")
            x += cell_w
        return mask

    def compose(self, text, bg, fg, progress=0.0, phase=0.0, wave=True, glow=None, fx=None, roll=None,
                photo=None, size=1.0, bg_alpha=1.0, font_alpha=1.0):
        """알약 + 글자 그림(RGBA)을 만든다. 창에 올리지는 않음 (설정 창 미리보기에서도 씀).

        progress(0~1): 진행도 게이지. 알약 바탕이 왼쪽부터 글자색(fg)으로 차오르고,
        게이지와 겹친 글자 부분은 원래 바탕색(bg)으로 그려 계속 읽히게 한다.
        phase: 물결 움직임 위치 (시간에 따라 바꿔 주면 경계가 물처럼 일렁인다).
        wave: False면 물결 없이 곧은 경계로 차오른다.
        glow(0~1): 빛 번짐. 위젯 그림을 흐린 것 위에 원래 그림을 이 비율만큼 겹치기를 반복해
        게이지·글자가 뿌옇게 번져 보이게 한다. 작을수록 많이 번진다. None이면 끔.
        fx: 퇴근 효과 재생 중이면 게이지 경계 {"edge", "tilt", "ripple"} (px). 주면 progress·wave는 무시.
        roll: 롤링을 켰으면 DigitRoller.update의 결과. 주면 text 대신 이걸 그림.
        photo: 사진 테마면 photo_layers의 결과. 주면 bg·fg 대신 사진과 거기 맞는 글자색으로 그림.
        size: 폰트 사이즈 (1이 100%, font_at 참고).
        bg_alpha, font_alpha(0~1): 배경(게이지·사진 포함)과 글자의 투명도. 위젯 투명도와 별개로 그림 자체에 들어감.
        """
        Image, w, h = self.Image, self.w, self.h
        if fx is not None:
            gauge = self._wave_mask(fx["edge"], phase, tilt=fx["tilt"], ripple=fx["ripple"])
        else:
            gauge = self._wave_mask(progress * w, phase, wave)

        # 바탕: 게이지(물결) 부분은 글자색 알약, 나머지는 바탕색 알약
        halo_color = None   # 사진 테마에서 글자 둘레에 깔 색
        if photo is not None:   # 사진 테마: 사진은 그대로 두고 지난 만큼 투명한 물(또는 진행도 배경 사진)이 참
            img = self._draw_liquid(photo, gauge, glow)
            # 글자색은 한 가지. 진행도 배경 사진이 있으면 그 위의 글자는 그 사진에 맞는 색으로
            over = photo["gauge"] if photo["gauge"] and photo["liquid"] is not None else photo
            bg, fg = over["text"], photo["text"]
            halo_color = Image.composite(Image.new("RGBA", (w, h), over["halo"]),
                                         Image.new("RGBA", (w, h), photo["halo"]), gauge)
        else:
            img = Image.composite(self._background(fg), self._background(bg), gauge)

        # 글자: 모양만 먼저 그린 뒤, 게이지 위는 바탕색 / 나머지는 글자색으로 칠한다
        if roll is not None:
            text_mask = self._roll_mask(roll, self.font_at(size))
        else:
            text_mask = Image.new("L", (w, h), 0)
            self.ImageDraw.Draw(text_mask).text((w / 2, h / 2), text, font=self.font_at(size),
                                                fill=255, anchor="mm")
        if photo is not None and glow is not None:
            # 사진 테마의 빛 번짐: 사진은 _draw_liquid에서 따로 번졌으니 여기서는 글자만 (아래의 그림 전체 번짐 대신)
            blur, sharp = self.ImageFilter.GaussianBlur(self.GLOW_RADIUS), self.GLOW_PHOTO_TEXT_SHARP
            spread = text_mask
            for _ in range(self.GLOW_STEPS):
                spread = Image.blend(spread.filter(blur), text_mask, glow)
            text_mask = Image.blend(spread, text_mask, sharp)
            glow = None
        if bg_alpha < 1 or font_alpha < 1:
            return self._compose_layers(img, text_mask, Image.composite(
                Image.new("RGBA", (w, h), bg), Image.new("RGBA", (w, h), fg), gauge), glow, halo_color, bg_alpha, font_alpha)
        if photo is not None:   # 복잡한 사진 위에서도 읽히게 글자 둘레에 반대색을 은은하게 깖
            halo = text_mask.filter(self.ImageFilter.GaussianBlur(2)).point(lambda v: min(170, v * 2))
            alpha = img.getchannel("A")
            img.paste(halo_color, (0, 0), halo)
            img.putalpha(alpha)
        text_color = Image.composite(Image.new("RGBA", (w, h), bg),
                                     Image.new("RGBA", (w, h), fg), gauge)
        if glow is None:
            img.paste(text_color, (0, 0), text_mask)
        else:
            # 글자는 게이지보다 덜 번지게: 조금 옅은 글자를 번지게 한 뒤, 옅게 한 만큼 선명한 글자를 덧그린다
            sharp = self.GLOW_TEXT_SHARP
            img.paste(text_color, (0, 0), text_mask.point(lambda v: round(v * (1 - sharp))))
            # 빛 번짐: (흐린 그림 위에 원래 그림을 glow만큼 겹치기)를 반복 → 밝은 부분이 주변으로 번짐.
            # 알약 밖(투명한 곳)의 검은색이 섞여 들지 않도록 알파를 곱한(RGBa) 상태로 흐린다
            blur = self.ImageFilter.GaussianBlur(self.GLOW_RADIUS)
            src, mask = img.convert("RGB"), img.getchannel("A")
            state = img
            for _ in range(self.GLOW_STEPS):
                blurred = state.convert("RGBa").filter(blur).convert("RGBA").convert("RGB")
                state = Image.blend(blurred, src, glow)
                state.putalpha(mask)
            img = state
            img.paste(text_color, (0, 0), text_mask.point(lambda v: round(v * sharp)))
        return img

    def _compose_layers(self, img, text_mask, text_color, glow, halo_color, bg_alpha, font_alpha):
        """배경과 글자의 투명도가 다를 때의 compose 뒷부분: 둘을 따로 완성해 각자의 투명도로 겹친다.
        img: 글자 없는 배경, 나머지는 compose의 중간 결과."""
        from PIL import ImageChops
        Image, shape = self.Image, img.getchannel("A")

        def layer(color, mask):   # color(RGBA 그림)를 mask만큼만 보이게. 알약 밖으로는 나가지 않음
            out = color.copy()
            out.putalpha(ImageChops.multiply(mask, shape))
            return out

        text = layer(text_color, text_mask)
        if glow is not None:   # 빛 번짐: 배경과 글자를 각각 번지게 (compose와 같은 방법)
            blur, sharp = self.ImageFilter.GaussianBlur(self.GLOW_RADIUS), self.GLOW_TEXT_SHARP

            def spread(src):
                state = src = src.convert("RGBa")
                for _ in range(self.GLOW_STEPS):
                    state = Image.blend(state.filter(blur), src, glow)
                return state.convert("RGBA")

            # 배경은 알약 밖의 투명한 곳이 섞여 가장자리가 옅어지므로 원래 모양으로 되돌림
            img = spread(img)
            soft = spread(layer(text_color, text_mask.point(lambda v: round(v * (1 - sharp)))))
            text = layer(soft, soft.getchannel("A"))
            text.alpha_composite(layer(text_color, text_mask.point(lambda v: round(v * sharp))))
        # 배경이 0%여도 1/255은 남긴다: 완전히 투명한 곳은 Windows가 클릭을 통과시켜 우클릭·드래그가 안 됨
        img.putalpha(shape.point(lambda v: max(1, round(v * bg_alpha)) if v else 0))
        if halo_color is not None:   # 글자 둘레 색은 사진 위에서 읽히게 하는 것이라 사진이 옅어지면 같이 옅어짐
            halo = text_mask.filter(self.ImageFilter.GaussianBlur(2)).point(
                lambda v: round(min(170, v * 2) * bg_alpha * font_alpha))
            img.alpha_composite(layer(halo_color, halo))
        text.putalpha(text.getchannel("A").point(lambda v: round(v * font_alpha)))
        img.alpha_composite(text)
        return img

    def _update(self, data, alpha):
        ctypes, wintypes = self.ctypes, self.wintypes
        u, g = self.user32, self.gdi32

        class BITMAPINFOHEADER(ctypes.Structure):
            _fields_ = [("biSize", wintypes.DWORD), ("biWidth", ctypes.c_long),
                        ("biHeight", ctypes.c_long), ("biPlanes", wintypes.WORD),
                        ("biBitCount", wintypes.WORD), ("biCompression", wintypes.DWORD),
                        ("biSizeImage", wintypes.DWORD), ("biXPelsPerMeter", ctypes.c_long),
                        ("biYPelsPerMeter", ctypes.c_long), ("biClrUsed", wintypes.DWORD),
                        ("biClrImportant", wintypes.DWORD)]

        class BLENDFUNCTION(ctypes.Structure):
            _fields_ = [("BlendOp", ctypes.c_ubyte), ("BlendFlags", ctypes.c_ubyte),
                        ("SourceConstantAlpha", ctypes.c_ubyte), ("AlphaFormat", ctypes.c_ubyte)]

        AC_SRC_OVER, AC_SRC_ALPHA, ULW_ALPHA = 0, 1, 2
        bmi = BITMAPINFOHEADER(ctypes.sizeof(BITMAPINFOHEADER), self.w, -self.h, 1, 32, 0,
                               0, 0, 0, 0, 0)   # 높이가 음수 = 위에서 아래 순서
        screen = u.GetDC(None)
        mem = g.CreateCompatibleDC(screen)
        bits = ctypes.c_void_p()
        bmp = g.CreateDIBSection(mem, ctypes.byref(bmi), 0, ctypes.byref(bits), None, 0)
        try:
            if not bmp or not bits:
                return False
            ctypes.memmove(bits, data, len(data))
            old = g.SelectObject(mem, bmp)
            size = wintypes.SIZE(self.w, self.h)
            src = wintypes.POINT(0, 0)
            blend = BLENDFUNCTION(AC_SRC_OVER, 0, int(alpha * 255), AC_SRC_ALPHA)
            # 위치 인자(pptDst)는 None → 창의 현재 위치 그대로 (드래그 이동은 Tk가 처리)
            ok = u.UpdateLayeredWindow(self.hwnd, screen, None, ctypes.byref(size), mem,
                                       ctypes.byref(src), 0, ctypes.byref(blend), ULW_ALPHA)
            g.SelectObject(mem, old)
            return bool(ok)
        finally:
            if bmp:
                g.DeleteObject(bmp)
            g.DeleteDC(mem)
            u.ReleaseDC(None, screen)


def menu_icon(root, name, color):
    """우클릭 메뉴 항목 앞의 작은 아이콘(16px, 바탕 투명). name: "lock"(자물쇠) / "gear"(톱니바퀴) / "power"(전원)."""
    from PIL import Image, ImageDraw, ImageTk
    size, k = 16, 8   # 8배로 크게 그린 뒤 줄여서 매끈하게
    mask = Image.new("L", (size * k, size * k), 0)
    d = ImageDraw.Draw(mask)
    width = round(1.4 * k)

    def line(points):
        points = [(x * k, y * k) for x, y in points]
        d.line(points, fill=255, width=width, joint="curve")
        for x, y in (points[0], points[-1]):   # 끝을 둥글게
            d.ellipse((x - width / 2, y - width / 2, x + width / 2, y + width / 2), fill=255)

    def around(cx, cy, radius, start, end, step=5):
        """원호 위의 점들 (도 단위, 0도가 위쪽이고 시계 방향)."""
        return [(cx + radius * math.sin(math.radians(a)), cy - radius * math.cos(math.radians(a)))
                for a in range(start, end + 1, step)]

    if name == "lock":
        d.rounded_rectangle((3 * k, 7 * k, 13 * k - 1, 14 * k - 1), radius=round(1.6 * k), fill=255)
        line([(5.2, 7.5)] + around(8, 5, 2.8, -90, 90) + [(10.8, 7.5)])
        d.ellipse((7 * k, 9.5 * k, 9 * k, 11.5 * k), fill=0)   # 열쇠 구멍
    elif name == "gear":
        points = []
        for tooth in range(8):   # 톱니 8개: 안쪽 원 → 바깥쪽 → 다시 안쪽. 속은 채우고 가운데 구멍만 (작아서 선으로 그리면 복잡해 보임)
            for angle, radius in ((-14, 5.2), (-9, 7), (9, 7), (14, 5.2)):
                points += around(8, 8, radius, tooth * 45 + angle, tooth * 45 + angle)
        d.polygon([(x * k, y * k) for x, y in points], fill=255)
        d.ellipse((5.6 * k, 5.6 * k, 10.4 * k, 10.4 * k), fill=0)
    elif name == "power":
        line(around(8, 8.6, 5.4, 38, 322, 4))
        line([(8, 2.2), (8, 7.6)])
    icon = Image.new("RGBA", mask.size, color)
    icon.putalpha(mask)
    return ImageTk.PhotoImage(icon.resize((size, size), Image.BOX), master=root)


class PopupMenu:
    """우클릭 메뉴. tk.Menu 대신 테두리 없는 창에 항목을 직접 그린다.

    Windows 기본 팝업 메뉴(tk.Menu)는 색·여백·모서리를 바꿀 수 없어 옛날 모양으로 보이므로,
    위젯의 다크/라이트 모드 색에 맞춘 메뉴를 직접 만든다. 하위 메뉴도 같은 클래스를 쓴다.

    items: 항목 dict 목록
      {"type": "command", "label": ..., "command": 함수, "enabled": True}
      {"type": "check",   "label": ..., "checked": bool, "command": 함수}   (선택된 항목에 ✓)
        "icon": 이름을 주면 글자 앞에 menu_icon 그림 (check 항목은 선택됐을 때만 ✓ 대신)
      {"type": "submenu", "label": ..., "items": [...]}
      {"type": "separator"}
    """
    PALETTES = UI_COLORS
    FONT = ("Pretendard", 10)
    DESC_FONT = ("Pretendard", 8)   # 항목 아래 작은 설명 글씨
    ROW_H, SEP_H, PAD_Y = 30, 9, 4
    DESC_H = 15                     # 설명이 있는 항목은 이만큼 더 높게
    CHECK_W, ARROW_W, MIN_W = 30, 30, 150

    def __init__(self, root, items, theme, parent=None, on_close=None):
        self.root, self.items, self.theme = root, items, theme
        self.c = self.PALETTES[theme]
        self.parent, self.on_close = parent, on_close
        self.win = None
        self.rows = {}           # 항목 번호 → {"item", "paint": 색을 바꿀 위젯들, "widgets": 이벤트 받을 위젯들}
        self.active = None       # 마우스가 올라가 있는 항목 번호
        self.child = None        # 열려 있는 하위 메뉴
        self.child_index = None

    # ---------- 열기 / 닫기 ----------
    def open(self, x, y, flip_x=None):
        """(x, y)에 메뉴를 띄운다. 화면 오른쪽을 넘으면 flip_x(하위 메뉴: 부모 왼쪽 끝) 기준 왼쪽으로 펼친다."""
        c = self.c
        win11 = is_windows11()   # Windows 11은 둥근 모서리 + 시스템 테두리를 쓰고, 그 외는 1px 테두리를 직접 그림
        win = self.win = tk.Toplevel(self.root, bg=c["bg"], highlightthickness=0 if win11 else 1,
                                     highlightbackground=c["border"], highlightcolor=c["border"])
        win.withdraw()
        win.overrideredirect(True)
        win.attributes("-topmost", True)

        font = tkfont.Font(root=self.root, font=self.FONT)
        self.desc_font = tkfont.Font(root=self.root, font=self.DESC_FONT)
        labels = [it["label"] for it in self.items if it["type"] != "separator"]
        descs = [it["desc"] for it in self.items if it.get("desc")]
        width = max(self.MIN_W,
                    self.CHECK_W + max(map(font.measure, labels), default=0) + self.ARROW_W,
                    self.CHECK_W + max(map(self.desc_font.measure, descs), default=0) + 14)

        body = tk.Frame(win, bg=c["bg"])
        body.pack(pady=self.PAD_Y)
        for i, item in enumerate(self.items):
            if item["type"] == "separator":
                sep = tk.Frame(body, width=width, height=self.SEP_H, bg=c["bg"])
                sep.pack()
                tk.Frame(sep, height=1, bg=c["border"]).place(x=10, rely=0.5, relwidth=1, width=-20)
            else:
                self._add_row(body, i, item, width, font)

        # 화면(작업표시줄 제외) 밖으로 나가지 않게 위치 조정
        win.update_idletasks()
        w, h = win.winfo_reqwidth(), win.winfo_reqheight()
        left, top, right, bottom = monitor_workarea(self.root, x, y)
        if x + w > right:
            x = flip_x - w if flip_x is not None else x - w
        if y + h > bottom:
            y = y - h if self.parent is None else bottom - h   # 기본 메뉴는 커서 위쪽으로 펼침
        x, y = max(left, x), max(top, y)
        win.geometry(f"+{x}+{y}")
        win.deiconify()
        win.lift()
        win.bind("<Escape>", lambda e: self.close_all())
        if win11:
            win.update_idletasks()
            style_popup_window(int(win.wm_frame(), 16), c["border"])
        if self.parent is None:
            win.focus_force()   # Esc로 닫을 수 있도록

    def _add_row(self, body, i, item, width, font):
        c = self.c
        fg = c["fg"] if item.get("enabled", True) else c["dim"]
        desc = item.get("desc")
        row = tk.Frame(body, width=width, height=self.ROW_H + (self.DESC_H if desc else 0), bg=c["bg"])
        row.pack()
        inner = tk.Frame(row, bg=c["bg"])   # 마우스를 올리면 칠해지는 영역 (좌우 4px 안쪽)
        inner.place(x=4, y=1, relwidth=1, width=-8, relheight=1, height=-2)
        line_h = self.ROW_H - 2   # 항목 이름 줄 높이 (설명은 그 아래)
        check = tk.Label(inner, text="✓" if item.get("checked") else "", font=font, bg=c["bg"], fg=fg)
        if item.get("icon") and (item["type"] != "check" or item["checked"]):
            try:
                check.image = menu_icon(self.root, item["icon"], fg)   # 참조를 잡아 두지 않으면 그림이 사라짐
                check.configure(image=check.image, text="")
            except Exception:
                log_error("메뉴 아이콘")   # 못 그려도 메뉴는 떠야 함 (잠금은 ✓로 보임)
        check.place(x=0, y=0, width=self.CHECK_W - 4, height=line_h)
        text = tk.Label(inner, text=item["label"], font=font, bg=c["bg"], fg=fg, anchor="e")
        # 아이콘은 왼쪽, 글자는 오른쪽 끝에 (하위 메뉴 항목은 화살표 자리를 비움)
        text.place(relx=1, x=-26 if item["type"] == "submenu" else -10, y=0, height=line_h, anchor="ne")
        paint = [inner, check, text]
        if desc:
            note = tk.Label(inner, text=desc, font=self.desc_font, bg=c["bg"], fg=c["dim"], anchor="nw")
            note.place(x=self.CHECK_W - 4, y=line_h - 6)
            paint.append(note)
        if item["type"] == "submenu":
            arrow = tk.Label(inner, text="›", font=(self.FONT[0], 13), bg=c["bg"], fg=c["dim"])
            arrow.place(relx=1, x=-26, y=0, width=20, relheight=1)
            paint.append(arrow)
        widgets = [row] + paint
        self.rows[i] = {"item": item, "paint": paint, "widgets": widgets}
        for w in widgets:
            w.bind("<Enter>", lambda e, i=i: self._hover(i))
            w.bind("<Leave>", lambda e, i=i: self.root.after(15, lambda: self._unhover(i)))
            w.bind("<ButtonRelease-1>", lambda e, i=i: self._click(i))

    def close(self):
        if self.child is not None:
            self.child.close()
        if self.win is not None:
            self.win.destroy()
            self.win = None
        if self.parent is not None and self.parent.child is self:
            self.parent.child = self.parent.child_index = None
        if self.on_close is not None:
            callback, self.on_close = self.on_close, None
            callback()

    def close_all(self):
        top = self
        while top.parent is not None:
            top = top.parent
        top.close()

    def contains(self, x, y):
        """화면 좌표 (x, y)가 이 메뉴나 열려 있는 하위 메뉴 위인지."""
        m = self
        while m is not None:
            if m.win is not None:
                wx, wy = m.win.winfo_rootx(), m.win.winfo_rooty()
                if wx <= x < wx + m.win.winfo_width() and wy <= y < wy + m.win.winfo_height():
                    return True
            m = m.child
        return False

    # ---------- 마우스 ----------
    def _pointer_on_row(self, i):
        try:
            x, y = self.root.winfo_pointerxy()
            return self.root.winfo_containing(x, y) in self.rows[i]["widgets"]
        except (KeyError, tk.TclError):
            return False

    def _paint(self, i, on):
        color = self.c["hover"] if on else self.c["bg"]
        for w in self.rows[i]["paint"]:
            w.configure(bg=color)

    def _hover(self, i):
        if self.win is None:
            return
        item = self.rows[i]["item"]
        enabled = item.get("enabled", True)
        if self.active is not None and self.active != i:
            self._paint(self.active, False)
        self.active = i if enabled else None
        if enabled:
            self._paint(i, True)
        if self.child is not None and self.child_index != i:
            self.child.close()
        if enabled and item["type"] == "submenu":
            self._open_child(i)

    def _unhover(self, i):
        if self.win is None or self.active != i:
            return
        if self.child is not None and self.child_index == i:
            return   # 하위 메뉴가 열린 항목은 강조 유지
        if self._pointer_on_row(i):
            return   # 같은 항목 안의 다른 글자 위로 옮겨간 것뿐
        self._paint(i, False)
        self.active = None

    def _click(self, i):
        item = self.rows[i]["item"]
        if self.win is None or not item.get("enabled", True) or not self._pointer_on_row(i):
            return   # 누른 채로 항목 밖에서 뗐으면 취소
        if item["type"] == "submenu":
            self._open_child(i)
            return
        self.close_all()
        item["command"]()

    def _open_child(self, i):
        if self.child is not None:
            if self.child_index == i:
                return
            self.child.close()
        row = self.rows[i]["widgets"][0]
        left = self.win.winfo_rootx()
        self.child = PopupMenu(self.root, self.rows[i]["item"]["items"], self.theme, parent=self)
        self.child_index = i
        self.child.open(left + self.win.winfo_width() - 3, row.winfo_rooty() - self.PAD_Y - 1,
                        flip_x=left + 3)


DEFAULT_ALPHA = 1.0
MIN_ALPHA, MAX_ALPHA = 0.1, 1.0


def load_config():
    try:
        with open(CONFIG_PATH, encoding="utf-8") as f:
            data = json.load(f)
            return data if isinstance(data, dict) else {}
    except (OSError, ValueError):
        return {}


def save_config(**values):
    """설정을 저장한다. 임시 파일에 다 쓴 뒤 한 번에 바꿔치기해서,
    쓰는 도중 전원이 꺼지거나 PC가 강제 종료돼도 config.json이 반쯤 쓰인 채로 깨지지 않게 한다
    (깨지면 다음 실행 때 시간표·설정이 전부 기본값으로 돌아감)."""
    data = load_config()
    data.update(values)
    tmp = CONFIG_PATH + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False)
        f.flush()
        os.fsync(f.fileno())   # 디스크에 실제로 기록된 뒤에 바꿔치기
    os.replace(tmp, CONFIG_PATH)   # 같은 폴더 안에서는 한 번에 바뀜 (옛 파일 아니면 새 파일)


def clamp_alpha(value, low=MIN_ALPHA):
    try:
        value = float(value)
        if not math.isfinite(value):   # NaN·무한대는 기본값으로
            return DEFAULT_ALPHA
        # 소수 셋째 자리까지 (설정 창 슬라이더를 끊김 없이 움직일 수 있게. 0.1% 단위)
        return round(min(MAX_ALPHA, max(low, value)), 3)
    except (TypeError, ValueError):
        return DEFAULT_ALPHA


MIN_FONT_SIZE = 0.5   # 폰트 사이즈: 1(기본 크기, 가장 큼) ~ 0.5배


def clamp_font_size(value):
    try:
        value = float(value)
        return round(min(1.0, max(MIN_FONT_SIZE, value)), 3) if math.isfinite(value) else 1.0
    except (TypeError, ValueError):
        return 1.0


def parse_time(text):
    """'18:00' 형식 문자열을 (시, 분)으로 변환. 잘못된 형식이면 None.
    문자열이 아니어도 None (설정 파일을 손으로 고쳐 1800·null 등이 들어가도 꺼지지 않게)."""
    if not isinstance(text, str):
        return None
    try:
        t = datetime.strptime(text.strip(), "%H:%M")
        return t.hour, t.minute
    except ValueError:
        return None


def normalize_time(text):
    """느슨하게 입력한 시간을 'HH:MM'으로 바꾼다. 알아볼 수 없으면 None.
    예) '9' → 09:00, '18' → 18:00, '930' → 09:30, '0900' → 09:00, '9:5' → 09:05, '18:00' → 18:00"""
    s = text.strip().replace(" ", "")
    if s.isdigit():
        if len(s) <= 2:
            h, m = int(s), 0
        elif len(s) == 3:
            h, m = int(s[0]), int(s[1:])
        elif len(s) == 4:
            h, m = int(s[:2]), int(s[2:])
        else:
            return None
    else:
        a, sep, b = s.partition(":")
        if not (sep and a.isdigit() and b.isdigit() and 1 <= len(a) <= 2 and 1 <= len(b) <= 2):
            return None
        h, m = int(a), int(b)
    if 0 <= h <= 23 and 0 <= m <= 59:
        return "%02d:%02d" % (h, m)
    return None


class Cat:
    """위젯 위에 사는 회갈색 줄무늬 고양이의 움직임과 그림. 위젯과 설정 창 미리보기가 하나씩 따로 가진다.

    머리와 몸이 한 덩어리인 통통한 고양이 한 마리의 윤곽(SHAPES)만 정해 두고, 동작마다 그 윤곽을
    누르고·늘이고·기울여서 그리므로 어떤 동작에서도 같은 모습이고 이어서 움직인다.
    y는 바닥(알약 윗면)에서 잰 값. 작게 보이는 그림이라 단순한 면과 굵은 선으로만 그린다."""
    W, H, GROUND, LEFT = 124, 120, 74, 23   # 그림 크기, 그림 안에서 바닥의 y, 왼쪽 여백 (바닥 아래는 알약과, 매달렸을 때의 다리·꼬리 자리)
    BODY_W, BODY_H = 64, 44     # 얌전히 있을 때 차지하는 크기 (나머지는 매달려 날리거나 팔을 뻗을 때 씀)
    PILL_H, PILL_RIGHT = 32 / 1.4, 64 + 32 / 1.4 / 3   # 알약의 높이와 오른쪽 끝 (CatWindow가 놓는 자리 기준)
    SIZE = 1.4                  # 위젯 높이가 32px일 때 위 좌표 1이 몇 px인지
    SS = 4                      # 이만큼 크게 그린 뒤 줄여서 가장자리를 부드럽게
    FUR, STRIPE, CREAM = "#9C8886", "#77615F", "#FBF3E0"   # 털, 줄무늬, 얼굴 가운데·배·발
    LINE, EDGE = "#1D1D1D", 1.35                  # 굵은 테두리와 눈·코·입, 테두리 굵기
    PINK = "#F2886C"                              # 귀 안쪽, 볼, 발바닥, 혀
    STAR, STAR_EDGE = "#FFD24A", "#8A6410"
    # 윤곽을 적은 좌표 → 그림 좌표: 1이 UNIT, (PIVOT, FLOOR)가 바닥의 PIVOT_X에 옴 (두 앞발 사이)
    UNIT, PIVOT, FLOOR, PIVOT_X = 0.0255, 1335, 1650, 39
    SHAPES = {   # 지나가는 점들. 사이는 부드러운 곡선으로 이음
        "tail": [(262, 1066), (180, 1105), (95, 1180), (42, 1280), (27, 1380), (50, 1480), (120, 1590), (220, 1670),
                 (340, 1720), (475, 1737), (580, 1720), (660, 1665), (693, 1585), (688, 1515), (655, 1450), (600, 1408), (530, 1390)],
        "body": [(1020, 80), (1120, 47), (1250, 35), (1380, 48), (1480, 85), (1553, 128), (1660, 205), (1760, 298),
                 (1860, 430), (1918, 560), (1942, 690), (1980, 830), (1998, 1000), (1982, 1150), (1925, 1280), (1830, 1390),
                 (1735, 1455), (1600, 1530), (1330, 1530), (1120, 1595), (900, 1604), (800, 1597), (690, 1578), (600, 1500),
                 (450, 1378), (385, 1335), (330, 1265), (298, 1170), (275, 1050), (280, 915), (320, 790), (395, 655), (500, 550), (610, 488)],
        "ear": [(617, 555), (628, 370), (665, 205), (712, 105), (755, 48), (860, 46), (960, 80), (1035, 125), (1088, 172)],
        "ear_in": [(806, 146), (770, 260), (757, 378), (880, 325), (985, 243), (900, 180)],
        "far_ear": [(1540, 130), (1620, 72), (1700, 38), (1770, 28), (1815, 105), (1836, 210), (1828, 330), (1760, 330)],
        "far_in": [(1640, 180), (1695, 140), (1757, 105), (1768, 195), (1782, 285), (1712, 240)],
        "cream": [(1395, 587), (1460, 603), (1495, 635), (1560, 735), (1650, 830), (1718, 900), (1775, 1000), (1800, 1130),
                  (1795, 1240), (1762, 1350), (1740, 1480), (1540, 1640), (1128, 1660), (700, 1640), (500, 1450), (345, 1290),
                  (360, 1258), (450, 1295), (550, 1308), (680, 1285), (800, 1200), (880, 1100), (950, 980), (1030, 880),
                  (1130, 815), (1210, 745), (1270, 650), (1320, 605)],
        "side": [(495, 540), (520, 720), (560, 860), (620, 965), (655, 1045), (640, 1080), (600, 1090), (540, 1065), (455, 980),
                 (400, 890), (345, 770), (400, 620)],
        "hip": [(295, 1090), (400, 1170), (490, 1215), (520, 1255), (500, 1293), (440, 1285), (350, 1255), (300, 1200)],
        "paw1": [(922, 1443), (945, 1515), (985, 1580), (1050, 1637), (1128, 1655), (1205, 1638), (1262, 1580), (1282, 1505), (1267, 1430)],
        "paw2": [(1347, 1405), (1356, 1460), (1390, 1535), (1460, 1592), (1540, 1607), (1620, 1590), (1690, 1535), (1735, 1460), (1747, 1370)],
    }
    WAKE_SEC, DOZE_SEC = 0.35, 1.2   # 일어나는 시간, 다시 잠드는 시간
    AWAKE_SEC = 20.0                 # 마우스가 떠난 뒤(아무 행동이 없을 때) 깨어 있는 시간
    STRETCH_SEC = 5.5                # 기지개 길이
    HUNT_RANGE, BORED_SEC = 62, 5.0  # 커서를 잡으려고 하는 거리(좌표 단위), 커서가 가만있으면 흥미를 잃는 시간
    GROOM_AFTER, GROOM_SEC = 3.0, 4.0   # 커서가 위젯 위에 가만있으면 그루밍을 시작하는 시간, 그 길이
    IDLE_SEC = (45, 120)             # 아무 일 없이 이만큼(이 사이에서 무작위) 지나면 혼자 행동함 (밥, 산책, 앞발 핥기, 뒹굴기)
    LIVELY_SEC = (8, 20)             # 퇴근이 가까워 잠들지 않는 동안(lively)의 행동 사이 간격
    ACTS = {"walk": 60, "lick": 25, "roll": 10, "eat": 5}   # 혼자 하는 행동을 고를 비중(%)
    EAT_SEC, LICK_SEC, ROLL_SEC, WALK_SPEED = 9.0, 6.0, 7.0, 15   # 밥 먹기·앞발 핥기·뒹굴기의 길이, 걷는 속도(1초에 좌표 단위로)
    BOWL, BOWL_BAND, FOOD = "#5C8FD6", "#A9C8F0", "#A8703F"   # 밥그릇, 그 띠, 사료
    DIZZY_SEC = 2.8                  # 어지러워하는 시간
    BREATH_SEC, BREATH_FRAMES = 4.5, 36   # 자면서 숨 쉬는 한 번의 길이, 그 장면 수 (한 번 그린 장면은 다시 씀)

    def __init__(self, scale):
        from PIL import Image, ImageDraw
        self.Image, self.ImageDraw = Image, ImageDraw
        self.scale = scale = scale * self.SIZE
        self.w, self.h = round(self.W * scale), round(self.H * scale)
        self.ground = round(self.GROUND * scale)
        self.left, self.body_w, self.body_h = (round(v * scale) for v in (self.LEFT, self.BODY_W, self.BODY_H))
        self.shapes = {name: self._smooth(pts, name in ("ear_in", "far_in", "cream", "side", "hip"))
                       for name, pts in self.SHAPES.items()}
        self.up = 0.0                 # 0 자는 중 ~ 1 앉아서 깨어 있음
        self.awake_until = self.stretch_at = -1e9
        self.time = time.monotonic()
        self.roam = None              # 산책할 수 있는 범위(제자리에서 잰 px의 왼쪽, 오른쪽 끝). None이면 혼자 행동하지 않음
        self.x, self.face = 0.0, 1.0  # 제자리에서 걸어간 거리(px) / 1 오른쪽을 봄 ~ -1 왼쪽을 봄
        self.act, self.act_at, self.path = None, 0.0, []   # 혼자 하는 행동("eat", "lick", "roll", "walk"), 시작한 시각, 걸어갈 곳들
        self.lively = False           # 잠들지 않고 계속 혼자 노는 중인지 (set_lively)
        self.walk = self.roll = 0.0   # 걷는 정도 0~1 / 뒹굴어 누운 정도 0~1
        self.next_act = self._next(self.time)
        self._naps = {}               # 자는 장면 번호 → 그림
        self.hunt = self.pet = self.groom = self.cling = 0.0   # 하고 있는 행동의 정도 0~1
        self.pointer, self.moved_at = None, -1e9     # 지난번 커서 위치, 커서가 마지막으로 움직인 시각
        self.dragging = False
        self.pos = self.seen = (0, 0)                # 끄는 중의 위젯 위치 / 지난번에 본 위치
        self.lag, self.lag_vel = [0.0, 0.0], [0.0, 0.0]   # 매달린 몸이 날리는 방향·세기, 그 변하는 속도
        self.turns, self.last_dir, self.dizzy_until = 0.0, 0, -1e9   # 좌우로 흔들린 횟수(서서히 줄어듦)

    @staticmethod
    def _smooth(pts, closed, n=4):
        """점들을 지나는 부드러운 곡선(Catmull-Rom)의 점 목록."""
        get = (lambda i: pts[i % len(pts)]) if closed else (lambda i: pts[max(0, min(len(pts) - 1, i))])
        out = []
        for i in range(len(pts) if closed else len(pts) - 1):
            a, b, c, e = (get(i + k) for k in (-1, 0, 1, 2))
            for j in range(n):
                t = j / n
                out.append(tuple(0.5 * (2 * q + (r - p) * t + (2 * p - 5 * q + 4 * r - o) * t * t + (3 * q - p - 3 * r + o) * t ** 3)
                                 for p, q, r, o in zip(a, b, c, e)))
        return out if closed else out + [pts[-1]]

    @property
    def busy(self):
        """자는 중이 아니라서 자주 다시 그려야 하는지."""
        now = time.monotonic()
        return self.dragging or self.cling > 0 or self.up > 0 or self.act or now < self.awake_until or now - self.stretch_at < self.STRETCH_SEC

    def stretch(self):
        self.stretch_at = time.monotonic()

    def set_lively(self, on):
        """퇴근이 가까우면 True: 잠들지 않고 혼자 하는 행동을 자주 함."""
        if on != self.lively:
            self.lively = on
            self.next_act = self._next(time.monotonic())

    def _next(self, now):
        """다음에 혼자 행동할 시각."""
        return now + random.uniform(*(self.LIVELY_SEC if self.lively else self.IDLE_SEC))

    def start(self, act):
        """혼자 하는 행동을 시작한다. "eat": 밥 먹기, "lick": 앞발 핥기, "roll": 뒹굴기, "walk": 알약 위 산책."""
        self.act, self.act_at = act, time.monotonic()
        if act == "walk":
            self.path = [*random.sample(self.roam, 2), 0]   # 양 끝을 들렀다가 제자리로

    def _idle(self, now, dt, touched):
        """혼자 하는 행동. touched(커서나 위젯이 움직여 반응할 일이 있음)면 바로 그만둔다."""
        if touched:
            self.act = None
        if self.act is None and (touched or self.next_act < now - 60):   # 잠자기 모드에서 막 깨어났을 때도 다시 셈
            self.next_act = self._next(now)
        if self.act is None and self.roam and now >= self.next_act:
            acts = [a for a in self.ACTS if a != "walk" or self.roam[1] - self.roam[0] > 12 * self.scale]   # 걸을 자리가 없으면 산책은 뺌
            self.start(random.choices(acts, [self.ACTS[a] for a in acts])[0])
        goal, walking = 1.0, False
        if self.act == "walk" and self.up == 1:
            way = self.path[0] - self.x
            goal = -1.0 if way < 0 else 1.0
            if abs(self.face - goal) < 0.05:     # 돌아선 다음에 걸음
                walking, step = True, self.WALK_SPEED * self.scale * dt
                self.x = self.path[0] if abs(way) <= step else self.x + math.copysign(step, way)
                if self.x == self.path[0]:
                    self.path.pop(0)
                    if not self.path:
                        self.act = None
        elif self.act not in (None, "walk") and now - self.act_at > {"eat": self.EAT_SEC, "lick": self.LICK_SEC, "roll": self.ROLL_SEC}[self.act]:
            self.act = None
        elif self.cling > 0:                     # 매달리는 동안 제자리로
            self.x = math.copysign(max(0.0, abs(self.x) - 250 * self.scale * dt), self.x)
        if self.act:
            self.awake_until = now + 8           # 끝나고 조금 있다가 다시 잠듦
            self.next_act = self._next(now)
        self.face += max(-dt / 0.12, min(dt / 0.12, goal - self.face))
        rolling = self.act == "roll" and self.up == 1 and now - self.act_at < self.ROLL_SEC - 1.0
        self.roll = min(1.0, self.roll + dt / 0.9) if rolling else max(0.0, self.roll - dt / (0.9 if self.act else 0.3))
        self.walk = min(1.0, self.walk + dt / 0.2) if walking else max(0.0, self.walk - dt / 0.2)

    def drag(self, x, y):
        """위젯을 끄는 중. (x, y)는 위젯 위치(px)."""
        if not self.dragging:
            self.dragging, self.seen = True, self.pos if self.cling > 0 else (x, y)
        self.pos = (x, y)

    def drop(self):
        """위젯을 놓음."""
        self.dragging = False

    def _swing(self, now, dt):
        """매달린 몸이 끌리는 반대쪽으로 날리다가, 멈추면 출렁이며 돌아온다 (감쇠 진동하는 추)."""
        vx, vy = ((a - b) / dt / self.scale / 420 for a, b in zip(self.pos, self.seen)) if dt > 0 else (0, 0)
        self.seen = self.pos
        size = math.hypot(vx, vy)
        if size > 1:
            vx, vy = vx / size, vy / size
        steps = max(1, math.ceil(dt * 200))
        w = 2 * math.pi * 2.6
        for _ in range(steps):
            for i, goal in enumerate((-vx, -vy)):
                self.lag_vel[i] += (w * w * (goal - self.lag[i]) - 2 * 0.38 * w * self.lag_vel[i]) * dt / steps
                self.lag[i] += self.lag_vel[i] * dt / steps
        # 좌우로 여러 번 세게 흔들리면 놓은 뒤에 어지러움
        self.turns = max(0.0, self.turns - 0.8 * dt)
        way = 0 if abs(vx) < 0.5 else 1 if vx > 0 else -1
        if way and way != self.last_dir:
            self.turns += 1 if self.last_dir else 0
            self.last_dir = way
        hold = self.dragging or (self.cling > 0 and math.hypot(*self.lag) > 0.3)
        self.cling = min(1.0, self.cling + dt / 0.12) if hold else max(0.0, self.cling - dt / 0.3)
        if not self.dragging and self.turns >= 4:
            self.dizzy_until, self.turns = now + self.DIZZY_SEC, 0.0
        if self.cling == 0:
            self.lag, self.lag_vel, self.last_dir = [0.0, 0.0], [0.0, 0.0], 0

    def image(self, pointer=None, on_pill=False):
        """지금 모습(RGBA). pointer: 그림 왼쪽 위에서 잰 커서 위치(px, 모르면 None), on_pill: 커서가 위젯(알약) 위에 있는지."""
        now = time.monotonic()
        dt, self.time = min(0.2, now - self.time), now
        t = now - self.stretch_at
        reach = 0.0
        if t < self.STRETCH_SEC:
            reach = max(0.0, min(1.0, t / 0.7, (self.STRETCH_SEC - t) / 0.7))

        # 커서가 어디에 있고 움직이는지
        speed, mx, my = 0.0, 0.0, 0.0
        over = above = False
        if pointer is not None:
            mx, my = pointer[0] / self.scale - self.LEFT, pointer[1] / self.scale - self.GROUND
            if self.pointer is not None and dt > 0:
                speed = math.hypot(mx - self.pointer[0], my - self.pointer[1]) / dt
            if self.pointer is None or speed > 8:
                self.moved_at = now
            self.pointer = (mx, my)
            over = 6 < mx < 57 and (-42 if self.up > 0.5 else -36) < my < 0
            above = (not over and not on_pill and my < -4 and math.hypot(mx - 34, my + 22) < self.HUNT_RANGE)
        else:
            self.pointer = None
        still = now - self.moved_at

        if self.dragging or self.cling > 0:
            self._swing(now, dt)
        dizzy = now < self.dizzy_until
        calm = reach == 0 and self.cling == 0 and not dizzy   # 다른 큰 동작을 하는 중이 아님
        hunting = calm and above and still < self.BORED_SEC

        def move(value, on, rise, fall):
            return min(1.0, value + dt / rise) if on else max(0.0, value - dt / fall)

        self.hunt = move(self.hunt, hunting and self.up > 0.3, 0.25, 0.3)
        self.pet = move(self.pet, calm and over and self.up > 0.6 and still < 0.6, 0.5, 0.8)
        turn = (still - self.GROOM_AFTER) % (self.GROOM_SEC * 2)   # 4초 그루밍, 4초 쉬기
        licking = self.act == "lick" and self.up == 1 and now - self.act_at < self.LICK_SEC - 0.4
        self.groom = move(self.groom, calm and (licking or on_pill and still > self.GROOM_AFTER and turn < self.GROOM_SEC), 0.35, 0.35)

        touched = on_pill or over or hunting or reach > 0 or self.cling > 0 or dizzy or t < self.STRETCH_SEC
        if touched:
            self.awake_until = now + self.AWAKE_SEC
        self._idle(now, dt, touched)
        if self.lively:
            self.awake_until = max(self.awake_until, now + 8)
        if now < self.awake_until:
            self.up = min(1.0, self.up + dt / self.WAKE_SEC)
        else:
            self.up = max(0.0, self.up - dt / self.DOZE_SEC)
        if self.up == 0 and reach == 0:
            n = int(now / self.BREATH_SEC * self.BREATH_FRAMES) % self.BREATH_FRAMES
            if n not in self._naps:
                self._naps[n] = self._draw(0.0, 0.0, n / self.BREATH_FRAMES * self.BREATH_SEC, (0, 0))
            return self._naps[n]
        look = (0, 0)
        if pointer is not None and not self.act:
            look = tuple(max(-1.0, min(1.0, v / 40)) for v in (mx - 40, my + 24))
        left = self.awake_until - now    # 잠들기 직전에 하품
        yawn = math.sin(math.pi * (1.2 - left) / 1.2) if 0 < left < 1.2 and self.up == 1 else 0.0
        meal = None
        if self.act == "eat":      # 그릇이 나타남 → 고개를 숙여 먹고, 중간중간 들어서 씹음 → 만족 → 그릇이 사라짐
            k = now - self.act_at - 0.5
            end = self.EAT_SEC - 0.5
            bite = max(0.0, min(1.0, k / 0.4, (end - 2.0 - k) / 0.4))
            dip = bite * max(0.0, min(1.0, 2.2 * math.sin(2 * math.pi * k / 2.4) + 1.3))
            meal = (max(0.0, min(1.0, k / 0.25, (end - k) / 0.25)), dip, max(0.0, min(1.0, 1 - k / (end - 2.2))), k > end - 1.9)
        img = self._draw(self.up, reach, now, look, hunt=self.hunt, aim=(mx, my), pet=self.pet, groom=self.groom,
                         cling=self.cling, lag=tuple(self.lag), yawn=yawn, dizzy=self.dizzy_until - now if dizzy else 0.0,
                         walk=self.walk, meal=meal, roll=self.roll)
        if self.face < 1:          # 돌아서기: 두 앞발 사이(그림의 가운데)를 축으로 좁아졌다가 뒤집힘
            if self.face < 0:
                img = img.transpose(self.Image.FLIP_LEFT_RIGHT)
            wide = max(round(self.w * 0.15), round(self.w * abs(self.face)))
            if wide < self.w:
                thin = img.convert("RGBa").resize((wide, self.h), self.Image.BILINEAR).convert("RGBA")
                img = self.Image.new("RGBA", (self.w, self.h), (0, 0, 0, 0))
                img.paste(thin, ((self.w - wide) // 2, 0))
        return img

    def _draw(self, up, reach, now, look, hunt=0.0, aim=(0, 0), pet=0.0, groom=0.0, cling=0.0, lag=(0, 0),
              yawn=0.0, dizzy=0.0, walk=0.0, meal=None, roll=0.0):
        """up: 0 자기 ~ 1 깨어 있음, reach: 0 ~ 1 기지개, now: 숨·꼬리·눈 깜빡임에 쓰는 시각, look: 쳐다보는 방향(-1~1).
        hunt·pet·groom·cling·yawn: 사냥·쓰다듬기·그루밍·매달리기·하품의 정도 0~1. aim: 잡으려는 커서 위치,
        lag: 매달린 몸이 날리는 방향과 세기, dizzy: 어지러움이 남은 시간(초), walk: 걷는 정도,
        meal: 밥 먹는 중이면 (그릇이 나타난 정도, 고개를 숙인 정도, 남은 사료, 다 먹고 만족했는지),
        roll: 뒹굴어 배를 보이고 누운 정도 0~1."""
        def ease(v):
            return v * v * (3 - 2 * v)

        def mix(a, b, k):
            return [x + (y - x) * k for x, y in zip(a, b)]

        asleep = up == 0 and reach == 0
        up, reach, hunt, groom, cling = (ease(v) for v in (up, reach, hunt, groom, cling))
        # 매달리기: 알약 뒤로 넘어가서 위로는 머리와 손, 아래로는 다리와 꼬리만 보임. 끌리는 반대쪽으로 흔들림
        fly = min(1.0, math.hypot(*lag)) * cling
        tug, sink = max(-1.0, min(1.0, lag[0])) * cling, max(-1.0, min(1.0, lag[1])) * cling

        bowl, dip, food, full = meal or (0.0, 0.0, 0.0, False)
        dip = ease(dip)
        pace = now * 11                          # 걸음 박자

        # ----- 몸 전체를 누르고(sx, sy) 기울이고(lean, turn) 옮기는(ox, oy) 값 -----
        breath = math.sin(2 * math.pi * now / self.BREATH_SEC) * (1 - max(up, reach))
        sy = 0.85 + 0.15 * up + 0.018 * breath   # 자는 동안은 납작, 숨 쉴 때 천천히 오르내림
        sy += (0.15 + 0.05 * math.sin(now * 13)) * hunt - 0.03 * groom + 0.03 * yawn
        sx = 1 + 0.45 * (1 - sy)
        lean = 0.22 * look[0] * hunt + 0.05 * math.sin(now * 7) * pet
        sy += 0.025 * abs(math.sin(pace)) * walk - (0.13 - 0.025 * math.sin(now * 15)) * dip
        turn = 0.13 * tug + 0.045 * math.sin(pace) * walk
        ox, oy = 1.2 * tug, (17 + (2 if sink > 0 else 4.5) * sink + 0.4 * math.sin(now * 20) * fly) * cling
        if dizzy > 0:
            lean += 0.13 * math.sin(now * 5) * min(1.0, dizzy / 0.5)
        shake = 0.8 * math.sin(now * 34) * max(0.0, reach - 0.9) / 0.1   # 기지개를 한껏 켰을 때 부르르
        cos, sin = math.cos(turn), math.sin(turn)
        # 뒹굴기: 몸통 가운데를 축으로 반 바퀴 굴러 누운 채 좌우로 뒤척임. 어느 각도에서도 바닥에 닿게 높이를 맞춤
        spin = math.pi * ease(roll) + 0.38 * math.sin(now * 3.6) * max(0.0, 2 * roll - 1)
        spin_cos, spin_sin = math.cos(spin), math.sin(spin)
        spin_up = 21 - math.hypot(25 * spin_sin, 21 * spin_cos)

        S, G, X, E, u = self.scale * self.SS, self.GROUND, self.LEFT, self.EDGE, self.UNIT
        rows = self.h if cling > 0 else round((G + 6) * self.scale)   # 매달리지 않으면 알약 아래쪽은 비어 있음
        img = self.Image.new("RGBA", (self.w * self.SS, rows * self.SS), (0, 0, 0, 0))
        d = self.ImageDraw.Draw(img)

        def place(x, y):
            """윤곽 좌표 → 바닥에서 잰 좌표."""
            x, y = (x - self.PIVOT) * u, (y - self.FLOOR) * u
            y *= sy * (1 - (reach + 0.7 * dip) * (0.1 + 0.17 * (x + 8) / 25))     # 기지개: 앞은 낮추고 엉덩이는 듦
            x = x * sx * (1 + 0.12 * reach) - lean * y + shake
            x, y = x * cos - y * sin + ox, x * sin + y * cos + oy
            if roll > 0:
                x, y = x + 5, y + 21
                x, y = x * spin_cos - y * spin_sin - 5, x * spin_sin + y * spin_cos - 21 + spin_up
            return self.PIVOT_X + x, y

        def spot(x, y):
            """바닥에서 잰 좌표 → 크게 그리는 그림의 점."""
            return (X + x) * S, (G + y) * S

        def oval(x, y, w, h, color):
            x, y = spot(x, y)
            d.ellipse((x - w * S, y - h * S, x + w * S, y + h * S), fill=color)

        def stroke(dots, width, color):
            """점들을 잇는, 끝과 꺾인 곳이 둥근 선 (점은 큰 그림 좌표)."""
            half = width * S / 2
            d.line(dots, fill=color, width=max(1, round(width * S)))
            for x, y in dots:
                d.ellipse((x - half, y - half, x + half, y + half), fill=color)

        def line(pts, width, color):
            stroke([spot(x, y) for x, y in pts], width, color)

        def shape(pts, color, grow):
            """모서리가 둥근 면 (grow만큼 부풀림)."""
            dots = [spot(x, y) for x, y in pts]
            d.polygon(dots, fill=color)
            stroke(dots + dots[:1], 2 * grow, color)

        def dots(pts):
            return [spot(*place(x, y)) for x, y in pts]

        def curve(pts, width, color):
            """윤곽 좌표의 점 셋을 지나는 짧은 곡선."""
            stroke(dots(self._smooth(pts, False)), width, color)

        def disc(x, y, w, h, color):
            """몸과 함께 눌리고 기울어지는 타원."""
            d.polygon(dots([(x + w * math.cos(k * math.pi / 12), y + h * math.sin(k * math.pi / 12)) for k in range(24)]), fill=color)

        def inside(area, paint):
            """면(점 목록) 안쪽에만 paint()의 그림을 남김 (무늬가 테두리를 넘지 않게). 그 부분만 다뤄서 시간을 아낌."""
            nonlocal d, X, G
            xs, ys = zip(*area)
            left, top = max(0, int(min(xs))), max(0, int(min(ys)))
            box = (left, top, max(left + 1, min(img.width, int(max(xs)) + 1)), max(top + 1, min(img.height, int(max(ys)) + 1)))
            layer, keep = img.crop(box), (d, X, G)
            mask = self.Image.new("L", layer.size, 0)
            self.ImageDraw.Draw(mask).polygon([(x - left, y - top) for x, y in area], fill=255)
            X, G, d = X - left / S, G - top / S, self.ImageDraw.Draw(layer)
            paint()
            d, X, G = keep
            img.paste(layer, box[:2], mask)

        def swing(pts, cx, cy, angle):
            """(cx, cy)를 중심으로 돌림."""
            c, n = math.cos(angle), math.sin(angle)
            return [(cx + (x - cx) * c - (y - cy) * n, cy + (x - cx) * n + (y - cy) * c) for x, y in pts]

        shapes, wide = self.shapes, 60 * u

        # ----- 귀: 가끔 쫑긋, 매달리면 뒤로 눕힘 -----
        flick = max(0.0, math.sin(now * 2 * math.pi / 5.2) - 0.93) / 0.07 * abs(math.sin(now * 22)) * up
        back = max(cling, 0.3 * groom)
        near = -0.42 * back
        far = 0.42 * back + 0.14 * flick
        far_ear = dots(swing(shapes["far_ear"], 1680, 300, far))
        d.polygon(far_ear, fill=self.FUR)
        stroke(far_ear, wide, self.LINE)
        inner = dots(swing(shapes["far_in"], 1680, 300, far))
        d.polygon(inner, fill=self.PINK)
        stroke(inner + inner[:1], 0.75 * wide, self.LINE)

        # ----- 몸과 머리 -----
        body = shapes["body"]
        if cling > 0:                            # 매달리면 등이 머리 뒤로 숨어서 왼쪽 뺨만 남음
            body = [(x + (650 - 75 * math.sin(math.pi * max(0.0, min(1.0, (y - 488) / 650))) - x) * cling, y) if x < 650 else (x, y)
                    for x, y in body]
        if hunt > 0:                             # 앞발을 들면 발이 있던 자리까지 배가 내려와 바닥에 앉음
            body = [(x, y + 0.9 * hunt * max(0, 1640 - y) * max(0.0, min(1.0, (y - 1380) / 80, (x - 750) / 250, (1950 - x) / 450)))
                    for x, y in body]
        body = dots(body)
        d.polygon(body, fill=self.FUR)

        def marks():
            d.polygon(dots(shapes["cream"]), fill=self.CREAM)
            if cling < 0.5:
                d.polygon(dots(shapes["side"]), fill=self.STRIPE)
            d.polygon(dots(shapes["hip"]), fill=self.STRIPE)
            for pts in (((1150, 20), (1200, 160), (1225, 290)), ((1305, 20), (1335, 170), (1350, 285)), ((1455, 40), (1485, 190), (1489, 290))):
                curve(pts, 80 * u, self.STRIPE)
        inside(body, marks)
        stroke(body, wide, self.LINE)

        ear = dots(swing(shapes["ear"], 850, 350, near))
        d.polygon(ear, fill=self.FUR)
        stroke(ear, wide, self.LINE)
        inner = dots(swing(shapes["ear_in"], 850, 350, near))
        d.polygon(inner, fill=self.PINK)
        stroke(inner + inner[:1], 0.75 * wide, self.LINE)

        # ----- 꼬리: 깨어 있으면 살랑살랑, 기지개를 켜거나 날릴 때는 들림 -----
        wag = 0.05 * math.sin(now * 2.6) * up + 0.22 * reach
        if cling < 0.6:                          # 매달리면 아래로 늘어뜨린 꼬리를 따로 그림
            tail = dots(swing(shapes["tail"], 470, 1400, wag))
            d.polygon(tail, fill=self.FUR)

            def rings():
                for pts, width in ((((70, 1185), (190, 1160), (310, 1195)), 48), (((20, 1430), (170, 1335), (350, 1290)), 88),
                                   (((325, 1760), (350, 1550), (460, 1385)), 140)):
                    curve(swing(pts, 470, 1400, wag), width * u, self.STRIPE)
            inside(tail, rings)
            stroke(tail, wide, self.LINE)
            stroke(body[24 * 4:28 * 4 + 1], wide, self.LINE)   # 꼬리에 덮인 엉덩이 선 (윤곽의 24~28번째 점)

        # ----- 발 -----
        def stub(start, end, pad=False):
            """짧고 통통한 발. 몸에 붙은 쪽은 테두리 없이 배와 이어짐."""
            line([start, end], 7.4 + 2 * E, self.LINE)
            line([start, end], 7.4, self.CREAM)
            oval(start[0], start[1], 3.7 + E, 3.7 + E, self.CREAM)
            if pad:                              # 분홍 발바닥
                oval(end[0], end[1] + 0.8, 1.7, 1.3, self.PINK)
                for o in (-1.9, 0, 1.9):
                    oval(end[0] + o, end[1] - 1.5 + abs(o) * 0.25, 0.7, 0.75, self.PINK)

        if reach > 0.05 and cling <= 0.05:       # 기지개: 앞발을 앞으로 내밂
            for x, tip in ((1600, 1890), (1240, 1510)):
                y = -3.6
                stub((place(x, self.FLOOR)[0], y - 2.6), (place(x + (tip - x) * reach, self.FLOOR)[0], y), False)
        elif cling <= 0.05 and hunt <= 0.05:     # 사냥할 때는 이 두 발을 들고 있음
            for i, name in enumerate(("paw1", "paw2")):
                pts = shapes[name]
                if i == 0 and groom > 0.05:      # 든 발은 얼굴 앞에 따로 그림
                    continue
                if walk > 0:                     # 두 발을 번갈아 내디딤
                    beat = pace + math.pi * i
                    pts = [(x + 70 * math.sin(beat) * walk, y - 75 * max(0.0, math.cos(beat)) * walk) for x, y in pts]
                if roll > 0:                     # 누워서 발을 버둥버둥
                    beat = now * 8 + math.pi * i
                    pts = [(x + 45 * math.sin(beat) * roll * (y > 1440), y + (45 + 45 * math.cos(beat)) * roll * (y > 1440)) for x, y in pts]
                paw = dots(pts)
                d.polygon(paw, fill=self.CREAM)
                stroke(paw, wide, self.LINE)

        # ----- 얼굴: 쳐다보는 쪽으로 조금 쏠림 -----
        fx, fy = 28 * look[0] * up, 22 * look[1] * up + 190 * dip
        beat = now % 3.7   # 3.7초마다 한 번 깜빡
        opened = max(0.0, min(1.0, (up - 0.45) / 0.4)) * (abs(beat - 0.1) / 0.1 if beat < 0.2 else 1.0)
        thin = 27 * u * 1.15
        for x in (948, 1764):
            disc(x + fx, 783 + fy, 77, 48, self.PINK)
        for pts in (((633, 688), (760, 658), (880, 677)), ((683, 788), (780, 735), (890, 718)), ((711, 930), (790, 830), (902, 758)),
                    ((1822, 685), (1940, 660), (2070, 685)), ((1814, 726), (1920, 732), (2025, 787)), ((1804, 767), (1900, 820), (1965, 890))):
            curve([(x + 0.5 * fx, y + 0.5 * fy) for x, y in pts], thin, self.LINE)
        for way, x, y in ((-1, 1098, 675), (1, 1607, 659)):
            x, y = x + fx, y + fy
            if dizzy > 0:                        # 어지러운 눈 @ @
                stroke(dots([(x + 11 * k * math.cos(k * 0.75 + now * 6 * way), y + 11 * k * math.sin(k * 0.75 + now * 6 * way))
                             for k in range(11)]), 0.85, self.LINE)
            elif cling > 0.5 and fly > 0.45:     # 질끈 감은 눈 > <
                stroke(dots([(x + way * 75, y - 70), (x - way * 55, y), (x + way * 75, y + 70)]), 1.3, self.LINE)
            elif reach > 0.5 or pet > 0.4 or full or roll > 0.4:       # 기분 좋은 눈 ^ ^
                curve([(x - 85, y + 35), (x, y - 50), (x + 85, y + 35)], 1.3, self.LINE)
            elif opened < 0.3 or groom > 0.5 or yawn > 0.35 or dip > 0.4:   # 감은 눈
                curve([(x - 85, y), (x, y + 55), (x + 85, y)], 1.3, self.LINE)
            else:                                # 사냥할 땐 눈이 커지고 초롱초롱, 놀라면 작아짐
                big = 1 + 0.25 * hunt - 0.2 * cling
                disc(x, y, 67 * big, max(16, 86 * big * opened), self.LINE)
                if hunt > 0.3:
                    disc(x - 22, y - 36 * opened, 26, 30 * opened, "#FFFFFF")
        gape = max(yawn, 0.55 * fly, 0.45 * hunt if math.sin(now * 13) > 0.3 else 0,
                   0.35 if 0 < bowl and not full and food < 1 and math.sin(now * 15) > 0 else 0)   # 마지막은 오물오물 씹기
        nx, ny = 1410 + fx, 764 + fy
        if gape > 0.15:        # 벌린 입
            disc(nx, ny + 45 + 60 * gape, 45 + 45 * gape, 25 + 80 * gape, self.LINE)
            disc(nx, ny + 45 + 60 * gape, 22 + 45 * gape, 4 + 80 * gape, "#D9604F")
        else:                  # ω 입
            for pts in (((-104, 26), (-62, 46), (-25, 31), (0, 0)), ((0, 0), (25, 29), (52, 44), (89, 28))):
                curve([(nx + x, ny + y) for x, y in pts], thin, self.LINE)
        disc(nx, ny, 27, 27, self.LINE)

        # ----- 든 앞발 -----
        if hunt > 0.05:        # 짧은 앞발을 번갈아 휘두름. 커서가 있는 쪽 발은 더 멀리
            for i, (way, sx0, sy0, low, top) in enumerate(((-1, 1010, 1260, (900, 1130), (800, 930)), (1, 1700, 1210, (1830, 1080), (1960, 860)))):
                swipe = 0.5 + 0.5 * math.sin(now * 13 + math.pi * i)
                toward = max(0.0, min(1.0, way * (aim[0] - 34) / 30))
                x, y = mix(low, top, swipe)
                start = place(sx0, sy0)
                stub(start, mix(start, place(x + way * 70 * toward * swipe, y), hunt), hunt > 0.5)
        if groom > 0.05:       # 앞발을 입에 대고 핥음
            lick = 40 * math.sin(now * 9)
            stub(place(1150, 1300), mix(place(1120, 1560), place(1290 + fx, 985 + fy + lick), groom))
            if groom > 0.5:
                disc(nx - 20, ny + 78, 34, 42, self.PINK)
        # ----- 매달렸을 때: 늘어뜨린 꼬리와 다리, 몸을 가리는 알약, 알약을 잡은 손 -----
        if cling > 0:
            low = self.PILL_H - 3 - (self.PILL_H - 6) * (1 - cling)   # 처음엔 알약 뒤에 숨어 있다가 아래로 내려옴
            mid = self.PIVOT_X + 7 * tug
            hang = 1 + 0.25 * sink                # 위로 끌면 축 늘어지고, 아래로 끌면 딸려 올라옴
            tail = [(mid - 11 + (9 * tug - 10 * k) * k + 1.8 * math.sin(now * 9 - 4 * k) * k,
                     low + 21 * hang * (k - 0.35 * k ** 3)) for k in (i / 14 for i in range(15))]
            line(tail, 6 + 2 * E, self.LINE)
            line(tail, 6, self.FUR)
            for i in (6, 9, 12):
                (x0, y0), (x1, y1) = tail[i - 1], tail[i + 1]
                far = math.hypot(x1 - x0, y1 - y0) or 1.0
                ax, ay = (y0 - y1) / far * 2, (x1 - x0) / far * 2
                line([(tail[i][0] - ax, tail[i][1] - ay), (tail[i][0] + ax, tail[i][1] + ay)], 1.9, self.STRIPE)
            for i, way in enumerate((-1, 1)):     # 버둥거리는 뒷발
                kick = (0.5 + 1.8 * fly) * math.sin(now * (6 + 12 * (fly > 0.3)) + math.pi * i)
                leg = [(mid + 1 + 5.6 * way, low - 2), (mid + 1 + 5.6 * way + 7 * tug + kick, low + 10.5 * hang - 0.5 * abs(kick))]
                line(leg, 7.4 + 2 * E, self.LINE)
                line(leg, 7.4, self.CREAM)
                x, y = leg[1]
                oval(x, y + 0.9, 1.7, 1.3, self.PINK)
                for o in (-1.9, 0, 1.9):
                    oval(x + o, y - 1.4 + abs(o) * 0.25, 0.7, 0.75, self.PINK)
            # 알약 자리를 비워서 뒤에 있는 것처럼 보이게 (알약은 아래 창에 그려져 있음)
            left, top = spot(-X - self.PILL_H, 0)
            right, bottom = spot(self.PILL_RIGHT - self.x / self.scale, self.PILL_H)
            d.rounded_rectangle((left, top, right, bottom), radius=(bottom - top) / 2, fill=(0, 0, 0, 0))
            for way in (-1, 1):
                x, y = mix((self.PIVOT_X + 5.2 * way, -1.5), (self.PIVOT_X - 0.8 + 14 * way, 0.6), cling)
                oval(x, y, 3.9 + E, 4.1 + E, self.LINE)
                oval(x, y, 3.9, 4.1, self.CREAM)
                for o in (-1.3, 1.3):             # 발가락
                    line([(x + o, y + 1.6), (x + o, y + 3.4)], 0.8, self.LINE)
        if bowl > 0:           # 밥그릇
            bx, k = self.PIVOT_X + 5, bowl

            def at(pts):
                return [(bx + x * k, y * k) for x, y in pts]
            for grow, color in ((E, self.LINE), (0, self.FOOD)):   # 수북한 사료가 점점 줄어듦
                if food > 0.05:
                    for x, y in ((-4, 0), (0, -1.4), (4, 0)):
                        oval(bx + x * k, (-6.2 + (y + 0.4) * food) * k, (3 + grow) * k, (0.6 + 2.2 * food + grow) * k, color)
            side = at(((-8.6, -6), (8.6, -6), (6.6, -0.4), (-6.6, -0.4)))
            shape(side, self.LINE, 0.6 + E)
            shape(side, self.BOWL, 0.6)
            line(at(((-7.4, -3.2), (7.4, -3.2))), 1.5 * k, self.BOWL_BAND)
            if dip > 0.5:                        # 튀는 부스러기
                for i in range(2):
                    t = (now * 2.2 + 0.5 * i) % 1
                    oval(bx + (1 if i else -1) * (5 + 6 * t), -8 - 14 * t * (1 - t), 0.75, 0.75, self.FOOD)
        hx, hy = place(1300, 500)                # 하트·별·z를 그릴 때 쓰는 머리 위치

        def floating(k, paint):
            """k(0~1)에 따라 나타났다 사라지는 작은 그림."""
            nonlocal d
            layer = self.Image.new("RGBA", img.size, (0, 0, 0, 0))
            keep, d = d, self.ImageDraw.Draw(layer)
            paint()
            d = keep
            fade = min(1.0, k * 5, (1 - k) * 3)
            layer.putalpha(layer.getchannel("A").point(lambda v: round(v * fade)))
            img.alpha_composite(layer)

        if pet > 0.4:          # 하트
            for i, start in enumerate((0.0, 0.5)):
                k = (now / 1.6 + start) % 1
                x, y, z = hx + (21 if i else -22) + math.sin(k * 6), hy - 8 - 14 * k, 0.9 + 0.4 * k

                def heart():
                    for color, grow in ((self.LINE, 0.7), ("#FF7A92", 0)):
                        shape([(x - 2.1 * z, y), (x, y + 2.5 * z), (x + 2.1 * z, y)], color, 0.3 + grow)
                        for o in (-1.1, 1.1):
                            oval(x + o * z, y - 0.5 * z, 1.35 * z + grow, 1.35 * z + grow, color)
                floating(k, heart)
        if dizzy > 0:          # 머리 위를 도는 별
            for i in range(3):
                a = now * 5 + i * 2 * math.pi / 3
                x, y = hx + 13 * math.cos(a), hy - 17 + 2.8 * math.sin(a)
                oval(x, y, 1.7, 1.7, self.STAR_EDGE)
                oval(x, y, 1.2, 1.2, self.STAR)

        # ----- 자는 동안 떠오르는 z -----
        if asleep:
            t = (now % self.BREATH_SEC) / self.BREATH_SEC
            for start in (0.0, 0.5):
                k = (t + start) % 1
                size, x, y = 1.1 + 0.9 * k, 17 - 3 * k + math.sin(k * 6), -38 - 12 * k
                zed = [(x - size, y - size), (x + size, y - size), (x - size, y + size), (x + size, y + size)]
                floating(k, lambda: (line(zed, 2.2, "#4A4458"), line(zed, 0.95, "#FFFFFF")))
        # 그림이 있는 부분만 줄여서 시간을 아낌
        n, (x0, y0, x1, y1) = self.SS, img.getbbox()
        x0, y0, x1, y1 = x0 // n, y0 // n, -(-x1 // n), -(-y1 // n)
        small = img.crop((x0 * n, y0 * n, x1 * n, y1 * n)).convert("RGBa").resize((x1 - x0, y1 - y0), self.Image.BOX)
        out = self.Image.new("RGBA", (self.w, self.h), (0, 0, 0, 0))
        out.paste(small.convert("RGBA"), (x0, y0))
        return out


class CatWindow:
    """Windows 전용: 고양이를 그려 위젯 위에 띄우는 투명한 창. 위젯 창은 알약 크기에 딱 맞아서 따로 둔다.
    마우스는 모두 통과시키고(고양이 뒤의 창을 그대로 누를 수 있음), 커서 위치만 보고 잠에서 깬다."""
    NAP_MS, BUSY_MS, DRAG_MS = 125, 33, 16   # 다시 그리는 간격: 자는 중 / 깨어 있을 때 / 매달려 있을 때

    def __init__(self, widget):
        self.widget = widget
        pill = widget.renderer
        self.cat = Cat(pill.h / 32)
        self.dx = pill.w - self.cat.body_w - pill.h // 3 - self.cat.left   # 알약 윗면의 평평한 부분에서 오른쪽
        self.dy = -self.cat.ground
        edge, home = pill.h * 0.35, self.dx + self.cat.left   # 두 앞발(좌표 28~50)이 알약 윗면의 평평한 데를 벗어나지 않게
        self.cat.roam = (min(0, edge - home - 28 * self.cat.scale), max(0, pill.w - edge - home - 50 * self.cat.scale))
        win = self.win = tk.Toplevel(widget.root)
        win.withdraw()
        win.overrideredirect(True)
        win.attributes("-topmost", True)
        win.attributes("-toolwindow", True)   # 뜨기 전에: 작업표시줄에 안 나오게
        win.attributes("-alpha", 0.0)
        self.follow(widget.root.winfo_x(), widget.root.winfo_y())
        win.deiconify()
        win.update_idletasks()
        hwnd = int(win.wm_frame(), 16)
        self.surface = PillRenderer(hwnd, self.cat.w, self.cat.h, FONT_PATH, 10)   # 투명 그림 올리기만 씀
        WS_EX_NOACTIVATE = 0x8000000
        set_ex_style(hwnd, add=WS_EX_TRANSPARENT | WS_EX_NOACTIVATE)
        self.guard = WindowGuard(hwnd)
        self.shown = None
        self.job = None
        self._loop()

    def follow(self, x, y):
        """위젯이 (x, y)에 있을 때의 자리로 옮긴다."""
        self.at, self.walked = (x, y), round(self.cat.x)
        self.win.geometry(f"{self.cat.w}x{self.cat.h}+{x + self.dx + self.walked}+{y + self.dy}")

    def draw(self):
        root = self.widget.root
        mx, my = root.winfo_pointerxy()
        x, y = mx - root.winfo_x(), my - root.winfo_y()   # 위젯 왼쪽 위에서 잰 커서
        cx, cy = x - self.dx - self.walked, y - self.dy                 # 고양이 그림에서 잰 커서
        pill = self.widget.renderer
        img = self.cat.image((cx, cy), 0 <= x < pill.w and 0 <= y < pill.h)
        if round(self.cat.x) != self.walked:         # 산책 중
            self.follow(*self.at)
        if (img, self.widget.alpha) != self.shown:   # 자는 동안 같은 장면이면 다시 올리지 않음
            self.surface.show(img, self.widget.alpha)
            self.shown = (img, self.widget.alpha)

    def _loop(self):
        try:
            self.draw()
        except Exception:
            log_error("고양이 그리기")
        hang = self.cat.dragging or self.cat.cling > 0
        fast_timer("cat", hang)
        self.job = self.win.after(self.DRAG_MS if hang else self.BUSY_MS if self.cat.busy else self.NAP_MS, self._loop)

    def drag(self, x, y):
        """위젯을 (x, y)로 끄는 중: 따라가면서 매달림."""
        self.follow(x, y)
        start = not self.cat.dragging
        self.cat.drag(x, y)
        if start:   # 자는 중의 긴 간격을 기다리지 않고 바로 반응
            self.win.after_cancel(self.job)
            self._loop()

    def drop(self):
        self.cat.drop()

    def close(self):
        fast_timer("cat", False)
        if self.job is not None:
            self.win.after_cancel(self.job)
        self.win.destroy()


class CountdownWidget:
    # 테마별 (배경색, 글자색). 라이트 모드는 다크 모드의 두 색을 서로 바꾼 것
    THEMES = {
        "dark": ("#282C34", "#ffffff"),
        "light": ("#ffffff", "#282C34"),
        "custom": ("#282C34", "#ffffff"),   # 사용자 설정(사진). 사진을 못 그릴 때만 이 색을 씀
    }
    FONT = ("Pretendard", 13, "normal")
    # 사용자 설정(사진)에 딸린 값들: 사진 번호·위치·크기(위젯 배경, 진행도 배경), 글자 명도
    PHOTO_KEYS = ("photo", "photo_pos", "photo_zoom", "photo_tone", "gauge", "gauge_pos", "gauge_zoom")
    # 사용자 설정 창의 프리셋 칸 수 (한 줄에 3칸). 진행도 배경의 여섯째 칸은 '없음' (누르면 사진을 뺌)
    PRESET_SLOTS = {"photo": 6, "gauge": 5}
    PAD_X, PAD_Y = 14, 4   # 양끝이 반원으로 잘리므로 좌우 여백을 넉넉히
    WATCH_MS = 2000
    WAVE_FRAME_MS = 50   # 물결 애니메이션 간격 (초당 20번)
    FX_FRAME_MS = 16     # 퇴근 효과 재생 중 프레임 간격 (초당 약 60번, 빠르게 움직여서 부드럽게)
    ROLL_FRAME_MS = 20   # 숫자가 굴러가는 중의 프레임 간격 (초당 약 50번)
    WAVE_SPEED = 2.5     # 물결이 일렁이는 속도
    GLOW_MAX_ALPHA = 0.3    # 빛 번짐에서 원래 그림을 겹치는 비율의 상한 (투명도가 이보다 높아도 이만큼은 번짐)

    def __init__(self):
        config = load_config()
        # 예전 버전의 한 가지 출근/퇴근 시간 → 요일별 시간이 없을 때의 기본값
        off_time = config.get("off_time", DEFAULT_TIME)
        if parse_time(off_time) is None:
            off_time = DEFAULT_TIME
        start_time = config.get("start_time", DEFAULT_START_TIME)   # 출근 시간 (진행도 계산용)
        if parse_time(start_time) is None:
            start_time = DEFAULT_START_TIME
        # 요일별 (출근, 퇴근) 시간: 월~금 5개. 설정 파일에는 {"0": ["09:00", "18:00"], ...} (0=월요일)
        saved = config.get("schedule")
        saved = saved if isinstance(saved, dict) else {}
        self.schedule = []
        for d in range(len(WEEKDAYS)):
            pair = saved.get(str(d))
            if (isinstance(pair, list) and len(pair) == 2 and all(isinstance(t, str) for t in pair)
                    and None not in map(parse_time, pair) and parse_time(pair[0]) < parse_time(pair[1])):
                self.schedule.append((pair[0], pair[1]))
            else:
                self.schedule.append((start_time, off_time))
        self.show_progress = config.get("progress", False) is True        # 진행도 게이지 표시 여부
        self.show_wave = config.get("wave", True) is not False            # 게이지 경계 물결 (진행도 켰을 때만)
        self.alpha = clamp_alpha(config.get("alpha", DEFAULT_ALPHA))
        self.bg_alpha = clamp_alpha(config.get("bg_alpha", 1.0), 0.0)   # 배경(게이지·사진)만의 투명도
        self.font_alpha = clamp_alpha(config.get("font_alpha", 1.0))    # 글자만의 투명도
        self.font_size = clamp_font_size(config.get("font_size", 1.0))   # 폰트 사이즈 (1이 100%)
        theme = config.get("theme", "dark")
        if not isinstance(theme, str) or theme not in self.THEMES:   # 목록 등이 들어가도 꺼지지 않게
            theme = "dark"
        # 사용자 설정 테마의 사진: 번호 → 그림. 설정 창에서 새 사진을 고르면 새 번호로 추가됨 (0은 사진 없음)
        # photo는 위젯 배경, gauge는 진행도 배경(차오르는 사진)의 번호
        self._photos, self.photo, self.gauge, self._photo_cache = {}, 0, 0, {}
        self._picking = False   # 사진 고르는 창이 떠 있는지 (그동안 설정 창 바깥 클릭을 무시)
        saved_look = read_photo_look(config)
        self.photo_pos, self.photo_zoom = saved_look["photo_pos"], saved_look["photo_zoom"]
        self.gauge_pos, self.gauge_zoom = saved_look["gauge_pos"], saved_look["gauge_zoom"]
        self.photo_tone = saved_look["photo_tone"]   # 글자 명도 0~100, None이면 자동
        # 사용자 설정 프리셋: 앞 칸부터 순서대로 (빈칸 없음, read_presets 참고)
        # 위젯 배경("photo")과 진행도 배경("gauge")이 따로 가짐
        self.presets = {kind: read_presets(config.get(kind + "_presets"), self.PRESET_SLOTS[kind], kind)
                        for kind in PRESET_FILES}
        self._preset_layers = {}   # 프리셋 사진 파일 이름 → 작은 그림용 바탕 (PillRenderer.photo_layers)
        if os.path.exists(photo_path()):
            try:
                self._photos[1] = load_photo(photo_path())
                self.photo = 1
            except Exception:
                log_error("사용자 사진 읽기")
        if os.path.exists(gauge_path()):
            try:
                self._photos[2] = load_photo(gauge_path())
                self.gauge = 2
            except Exception:
                log_error("진행도 배경 사진 읽기")   # 투명한 물로 표시
        if theme == "custom" and not self.photo:   # 사진 파일이 없어졌으면
            theme = "dark"

        load_private_font(FONT_PATH)
        self.root = tk.Tk()
        # 클릭·메뉴·타이머 등 Tk 콜백에서 난 에러: 기본 동작은 stderr 출력인데 pythonw·exe에선 사라지므로 파일로
        self.root.report_callback_exception = lambda typ, exc, tb: log_error("Tk 콜백", exc)
        self.root.overrideredirect(True)
        self.root.attributes("-topmost", True)
        # Windows는 PillRenderer로 다시 그리기 전까지 안 보이게 시작 (네모난 창이 잠깐 비치는 것 방지)
        self.root.attributes("-alpha", 0.0 if os.name == "nt" else self.alpha)

        self.clock = tk.Label(self.root, font=self.FONT)   # PillRenderer를 못 쓸 때의 표시용
        self.clock.pack(expand=True)
        self.renderer = None   # 알약 모양 그림으로 그리는 도우미 (Windows)
        self.show_haze = config.get("haze", False) is True   # 빛 번짐 (게이지·글자·배경 사진이 뿌옇게 번짐)
        self.show_roll = config.get("roll", False) is True   # 롤링 (숫자가 바뀔 때 튕기며 굴러감)
        self._roller = DigitRoller()
        self.show_cat = config.get("cat", False) is True     # 위젯 위의 고양이
        self._cat = None         # 떠 있는 고양이 창 (CatWindow)
        # 퇴근 효과: 퇴근 시각에 게이지가 왼쪽으로 빠지고 그날은 빈 상태 (진행도를 켰을 때만)
        self.show_finish_fx = config.get("finish_fx", True) is not False
        # 위젯에 보일 내용: "time"(남은 시간) / "percent"(진행률) / "hidden"(숨김, 진행도를 켰을 때만)
        self.display = config.get("display")
        if self.display not in ("percent", "hidden") or (self.display == "hidden" and not self.show_progress):
            self.display = "time"
        self.update_later = config.get("update_later")   # 업데이트 창에서 [나중에]를 누른 버전 (이 버전은 저절로 안 띄움)

        self.theme = theme
        self.locked = False
        self._menu = None        # 열려 있는 우클릭 메뉴 (PopupMenu)
        self._confirm = None     # 설정 창 위에 다 열려 있는 작은 창: 제거 확인·사용자 설정 (창, 닫는 함수)
        self._menu_gen = 0       # 메뉴를 새로 열 때마다 증가 (이전 메뉴의 점검 루프 중단용)
        self._fx = None          # 재생 중인 퇴근 효과의 시작 시각 (time.monotonic)
        self._was_soon = None        # 지난 1초 갱신 때 퇴근 10분 전을 지났는지 (넘는 순간 고양이가 기지개를 켬)
        self._last_progress = None   # 지난 1초 갱신 때의 진행률 (퇴근 시각을 넘는 순간을 알아채는 데 씀)

        self.root.bind("<ButtonPress-1>", self.start_drag)
        self.root.bind("<B1-Motion>", self.on_drag)
        self.root.bind("<ButtonRelease-1>", self.end_drag)
        self.root.bind("<Double-Button-1>", lambda e: self.change_time())
        self.root.bind("<Button-3>", self.show_menu)
        self.root.bind("<MouseWheel>", self.on_wheel)

        self.apply_theme(theme)
        self.tick()
        self.place_initial(config.get("pos"))

        self.click_through = None
        self.guard = None
        if os.name == "nt":
            self.root.update_idletasks()
            hwnd = int(self.root.wm_frame(), 16)
            hide_from_taskbar(hwnd)
            self.click_through = ClickThrough(hwnd)
            self._init_pill(hwnd)
            self.guard = WindowGuard(hwnd)
            self.root.bind("<Configure>", self._move_cat)   # 위젯이 어떻게 옮겨지든 고양이도 따라감
            self.apply_cat()
            # exe 폴더를 옮긴 뒤 실행했으면 자동 실행 경로도 새 위치로 고쳐 둔다 (exe일 때만).
            # 등록된 프로그램 파일이 실제로 없어졌을 때만 바꾼다: 다른 곳의 위젯(소스 실행 등)이
            # 멀쩡히 등록돼 있는데 이 exe를 한 번 켰다고 가로채면, 부팅 때 엉뚱한 위젯(설정 파일이 다름)이 뜸
            registered = get_autostart()
            target = autostart_target(registered) if registered else None
            if (getattr(sys, "frozen", False) and registered and not is_my_autostart(registered)
                    and target and not os.path.exists(target)):
                try:
                    set_autostart(True)
                except OSError:
                    pass
            # 지난번에 잠금 상태로 끝냈으면 잠금 상태로 시작 (창이 화면에 뜬 뒤에 적용)
            if config.get("locked") is True:
                self.root.after(100, lambda: self.set_locked(True))
        self.root.after(self.WATCH_MS, self.watch)
        self._anim_job = self.root.after(self.WAVE_FRAME_MS, self._animate_wave)

    # ---------- 고양이 ----------
    def apply_cat(self):
        """show_cat 값에 맞춰 고양이를 띄우거나 치운다 (알약을 그림으로 그릴 수 있을 때만)."""
        want = self.show_cat and self.renderer is not None
        if want and self._cat is None:
            try:
                self._cat = CatWindow(self)
            except Exception:
                log_error("고양이 띄우기")
        elif not want and self._cat is not None:
            self._cat.close()
            self._cat = None

    def _move_cat(self, e):
        if e.widget is self.root and self._cat is not None:
            self._cat.follow(self.root.winfo_x(), self.root.winfo_y())

    # ---------- 퇴근 효과 (물결 게이지 애니메이션) ----------
    FINISH_FX_SEC = 1.95   # 퇴근 효과(썰물) 길이 (1.5초의 1.3배): 가득 찬 게이지가 왼쪽 끝까지 빠지는 시간
    FINISH_FX_DELAY = 2.0   # 게이지가 다 찬 뒤 효과가 시작되기까지 기다리는 시간 (그동안은 가득 찬 채로)

    def play_finish_fx(self, delay=0.0):
        """퇴근 효과 재생 시작 (delay초 뒤). 실제 그리기는 _animate_wave가 매 프레임 render()로 한다."""
        if self.renderer is not None:
            self._fx = time.monotonic() + delay   # 기다리는 동안은 _fx_shape가 가득 찬 첫 장면을 돌려줌
            fast_timer("widget", True)

    def _finish_fx_frame(self):
        """위젯에서 재생 중인 퇴근 효과의 이번 프레임 게이지 모양. 끝났으면 None."""
        if self._fx is None:
            return None
        shape = self._fx_shape(self._fx)
        if shape is None:
            self._fx = None
            fast_timer("widget", False)
        return shape

    def _fx_shape(self, start):
        """start(time.monotonic)에 시작한 썰물 효과의 지금 게이지 모양 {"edge", "tilt", "ripple"} (px).
        끝났으면 None. 가득 찬 물이 천천히 출발해 빨라졌다가 왼쪽 끝에서 천천히 멈추며 빠진다.
        (설정 창 미리보기도 자기 시작 시각으로 이 함수를 씀)"""
        t = max(0.0, time.monotonic() - start)   # 시작 전(기다리는 중)이면 가득 찬 첫 장면 그대로
        T = self.FINISH_FX_SEC
        if t >= T:
            return None
        w = self.renderer.w
        p = 0.5 + 0.5 * math.cos(math.pi * t / T)                   # 1 → 0
        v = -0.5 * math.pi / T * math.sin(math.pi * t / T) * w      # 경계 속도 (px/초, 왼쪽이 음수)
        tilt = max(-9.0, min(9.0, -0.06 * v))   # 움직이는 쪽 반대로 물이 쏠림
        return {"edge": p * w, "tilt": tilt, "ripple": 1.6}

    def _init_pill(self, hwnd):
        """양끝이 둥근 알약 모양 만들기. 부드러운 방식(PillRenderer)이 안 되면 창 모양 자르기로 대체."""
        w, h = self.fixed_size()
        try:
            font_px = round(self.root.winfo_fpixels(f"{self.FONT[1]}p"))
            self.renderer = PillRenderer(hwnd, w, h, FONT_PATH, font_px)
            self.click_through.use_layered_alpha = False   # 투명도는 PillRenderer가 처리
            if self.render():
                return
        except Exception:
            log_error("알약 모양 그리기 준비 실패 (대체 방식으로 표시)")
        # 대체 방식: 가장자리가 조금 울퉁불퉁하지만 어디서나 동작
        self.renderer = None
        if self.display == "hidden":   # 게이지를 못 그리므로 숨김이면 아무것도 안 보임 → 남은 시간으로
            self.display = "time"
            self.clock.config(text=self.clock_text("time"))
        self.click_through.use_layered_alpha = True
        self.root.attributes("-alpha", self.alpha)
        set_pill_region(hwnd, w, h)

    def render(self):
        """PillRenderer를 쓰는 중이면 현재 시간·테마·투명도로 다시 그린다."""
        if self.renderer is None:
            return False
        self._update_percent_text()   # 퍼센트는 그릴 때마다 새로 계산 (1초보다 자주 바뀌므로)
        bg, fg, progress, wave, glow = self._look_args(self._display_state())
        phase = time.monotonic() * self.WAVE_SPEED
        fx = self._finish_fx_frame()
        if fx is not None:
            phase *= 1.6   # 효과 중엔 잔물결도 더 빠르게
        text = self.clock.cget("text")
        if self.show_roll and self.display == "time":   # 퍼센트는 숫자가 너무 자주 바뀌어 굴리지 않음
            roll = self._roller.update(text)
        else:
            self._roller.reset()
            roll = None
        return self.renderer.render(text, bg, fg, self.alpha, progress, phase, wave, glow, fx, roll,
                                    photo=self._photo_layers(self._display_state()), size=self.font_size,
                                    bg_alpha=self.bg_alpha, font_alpha=self.font_alpha)

    def _photo_layers(self, look):
        """화면 모드 설정(look)이 사진 테마면 그릴 바탕(PillRenderer.photo_layers), 아니면 None."""
        img = self._photos.get(look["photo"]) if look["theme"] == "custom" else None
        if img is None or self.renderer is None:
            return None
        key = tuple(look[k] for k in self.PHOTO_KEYS)
        if key not in self._photo_cache:
            if len(self._photo_cache) > 8:   # 사진을 끄는 동안 위치마다 쌓이지 않게
                self._photo_cache.clear()
            over = self._photos.get(look["gauge"])
            self._photo_cache[key] = self.renderer.photo_layers(
                img, look["photo_pos"], look["photo_zoom"], look["photo_tone"],
                gauge=over and (over, look["gauge_pos"], look["gauge_zoom"]))
        layers = self._photo_cache[key]
        # 진행도를 껐으면 물 없이 사진만
        return layers if look["progress"] else dict(layers, liquid=None)

    def _look_args(self, look, schedule=None):
        """화면 모드 설정(look: _display_state 형식)으로 그릴 때의 (바탕색, 글자색, 진행률, 물결, 빛 번짐).
        schedule: 진행률 계산에 쓸 시간표 (없으면 위젯의 시간표)."""
        bg, fg = self.THEMES[look["theme"]]
        progress = self.work_progress(schedule) if look["progress"] else 0.0
        if progress >= 1 and look["finish_fx"]:
            progress = 0.0   # 퇴근 효과를 켰으면 퇴근 뒤엔 게이지가 빠진 빈 상태 (끄면 가득 찬 채로 둠)
        # 빛 번짐: 투명도가 낮을수록 많이 번지고, 투명도가 높아도 GLOW_MAX_ALPHA일 때만큼은 번짐
        glow = min(look["alpha"], self.GLOW_MAX_ALPHA) if look["haze"] else None
        return bg, fg, progress, look["wave"], glow

    def percent_text(self, schedule=None):
        """퍼센트 표시 글자. 소수점 셋째 자리까지, 반올림 대신 버림 (퇴근 직전에 100.000%로 먼저 보이지 않게)."""
        v = int(self.work_progress(schedule) * 100000)
        return f"{v // 1000}.{v % 1000:03d}%"

    def _update_percent_text(self):
        """퍼센트 표시 중(평일)이면 글자를 지금 값으로 바꾼다. 바뀌었으면 True."""
        if self.display != "percent" or self.today_times() is None:
            return False
        text = self.percent_text()
        if text == self.clock.cget("text"):
            return False
        self.clock.config(text=text)
        return True

    def _animate_wave(self):
        """자주 다시 그려야 할 때만 그린다: 물결이 움직이는 중(게이지 0%~100% 사이)이거나,
        숫자가 굴러가는 중이거나, 퍼센트 표시 중 값(0.001% 단위)이 바뀌었을 때."""
        try:
            if self._fx is not None or self._roller.moving or (self.renderer is not None
                                                               and self.show_progress
                                                               and self.show_wave
                                                               and 0 < self.work_progress() < 1):
                self.render()
            elif self._update_percent_text():
                self.render()   # PillRenderer를 못 쓰는 경우엔 글자(Label)만 바뀌고 이 줄은 아무것도 안 함
        except Exception:
            log_error("물결 애니메이션")   # 그리기 실패로 위젯이 멈추면 안 되므로 다음 프레임에 재시도
        playing = self._fx is not None and time.monotonic() >= self._fx   # 기다리는 중엔 보통 간격
        fast_timer("roll", self._roller.moving)
        self._anim_job = self.root.after(self.FX_FRAME_MS if playing else self.ROLL_FRAME_MS
                                         if self._roller.moving else self.WAVE_FRAME_MS, self._animate_wave)

    def set_display(self, mode):
        """위젯에 보일 내용: "time"(남은 시간) / "percent"(출근~퇴근 진행률) / "hidden"(글자 없음)."""
        self.display = mode
        save_config(display=mode)
        self.tick(reschedule=False)

    def today_times(self, now=None, schedule=None):
        """오늘의 (출근, 퇴근) 시간 문자열. 주말이면 None.
        schedule: 요일별 시간표 (없으면 위젯의 시간표. 설정 창 미리보기는 입력 중인 시간표를 넘김)."""
        schedule = schedule or self.schedule
        day = (now or datetime.now()).weekday()   # 0=월 ... 6=일
        return schedule[day] if day < len(schedule) else None

    def work_progress(self, schedule=None):
        """출근~퇴근 중 지금까지 지난 비율 (0.0 ~ 1.0). 주말은 0."""
        now = datetime.now()
        times = self.today_times(now, schedule)
        if times is None:
            return 0.0
        (sh, sm), (eh, em) = map(parse_time, times)
        start = now.replace(hour=sh, minute=sm, second=0, microsecond=0)
        end = now.replace(hour=eh, minute=em, second=0, microsecond=0)
        total = (end - start).total_seconds()
        if total <= 0:
            return 0.0
        return min(1.0, max(0.0, (now - start).total_seconds() / total))

    CAT_LIVELY_MIN = 10   # 퇴근 몇 분 전부터 고양이가 잠들지 않는지

    def leaving_soon(self):
        """퇴근 10분 전 ~ 그날 자정이면 True. 주말은 False."""
        now = datetime.now()
        times = self.today_times(now)
        if times is None:
            return False
        h, m = parse_time(times[1])
        return now >= now.replace(hour=h, minute=m, second=0, microsecond=0) - timedelta(minutes=self.CAT_LIVELY_MIN)

    def on_lock_menu(self):
        locked = not self.locked
        self.root.after(50, lambda: self.set_locked(locked))

    def set_locked(self, locked):
        if self.click_through is None:
            return
        was_locked, self.locked = self.locked, locked
        if locked:
            self.click_through.enable(self.alpha)
            if not was_locked:   # 이미 잠금 중이면 점검 루프가 돌고 있으므로 또 시작하지 않음
                self._poll_locked_click()
        else:
            self.click_through.disable()
        save_config(locked=locked)   # 다음 실행 때 같은 상태로 시작

    def _poll_locked_click(self):
        """잠금 중: 훅이 잡은 우클릭이 있으면 메뉴를 띄운다 (훅 콜백 안에서 Tk를 직접 건드리지 않기 위함)."""
        if not self.locked:
            return
        if self.click_through.take_click():
            x, y = self.root.winfo_pointerxy()
            self.click_through.bring_to_front()
            self.popup_menu(x, y)
        self.root.after(30, self._poll_locked_click)

    def quit(self):
        self.close_menu()
        if self.click_through is not None:
            self.click_through.disable()
        self.root.destroy()

    # ---------- 창 위치 / 드래그 ----------
    def fixed_size(self):
        """숫자가 바뀌어도 창 크기가 변하지 않도록, 가장 넓은 숫자 기준으로 크기를 고정 계산."""
        font = tkfont.Font(root=self.root, font=self.FONT)
        widest = max("0123456789", key=font.measure)
        text = f"{widest * 2}:{widest * 2}:{widest * 2}"
        w = font.measure(text) + self.PAD_X * 2 + 4
        h = font.metrics("linespace") + self.PAD_Y * 2 + 4
        return w, h

    def default_pos(self, w, h):
        """주 모니터 오른쪽 아래 기본 위치."""
        return self.root.winfo_screenwidth() - w - 20, self.root.winfo_screenheight() - h - 60

    def place_initial(self, saved_pos):
        """이전에 저장된 위치가 화면 안이면 그 자리에, 아니면 오른쪽 아래에 띄운다."""
        self.root.update_idletasks()
        w, h = self.fixed_size()
        x, y = self.default_pos(w, h)
        try:
            sx, sy = int(saved_pos[0]), int(saved_pos[1])
            # 모니터를 빼거나 해상도가 바뀌어 화면 밖이 되면 무시
            if self.is_on_screen(sx + w // 2, sy + h // 2):
                x, y = sx, sy
        except (TypeError, ValueError, IndexError, OverflowError):   # 설정 파일에 이상한 값이 있어도 기본 위치로
            pass
        self.root.geometry(f"{w}x{h}+{x}+{y}")

    def is_on_screen(self, x, y):
        """좌표가 연결된 모니터 중 하나 위에 있는지 (보조 모니터 포함)."""
        if os.name == "nt":
            try:
                import ctypes
                from ctypes import wintypes
                MONITOR_DEFAULTTONULL = 0
                user32 = ctypes.windll.user32
                user32.MonitorFromPoint.argtypes = (wintypes.POINT, wintypes.DWORD)
                user32.MonitorFromPoint.restype = wintypes.HMONITOR
                return bool(user32.MonitorFromPoint(wintypes.POINT(x, y), MONITOR_DEFAULTTONULL))
            except (OSError, AttributeError):
                pass
        return 0 <= x < self.root.winfo_screenwidth() and 0 <= y < self.root.winfo_screenheight()

    def start_drag(self, e):
        self._dragging = True
        self._dx, self._dy = e.x_root - self.root.winfo_x(), e.y_root - self.root.winfo_y()

    def on_drag(self, e):
        x, y = e.x_root - self._dx, e.y_root - self._dy
        self.root.geometry(f"+{x}+{y}")
        if self._cat is not None:
            self._cat.drag(x, y)   # 위젯과 같은 순간에 옮겨서 뒤처져 보이지 않게

    def end_drag(self, e):
        self._dragging = False
        if self._cat is not None:
            self._cat.drop()
        pos = [self.root.winfo_x(), self.root.winfo_y()]
        if pos != load_config().get("pos"):   # 그냥 클릭만 한 경우엔 저장하지 않음
            save_config(pos=pos)

    def show_menu(self, e):
        self.popup_menu(e.x_root, e.y_root)

    def menu_items(self):
        """우클릭 메뉴 항목. 열 때마다 새로 만들어 현재 상태(잠금이면 자물쇠 표시)를 반영한다."""
        sep = {"type": "separator"}
        return [
            {"type": "check", "label": "잠금", "icon": "lock", "checked": self.locked,
             "command": self.on_lock_menu, "enabled": self.click_through is not None},
            # 화면 모드 / 투명도 / 기본 설정 / 시간 변경 탭
            {"type": "command", "label": "설정", "icon": "gear", "command": self.open_settings},
            sep,
            {"type": "command", "label": "종료", "icon": "power", "command": self.quit},
        ]

    def popup_menu(self, x, y):
        self.close_menu()
        self._menu_gen += 1
        self._menu = PopupMenu(self.root, self.menu_items(), self.ui_theme(),
                               on_close=self._on_menu_closed)
        self._menu_open = True   # 메뉴가 떠 있는 동안에는 watch가 창 순서를 건드리지 않음
        self._menu.open(x + 1, y + 1)
        self._mouse_prev = self._mouse_buttons()   # 메뉴를 연 그 클릭은 '바깥 클릭'으로 치지 않음
        self.root.after(30, lambda gen=self._menu_gen: self._watch_menu_click(gen))

    def close_menu(self):
        if self._menu is not None:
            self._menu.close()

    def _on_menu_closed(self):
        self._menu = None
        self._menu_open = False

    @staticmethod
    def _mouse_buttons():
        """Windows: 지금 눌려 있는 마우스 버튼(왼쪽·오른쪽·가운데)을 비트로 돌려준다."""
        if os.name != "nt":
            return 0
        try:
            import ctypes
            gaks = ctypes.windll.user32.GetAsyncKeyState
            gaks.restype = ctypes.c_short
            return sum(1 << n for n, vk in enumerate((0x01, 0x02, 0x04)) if gaks(vk) & 0x8000)
        except (OSError, AttributeError):
            return 0

    def _watch_menu_click(self, gen):
        """메뉴가 떠 있는 동안 메뉴 바깥(다른 프로그램 포함)을 클릭하면 메뉴를 닫는다."""
        if self._menu is None or gen != self._menu_gen:
            return
        now = self._mouse_buttons()
        pressed, self._mouse_prev = now & ~self._mouse_prev, now
        if pressed and not self._menu.contains(*self.root.winfo_pointerxy()):
            self.close_menu()
            return
        self.root.after(30, lambda: self._watch_menu_click(gen))

    # ---------- 사라짐 방지 ----------
    def watch(self):
        """주기적으로 위젯이 보이는 상태인지 점검하고, 아니면 되살린다.

        - 모니터를 빼거나 해상도가 바뀌어 화면 밖에 있게 되면 → 오른쪽 아래로 되돌림
        - Win+D 등으로 숨겨졌거나 다른 창에 밀려 '항상 위'가 풀렸으면 → 다시 표시·맨 위로
        드래그 중이거나 메뉴·설정 창이 떠 있을 때는 방해하지 않도록 건너뛴다.
        """
        try:
            dialog_open = getattr(self, "_dialog", None) is not None
            if not (getattr(self, "_dragging", False) or getattr(self, "_menu_open", False)
                    or dialog_open):
                w, h = self.root.winfo_width(), self.root.winfo_height()
                x, y = self.root.winfo_x(), self.root.winfo_y()
                if not self.is_on_screen(x + w // 2, y + h // 2):
                    x, y = self.default_pos(w, h)
                    self.root.geometry(f"+{x}+{y}")
                    save_config(pos=[x, y])
                if self.guard is not None:
                    self.guard.restore()
                    if self._cat is not None:
                        self._cat.guard.restore()
                else:
                    self.root.deiconify()
                    self.root.attributes("-topmost", True)
        except Exception:
            pass   # 점검 실패로 위젯이 멈추면 안 되므로 무시하고 다음 주기에 재시도
        self.root.after(self.WATCH_MS, self.watch)

    # ---------- 화면 모드 ----------
    def ui_theme(self):
        """우클릭 메뉴·설정 창에 쓸 색 ("dark" / "light"). 사용자 설정(사진)이면 위젯과 구분되게
        밝은 사진은 다크, 어두운 사진은 라이트. 밝기 기준은 글자색 자동과 같다."""
        if self.theme != "custom":
            return self.theme
        layers = self._photo_layers(self._display_state())
        return "light" if layers is not None and not layers["bright"] else "dark"   # 사진을 못 그리면 다크

    def apply_theme(self, theme):
        bg, fg = self.THEMES[theme]
        self.root.configure(bg=bg)
        self.clock.config(bg=bg, fg=fg)
        self.render()

    def set_theme(self, theme):
        self.theme = theme
        self.apply_theme(theme)
        save_config(theme=theme)

    # ---------- 투명도 ----------
    def set_alpha(self, value):
        self.alpha = clamp_alpha(value)
        if self.renderer is not None:
            self.render()
        else:
            self.root.attributes("-alpha", self.alpha)
        if self.click_through is not None and self.locked:
            self.click_through.enable(self.alpha)   # Tk가 창 스타일을 바꿨을 수 있어 다시 적용
        save_config(alpha=self.alpha)

    def on_wheel(self, e):
        dlg = getattr(self, "_dialog", None)
        if dlg is not None and dlg.winfo_exists():
            return   # 설정 창은 열 때의 투명도를 갖고 있어서, 여기서 바꿔도 확인을 누르면 되돌아감
        step = 0.05 if e.delta > 0 else -0.05   # 휠 위로: 진하게, 아래로: 투명하게
        self.set_alpha(self.alpha + step)

    # ---------- 설정 창 공통 틀 ----------
    def _focus_open_dialog(self, kind):
        """같은 창이 이미 떠 있으면 앞으로 가져오고 True. 다른 창이 떠 있으면 닫고 False (창은 한 번에 하나)."""
        dlg = getattr(self, "_dialog", None)
        if dlg is None or not dlg.winfo_exists():
            self._dialog = None
            return False
        if getattr(self, "_dialog_kind", None) == kind:
            dlg.lift()
            dlg.focus_force()
            return True
        dlg.destroy()   # 확인을 누르지 않은 채 닫히므로 고르던 내용은 버려짐 (취소와 같음)
        self._dialog = None
        return False

    def _dialog_shell(self, kind, title_text, on_close):
        """설정 창의 공통 틀. 우클릭 메뉴처럼 테두리 없는 창에 직접 그려 다크/라이트 모드 색을 따른다.
        제목줄(드래그로 이동, ✕로 닫기)까지 만들고 (창, 내용을 넣을 Frame, 색, 글꼴 이름)을 돌려준다.
        on_close: ✕·Esc로 닫을 때 부를 함수.

        (tkinter 기본 simpledialog는 테두리 없는(overrideredirect) + 항상 위(topmost) 창에
        종속되면 Windows에서 버튼 클릭이 먹지 않는 문제가 있어서 원래부터 직접 만든 창을 쓴다.)
        """
        c = UI_COLORS[self.ui_theme()]
        family = PopupMenu.FONT[0]
        win11 = is_windows11()   # Windows 11은 둥근 모서리 + 시스템 테두리, 그 외는 1px 테두리를 직접 그림
        dlg = tk.Toplevel(self.root, bg=c["bg"], highlightthickness=0 if win11 else 1,
                          highlightbackground=c["border"], highlightcolor=c["border"])
        # self._dialog(지금 떠 있는 창)로는 화면에 보일 때(_show_settings) 등록한다 (미리 만들어 둘 수 있게)
        dlg.withdraw()
        dlg.overrideredirect(True)
        dlg.attributes("-topmost", True)   # 위젯보다 위에 보이도록
        if os.name == "nt":
            # 화면에 뜨기 전에 '도구 창'으로: 작업표시줄·Alt+Tab에 아예 안 나옴
            # (띄운 뒤에 바꾸면 작업표시줄에 잠깐 떴다 사라짐)
            dlg.attributes("-toolwindow", True)

        # 제목줄: 드래그로 창 이동, ✕로 닫기
        header = tk.Frame(dlg, bg=c["bg"])
        header.pack(fill="x", padx=(18, 10), pady=(6, 0))   # 오른쪽 10 + 버튼 안 여백 10 = 내용 여백 20 (✕ 끝이 내용 오른쪽 선에 맞음)
        title = tk.Label(header, text=title_text, font=(family, 11, "bold"), bg=c["bg"], fg=c["fg"])
        title.pack(side="left")
        # ✕는 글자로 쓰면 글꼴 여백 때문에 한쪽으로 치우쳐서, 정중앙에 선으로 직접 그린다 (가운데가 딱 떨어지게 크기는 홀수)
        close_btn = tk.Canvas(header, width=29, height=27, bg=c["bg"], highlightthickness=0, cursor="hand2")
        for y1, y2 in ((9, 18), (17, 8)):   # 선의 끝점은 그려지지 않아 1px 더 길게
            close_btn.create_line(10, y1, 19, y2, fill=c["dim"], tags="x")
        close_btn.pack(side="right")

        def paint_close(bg, fg):
            close_btn.configure(bg=bg)
            close_btn.itemconfigure("x", fill=fg)

        close_btn.bind("<Enter>", lambda e: paint_close(c["button_hover"], c["fg"]))
        close_btn.bind("<Leave>", lambda e: paint_close(c["bg"], c["dim"]))
        close_btn.bind("<ButtonRelease-1>", lambda e: on_close())
        dlg.bind("<Escape>", lambda e: on_close())
        dlg.protocol("WM_DELETE_WINDOW", on_close)

        drag = {}

        def start_move(e):
            drag["dx"], drag["dy"] = e.x_root - dlg.winfo_x(), e.y_root - dlg.winfo_y()

        def move(e):
            dlg.geometry(f"+{e.x_root - drag['dx']}+{e.y_root - drag['dy']}")

        for w in (header, title):
            w.bind("<ButtonPress-1>", start_move)
            w.bind("<B1-Motion>", move)

        body = tk.Frame(dlg, bg=c["bg"])
        body.pack(fill="x", padx=20, pady=(4, 18))
        return dlg, body, c, family

    # 설정 창 열기/닫기: 스마트폰 폴더처럼 작게 시작해 튕기듯 커지고, 닫을 땐 살짝 부풀었다 쏙 줄어듦
    DIALOG_OPEN_MS = 320    # 열리는 시간
    DIALOG_CLOSE_MS = 200   # 닫히는 시간
    DIALOG_MIN_SCALE = 0.6  # 시작(열기)·끝(닫기) 크기 비율
    DIALOG_BOUNCE = 1.3     # 튕김 세기 (0이면 튕김 없음)
    POP_KEY = "#010203"     # 대역 창에서 투명하게 뚫을 색 (창 그림 바깥 부분)

    def _pop_dialog(self, dlg, opening, done=None):
        """창을 그림으로 찍어 '대역 창'에서 키우거나 줄여 보여 준다 (Tk 창은 내용 확대가 안 돼서).

        열기: 진짜 창은 투명하게 둔 채 대역이 작게→살짝 크게→제 크기로 튕긴 뒤 진짜 창을 보임.
        닫기: 진짜 창을 숨기고 대역이 살짝 커졌다가 작아지며 사라진 뒤 진짜 창을 없앰.
        그림을 못 찍으면(Windows가 아니거나 실패) 애니메이션 없이 바로 처리한다.
        """
        def finish():
            try:
                if opening:
                    dlg.attributes("-alpha", 1.0)
                else:
                    dlg.destroy()
            except tk.TclError:
                pass
            if done:
                done()

        try:
            dlg.update_idletasks()
            x, y, w, h = dlg.winfo_rootx(), dlg.winfo_rooty(), dlg.winfo_width(), dlg.winfo_height()
            frame = int(dlg.wm_frame(), 16)
            fx, fy = x, y
            if os.name == "nt":   # 테두리를 포함한 바깥 창 위치·크기 (그림은 바깥 창 기준)
                import ctypes
                from ctypes import wintypes
                rc = wintypes.RECT()
                ctypes.windll.user32.GetWindowRect(wintypes.HWND(frame), ctypes.byref(rc))
                fx, fy, w, h = rc.left, rc.top, rc.right - rc.left, rc.bottom - rc.top
            shot = capture_window(frame, w, h) if os.name == "nt" else None
        except (tk.TclError, OSError, ValueError):
            shot = None
        if shot is None:
            finish()
            return

        from PIL import Image, ImageDraw, ImageTk
        if is_windows11():   # Windows 11 창은 모서리가 둥글어서 대역 그림도 둥글게 (바깥은 투명색)
            mask = Image.new("L", (w, h), 0)
            ImageDraw.Draw(mask).rounded_rectangle((0, 0, w - 1, h - 1), radius=8, fill=255)
            shot = Image.composite(shot, Image.new("RGB", (w, h), self.POP_KEY), mask)

        margin_x, margin_y = int(w * 0.06) + 2, int(h * 0.06) + 2   # 튕길 때 커지는 만큼 여유
        cw, ch = w + margin_x * 2, h + margin_y * 2
        proxy = tk.Toplevel(self.root, bg=self.POP_KEY)
        proxy.withdraw()   # 설정을 다 마친 뒤에 띄움
        proxy.overrideredirect(True)
        proxy.attributes("-topmost", True)
        proxy.attributes("-alpha", 0.0)
        if os.name == "nt":
            proxy.attributes("-toolwindow", True)   # 뜨기 전에: 작업표시줄에 안 나오게
        try:
            proxy.attributes("-transparentcolor", self.POP_KEY)
        except tk.TclError:
            pass
        proxy.geometry(f"{cw}x{ch}+{fx - margin_x}+{fy - margin_y}")
        view = tk.Label(proxy, bg=self.POP_KEY, bd=0, highlightthickness=0)
        view.place(x=0, y=0, width=cw, height=ch)
        proxy.deiconify()

        k, lo = self.DIALOG_BOUNCE, self.DIALOG_MIN_SCALE
        ms = self.DIALOG_OPEN_MS if opening else self.DIALOG_CLOSE_MS
        clock = {"t0": None}   # 첫 장면이 실제로 화면에 나온 뒤부터 시간을 잼 (앞 장면이 건너뛰어지지 않게)

        def frame_at(t):
            if opening:   # easeOutBack: 빠르게 커지며 살짝 지나쳤다가 제 크기로
                e = 1 + (k + 1) * (t - 1) ** 3 + k * (t - 1) ** 2
                return lo + (1 - lo) * e, min(t * 3, 1.0)
            # easeInBack: 살짝 부풀었다가 점점 빠르게 줄어듦
            e = (k + 1) * t ** 3 - k * t ** 2
            return 1 - (1 - lo) * e, 1 - t ** 2

        def step():
            try:
                if clock["t0"] is None:
                    clock["t0"], t = time.monotonic(), 0.0
                else:
                    t = min((time.monotonic() - clock["t0"]) * 1000 / ms, 1.0)
                scale, alpha = frame_at(t)
                sw, sh = max(int(w * scale), 1), max(int(h * scale), 1)
                canvas = Image.new("RGB", (cw, ch), self.POP_KEY)
                canvas.paste(shot.resize((sw, sh), Image.BILINEAR), ((cw - sw) // 2, (ch - sh) // 2))
                photo = ImageTk.PhotoImage(canvas)
                view.configure(image=photo)
                view.image = photo
                proxy.attributes("-alpha", max(min(alpha, 1.0), 0.0))
                if t < 1:
                    proxy.after(15, step)
                    return
                finish()
                proxy.after(30, proxy.destroy)   # 진짜 창이 그려진 다음에 대역을 치워 깜빡임 방지
            except tk.TclError:
                try:
                    proxy.destroy()
                except tk.TclError:
                    pass
                finish()

        if not opening:
            try:
                dlg.attributes("-alpha", 0.0)   # 대역이 대신 보이는 동안 진짜 창은 숨김
            except tk.TclError:
                pass
        proxy.lift()
        step()

    def _close_dialog(self):
        dlg = getattr(self, "_dialog", None)
        self._dialog = None   # 사라지는 동안에도 새 창은 바로 열 수 있게 먼저 비워 둠
        if dlg is None:
            return
        try:
            if not dlg.winfo_exists():
                return
            if os.name == "nt":
                dlg.attributes("-disabled", True)   # 사라지는 중에 확인 등이 두 번 눌리지 않게
        except tk.TclError:
            return
        self._pop_dialog(dlg, opening=False)
        # 다 사라진 뒤 한가할 때 다음에 열 설정 창을 미리 만들어 둠 (다시 열 때 바로 뜨게)
        self._schedule_prebuild(self.DIALOG_CLOSE_MS + 400)

    def _place_dialog(self, dlg):
        """창을 투명(alpha 0)한 채로 위젯이 있는 모니터 가운데에 띄운다.
        (작업표시줄에 안 나오게 하는 건 _dialog_shell에서 뜨기 전에 -toolwindow로 해 둠)"""
        dlg.update_idletasks()
        w, h = dlg.winfo_reqwidth(), dlg.winfo_reqheight()
        left, top, right, bottom = monitor_workarea(self.root, self.root.winfo_rootx(),
                                                    self.root.winfo_rooty())
        dlg.attributes("-alpha", 0.0)
        dlg.geometry(f"+{left + (right - left - w) // 2}+{top + (bottom - top - h) // 2}")
        if dlg.state() == "withdrawn":
            dlg.deiconify()
            dlg.update_idletasks()
            if is_windows11():
                style_popup_window(int(dlg.wm_frame(), 16), UI_COLORS[self.ui_theme()]["border"])

    def _present_dialog(self, dlg, opened):
        """다 만든(또는 미리 만들어 둔) 설정 창을 위젯이 있는 모니터 가운데에 튕기듯 띄운다. 다 열리면 opened()를 부름."""
        # 투명한 상태로 제자리에 띄워 두고, 대역 그림이 튕기듯 커진 다음 진짜 창을 보임 (_pop_dialog)
        self._place_dialog(dlg)
        if os.name == "nt":
            force_foreground(int(dlg.wm_frame(), 16))   # 다른 프로그램이 앞에 있어도 바로 입력되도록
        dlg.lift()
        dlg.focus_force()
        dlg.update()   # 탭 밑줄 등까지 다 그려진 뒤에 찍어야 대역 그림이 진짜 창과 같음
        # 바깥 클릭 감시는 다 열린 뒤부터 (열리는 중에 닫으면 두 애니메이션이 겹침)
        def done():
            self._watch_dialog_click(dlg, self._mouse_buttons())
            opened()

        self._pop_dialog(dlg, opening=True, done=done)

    def _watch_dialog_click(self, dlg, prev, pending=None):
        """설정 창이 떠 있는 동안 창 바깥(다른 프로그램 포함)을 클릭하면 취소처럼 닫는다.
        prev: 지난번 점검 때 눌려 있던 마우스 버튼 (새로 눌린 순간만 클릭으로 침 → 안에서 눌러 밖으로 끄는 건 무시).
        제거 확인 창이 떠 있으면: 설정 창 쪽을 누르면 확인 창만, 두 창 모두의 바깥을 누르면 둘 다 닫는다.
        pending: 확인 창 바깥을 눌러 버튼을 떼기를 기다리는 중 (확인 창, 설정 창도 닫을지)."""
        if getattr(self, "_dialog", None) is not dlg:
            return   # 이미 닫혔음

        def inside(win, x, y):
            left, top = win.winfo_rootx(), win.winfo_rooty()
            return left <= x < left + win.winfo_width() and top <= y < top + win.winfo_height()

        try:
            now = self._mouse_buttons()
            if self._picking:   # 사진 고르는 창에서 누르는 것은 바깥 클릭이 아님
                pass
            elif pending is not None:
                # 누르는 순간 확인 창을 닫으면 설정 창이 풀려서, 버튼을 떼는 동작이 그 자리의
                # 설정 버튼을 눌러 버린다 → 버튼을 다 떼고 한 번 더 지난 뒤에 닫음
                if not now and not prev:
                    win, close_all = pending
                    pending = None
                    if self._confirm is not None and self._confirm[0] is win:
                        self._confirm[1]()
                    if close_all:
                        self._close_dialog()
                        return
            elif now & ~prev:
                x, y = self.root.winfo_pointerxy()
                if self._confirm is not None:
                    if not inside(self._confirm[0], x, y):
                        pending = (self._confirm[0], not inside(dlg, x, y))
                # 설정 창이 막혀 있으면 확인 창이 열리는 중 → 다 열릴 때까지 무시
                elif not (os.name == "nt" and dlg.attributes("-disabled")) and not inside(dlg, x, y):
                    self._close_dialog()
                    return
        except tk.TclError:   # 그사이 창이 없어진 경우
            return
        self.root.after(30, lambda: self._watch_dialog_click(dlg, now, pending))

    # ---------- 설정 창 미리 만들기 ----------
    # 설정 창은 위젯이 100개 가까이라 만들고 처음 그리는 데 0.3~0.5초가 걸려 열 때 굼떠 보인다.
    # 그래서 한가할 때 다음에 열 창을 미리 만들어, 투명 + 클릭 통과 상태로 화면에 숨겨 둔다.
    # 열 때 그 사이 설정·시간표·날짜·자동 실행이 바뀌었으면(_settings_key가 다르면) 버리고 새로 만든다.
    def _settings_key(self):
        return (sorted(self._display_state().items()), [tuple(p) for p in self.schedule],
                datetime.now().date(), get_autostart() if os.name == "nt" else None)

    def _schedule_prebuild(self, ms):
        job = getattr(self, "_prebuild_job", None)
        if job:
            self.root.after_cancel(job)
        self._prebuild_job = self.root.after(ms, self._prebuild_settings)

    def _prebuild_settings(self):
        self._prebuild_job = None
        if getattr(self, "_prebuilt", None) is not None or getattr(self, "_dialog", None) is not None:
            return   # 이미 만들어 뒀거나 설정 창이 떠 있으면 할 일 없음
        try:
            built = self._build_settings_dialog()
            dlg = built["dlg"]
            self._place_dialog(dlg)
            if os.name == "nt":
                dlg.attributes("-disabled", True)   # 숨어 있는 동안 키보드·마우스를 받지 않게
                set_ex_style(int(dlg.wm_frame(), 16), add=WS_EX_TRANSPARENT)   # 클릭은 아래 창으로 통과
            built["draw"]()   # 미리보기까지 그려 둠
            dlg.update()      # 처음 그리기(가장 오래 걸리는 부분)를 지금 끝내 둠
            # 탭 전환 애니메이션용으로 탭마다 모습을 찍어 둠 (투명한 동안). 먼저 탭 하나를 골라 둬야
            # 실제로 열었을 때와 크기가 같음 (고른 탭 이름이 굵은 글씨라 탭 줄 높이가 달라짐)
            built["set_tab"]("화면 모드")
            dlg.update()
            built["capture_pages"]()
            built["captured"] = True
            self._prebuilt = built
        except Exception:
            log_error("설정 창 미리 만들기")

    def _take_prebuilt_settings(self):
        """미리 만들어 둔 설정 창을 꺼낸다. 없거나 지금 상태와 안 맞으면 None (맞지 않는 건 버림)."""
        built, self._prebuilt = getattr(self, "_prebuilt", None), None
        if built is None:
            return None
        try:
            if built["dlg"].winfo_exists() and built["key"] == self._settings_key():
                return built
            built["dlg"].destroy()
        except tk.TclError:
            pass
        return None

    # ---------- 설정 창 (화면 모드 / 투명도 / 기본 설정 / 시간 변경) ----------
    def open_settings(self, tab="화면 모드"):
        """설정 창을 tab 탭으로 연다 (위젯 더블클릭은 시간 변경 탭)."""
        # 마우스 이벤트 처리가 끝난 뒤에 창을 띄워야 클릭이 꼬이지 않음
        self.root.after(50, lambda: self._open_settings_dialog(tab))

    def _display_state(self):
        """설정 창에서 바꾸는 값들: 화면 모드(테마·빛 번짐·롤링·진행도·물결·퇴근 효과) + 투명도(위젯·배경·폰트) + 표시(남은 시간/퍼센트) + 폰트 사이즈."""
        return {"theme": self.theme, "haze": self.show_haze, "progress": self.show_progress,
                "wave": self.show_wave, "finish_fx": self.show_finish_fx, "alpha": self.alpha,
                "bg_alpha": self.bg_alpha, "font_alpha": self.font_alpha,
                "display": self.display, "font_size": self.font_size, "roll": self.show_roll, "cat": self.show_cat,
                **{k: getattr(self, k) for k in self.PHOTO_KEYS}}

    def _apply_display_state(self, state):
        """설정을 한꺼번에 적용·저장 (설정 창에서 확인을 눌렀을 때)."""
        self.show_haze, self.show_progress, self.show_wave = (state["haze"], state["progress"],
                                                              state["wave"])
        self.show_finish_fx, self.show_roll = state["finish_fx"], state["roll"]
        self.show_cat, self.font_size = state["cat"], state["font_size"]
        self.bg_alpha, self.font_alpha = state["bg_alpha"], state["font_alpha"]
        self.apply_cat()
        save_config(haze=self.show_haze, progress=self.show_progress, wave=self.show_wave,
                    finish_fx=self.show_finish_fx, roll=self.show_roll, cat=self.show_cat, font_size=self.font_size,
                    bg_alpha=self.bg_alpha, font_alpha=self.font_alpha)
        if state["photo"] != self.photo:
            try:
                save_photo(self._photos[state["photo"]])
            except Exception:
                log_error("사용자 사진 저장")   # 이번에 켜 둔 동안은 그대로 보임
        if state["gauge"] != self.gauge:
            try:
                if state["gauge"]:
                    save_photo(self._photos[state["gauge"]], gauge_path())
                elif os.path.exists(gauge_path()):   # 진행도 배경 사진을 뺐음
                    os.remove(gauge_path())
            except Exception:
                log_error("진행도 배경 사진 저장")
        for k in self.PHOTO_KEYS:
            setattr(self, k, state[k])
        self._photos = {k: v for k, v in self._photos.items() if k in (self.photo, self.gauge)}   # 안 쓰는 사진은 버림
        save_config(**{k: getattr(self, k) for k in self.PHOTO_KEYS if k not in ("photo", "gauge")})
        self.theme = state["theme"]
        self.apply_theme(state["theme"])
        save_config(theme=state["theme"])
        if state["alpha"] != self.alpha:
            self.set_alpha(state["alpha"])
        self.set_display(state["display"])   # 글자를 바꾸고 다시 그리기까지 함

    # ---------- 사용자 설정 프리셋 ----------
    # kind: "photo"(위젯 배경) / "gauge"(진행도 배경). 목록이 서로 다르다
    def _set_presets(self, kind, presets):
        """설정 파일에 먼저 쓰고, 성공하면 목록을 바꾼다."""
        save_config(**{kind + "_presets": presets})
        self.presets[kind] = presets

    def add_preset(self, kind, img, look):
        """사진과 위치·크기(위젯 배경은 글자 명도도)를 맨 앞 빈 칸에 저장하고 그 칸 번호를 돌려준다
        (설정 창의 확인과 상관없이 바로 파일에 씀)."""
        n = 1   # 파일 이름은 칸 번호와 상관없이 안 쓰는 번호로
        while os.path.exists(preset_path(f"{PRESET_FILES[kind]}{n}.jpg")):
            n += 1
        name = f"{PRESET_FILES[kind]}{n}.jpg"
        save_photo(img, preset_path(name))
        self._preset_layers.pop(name, None)
        self._set_presets(kind, self.presets[kind] + [
            {"file": name, **{k: look[k] for k in self.PHOTO_KEYS if k.startswith(kind + "_")}}])
        return len(self.presets[kind]) - 1

    def delete_preset(self, kind, slot):
        """프리셋을 지운다. 뒤 칸들은 하나씩 앞으로 당겨진다."""
        name = self.presets[kind][slot]["file"]
        self._set_presets(kind, self.presets[kind][:slot] + self.presets[kind][slot + 1:])
        self._preset_layers.pop(name, None)
        try:
            os.remove(preset_path(name))
        except OSError:
            pass   # 이미 없으면 그만

    def drop_broken_presets(self, kind):
        """사진 파일이 없어졌거나 깨진 프리셋을 목록에서 뺀다 (중간에 빈칸이 생기지 않게)."""
        self.presets[kind] = [p for i, p in enumerate(self.presets[kind]) if self.preset_layers(kind, i) is not None]

    def preset_layers(self, kind, slot):
        """프리셋 칸의 작은 그림용 바탕. 빈 칸이거나 사진을 읽을 수 없으면 None."""
        if slot >= len(self.presets[kind]):
            return None
        look = self.presets[kind][slot]
        name = look["file"]
        if self._preset_layers.get(name) is None:
            layers = None
            if os.path.exists(preset_path(name)):
                try:
                    layers = self.renderer.photo_layers(load_photo(preset_path(name)), look[kind + "_pos"],
                                                        look[kind + "_zoom"], look.get("photo_tone"))
                except Exception:
                    log_error("프리셋 사진 읽기")
            self._preset_layers[name] = layers
        return self._preset_layers[name]

    PREVIEW_PROGRESS = 0.5   # 미리보기 게이지: 실제 진행률 대신 늘 이만큼 (효과가 잘 보이게 고정. 퍼센트 글자는 실제 값)

    def _open_settings_dialog(self, tab="화면 모드"):
        """설정 창. 맨 위 미리보기 아래에 [화면 모드] [투명도] [기본 설정] [시간 변경] 탭.
        고르는 내용은 미리보기에만 바로 반영되고, 확인을 눌러야 실제 위젯에 적용된다.
        취소·✕·Esc·창 바깥 클릭이면 아무것도 바꾸지 않고 닫는다."""
        if self._focus_open_dialog("settings"):
            self._settings_select_tab(tab)   # 이미 떠 있으면 그 탭으로만 넘김
            return
        built = self._take_prebuilt_settings() or self._build_settings_dialog()
        dlg = built["dlg"]
        self._dialog, self._dialog_kind = dlg, "settings"
        self._settings_select_tab = built["select_tab"]   # 창이 떠 있을 때 다른 탭으로 다시 열기용
        built["set_tab"](tab)
        built["draw"]()
        built["active"]["on"] = True   # 이제부터 미리보기 애니메이션을 계속 그림
        if os.name == "nt":   # 미리 만들어 둔 창이면 숨김용 설정(입력 막기·클릭 통과)을 풂
            dlg.attributes("-disabled", False)
            dlg.update_idletasks()
            set_ex_style(int(dlg.wm_frame(), 16), remove=WS_EX_TRANSPARENT)
        if not built.get("captured"):   # 바로 만든 창이면: 투명하게 띄운 채 탭 모습을 찍어 둠
            try:
                self._place_dialog(dlg)
                built["capture_pages"]()
            except tk.TclError:
                pass
        built["auto_check"]()   # 새 버전이 있는지 (기다리지 않음. 열리는 동안 미리 확인해서 다 열리자마자 알려 줌)
        self._present_dialog(dlg, built["opened"])
        if tab == "시간 변경":
            built["select_tab"](tab)

    def _build_settings_dialog(self):
        """설정 창을 화면에 띄우지 않고(숨긴 채) 만든다. 띄우는 건 _open_settings_dialog.
        돌려주는 값: {"dlg", "select_tab", "set_tab", "draw"(미리보기 한 번 그리기),
        "active"(True일 때만 미리보기를 계속 그림), "key"(만들 때의 _settings_key)}."""
        key = self._settings_key()
        draft = self._display_state()   # 창에서 고르는 중인 설정 (확인 전까지 위젯엔 반영 안 함)
        active = {"on": False}   # 숨겨져 있는 동안엔 미리보기를 계속 그리지 않음 (CPU 절약)

        def cancel():
            self._close_dialog()

        dlg, body, c, family = self._dialog_shell("settings", "설정", cancel)
        pill = self.renderer is not None   # 미리보기·빛 번짐·진행도·물결은 알약 그리기(PillRenderer)를 쓸 때만
        refreshers = []   # 설정이 바뀌면 버튼·체크 표시·탭을 모두 다시 그림 (미리보기는 계속 다시 그림)
        preview_fx = {"start": None}   # 미리보기에서 재생 중인 퇴근 효과의 시작 시각 (실제 위젯과 따로)

        preview_roller = DigitRoller()     # 미리보기의 롤링 (실제 위젯과 따로)

        # 미리보기의 고양이 (실제 위젯과 따로)
        preview_cat = Cat(self.renderer.h / 32) if pill else None

        def play_preview_cat():
            if time.monotonic() - preview_cat.stretch_at >= Cat.STRETCH_SEC:   # 하는 중에 또 누르면 그대로 둠
                preview_cat.stretch()

        def cat_shown():
            """미리보기에 고양이가 보이는 정도 0~1. 꺼져 있어도 ▶ 미리보기를 누르면 기지개를 켜는 동안만 나타남."""
            if draft["cat"]:
                return 1.0
            t = time.monotonic() - preview_cat.stretch_at
            return max(0.0, min(1.0, t / 0.25, (Cat.STRETCH_SEC - t) / 0.4))

        def play_preview_fx():
            if pill:
                preview_fx["start"] = time.monotonic()
                fast_timer("preview", True)

        def changed():
            for r in refreshers:
                r()

        # ----- 미리보기: 실제 위젯과 같은 그림을 같은 크기로, 조금 어두운(밝은) 무대 위에 그린다 -----
        if pill:
            from PIL import ImageTk
            stage = tk.Frame(body, bg=c["input"], highlightthickness=1,
                             highlightbackground=c["border"])
            stage.pack(fill="x", pady=(8, 0))
            view = tk.Label(stage, bg=c["input"], bd=0)
            view.pack(padx=24)
            # 알약 위로 고양이가 앉을 자리까지 한 그림으로 그림. 고양이를 켜고 꺼도 창 크기는 그대로고 알약만 조금 내려감
            view_h = self.renderer.h + preview_cat.body_h + 7
            stage_rgb = tuple(v // 256 for v in self.root.winfo_rgb(c["input"]))

            def draw_once():
                try:
                    # 남은 시간·퍼센트 글자는 실제 값: 시간 변경 탭에 입력 중인 시간이 올바르면
                    # 그 시간표로 계산 (아니면 지금 시간표)
                    schedule = read_schedule()[0]
                    bg, fg, _, wave, glow = self._look_args(draft, schedule)
                    text = self.clock_text(draft["display"], schedule)
                    # 게이지는 실제 진행률과 상관없이 50% 고정 (진행도를 켰을 때만)
                    progress = self.PREVIEW_PROGRESS if draft["progress"] else 0.0
                    phase = time.monotonic() * self.WAVE_SPEED
                    fx = None
                    if preview_fx["start"] is not None:   # 미리보기 안에서 퇴근 효과 재생 중
                        fx = self._fx_shape(preview_fx["start"])
                        if fx is None:
                            preview_fx["start"] = None
                            fast_timer("preview", False)
                        else:
                            phase *= 1.6
                    if draft["roll"] and draft["display"] == "time":
                        roll = preview_roller.update(text)
                    else:
                        preview_roller.reset()
                        roll = None
                    img = self.renderer.compose(text, bg, fg, progress,
                                                phase, wave, glow, fx, roll,
                                                photo=self._photo_layers(draft), size=draft["font_size"],
                                                bg_alpha=draft["bg_alpha"], font_alpha=draft["font_alpha"])
                    # 위젯 투명도도 반영해서 무대 색 위에 겹친다
                    img.putalpha(img.getchannel("A").point(lambda v: int(v * draft["alpha"])))
                    base = self.renderer.Image.new("RGBA", (img.width, view_h), stage_rgb + (255,))
                    shown = cat_shown()   # 고양이가 나타나는 만큼 알약이 가운데에서 아래로 비켜남
                    middle = (view_h - img.height) // 2
                    top = round(middle + (view_h - img.height - 6 - middle) * shown)
                    base.alpha_composite(img, (0, top))
                    if shown > 0:
                        left, up = img.width - preview_cat.body_w - img.height // 3 - preview_cat.left, top - preview_cat.ground
                        mx, my = (a - b for a, b in zip(view.winfo_pointerxy(), (view.winfo_rootx(), view.winfo_rooty())))
                        inside = active["on"] and 0 <= mx < img.width and 0 <= my < view_h
                        cat = preview_cat.image((mx - left, my - up) if inside else None, inside and my >= top)
                        cut = max(0, -left), max(0, -up)   # 미리보기 칸을 벗어나는 부분은 자름
                        cat = cat.crop(cut + (min(cat.width, img.width - left), min(cat.height, view_h - up)))
                        left, up = left + cut[0], up + cut[1]
                        base.alpha_composite(self.renderer.Image.blend(
                            self.renderer.Image.new("RGBA", cat.size, (0, 0, 0, 0)).convert("RGBa"),
                            cat.convert("RGBa"), draft["alpha"] * shown).convert("RGBA"), (left, up))
                    photo = ImageTk.PhotoImage(base)
                    view.configure(image=photo)
                    view.image = photo
                except Exception:
                    log_error("설정 미리보기")

            def draw_preview():
                if not view.winfo_exists():
                    fast_timer("preview", False)   # 효과 도중 창을 닫았을 때
                    return
                if active["on"]:
                    draw_once()
                elif preview_fx["start"] is not None:   # 창이 숨겨지면 효과도 끝냄 (정밀 타이머를 계속 켜 두지 않게)
                    preview_fx["start"] = None
                    fast_timer("preview", False)
                fast = preview_fx["start"] is not None and active["on"]
                rolling = preview_roller.moving and active["on"]
                fast_timer("preview_roll", rolling)
                dlg.after(self.FX_FRAME_MS if fast else self.ROLL_FRAME_MS if rolling
                          else self.WAVE_FRAME_MS, draw_preview)

            def stop_timers(e):   # 창이 없어지면 draw_preview도 더 안 불리므로 여기서 정밀 타이머를 끔
                if e.widget is dlg:
                    fast_timer("preview", False)
                    fast_timer("preview_roll", False)

            dlg.bind("<Destroy>", stop_timers, add="+")
            dlg.after(self.WAVE_FRAME_MS, draw_preview)
        else:
            def draw_once():
                pass

        # ----- 탭: 이름 줄(고른 탭은 진한 글씨 + 밑줄) + 내용 칸(탭 내용을 같은 칸에 겹쳐 두고 앞으로 올림) -----
        tab_bar = tk.Frame(body, bg=c["bg"])
        tab_bar.pack(fill="x", pady=(14, 0))
        tk.Frame(body, bg=c["border"], height=1).pack(fill="x")
        pages = tk.Frame(body, bg=c["bg"])
        pages.pack(fill="x")
        pages.columnconfigure(0, weight=1)
        current = {"tab": None}

        # 고른 탭 밑줄: 탭마다 따로 켜고 끄지 않고, 밑줄 하나가 고른 탭 쪽으로 미끄러져 이동
        TAB_SLIDE_MS = 320   # 밑줄이 옮겨 가는 시간
        TAB_BOUNCE = 0.9    # 튕김 세기: 목표를 살짝 지나쳤다가 돌아옴 (0이면 튕김 없음)
        tab_frames = {}      # 탭 이름 → 이름 칸 Frame (밑줄 위치·너비 계산용)
        indicator = tk.Frame(tab_bar, height=2, bg=c["accent"])
        ind = {"x": None, "w": None, "job": None}

        def place_indicator(x, w):
            ind["x"], ind["w"] = x, w
            indicator.place(x=round(x), y=tab_bar.winfo_height() - 2, width=round(w), height=2)
            indicator.lift()

        def move_indicator(animate=True):
            tab = tab_frames.get(current["tab"])
            if tab is None or tab.winfo_width() <= 1:   # 아직 화면에 안 놓였으면 <Configure>에서 다시
                return
            tx, tw = tab.winfo_x(), tab.winfo_width()
            if ind["job"]:
                dlg.after_cancel(ind["job"])
                ind["job"] = None
            if not animate or ind["x"] is None:
                place_indicator(tx, tw)
                return
            if (round(ind["x"]), round(ind["w"])) == (tx, tw):
                return
            sx, sw, t0 = ind["x"], ind["w"], time.monotonic()

            def step():
                t = min((time.monotonic() - t0) * 1000 / TAB_SLIDE_MS, 1.0)
                # easeOutBack: 빠르게 출발 → 목표를 살짝 지나침 → 부드럽게 되돌아와 멈춤
                k = TAB_BOUNCE
                e = 1 + (k + 1) * (t - 1) ** 3 + k * (t - 1) ** 2
                try:
                    place_indicator(sx + (tx - sx) * e, sw + (tw - sw) * e)
                    ind["job"] = dlg.after(15, step) if t < 1 else None
                except tk.TclError:   # 창이 닫힌 뒤
                    ind["job"] = None

            step()

        refreshers.append(move_indicator)

        # 탭을 누르면 내용이 옆으로 밀려나며 바뀜: 오른쪽 탭으로 가면 새 내용이 오른쪽에서 들어오고
        # 지금 내용은 왼쪽으로 빠짐 (왼쪽 탭으로 가면 반대).
        # 버튼·글자가 많은 실제 내용 칸을 매 장면 옮기면 Windows가 전부 다시 그려 뚝뚝 끊기므로,
        # 두 탭의 모습을 그림으로 찍어 내용 칸 위에 덮은 Canvas에서 그림 두 장만 옮긴다 (끝나면 Canvas를 치움).
        PAGE_SLIDE_MS = 520
        # 스프링 움직임: 멈춘 상태에서 부드럽게 출발 → 목표를 살짝 지나침(약 2.8%) → 튕기듯 돌아와 멈춤.
        # 시작이 급하지 않아 한 장면에 크게 건너뛰지 않음 (easeOut 계열은 첫 장면부터 수십 px씩 튐)
        SPRING_ZETA = 0.7525   # 감쇠: 작을수록 더 많이 튕김 (0.7525 → 약 2.8% 지나침)
        SPRING_DECAY = 5.3   # 끝날 때 남은 흔들림이 0.5% 정도가 되게

        def spring(t):
            if t >= 1:
                return 1.0
            z = SPRING_ZETA
            w0 = SPRING_DECAY / z            # t(0~1) 기준 고유 진동수
            wd = w0 * math.sqrt(1 - z * z)
            env = math.exp(-z * w0 * t)
            return 1 - env * (math.cos(wd * t) + (z * w0 / wd) * math.sin(wd * t))

        page_of = {}     # 탭 이름 → (내용 Frame, 몇 번째 탭)
        page_imgs = {}   # 탭 이름 → 내용 칸 모습 그림 (창을 띄우기 전에 미리 찍고, 탭을 떠날 때 새로 찍음)
        page_slide = {"job": None, "done": None, "cover": None}   # 탭 내용 밀기 애니메이션 상태

        def capture_pages_area():
            """지금 내용 칸(pages)에 보이는 모습을 그림으로. 실패하면 None."""
            if os.name != "nt":
                return None
            try:
                import ctypes
                from ctypes import wintypes
                frame = int(dlg.wm_frame(), 16)
                rc = wintypes.RECT()
                ctypes.windll.user32.GetWindowRect(wintypes.HWND(frame), ctypes.byref(rc))
                shot = capture_window(frame, rc.right - rc.left, rc.bottom - rc.top)
                if shot is None:
                    return None
                x, y = pages.winfo_rootx() - rc.left, pages.winfo_rooty() - rc.top
                return shot.crop((x, y, x + pages.winfo_width(), y + pages.winfo_height()))
            except (tk.TclError, OSError, ValueError):
                return None

        def capture_all_pages():
            """모든 탭의 모습을 미리 찍어 둔다. 창이 투명(alpha 0)하게 떠 있을 때 부름 (보이지 않게)."""
            keep = current["tab"]
            try:
                for name, (page, _) in page_of.items():
                    page.tkraise()
                    dlg.update()
                    img = capture_pages_area()
                    if img is not None:
                        page_imgs[name] = img
                if keep in page_of:
                    page_of[keep][0].tkraise()
                    dlg.update_idletasks()
            except tk.TclError:
                pass

        def finish_slide():
            if page_slide["job"] is not None:
                self.root.after_cancel(page_slide["job"])
                page_slide["job"] = None
            if page_slide["done"] is not None:
                done, page_slide["done"] = page_slide["done"], None
                done()

        def slide_pages(old_name, new_name):
            """탭을 바꾸기 직전에 부름. 그림 준비가 되면 True (그다음 실제 탭 전환은 덮개 아래에서)."""
            if page_slide["done"] is not None:
                finish_slide()   # 앞의 애니메이션이 아직 돌면 끝 상태로 정리
                dlg.update_idletasks()   # 덮개를 치운 모습이 그려진 뒤에 찍어야 함
            w, h = pages.winfo_width(), pages.winfo_height()
            old_img = capture_pages_area()   # 떠나는 탭: 지금 모습 그대로 (입력한 내용까지)
            if old_img is None or w <= 1 or h <= 1:
                return False
            page_imgs[old_name] = old_img
            new_img = page_imgs.get(new_name)
            if new_img is None:
                return False
            if new_img.size != old_img.size:   # 몇 px 차이 나면 바탕색 위에 맞춰 붙임 (애니메이션은 그대로)
                fitted = PILImage.new("RGB", old_img.size, c["bg"])
                fitted.paste(new_img, (0, 0))
                new_img = fitted
            from PIL import ImageTk
            direction = 1 if page_of[new_name][1] > page_of[old_name][1] else -1
            cover = tk.Canvas(pages, width=w, height=h, bg=c["bg"], highlightthickness=0, bd=0)
            cover.place(x=0, y=0, width=w, height=h)
            tk.Misc.lift(cover)   # Canvas.lift()는 그림 항목용이라 창 자체를 올리는 Misc.lift를 씀
            photos = (ImageTk.PhotoImage(old_img), ImageTk.PhotoImage(new_img))
            cover.photos = photos   # 참조 유지
            old_item = cover.create_image(0, 0, anchor="nw", image=photos[0])
            new_item = cover.create_image(direction * w, 0, anchor="nw", image=photos[1])
            cover.update_idletasks()

            def done():
                page_slide["cover"] = None
                try:
                    cover.destroy()
                except tk.TclError:
                    pass
                fast_timer("tabs", False)

            page_slide["cover"] = cover
            page_slide["done"] = done
            fast_timer("tabs", True)
            clock = {"t0": None}

            def step():
                now = time.monotonic()
                if clock["t0"] is None:   # 시계는 첫 장면부터 (탭 전환 준비 시간만큼 건너뛰지 않게)
                    clock["t0"] = now
                t = min((now - clock["t0"]) * 1000 / PAGE_SLIDE_MS, 1.0)
                e = spring(t)
                try:
                    cover.coords(old_item, round(-direction * w * e), 0)
                    cover.coords(new_item, round(direction * w * (1 - e)), 0)
                except tk.TclError:   # 창이 닫힌 뒤
                    t = 1
                if t < 1:
                    page_slide["job"] = self.root.after(8, step)
                else:
                    page_slide["job"] = None
                    finish_slide()

            page_slide["job"] = self.root.after(0, step)
            return True

        # 탭 내용이 칸보다 길면 아래로 스크롤 (휠, 또는 창 오른쪽 여백의 얇은 막대를 끌기).
        # 칸 높이는 시간 변경 탭에 맞춰 고정 → 다른 탭에 항목이 늘어도 창이 길어지지 않음 (fit_pages)
        scrolls = {}     # 탭 이름 → (Canvas, 내용 Frame)
        BAR_W = 4
        bar = tk.Frame(dlg, bg=c["accent"], width=BAR_W, cursor="hand2")   # 다크 모드는 흰색, 라이트 모드는 어두운색
        bar_drag = {}

        def update_bar(*a):
            """스크롤 막대를 지금 탭의 위치에 맞춰 다시 놓는다. 넘치지 않는 탭이면 숨김."""
            if current["tab"] not in scrolls:
                return
            first, last = scrolls[current["tab"]][0].yview()
            if last - first >= 0.999:
                bar.place_forget()
            else:
                bar.place(in_=pages, relx=1, x=8, rely=first, relheight=last - first, width=BAR_W)
                bar.lift()

        # 휠을 굴리면 목표 위치까지 미끄러지듯 따라감: 남은 거리의 일정 비율씩 다가가서 끝에서 천천히 멈추고,
        # 움직이는 중에 또 굴리면 목표만 더 멀어져 끊기지 않고 이어짐
        SCROLL_TAU = 0.07   # 따라가는 빠르기 (초, 작을수록 빨리 멈춤)
        glide = {"job": None, "tab": None, "pos": 0.0, "target": 0.0, "t": 0.0}

        def stop_glide():
            if glide["job"] is not None:
                self.root.after_cancel(glide["job"])
                glide["job"] = None
                fast_timer("scroll", False)

        def glide_step():
            now = time.monotonic()
            gap = (glide["target"] - glide["pos"]) * math.exp(-(now - glide["t"]) / SCROLL_TAU)
            glide["t"], glide["pos"] = now, glide["target"] - gap
            done = abs(gap) < 0.5
            glide["job"] = None
            try:
                if current["tab"] == glide["tab"] and page_slide["cover"] is None:   # 그사이 탭이 바뀌면 멈춤
                    area = scrolls[glide["tab"]][0]
                    area.yview_scroll(round(glide["pos"]) - round(area.canvasy(0)), "units")
                    update_bar()
                else:
                    done = True
            except tk.TclError:   # 창이 닫힌 뒤
                done = True
            if done:
                fast_timer("scroll", False)
            else:
                glide["job"] = self.root.after(8, glide_step)

        def scroll_by(px):
            tab = current["tab"]
            if tab not in scrolls or page_slide["cover"] is not None:   # 탭이 밀려나는 중엔 무시
                return
            area, inner = scrolls[tab]
            if glide["job"] is None or glide["tab"] != tab:   # 멈춰 있었으면 지금 자리에서 출발
                stop_glide()
                glide.update(tab=tab, pos=area.canvasy(0), target=area.canvasy(0), t=time.monotonic())
            room = max(0, inner.winfo_reqheight() - area.winfo_height())
            glide["target"] = min(room, max(0, glide["target"] + px))
            if glide["job"] is None and abs(glide["target"] - glide["pos"]) >= 0.5:
                fast_timer("scroll", True)
                glide["job"] = self.root.after(0, glide_step)

        def start_bar(e):
            stop_glide()
            bar_drag.update(y=e.y_root, first=scrolls[current["tab"]][0].yview()[0])

        def move_bar(e):
            if bar_drag:
                scrolls[current["tab"]][0].yview_moveto(
                    bar_drag["first"] + (e.y_root - bar_drag["y"]) / max(1, pages.winfo_height()))
                update_bar()

        bar.bind("<ButtonPress-1>", start_bar)
        bar.bind("<B1-Motion>", move_bar)
        bar.bind("<Enter>", lambda e: bar.configure(bg=c["accent_hover"]))
        bar.bind("<Leave>", lambda e: bar.configure(bg=c["accent"]))
        dlg.bind("<MouseWheel>", lambda e: scroll_by(-e.delta / 120 * 40))   # 클릭해 둔 시간 칸 위에서는 시간이 바뀜
        refreshers.append(update_bar)

        def fit_pages():
            """탭 칸 크기를 정한다: 높이는 시간 변경 탭, 너비는 가장 넓은 탭 기준."""
            dlg.update_idletasks()
            pages.rowconfigure(0, minsize=times_tab.winfo_reqheight())
            pages.columnconfigure(0, minsize=max(inner.winfo_reqwidth() for _, inner in scrolls.values()))
            dlg.update_idletasks()
            update_bar()

        option_rows = {}   # 탭 내용 Frame → [(줄, 체크 상자, 설명 또는 None, 줄 위로 나온 연결선 길이)] (아래쪽이 어중간하게 잘리는지 볼 때 씀)

        def cut_height(inner, height):
            """맨 위에서 봤을 때 칸 아래쪽 끝에 체크 상자나 설명이 걸쳐 잘리면, 그만큼 가릴 높이 (안 걸치면 0)."""
            for row, box, desc, above in option_rows[inner]:
                top = row.winfo_y()
                if top - above < height < top + box.winfo_y() + box.winfo_height():
                    return height - top + above
                if desc is not None and desc.winfo_manager():
                    top += desc.winfo_y()
                    if top < height < top + desc.winfo_height():
                        return height - top
            return 0

        def add_tab(name):
            page = tk.Frame(pages, bg=c["bg"])
            page.grid(row=0, column=0, sticky="nsew")
            page_of[name] = (page, len(page_of))
            area = tk.Canvas(page, width=1, height=1, bg=c["bg"], highlightthickness=0, bd=0, yscrollincrement=1)
            area.pack(fill="both", expand=True)
            inner = tk.Frame(area, bg=c["bg"])   # 실제 내용이 들어가는 곳
            item = area.create_window(0, 0, anchor="nw", window=inner)
            scrolls[name] = (area, inner)
            option_rows[inner] = []
            cut = {"px": 0}

            def fit_area(e=None):
                px = cut_height(inner, page.winfo_height())
                if px != cut["px"]:   # 걸친 항목은 통째로 가림 (스크롤하면 보임)
                    cut["px"] = px
                    area.pack_configure(pady=(0, px))
                area.itemconfigure(item, width=area.winfo_width())
                area.configure(scrollregion=(0, 0, area.winfo_width(),
                                             max(inner.winfo_reqheight(), area.winfo_height())))
                update_bar()

            area.bind("<Configure>", fit_area)
            inner.bind("<Configure>", fit_area)
            inner.fit_area = fit_area   # 항목 줄이 움직일 때도 다시 맞춤 (option_row)
            # 탭 이름 칸은 모두 같은 너비로 나눔 (uniform: 탭이 4개면 25%씩). 밑줄도 칸 너비만큼
            col = len(tab_bar.grid_slaves(row=0))
            tab_bar.columnconfigure(col, weight=1, uniform="tab")
            tab = tk.Frame(tab_bar, bg=c["bg"], cursor="hand2")
            tab.grid(row=0, column=col, sticky="ew")
            label = tk.Label(tab, text=name, font=(family, 10), bg=c["bg"], cursor="hand2")
            label.pack(fill="x", padx=0, pady=(0, 5), ipadx=8)   # ipadx: 탭 글자 사이 여유
            line = tk.Frame(tab, height=2, bg=c["bg"])   # 밑줄(indicator)이 지나다닐 자리
            line.pack(fill="x")
            tab_frames[name] = tab
            # 탭 칸 크기가 정해지거나 바뀌면(창이 처음 뜰 때 등) 밑줄을 애니메이션 없이 제자리로
            tab.bind("<Configure>", lambda e: move_indicator(animate=False), add="+")

            def refresh():
                on = current["tab"] == name
                label.configure(fg=c["fg"] if on else c["dim"],
                                font=(family, 10, "bold") if on else (family, 10))
                if on:
                    page.tkraise()
                    cover = page_slide.get("cover")
                    if cover is not None:   # 밀기 애니메이션 중이면 덮개(그림)가 계속 맨 위에 있어야 보임
                        tk.Misc.lift(cover)

            def select(e=None):
                prev = current["tab"]
                if prev is not None and prev != name:
                    try:
                        slide_pages(prev, name)   # 덮개(그림)를 먼저 깔고
                    except Exception:
                        log_error("탭 전환 애니메이션")   # 실패해도 탭은 바뀌어야 함
                        finish_slide()
                current["tab"] = name
                changed()                     # 실제 탭은 덮개 아래에서 바꿈

            for w in (tab, label, line):
                w.bind("<ButtonRelease-1>", select)
            refreshers.append(refresh)
            return inner

        def section(parent, text, top):
            tk.Label(parent, text=text, font=(family, 9), bg=c["bg"], fg=c["dim"]).pack(
                anchor="w", pady=(top, 4))

        from PIL import Image as PILImage, ImageDraw as PILDraw, ImageTk as PILTk
        SS = 4
        icons = {}

        def smooth_image(w, h, paint, bg=None):
            big = PILImage.new("RGB", (w * SS, h * SS), bg or c["bg"])
            paint(PILDraw.Draw(big), SS)
            return PILTk.PhotoImage(big.resize((w, h), PILImage.BOX))

        def round_line(d, pts, color, width):
            """끝이 둥근 선 (PIL 선은 끝이 각져서 양끝에 원을 덧그림)."""
            d.line(pts, fill=color, width=round(width), joint="curve")
            r = width / 2
            for x, y in (pts[0], pts[-1]):
                d.ellipse((x - r, y - r, x + r, y + r), fill=color)

        def option_icon(radio, value, enabled, bg=None, dot=1.0, edge=None):
            """bg: 그림 바탕색 (마우스를 올린 줄은 바탕이 밝아지므로 그 색으로 따로 그림).
            dot: 라디오 버튼 가운데 점 크기 비율 (선택될 때 튕기듯 커지는 애니메이션용, 1이 원래 크기).
            edge: 선택 안 된 상자의 테두리 색 (줄이 반짝일 때 배경에 묻히지 않게 진하게)."""
            bg = bg or c["bg"]
            edge = edge or c["border"]
            dot = round(dot, 2)   # 애니메이션 장면 수를 제한해 그림 캐시가 커지지 않게
            key = (radio, value, enabled, bg, dot, edge)
            if key not in icons:
                on = c["accent"] if enabled else c["dim"]

                def paint(d, s):
                    box = (1 * s, 1 * s, 17 * s - 1, 17 * s - 1)
                    if radio:
                        d.ellipse(box, outline=on if value else edge, width=round(1.5 * s))
                        r = 4 * dot * s   # 가운데 점 반지름 (원래 4px)
                        if value and r > 0:
                            m = 9 * s - 0.5
                            d.ellipse((m - r, m - r, m + r, m + r), fill=on)
                    elif value:
                        d.rounded_rectangle(box, radius=3 * s, fill=on)
                        round_line(d, [(5 * s, 9 * s), (8 * s, 12 * s), (13 * s, 6 * s)],
                                   c["accent_fg"] if enabled else bg, 2 * s)
                    else:
                        d.rounded_rectangle(box, radius=3 * s, outline=edge, width=round(1.5 * s))

                icons[key] = smooth_image(18, 18, paint, bg)
            return icons[key]

        SUB_INDENT, SUB_LINE_X, SUB_LINE_Y = 26, 15, 13   # 딸린 항목: 들여쓰는 폭, 연결선 위치(상위 체크 상자 가운데, 줄 가운데)
        FLASH_MS = 600   # 상위 항목 줄이 한 번 반짝이는 시간

        def mix_color(a, b, k):
            """색 a에 b를 k(0~1)만큼 섞은 색."""
            return "#" + "".join(f"{round(int(a[i:i + 2], 16) * (1 - k) + int(b[i:i + 2], 16) * k):02X}" for i in (1, 3, 5))

        def option_row(parent, label, get_value, command, is_enabled, get_desc, radio=False, link=None,
                       link_enabled=None, under=None, last=False):
            """체크 상자(radio=True면 동그란 선택 표시) + 이름 + 아래 작은 설명. 줄 어디를 눌러도 선택.
            get_value·is_enabled·get_desc는 함수: 다른 설정에 따라 바뀔 수 있어서 그릴 때마다 물어봄.
            link=(글자, 함수): 줄 오른쪽 끝에 작은 알약 모양 버튼 (누르면 그 함수만 실행, 선택은 안 바뀜).
            link_enabled: 버튼을 쓸 수 있는지 (없으면 is_enabled와 같음).
            under: 이 항목이 딸린 상위 항목 (option_row가 돌려준 값). 들여쓰고 연결선을 그리며, 쓸 수 없을 때 누르면
            상위 항목 줄을 반짝여 먼저 켜야 할 곳을 알려 줌. last: 딸린 항목 중 마지막 (연결선이 여기서 끝남).
            돌려주는 값: {"row": 줄, "flash": 줄을 반짝이는 함수, "subs": 딸린 항목 수}."""
            link_enabled = link_enabled or is_enabled
            # 줄 안쪽 여백: 마우스를 올렸을 때 밝아지는 배경이 글자에 딱 붙지 않게
            row = tk.Frame(parent, bg=c["bg"], padx=6)
            row.pack(fill="x", padx=(SUB_INDENT if under else 0, 0), pady=(2, 0))
            above, stub = 0, ()
            if under:   # 연결선(├ └)은 줄 왼쪽 빈 곳에 그림: 상위 체크 상자 가운데에서 내려와 이 줄로 꺾임
                above = 2 if under["subs"] else 5   # 첫 줄은 상위 체크 상자 바로 아래부터, 다음 줄은 앞줄에 이어서
                under["subs"] += 1
                x = SUB_LINE_X - SUB_INDENT

                def line(master, **place):   # bordermode="outside": 줄의 안쪽 여백(padx)이 위치에 더해지지 않게
                    f = tk.Frame(master, bg=c["border"])
                    f.place(in_=row, bordermode="outside", **place)
                    return f

                line(parent, x=x, y=-above, width=1, height=above + SUB_LINE_Y + 1)
                if not last:
                    line(parent, x=x, y=SUB_LINE_Y, width=1, relheight=1, height=-SUB_LINE_Y)
                line(parent, x=x, y=SUB_LINE_Y, width=-x, height=1)
                stub = (line(row, x=0, y=SUB_LINE_Y, width=5, height=1),)   # 줄 안쪽: 체크 상자 바로 앞까지
            hover = {"on": False}
            flash = {"k": 0.0, "job": None}   # k: 반짝이는 정도 0~1
            box = tk.Label(row, bg=c["bg"], bd=0)   # 체크 상자 그림 (option_icon)
            box.grid(row=0, column=0, padx=(0, 8), pady=4)
            name = tk.Label(row, text=label, font=(family, 10), bg=c["bg"])
            name.grid(row=0, column=1, sticky="w")
            row.columnconfigure(2, weight=1)   # 설명이 길어 남는 폭은 오른쪽 칸으로 (버튼은 그 칸의 오른쪽 끝에 붙음)
            widgets = (row, box, name)
            btn = None
            desc = None
            if get_desc:   # 설명이 없는 항목은 설명 줄을 아예 만들지 않음 (빈 줄 높이가 남지 않게)
                desc = tk.Label(row, font=(family, 8), bg=c["bg"], fg=c["dim"])
                desc.grid(row=1, column=1, columnspan=2, sticky="w")
                widgets += (desc,)
            option_rows[parent].append((row, box, desc, above))
            row.bind("<Configure>", parent.fit_area, add="+")
            if link:
                small = tkfont.Font(root=row, font=(family, 8))
                btn_w, btn_h = small.measure(link[0]) + 18, small.metrics("linespace") + 6
                btn = tk.Label(row, font=(family, 8), compound="center", bd=0, padx=0, pady=0)
                btn.grid(row=0, column=2, sticky="e", padx=(8, 0))
                btn_hover = {"on": False}

                def paint_btn(bg, enabled):
                    """알약 그림 위에 글자를 겹쳐 그림. bg: 줄 배경색. 쓸 수 없을 때(진행도 꺼짐 등)는 숨김."""
                    over = btn_hover["on"]
                    key = ("pill", btn_w, btn_h, bg, over, enabled)
                    if key not in icons:
                        def paint(d, s):
                            if enabled:   # 테두리가 있어야 줄 배경이 밝아졌을 때도 버튼 모양이 보임
                                d.rounded_rectangle((0, 0, btn_w * s - 1, btn_h * s - 1), radius=btn_h * s // 2,
                                                    fill=c["button_hover"] if over else c["button"],
                                                    outline=c["border"], width=s)
                        icons[key] = smooth_image(btn_w, btn_h, paint, bg)
                    btn.configure(image=icons[key], text=link[0] if enabled else "", bg=bg, fg=c["fg"],
                                  cursor="hand2" if enabled else "")

                def set_btn_hover(on):
                    btn_hover["on"] = on
                    refresh()

                btn.bind("<Enter>", lambda e: set_btn_hover(True))
                btn.bind("<Leave>", lambda e: set_btn_hover(False))
                # 누른 채로 버튼 밖에서 떼면 취소
                btn.bind("<ButtonRelease-1>", lambda e: None if btn.winfo_containing(e.x_root, e.y_root) is not btn
                         else link[1]() if link_enabled() else flash_under())   # 숨겨진 버튼 자리도 흐린 줄의 일부

            # 라디오 버튼이 새로 선택되면 가운데 점이 튕기듯 커지며 나타남 (설정 창이 열릴 때와 같은 느낌)
            pop = {"dot": 1.0, "job": None, "prev": None, "look": None}
            POP_MS, POP_K = 320, 2.4   # 길이, 튕김 세기 (easeOutBack)
            pop_key = f"radio{id(box)}"   # 정밀 타이머 이름 (줄마다 따로: 여러 줄이 겹쳐 움직여도 먼저 끄지 않게)

            def pop_step(t0):
                t = min((time.monotonic() - t0) * 1000 / POP_MS, 1.0)
                pop["dot"] = 1 + (POP_K + 1) * (t - 1) ** 3 + POP_K * (t - 1) ** 2   # 0 → 살짝 크게 → 1
                try:
                    box.configure(image=option_icon(radio, True, *pop["look"], dot=pop["dot"]))
                except tk.TclError:   # 그사이 창이 닫힌 경우
                    t = 1
                if t < 1:
                    pop["job"] = self.root.after(16, lambda: pop_step(t0))
                else:
                    pop["job"], pop["dot"] = None, 1.0
                    fast_timer(pop_key, False)

            def refresh():
                value, enabled = get_value(), is_enabled()
                # 마우스를 올린 줄(누를 수 있을 때만)은 배경을 살짝 밝게
                bg = c["hover"] if hover["on"] and enabled else c["bg"]
                if flash["k"]:
                    bg = mix_color(bg, c["accent"], 0.28 * flash["k"])
                pop["look"] = (bool(enabled), bg)
                if radio:
                    if pop["prev"] is False and value and pop["job"] is None:   # 방금 선택됨
                        pop["dot"] = 0.0
                        fast_timer(pop_key, True)
                        pop["job"] = self.root.after(0, lambda t0=time.monotonic(): pop_step(t0))
                    pop["prev"] = bool(value)
                box.configure(image=option_icon(radio, bool(value), bool(enabled), bg,
                                                dot=pop["dot"] if value else 1.0,
                                                edge=mix_color(c["border"], c["accent"], flash["k"])))
                name.configure(fg=c["fg"] if enabled else c["dim"])
                if desc:
                    text = get_desc()
                    desc.configure(text=text)
                    if text:
                        desc.grid()
                    else:   # 지금 보여 줄 설명이 없으면 빈 줄 높이가 남지 않게 숨김
                        desc.grid_remove()
                for w in widgets:
                    w.configure(cursor="hand2" if enabled else "", bg=bg)
                if btn is not None:
                    paint_btn(bg, bool(link_enabled()))

            def flash_step(t0):
                t = (time.monotonic() - t0) * 1000 / FLASH_MS
                # 한 번 밝아졌다 돌아옴. 10단계로 끊어서 그림 캐시가 커지지 않게
                flash["k"] = round(math.sin(math.pi * t) ** 2, 1) if t < 1 else 0.0
                flash["job"] = self.root.after(16, lambda: flash_step(t0)) if t < 1 else None
                try:
                    refresh()
                except tk.TclError:   # 그사이 창이 닫힌 경우
                    if flash["job"]:
                        self.root.after_cancel(flash["job"])

            def start_flash():
                if flash["job"] is None:   # 반짝이는 중에 또 누르면 그대로 둠
                    flash_step(time.monotonic())

            def flash_under():
                if under:
                    under["flash"]()

            def update_hover(e=None):
                # 줄 안의 글자·그림 사이를 오갈 때도 Enter/Leave가 생기므로, 마우스가 실제로
                # 줄 안에 있는지로 판단 (줄 밖으로 나갔을 때만 꺼짐)
                try:
                    x, y = row.winfo_pointerxy()
                    under = row.winfo_containing(x, y)
                except (tk.TclError, KeyError):
                    under = None
                inside = under is not None and str(under).startswith(str(row))
                if inside != hover["on"]:
                    hover["on"] = inside
                    refresh()

            def click(e):
                if is_enabled():
                    command()
                    changed()
                else:
                    flash_under()

            for w in widgets + stub + ((btn,) if btn is not None else ()):
                w.bind("<Enter>", update_hover, add="+")
                w.bind("<Leave>", update_hover, add="+")
            for w in widgets + stub:
                w.bind("<ButtonRelease-1>", click)
            refreshers.append(refresh)
            return {"row": row, "flash": start_flash, "subs": 0}

        modal = {"win": None}

        def open_modal(title, fill):
            """설정 창과 같은 모양의 작은 창을 설정 창 가운데에 띄운다. 떠 있는 동안 설정 창은 누를 수 없음.
            fill(win, box, close): 내용 채우기. close()는 애니메이션과 함께 닫고, close(함수)는 바로 닫고 그 함수를 실행."""
            if modal["win"] is not None:
                return

            def close(then=None):
                win = modal["win"]
                modal["win"] = self._confirm = None
                if win is None:
                    return
                try:
                    if os.name == "nt":
                        dlg.attributes("-disabled", False)
                    dlg.focus_force()
                except tk.TclError:
                    pass
                if then is not None:
                    win.destroy()
                    then()
                else:
                    self._pop_dialog(win, opening=False)

            win, box, _, _ = self._dialog_shell("modal", title, close)
            modal["win"] = win
            fill(win, box, close)

            # 투명하게 둔 뒤 튕기듯 커지며 나타남
            win.update_idletasks()
            w, h = max(win.winfo_reqwidth(), 280), win.winfo_reqheight()
            x = dlg.winfo_rootx() + (dlg.winfo_width() - w) // 2
            y = dlg.winfo_rooty() + (dlg.winfo_height() - h) // 2
            win.attributes("-alpha", 0.0)
            win.geometry(f"{w}x{h}+{x}+{y}")
            win.deiconify()
            win.update_idletasks()
            if is_windows11():
                style_popup_window(int(win.wm_frame(), 16), c["border"])
            if os.name == "nt":
                dlg.attributes("-disabled", True)   # 떠 있는 동안 설정 창은 막아 둠 (모달)
            win.lift()
            win.focus_force()
            win.update()

            def opened():   # 다 열린 뒤부터 바깥 클릭으로 닫을 수 있음 (_watch_dialog_click)
                if modal["win"] is win:
                    self._confirm = (win, close)

            self._pop_dialog(win, opening=True, done=opened)

        SLIDER_H, KNOB_R, PAD = 26, 8, 9   # 슬라이더 높이, 손잡이 반지름, 양끝 여백(손잡이가 잘리지 않게)

        def paint_slider(slider, ratio, enabled=True):
            """Canvas에 슬라이더를 그린다 (ratio: 손잡이 위치 0~1, enabled=False면 흐리게)."""
            on = c["accent"] if enabled else c["border"]
            w = slider.winfo_width()
            if w <= 2 * PAD:
                return

            def paint(d, s):
                y = SLIDER_H / 2 * s
                left, right = PAD * s, (w - PAD) * s
                x = left + ratio * (right - left)
                round_line(d, [(left, y), (right, y)], c["border"], 4 * s)   # 전체 길
                round_line(d, [(left, y), (x, y)], on, 4 * s)       # 채운 부분
                r = KNOB_R * s   # 손잡이: 바탕색 테두리로 길과 떨어져 보이게
                d.ellipse((x - r, y - r, x + r, y + r), fill=c["bg"])
                r -= 2 * s
                d.ellipse((x - r, y - r, x + r, y + r), fill=on)

            photo = smooth_image(w, SLIDER_H, paint)
            slider.delete("all")
            slider.create_image(0, 0, anchor="nw", image=photo)
            slider.image = photo   # 참조를 잡아 두지 않으면 그림이 사라짐

        def slider_ratio(slider, x):
            """슬라이더에서 누른 자리 → 0~1."""
            return min(1.0, max(0.0, (x - PAD) / max(1, slider.winfo_width() - 2 * PAD)))

        # ----- [화면 모드] 탭 -----
        look = add_tab("화면 모드")

        # 테마: 선택 버튼 (고른 쪽이 진하게). 윗줄에 다크·라이트, 아랫줄에 사용자 설정이 가로로 꽉 차게
        section(look, "테마", 12)

        def fill_photo_dialog(win, box, close):
            """[사용자 설정] 창: 사진 두 장(위젯 배경·진행도 배경) 고르기 + 크기·위치 + 프리셋. 여기서 확인하면 설정 창에 반영되고(미리보기),
            설정 창에서도 확인을 눌러야 위젯에 저장·적용된다."""
            edit = {k: draft[k] for k in self.PHOTO_KEYS}
            target = {"key": "photo"}   # 편집 중인 사진: "photo"(위젯 배경) / "gauge"(진행도 배경)

            def target_key(name=""):
                """편집 중인 사진의 edit 키 (target_key("_pos") → "photo_pos" 또는 "gauge_pos")."""
                return target["key"] + name

            ew, eh = 276, 150                                  # 편집 칸 크기
            k = 240 / self.renderer.w                          # 위젯을 이만큼 확대해서 보여 줌
            pw, ph = 240, round(self.renderer.h * k)
            px, py = (ew - pw) // 2, (eh - ph) // 2            # 편집 칸 안에서 알약의 자리
            from PIL import ImageFilter, ImageFont
            font = ImageFont.truetype(FONT_PATH, round(self.renderer.font_at(draft["font_size"]).size * k))
            pill_mask = PILImage.new("L", (pw * SS, ph * SS), 0)
            PILDraw.Draw(pill_mask).rounded_rectangle((0, 0, pw * SS - 1, ph * SS - 1), radius=ph * SS // 2, fill=255)
            pill_mask = pill_mask.resize((pw, ph), PILImage.BOX)

            target_row = tk.Frame(box, bg=c["bg"])   # 위젯 배경 / 진행도 배경
            target_row.pack(fill="x", pady=(8, 0))
            stage = tk.Label(box, bg=c["input"], bd=0, highlightthickness=1, highlightbackground=c["border"])
            stage.pack(pady=(8, 0))
            hint = tk.Label(box, font=(family, 8), bg=c["bg"], fg=c["dim"])
            hint.pack(anchor="w", pady=(6, 0))
            HINT = "사진을 끌면 위치, 사진 위에서 휠을 굴리면 크기가 바뀌어요."
            NAMES = {"photo": "위젯 배경", "gauge": "진행도 배경"}
            NO_PHOTO = {"photo": "위젯 배경으로 쓸 사진을 골라 주세요.",
                        "gauge": "차오를 사진을 골라 주세요. 없으면 투명한 물이 차올라요."}

            # 프리셋 자리 (칸은 아래에서 채움)
            preset_head = tk.Frame(box, bg=c["bg"])
            preset_head.pack(fill="x", pady=(10, 2))
            tk.Label(preset_head, text="프리셋", font=(family, 9), bg=c["bg"], fg=c["dim"]).pack(side="left")
            preset_hint = tk.Label(preset_head, font=(family, 8), bg=c["bg"], fg=c["dim"])
            preset_hint.pack(side="right")
            preset_grid = tk.Frame(box, bg=c["bg"])
            preset_grid.pack(fill="x")

            head = tk.Frame(box, bg=c["bg"])
            head.pack(fill="x", pady=(14, 0))
            tk.Label(head, text="크기", font=(family, 9), bg=c["bg"], fg=c["dim"]).pack(side="left")
            zoom_label = tk.Label(head, font=(family, 10, "bold"), bg=c["bg"], fg=c["fg"])
            zoom_label.pack(side="right")
            slider = tk.Canvas(box, width=160, height=SLIDER_H, bg=c["bg"], highlightthickness=0, cursor="hand2")
            slider.pack(fill="x")

            photo_row = tk.Frame(box, bg=c["bg"])   # 사진 바꾸기 / 크기·위치 처음으로
            photo_row.pack(fill="x", pady=(8, 0))

            # 프리셋(지금 고른 배경의 것만 보임): 빈 칸(＋)을 누르면 지금 모습을 맨 앞 빈 칸에 저장, 저장된 칸을 누르면 불러옴, 칸 위의 ✕를 두 번 누르면 지움
            tw = 84                                                  # 작은 그림(알약) 크기
            th = round(self.renderer.h * tw / self.renderer.w)
            cw, ch, gap = tw + 8, th + 8, 4                          # 칸 크기, 알약 둘레 여백 (고른 표시용)
            KNOB = 7                                                 # ✕ 동그라미 반지름
            cells = []
            using = {kind: {"slot": None, "look": None} for kind in NAMES}   # 배경별로 불러온(저장한) 칸, 그때의 값
            marked = {"slot": None}                                  # '고른 칸' 표시가 있는 칸
            over = {"slot": None, "armed": False}                    # 마우스가 올라간 칸, ✕를 한 번 눌렀는지

            def kind_look():
                """편집 중인 배경에 딸린 값들만 (프리셋에서 불러온 그대로인지 견주는 데 씀)."""
                return {k: v for k, v in edit.items() if k.startswith(target_key())}

            def is_none_cell(slot):
                """진행도 배경의 마지막 칸인지 (누르면 사진을 빼고 투명한 물로)."""
                return slot >= self.PRESET_SLOTS[target_key()]

            def paint_preset(slot):
                layers = self.preset_layers(target_key(), slot)
                hover, big = over["slot"] == slot, PILImage.new("RGBA", (cw * SS, ch * SS), (0, 0, 0, 0))
                d = PILDraw.Draw(big)

                def outline(grow, color, width):
                    m = (gap - grow) * SS
                    d.rounded_rectangle((m, m, cw * SS - 1 - m, ch * SS - 1 - m),
                                        radius=(ch * SS - 2 * m) // 2, outline=color, width=round(width * SS))

                canvas = PILImage.new("RGBA", (cw, ch), c["bg"])
                if is_none_cell(slot):   # 흰 알약에 오른쪽 위 → 왼쪽 아래 빨간 사선
                    m, right, bottom = gap * SS, (cw - gap) * SS, (ch - gap) * SS
                    none = PILImage.new("RGBA", big.size, "#ffffff")
                    PILDraw.Draw(none).line((right, m, m, bottom), fill="#E5484D", width=round(1.8 * SS))
                    shape = PILImage.new("L", big.size, 0)
                    PILDraw.Draw(shape).rounded_rectangle((m, m, right - 1, bottom - 1), radius=(bottom - m) // 2, fill=255)
                    big.paste(none, (0, 0), shape)
                    if marked["slot"] == slot:
                        outline(3, c["accent"], 1.5)
                    else:
                        outline(1, c["dim"] if hover else c["border"], 1)
                elif layers is None:
                    color = c["fg"] if hover else c["dim"]
                    outline(0, color if hover else c["border"], 1)
                    x, y, arm = cw * SS / 2, ch * SS / 2, 4 * SS
                    round_line(d, [(x - arm, y), (x + arm, y)], color, 1.3 * SS)
                    round_line(d, [(x, y - arm), (x, y + arm)], color, 1.3 * SS)
                else:
                    pill_img = self.renderer.compose(sample, "#282C34", "#ffffff", photo=dict(layers, liquid=None),
                                                     size=draft["font_size"])
                    canvas.alpha_composite(pill_img.resize((tw, th), PILImage.LANCZOS), (gap, gap))
                    if marked["slot"] == slot:
                        outline(3, c["accent"], 1.5)
                    else:   # 바탕과 비슷한 색의 사진도 칸이 보이게
                        outline(1, c["dim"] if hover else c["border"], 1)
                    if hover:
                        x, y, rad, arm = (cw - KNOB - 1) * SS, (KNOB + 1) * SS, KNOB * SS, 2.5 * SS
                        d.ellipse((x - rad, y - rad, x + rad, y + rad),
                                  fill=c["error"] if over["armed"] else c["button_hover"], outline=c["bg"], width=SS)
                        mark = c["bg"] if over["armed"] else c["fg"]
                        round_line(d, [(x - arm, y - arm), (x + arm, y + arm)], mark, 1.3 * SS)
                        round_line(d, [(x - arm, y + arm), (x + arm, y - arm)], mark, 1.3 * SS)
                canvas.alpha_composite(big.resize((cw, ch), PILImage.BOX))
                photo = PILTk.PhotoImage(canvas.convert("RGB"))
                cells[slot].configure(image=photo)
                cells[slot].image = photo

            def paint_presets():
                """모든 칸과 오른쪽 안내 문구를 지금 프리셋에 맞춤."""
                for i in range(len(cells)):
                    paint_preset(i)
                full = len(self.presets[target_key()]) >= self.PRESET_SLOTS[target_key()]
                preset_hint.configure(text="프리셋이 가득 찼어요." if full else "빈 칸을 누르면 지금 모습이 저장돼요.")

            def refresh_using():
                """불러온 프리셋에서 값을 바꾸면 '고른 칸' 표시를 끈다 (같은 값으로 돌아오면 다시 켬)."""
                mine = using[target_key()]
                now = mine["slot"] if mine["look"] == kind_look() else None
                if target_key() == "gauge" and not edit["gauge"]:
                    now = self.PRESET_SLOTS["gauge"]   # 사진이 없으면 '없음' 칸
                if now != marked["slot"]:
                    old, marked["slot"] = marked["slot"], now
                    for slot in (old, now):
                        if slot is not None:
                            paint_preset(slot)

            def hover_preset(slot, on):
                was_armed = over["armed"]
                over.update(slot=slot if on else None, armed=False)
                paint_preset(slot)
                if was_armed:
                    say_hint()

            def click_preset(e, slot):
                if not (0 <= e.x < cw and 0 <= e.y < ch):   # 누른 채 밖에서 떼면 취소
                    return
                kind = target_key()
                mine, presets = using[kind], self.presets[kind]
                if is_none_cell(slot):
                    use_photo("gauge", None)
                    say("진행도 배경 사진 없이 투명한 물이 차올라요.")
                    show()
                elif slot >= len(presets):   # 빈 칸
                    img = self._photos.get(edit[kind])
                    if img is None:
                        need_photo(kind)
                        return
                    try:
                        slot = self.add_preset(kind, img, edit)
                    except Exception:
                        log_error("프리셋 저장")
                        say("프리셋을 저장하지 못했어요.", error=True)
                        return
                    mine.update(slot=slot, look=kind_look())
                    say(f"프리셋 {slot + 1}번에 저장했어요.")
                elif e.x >= cw - 2 * KNOB - 2 and e.y <= 2 * KNOB + 2:   # ✕
                    if not over["armed"]:
                        over["armed"] = True
                        say("✕를 한 번 더 누르면 프리셋이 지워져요.", error=True)
                    else:
                        over["armed"] = False
                        try:
                            self.delete_preset(kind, slot)
                        except OSError:
                            log_error("프리셋 삭제")
                            say("프리셋을 지우지 못했어요.", error=True)
                            return
                        if mine["slot"] == slot:
                            mine.update(slot=None, look=None)
                        elif mine["slot"] is not None and mine["slot"] > slot:
                            mine["slot"] -= 1   # 뒤 칸이 당겨졌으므로
                        say(f"프리셋 {slot + 1}번을 지웠어요.")
                else:
                    try:
                        img = load_photo(preset_path(presets[slot]["file"]))
                    except Exception:
                        say("프리셋 사진을 열 수 없어요.", error=True)
                        return
                    over["armed"] = False
                    use_photo(kind, img)
                    edit.update({k: v for k, v in presets[slot].items() if k != "file"})
                    mine.update(slot=slot, look=kind_look())
                    say(f"프리셋 {slot + 1}번을 불러왔어요.")
                    show()
                refresh_using()
                paint_presets()   # 지우면 뒤 칸도 모두 바뀜

            for i in range(max(self.PRESET_SLOTS.values())):
                cell = tk.Label(preset_grid, name=f"preset{i}", bg=c["bg"], bd=0, padx=0, pady=0, cursor="hand2")
                cell.grid(row=i // 3, column=i % 3, pady=1)
                preset_grid.columnconfigure(i % 3, weight=1, uniform="preset")
                cell.bind("<Enter>", lambda e, n=i: hover_preset(n, True))
                cell.bind("<Leave>", lambda e, n=i: hover_preset(n, False))
                cell.bind("<ButtonRelease-1>", lambda e, n=i: click_preset(e, n))
                cells.append(cell)

            def use_photo(key, img):
                """새로 읽은 사진(None이면 사진 없음)을 편집 중인 위젯 배경("photo")·진행도 배경("gauge")으로.
                지금 쓰는 것과 설정 창에서 고른 것만 남기고, 여기서 골랐다가 바꾼 사진은 버림."""
                edit[key] = 0
                keep = [state[k] for state in (self._display_state(), draft, edit) for k in ("photo", "gauge")]
                self._photos = {n: v for n, v in self._photos.items() if n in keep}
                self._photo_cache.clear()
                using[key].update(slot=None, look=None)   # 버린 사진의 번호를 다시 쓸 수 있으므로
                if img is not None:
                    edit[key] = max(self._photos, default=0) + 1
                    self._photos[edit[key]] = img
                edit.update({key + "_pos": (0.5, 0.5), key + "_zoom": 1.0})

            def need_photo(key):
                """사진 없이는 저장·확인을 할 수 없음을 알려 준다."""
                set_target(key)
                say(f"먼저 {NAMES[key]} 사진을 골라 주세요.", error=True)

            def set_target(key):
                target["key"] = key
                over["armed"] = False
                self.drop_broken_presets(key)
                say_hint()
                show()
                paint_presets()   # 프리셋은 배경마다 따로

            def say_hint():
                say(HINT if edit[target_key()] else NO_PHOTO[target_key()])

            def say(text, error=False):
                hint.configure(text=text, fg=c["error"] if error else c["dim"])

            def show():
                img = self._photos.get(edit[target_key()])
                photo_btn.set_primary(target_key() == "photo")
                gauge_btn.set_primary(target_key() == "gauge")
                pick_btn.configure(text="사진 바꾸기" if img else "사진 고르기")
                zoom_label.configure(text=f"{round(edit[target_key('_zoom')] * 100)}%")
                paint_slider(slider, (edit[target_key("_zoom")] - 1) / (PHOTO_MAX_ZOOM - 1))
                stage.configure(cursor="fleur" if img else "")
                layers = img and self.renderer.photo_layers(img, edit[target_key("_pos")], edit[target_key("_zoom")],
                                                            edit["photo_tone"])
                canvas = PILImage.new("RGB", (ew, eh), c["input"])
                if img is None:
                    canvas.paste(c["button"], (px, py), pill_mask)
                else:
                    # 알약에 보일 부분(box) 둘레의 사진도 흐리게 보여 줘서 어디를 고르는 중인지 알 수 있게
                    l, t, r, b = photo_box(img.size, self.renderer.w, self.renderer.h, edit[target_key("_pos")],
                                           edit[target_key("_zoom")])
                    s = pw / (r - l)   # 사진 1px이 편집 칸에서 몇 px인지
                    x0, y0 = max(0, round(px - l * s)), max(0, round(py - t * s))
                    x1 = min(ew, round(px + (img.width - l) * s))
                    y1 = min(eh, round(py + (img.height - t) * s))
                    src = (max(0, l + (x0 - px) / s), max(0, t + (y0 - py) / s),
                           min(img.width, l + (x1 - px) / s), min(img.height, t + (y1 - py) / s))
                    around = img.resize((x1 - x0, y1 - y0), PILImage.BILINEAR, box=src)
                    canvas.paste(PILImage.blend(around, PILImage.new("RGB", around.size, c["input"]), 0.65), (x0, y0))
                    canvas.paste(img.resize((pw, ph), PILImage.BICUBIC, box=(l, t, r, b)), (px, py), pill_mask)
                    text = PILImage.new("L", (ew, eh), 0)
                    PILDraw.Draw(text).text((ew / 2, eh / 2), sample, font=font, fill=255, anchor="mm")
                    halo = text.filter(ImageFilter.GaussianBlur(2 * k)).point(lambda v: min(170, v * 2))
                    pill = PILImage.new("L", (ew, eh), 0)
                    pill.paste(pill_mask, (px, py))
                    canvas.paste(layers["halo"], (0, 0), PILImage.composite(halo, PILImage.new("L", (ew, eh), 0), pill))
                    canvas.paste(layers["text"], (0, 0), text)
                photo = PILTk.PhotoImage(canvas)
                stage.configure(image=photo)
                stage.image = photo
                refresh_using()

            def set_zoom(value):
                """보이는 부분의 가운데를 그대로 두고 크기만 바꾼다."""
                img = self._photos.get(edit[target_key()])
                value = min(PHOTO_MAX_ZOOM, max(1.0, round(value, 2)))
                if img is None or value == edit[target_key("_zoom")]:
                    return
                w, h = self.renderer.w, self.renderer.h
                l, t, r, b = photo_box(img.size, w, h, edit[target_key("_pos")], edit[target_key("_zoom")])
                nl, nt, nr, nb = photo_box(img.size, w, h, (0, 0), value)
                pos = []
                for center, part, whole, old in (((l + r) / 2, nr - nl, img.width, edit[target_key("_pos")][0]),
                                                 ((t + b) / 2, nb - nt, img.height, edit[target_key("_pos")][1])):
                    room = whole - part   # 움직일 수 있는 여유
                    pos.append(min(1.0, max(0.0, (center - part / 2) / room)) if room >= 0.5 else old)
                edit.update({target_key("_zoom"): value, target_key("_pos"): tuple(pos)})
                show()

            drag = {}

            def start_drag(e):
                drag.update(x=e.x_root, y=e.y_root, pos=edit[target_key("_pos")])

            def move_photo(e):
                img = self._photos.get(edit[target_key()])
                if img is None or not drag:
                    return
                l, t, r, b = photo_box(img.size, self.renderer.w, self.renderer.h, drag["pos"], edit[target_key("_zoom")])
                s = pw / (r - l)
                pos = []
                for start, moved, room in ((drag["pos"][0], e.x_root - drag["x"], (img.width - (r - l)) * s),
                                           (drag["pos"][1], e.y_root - drag["y"], (img.height - (b - t)) * s)):
                    pos.append(min(1.0, max(0.0, start - moved / room)) if room >= 1 else start)
                if tuple(pos) != edit[target_key("_pos")]:
                    edit[target_key("_pos")] = tuple(pos)
                    show()

            def pick_photo():
                from tkinter import filedialog
                self._picking = True
                try:
                    path = filedialog.askopenfilename(parent=win, title="위젯에 넣을 사진 고르기", filetypes=[
                        ("사진", "*.jpg *.jpeg *.png *.bmp *.gif *.webp"), ("모든 파일", "*.*")])
                except tk.TclError:
                    path = ""
                try:
                    # 파일을 더블클릭해 골랐을 때 그 클릭이 바깥 클릭으로 잡히지 않게 조금 뒤에 풂
                    self.root.after(400, lambda: setattr(self, "_picking", False))
                    if not win.winfo_exists():
                        return
                    win.focus_force()
                except tk.TclError:   # 고르는 사이 위젯이 종료됨
                    return
                if not path:
                    return
                try:
                    img = load_photo(path)
                except Exception:   # 사진이 아니거나 깨진 파일
                    say("사진을 열 수 없어요. 다른 사진을 골라 주세요.", error=True)
                    return
                use_photo(target_key(), img)
                say(HINT)
                show()

            def reset():
                edit.update({target_key("_pos"): (0.5, 0.5), target_key("_zoom"): 1.0})
                show()

            def apply(event=None):
                if edit["photo"] not in self._photos:
                    need_photo("photo")
                    return
                if edit["gauge"] and edit["gauge"] != draft["gauge"] and not draft["progress"]:
                    flip_progress()   # 진행도 배경 사진을 새로 넣었는데 진행도가 꺼져 있으면 안 보이므로 켬
                draft.update(edit, theme="custom")
                changed()
                draw_once()
                close()

            row = photo_row
            for r in (target_row, photo_row):
                for col in (0, 1):
                    r.columnconfigure(col, weight=1, uniform="photo")
            photo_btn = flat_button(target_row, NAMES["photo"], lambda: set_target("photo"), c, (family, 9))
            photo_btn.grid(row=0, column=0, sticky="ew", padx=(0, 3))
            gauge_btn = flat_button(target_row, NAMES["gauge"], lambda: set_target("gauge"), c, (family, 9))
            gauge_btn.grid(row=0, column=1, sticky="ew", padx=(3, 0))
            pick_btn = flat_button(row, "사진 고르기", lambda: win.after(10, pick_photo), c, (family, 9))
            pick_btn.grid(row=0, column=0, sticky="ew", padx=(0, 3))
            flat_button(row, "크기·위치 처음으로", reset, c, (family, 9)).grid(row=0, column=1, sticky="ew", padx=(3, 0))

            btns = tk.Frame(box, bg=c["bg"])
            btns.pack(fill="x", pady=(18, 0))
            flat_button(btns, "취소", close, c, (family, 10)).pack(side="right")
            flat_button(btns, "확인", apply, c, (family, 10), primary=True).pack(side="right", padx=(0, 6))

            sample = self.clock_text(draft["display"])
            say_hint()
            self.drop_broken_presets("photo")
            paint_presets()
            stage.bind("<ButtonPress-1>", start_drag)
            stage.bind("<B1-Motion>", move_photo)
            # 휠은 편집 칸 위에서만 (창의 다른 곳에서 굴리면 크기가 바뀌지 않게)
            stage.bind("<MouseWheel>", lambda e: set_zoom(edit[target_key("_zoom")] * (1.1 if e.delta > 0 else 1 / 1.1)))
            win.bind("<Return>", apply)
            for event in ("<ButtonPress-1>", "<B1-Motion>"):
                slider.bind(event, lambda e: set_zoom(1 + slider_ratio(slider, e.x) * (PHOTO_MAX_ZOOM - 1)))
            slider.bind("<Configure>", lambda e: show())
            show()

        seg = tk.Frame(look, bg=c["bg"])
        seg.pack(fill="x")

        def seg_button(theme, label, row, col, span=1, command=None):
            """command: 눌렀을 때 할 일 (없으면 그 테마를 고름)."""
            b = tk.Label(seg, text=label, font=(family, 10), padx=4, pady=5, cursor="hand2")
            b.grid(row=row, column=col, columnspan=span, sticky="ew",
                   padx=(3 if col else 0, 3 if col + span < 2 else 0), pady=(6 if row else 0, 0))
            hover = {"on": False}

            def refresh():
                if draft["theme"] == theme:
                    b.configure(bg=c["accent_hover"] if hover["on"] else c["accent"], fg=c["accent_fg"])
                else:
                    b.configure(bg=c["button_hover"] if hover["on"] else c["button"], fg=c["fg"])

            def set_hover(v):
                hover["on"] = v
                refresh()

            def click(e):
                if b.winfo_containing(e.x_root, e.y_root) is b:   # 누른 채 밖에서 떼면 취소
                    if command is not None:
                        command()
                    else:
                        draft["theme"] = theme
                    changed()

            b.bind("<Enter>", lambda e: set_hover(True))
            b.bind("<Leave>", lambda e: set_hover(False))
            b.bind("<ButtonRelease-1>", click)
            refreshers.append(refresh)

        for col in (0, 1):
            seg.columnconfigure(col, weight=1, uniform="seg")   # 두 칸 너비를 똑같이
        seg_button("dark", "다크", 0, 0)
        seg_button("light", "라이트", 0, 1)
        if pill:
            seg_button("custom", "사용자 설정", 1, 0, 2, lambda: open_modal("사용자 설정", fill_photo_dialog))

        def flip(key):
            draft[key] = not draft[key]

        last_shown = {"mode": draft["display"] if draft["display"] != "hidden" else "time"}
        # 숨김인데 진행도를 꺼서 표시가 바뀐 상태인지: 다시 켜면 숨김으로 되돌림 (이 창이 열려 있는 동안만 기억, 저장 안 함)
        rehide = {"on": False}

        def flip_progress():
            flip("progress")
            if not draft["progress"] and draft["display"] == "hidden":
                draft["display"] = last_shown["mode"]   # 게이지도 숫자도 없는 빈 위젯이 되지 않게 전에 쓰던 표시로
                rehide["on"] = True
            elif draft["progress"] and rehide["on"]:   # 진행도를 끄느라 풀렸던 숨김을 되돌림
                draft["display"], rehide["on"] = "hidden", False

        section(look, "효과", 14)
        progress_row = option_row(look, "진행도", lambda: draft["progress"], flip_progress, lambda: pill,
                                  None)
        # 물결은 진행도 게이지의 경계 모양이라 진행도를 켰을 때만 바꿀 수 있음 (꺼져 있으면 흐리게, 누르면 진행도 줄이 반짝임)
        option_row(look, "물결", lambda: draft["wave"], lambda: flip("wave"),
                   lambda: pill and draft["progress"], None, under=progress_row)

        def flip_finish_fx():
            flip("finish_fx")
            if draft["finish_fx"]:
                play_preview_fx()   # 켜면 어떤 효과인지 미리보기에서 바로 한 번 보여줌

        # 퇴근 효과도 진행도 게이지가 빠지는 모습이라 진행도를 켰을 때만 바꿀 수 있음
        option_row(look, "퇴근 효과", lambda: draft["finish_fx"], flip_finish_fx,
                   lambda: pill and draft["progress"], None,
                   link=("▶ 미리보기", play_preview_fx), under=progress_row, last=True)

        option_row(look, "빛 번짐", lambda: draft["haze"], lambda: flip("haze"), lambda: pill, None)
        # 롤링은 표시(기본 설정 탭)가 남은 시간일 때만. 퍼센트로 바꿔도 체크해 둔 값은 기억함
        option_row(look, "롤링", lambda: draft["roll"], lambda: flip("roll"),
                   lambda: pill and draft["display"] == "time",
                   # 진행도를 꺼서 숨김이 풀린 동안은 빈칸(" ")으로 자리를 남김: 아래 고양이 줄이 오르내리지 않게
                   lambda: "표시가 남은 시간일 때만 쓸 수 있어요." if draft["display"] != "time"
                   else " " if rehide["on"] else "")

        def flip_cat():
            flip("cat")
            if draft["cat"]:
                preview_cat.stretch()   # 켜면 미리보기에서 기지개를 한 번 보여줌
            else:
                preview_cat.stretch_at = -1e9   # 끄면 기지개 중이었어도 바로 사라지게

        option_row(look, "고양이", lambda: draft["cat"], flip_cat, lambda: pill, None,
                   link=("▶ 미리보기", play_preview_cat), link_enabled=lambda: pill)

        # ----- [투명도] 탭: 슬라이더 3개 (1% 단위로 스르륵) -----
        clear = add_tab("투명도")

        def alpha_slider(title, name, low, top, enabled):
            """투명도 슬라이더 한 묶음. name: draft의 이름, low: 가장 낮은 값, enabled(): 지금 움직일 수 있는지."""
            head = tk.Frame(clear, bg=c["bg"])
            head.pack(fill="x", pady=(top, 4))
            tk.Label(head, text=title, font=(family, 9), bg=c["bg"], fg=c["dim"]).pack(side="left")
            value_label = tk.Label(head, font=(family, 10, "bold"), bg=c["bg"], fg=c["fg"])
            value_label.pack(side="right")
            # width는 최소 폭: Canvas 기본 폭(약 380px)이 창을 넓히지 않게 작게 두고 fill="x"로 늘림
            slider = tk.Canvas(clear, width=160, height=SLIDER_H, bg=c["bg"], highlightthickness=0)
            slider.pack(fill="x")
            scale = tk.Frame(clear, bg=c["bg"])
            scale.pack(fill="x")
            for side, text in (("left", f"{int(low * 100)}%"), ("right", f"{int(MAX_ALPHA * 100)}%")):
                tk.Label(scale, text=text, font=(family, 8), bg=c["bg"], fg=c["dim"]).pack(side=side)

            def draw_slider(e=None):
                on = enabled()
                paint_slider(slider, (draft[name] - low) / (MAX_ALPHA - low), on)
                slider.configure(cursor="hand2" if on else "")
                value_label.configure(text=f"{round(draft[name] * 100)}%", fg=c["fg"] if on else c["dim"])

            def slide(e):
                """1% 단위로 마우스를 따라 스르륵 (한 칸이 약 3px라 끊겨 보이지 않음)."""
                if not enabled():
                    return
                value = clamp_alpha(round((low + slider_ratio(slider, e.x) * (MAX_ALPHA - low)) * 100) / 100, low)
                if value != draft[name]:
                    draft[name] = value
                    changed()     # 슬라이더·숫자·확인 버튼 상태 등
                    draw_once()   # 미리보기도 다음 프레임(50ms)을 기다리지 않고 바로

            slider.bind("<Configure>", draw_slider)
            slider.bind("<ButtonPress-1>", slide)
            slider.bind("<B1-Motion>", slide)
            refreshers.append(draw_slider)

        alpha_slider("위젯 투명도", "alpha", MIN_ALPHA, 12, lambda: True)
        tk.Label(clear, text="설정 창을 닫고 위젯 위에서 휠을 굴려도 조절할 수 있어요.", font=(family, 8),
                 bg=c["bg"], fg=c["dim"]).pack(anchor="w", pady=(4, 0))
        # 아래 둘은 위젯 투명도 안에서 배경과 글자를 따로 옅게 함
        alpha_slider("배경 투명도", "bg_alpha", 0.0, 9, lambda: pill)
        alpha_slider("폰트 투명도", "font_alpha", MIN_ALPHA, 9,
                     lambda: pill and draft["display"] != "hidden")   # 숨김이면 보이는 글자가 없음

        # ----- [기본 설정] 탭: 표시 + Windows 시작 시 자동 실행 -----
        basic = add_tab("기본 설정")
        section(basic, "표시", 12)

        def pick(mode):
            draft["display"] = mode
            rehide["on"] = False   # 직접 골랐으면 그 표시를 따름
            if mode != "hidden":
                last_shown["mode"] = mode

        option_row(basic, "남은 시간", lambda: draft["display"] == "time", lambda: pick("time"),
                   lambda: True, lambda: "퇴근까지 남은 시간을 보여줘요.", radio=True)
        option_row(basic, "퍼센트", lambda: draft["display"] == "percent", lambda: pick("percent"),
                   lambda: True, lambda: "출근부터 퇴근까지 지난 비율을 보여줘요.", radio=True)

        option_row(basic, "숨김", lambda: draft["display"] == "hidden", lambda: pick("hidden"),
                   lambda: pill and draft["progress"],
                   lambda: "숫자 없이 진행도만 보여줘요." if draft["progress"]
                   else "화면 모드에서 진행도를 켜야 쓸 수 있어요.", radio=True)

        # 폰트 사이즈: 지금까지의 크기가 100%(가장 큼). 글꼴이 1px 단위로만 바뀌므로 슬라이더도 그 칸마다 멈춤
        size_head = tk.Frame(basic, bg=c["bg"])
        size_head.pack(fill="x", pady=(14, 4))
        tk.Label(size_head, text="폰트 사이즈", font=(family, 9), bg=c["bg"], fg=c["dim"]).pack(side="left")
        size_label = tk.Label(size_head, font=(family, 10, "bold"), bg=c["bg"], fg=c["fg"])
        size_label.pack(side="right")
        size_slider = tk.Canvas(basic, width=160, height=SLIDER_H, bg=c["bg"], highlightthickness=0)
        size_slider.pack(fill="x")
        big_px = self.renderer.font.size if pill else 2
        small_px = math.ceil(big_px * MIN_FONT_SIZE)

        def size_enabled():   # 숨김이면 보이는 숫자가 없음
            return pill and draft["display"] != "hidden"

        def draw_size(e=None):
            px, on = round(big_px * draft["font_size"]), size_enabled()
            paint_slider(size_slider, (px - small_px) / (big_px - small_px), on)
            size_slider.configure(cursor="hand2" if on else "")
            size_label.configure(text=f"{round(px / big_px * 100)}%", fg=c["fg"] if on else c["dim"])

        def slide_size(e):
            if not size_enabled():
                return
            px = round(small_px + slider_ratio(size_slider, e.x) * (big_px - small_px))
            if px != round(big_px * draft["font_size"]):
                draft["font_size"] = clamp_font_size(px / big_px)
                changed()
                draw_once()

        size_slider.bind("<Configure>", draw_size)
        size_slider.bind("<ButtonPress-1>", slide_size)
        size_slider.bind("<B1-Motion>", slide_size)
        refreshers.append(draw_size)

        # 글자색: 자동(사진 밝기에 맞춤) / 수동(명도 슬라이더). 사용자 설정 테마의 글자에만 쓰임 (다른 테마면 흐리게)
        tone_head = tk.Frame(basic, bg=c["bg"])
        tone_head.pack(fill="x", pady=(14, 4))
        tone_title = tk.Label(tone_head, text="글자색", font=(family, 9), bg=c["bg"], fg=c["dim"])
        tone_title.pack(side="left")
        option_rows[basic].append((tone_head, tone_title, None, 0))   # 칸 아래쪽 끝에 글씨가 반쯤 잘려 보이지 않게
        tone_label = tk.Label(tone_head, bg=c["bg"])
        tone_label.pack(side="right")
        tone_row = tk.Frame(basic, bg=c["bg"])
        tone_row.pack(fill="x")
        for col in (0, 1):
            tone_row.columnconfigure(col, weight=1, uniform="tone")
        tone_slider = tk.Canvas(basic, width=160, height=SLIDER_H, bg=c["bg"], highlightthickness=0)
        tone_slider.pack(fill="x", pady=(4, 0))
        tone = {"auto": 100, "manual": None}   # 자동으로 정해진 명도, 마지막으로 고른 수동 명도

        def tone_enabled():
            return size_enabled() and draft["theme"] == "custom"

        def draw_tone(e=None):
            on, value = tone_enabled(), draft["photo_tone"]
            manual = value is not None
            if manual:   # 프리셋에서 불러온 값도 기억
                tone["manual"] = value
            else:
                layers = self._photo_layers(draft)
                if layers:   # 자동으로 정해진 글자색의 명도
                    rgb = self.root.winfo_rgb(layers["text"])
                    tone["auto"] = round((rgb[0] * 0.299 + rgb[1] * 0.587 + rgb[2] * 0.114) / 655.35)
                value = tone["auto"]
            auto_btn.set_primary(not manual)
            manual_btn.set_primary(manual)
            for b in (auto_btn, manual_btn):
                b.set_enabled(on)
            if draft["theme"] != "custom":
                tone_label.configure(text="사용자 설정일 때만 쓸 수 있어요.", font=(family, 8), fg=c["dim"])
            else:
                tone_label.configure(text=f"명도 {value}%" if manual else "", font=(family, 10, "bold"),
                                     fg=c["fg"] if on else c["dim"])
            tone_slider.configure(cursor="hand2" if on and manual else "")
            paint_slider(tone_slider, value / 100, on and manual)

        def set_tone(value):
            if value != draft["photo_tone"]:
                draft["photo_tone"] = value
                changed()
                draw_once()

        def set_manual():
            if draft["photo_tone"] is None:   # 처음이면 지금 자동으로 보이는 색에서 시작
                set_tone(tone["auto"] if tone["manual"] is None else tone["manual"])

        def slide_tone(e):
            if tone_enabled() and draft["photo_tone"] is not None:   # 자동일 때는 못 움직임
                set_tone(round(slider_ratio(tone_slider, e.x) * 100))

        auto_btn = flat_button(tone_row, "자동", lambda: set_tone(None), c, (family, 9))
        auto_btn.grid(row=0, column=0, sticky="ew", padx=(0, 3))
        manual_btn = flat_button(tone_row, "수동", set_manual, c, (family, 9))
        manual_btn.grid(row=0, column=1, sticky="ew", padx=(3, 0))
        tone_slider.bind("<Configure>", draw_tone)
        tone_slider.bind("<ButtonPress-1>", slide_tone)
        tone_slider.bind("<B1-Motion>", slide_tone)
        refreshers.append(draw_tone)

        # 자동 실행은 레지스트리 값이라 _display_state(매 프레임 그릴 때 씀)에 넣지 않고 따로 고른다
        # 등록은 하나뿐(소스 실행·배포 exe가 같이 씀)이라, 이 위젯이 등록됐을 때만 체크로 보인다.
        # 다른 곳의 위젯이 등록돼 있으면 그걸 알려 주고, 체크하면 이 위젯으로 바뀜
        registered_cmd = get_autostart() if os.name == "nt" else None
        autostart_now = is_my_autostart(registered_cmd)
        start_choice = {"on": autostart_now}

        def flip_autostart():
            start_choice["on"] = not start_choice["on"]

        def autostart_desc():
            if registered_cmd and not autostart_now and not start_choice["on"]:
                return f"지금은 다른 위젯이 자동 실행돼요 ({autostart_label(registered_cmd)})."
            return "PC를 켜고 로그인하면 이 위젯이 저절로 실행돼요."

        section(basic, "시작", 14)
        option_row(basic, "Windows 시작 시 자동 실행", lambda: start_choice["on"], flip_autostart,
                   lambda: os.name == "nt", autostart_desc)

        # 업데이트: 설정 창이 열릴 때 확인해서 있으면 업데이트 창을 띄우고(auto_check), 버튼으로 직접 확인할 수도 있다.
        # 새 버전이 있으면 버튼이 [업데이트]로 바뀌고, 어느 탭에서든 보이게 창 왼쪽 아래 버전 글자도 바뀐다
        section(basic, "업데이트", 14)
        checking = {"on": False}

        def show_update():
            """버튼과 버전 글자를 지금 상태에 맞춘다: 새 버전을 찾아 뒀으면 [업데이트], 아니면 [업데이트 확인]."""
            if not update_btn.winfo_exists():
                return
            info = self._update_info
            version_label.configure(text=f"● 새 버전 v{info['version']}" if info else f"v{VERSION}",
                                    font=(family, 9, "bold") if info else (family, 8),
                                    fg=c["fg"] if info else c["dim"], cursor="hand2" if info else "")
            if not checking["on"]:
                update_btn.configure(text="업데이트" if self._update_info else "업데이트 확인")
                update_btn.set_primary(self._update_info is not None)

        def press_update():
            if checking["on"]:
                return
            if self._update_info:
                open_modal("업데이트", fill_update)
                return
            checking["on"] = True
            update_btn.configure(text="확인하는 중…")

            def checked(info, error):
                if info is not None:
                    self._update_info = info   # 설정 창을 닫았다 열어도 [업데이트]로 남게
                if not update_btn.winfo_exists():
                    return
                if info is not None:
                    checking["on"] = False
                    show_update()
                    return
                if error is None or getattr(error, "code", None) == 404:   # 404: 아직 올린 버전이 없음
                    text = "최신 버전이에요"
                else:
                    text = "확인하지 못했어요. 인터넷 연결을 확인해 주세요."
                update_btn.configure(text=text)

                def back():   # 결과를 잠깐 보여 주고 원래 버튼으로
                    checking["on"] = False
                    show_update()
                self.root.after(self.UPDATE_RESULT_MS, back)

            self._in_background(lambda: updater.check(VERSION), checked)

        ready = {"opened": False, "found": False}   # 설정 창이 다 열렸는지, 새 버전을 찾았는지

        def pop_update():
            """설정 창이 다 열렸고 새 버전도 찾았으면 업데이트 창을 띄운다 (다른 작은 창이 떠 있으면 띄우지 않음)."""
            if not (ready["opened"] and ready["found"]):   # 둘 중 늦게 끝난 쪽이 다시 부름
                return
            if self._dialog is not dlg or not dlg.winfo_exists():   # 확인하는 사이 닫힘
                return
            if self._mouse_buttons():   # 슬라이더 등을 끄는 중이면 버튼을 뗀 뒤에
                self.root.after(100, pop_update)
                return
            open_modal("업데이트", fill_update)

        def opened():
            ready["opened"] = True
            pop_update()

        def auto_check():
            def found(info, error):   # 새 버전이 없거나 인터넷이 안 되면 아무 표시도 하지 않음
                if info is not None:
                    self._update_info = info
                    show_update()
                    if info["version"] != self.update_later:   # [나중에]를 누른 버전이면 표시만 하고 창은 안 띄움
                        ready["found"] = True
                        pop_update()
            self._in_background(lambda: updater.check(VERSION), found)

        def fill_update(win, box, close):
            info = self._update_info
            simple = info["base"] <= updater.BASE   # 코드만 바꾸면 되는지 (아니면 zip을 새로 받아야 함)
            busy = {"on": False}
            tk.Label(box, text="업데이트가 있어요.", font=(family, 11, "bold"), bg=c["bg"], fg=c["fg"],
                     anchor="w").pack(fill="x", pady=(6, 8))
            for note in info.get("notes", [])[:8]:
                tk.Label(box, text=f"· {note}", font=(family, 9), bg=c["bg"], fg=c["fg"], anchor="w", justify="left",
                         wraplength=290).pack(fill="x", pady=1)
            status = tk.Label(box, text="설정과 사진은 그대로 남아요." if simple else "이번에는 새 zip 파일을 받아야 해요.",
                              font=(family, 9), bg=c["bg"], fg=c["dim"], anchor="w", justify="left", wraplength=240)
            status.pack(fill="x", pady=(8, 0))
            btns = tk.Frame(box, bg=c["bg"])
            btns.pack(fill="x", pady=(14, 0))

            def downloaded(_, error):
                busy["on"] = False
                if error is None:
                    self._restart_updated()
                    return
                log_error("업데이트 받기", error)
                if win.winfo_exists():
                    go.configure(text="다시 시도")
                    status.configure(text="업데이트를 받지 못했어요. 인터넷 연결을 확인하고 다시 눌러 주세요.")
                    win.update_idletasks()   # 안내가 두 줄이 되면 창 높이도 맞춤
                    win.geometry(f"{win.winfo_width()}x{win.winfo_reqheight()}")

            def start():
                if busy["on"]:
                    return
                if not simple:
                    import webbrowser
                    webbrowser.open(updater.PAGE)
                    close()
                    return
                busy["on"] = True
                go.configure(text="받는 중…")
                self._in_background(lambda: updater.download(info), downloaded)

            def later():
                """이 버전은 다음부터 저절로 띄우지 않음 (더 새 버전이 나오면 다시 뜸. ✕·Esc로 닫은 건 기억하지 않음)."""
                self.update_later = info["version"]
                close()
                save_config(update_later=self.update_later)

            flat_button(btns, "나중에", later, c, (family, 10)).pack(side="right")
            go = flat_button(btns, "업데이트" if simple else "다운로드 페이지 열기", start, c, (family, 10), primary=True)
            go.pack(side="right", padx=(0, 6))

        update_btn = flat_button(basic, "업데이트 확인", press_update, c, (family, 9))
        update_btn.pack(fill="x", pady=(2, 0))
        refreshers.append(show_update)

        # 프로그램 제거: 자동 실행 등록을 지우고 종료 + 프로그램 폴더를 열어 줌 (폴더 삭제는 사용자가).
        # exe가 자기 폴더를 직접 지우는 건 악성코드와 비슷한 동작이라 회사 보안 프로그램에 막힐 수 있어서 하지 않음.
        # 잘못 누르는 것 방지: 누르면 "프로그램을 제거하시겠습니까?" 확인 창(모달)을 띄우고, [제거]를 눌러야 실행
        section(basic, "제거", 14)
        frozen = getattr(sys, "frozen", False)

        def fill_uninstall(win, box, close):
            tk.Label(box, text="프로그램을 제거하시겠습니까?", font=(family, 10), bg=c["bg"],
                     fg=c["fg"]).pack(anchor="w", pady=(10, 0))
            btns = tk.Frame(box, bg=c["bg"])
            btns.pack(fill="x", pady=(22, 0))
            flat_button(btns, "취소", close, c, (family, 10)).pack(side="right")
            flat_button(btns, "제거", lambda: close(uninstall), c, (family, 10),
                        primary=True).pack(side="right", padx=(0, 6))

        def uninstall():
            try:
                # 이 위젯이 등록된 경우만 해제 (다른 곳의 위젯 자동 실행은 건드리지 않음)
                if os.name == "nt" and is_my_autostart(get_autostart()):
                    set_autostart(False)
            except OSError:
                log_error("제거: 자동 실행 해제 실패")
            if frozen and os.name == "nt":
                try:
                    import subprocess
                    # 상위 폴더를 열고 프로그램 폴더를 선택해 둠 → 바로 Delete 키로 지울 수 있게
                    subprocess.Popen(f'explorer /select,"{os.path.normpath(APP_DIR)}"')
                except OSError:
                    log_error("제거: 폴더 열기 실패")
            self._close_dialog()
            self.quit()

        # 확인 창의 [제거] 버튼과 같은 진한 색 (primary)
        uninstall_btn = flat_button(basic, "프로그램 제거", lambda: open_modal("프로그램 제거", fill_uninstall), c, (family, 9), primary=True)
        uninstall_btn.pack(fill="x", pady=(2, 0))

        # ----- [시간 변경] 탭: 요일별 출근·퇴근 시간 -----
        times_tab = add_tab("시간 변경")
        tk.Label(times_tab, text="요일별 시간을 입력하세요", font=(family, 9),
                 bg=c["bg"], fg=c["dim"]).pack(anchor="w", pady=(12, 0))

        # 요일마다 한 줄: 요일 | 출근 ~ 퇴근 (출근 시간은 진행도 계산에 쓰임). 오늘 요일은 진하게
        fields = tk.Frame(times_tab, bg=c["bg"])
        fields.pack(fill="x", pady=(6, 0))
        for col, text in ((1, "출근"), (3, "퇴근")):
            tk.Label(fields, text=text, font=(family, 9), bg=c["bg"],
                     fg=c["dim"]).grid(row=0, column=col)
        fields.columnconfigure(1, weight=1)
        fields.columnconfigure(3, weight=1)

        # 휠로 시간을 바꿀 칸: 마우스로 직접 클릭한 칸만 (스크롤하다 지나가는 칸이 바뀌지 않게).
        # 탭을 열 때 자동으로 커서가 놓인 칸은 클릭한 게 아니므로 해당하지 않는다.
        wheel_target = {"box": None}
        time_parts, time_entries = set(), []   # 시간 칸을 이루는 위젯 전부 / 그중 글자를 입력하는 칸

        def time_entry(row, column, value):
            """시간 입력 칸: [시 2칸] : [분 2칸]. ':'는 칸 사이의 글자라 지울 수도, 커서가 설 수도 없다.
            var에는 늘 "HH:MM" 전체가 들어 있음 (다른 곳은 var만 읽고 씀).
            돌려주는 box는 테두리 색 바꾸기(configure)·focus_set·select_range를 지원한다."""
            var = tk.StringVar(value=normalize_time(value) or "00:00")
            box = tk.Frame(fields, bg=c["input"], highlightthickness=1,
                           highlightbackground=c["border"], highlightcolor=c["border"], cursor="xterm")
            box.grid(row=row, column=column, sticky="ew", pady=(3, 0))
            inner = tk.Frame(box, bg=c["input"])
            inner.pack(pady=2)   # 가운데 정렬

            def part(text, side):
                """side: 숫자를 붙일 쪽. 시는 오른쪽, 분은 왼쪽으로 ':'에 붙여야 폭이 좁은 1이 있어도 ':' 앞뒤 간격이 고름."""
                pv = tk.StringVar(value=text)
                e = tk.Entry(inner, textvariable=pv, justify=side, font=(family, 12), width=2,
                             bg=c["input"], fg=c["fg"], insertbackground=c["fg"], relief="flat",
                             bd=0, highlightthickness=0, selectbackground=c["select_bg"],
                             selectforeground=c["select_fg"])
                return pv, e

            hv, hour = part(var.get()[:2], "right")
            mv, minute = part(var.get()[3:], "left")
            hour.pack(side="left")
            colon = tk.Label(inner, text=":", font=(family, 12), bg=c["input"], fg=c["fg"], bd=0,
                             padx=1, pady=0, cursor="xterm")
            colon.pack(side="left")
            minute.pack(side="left")

            syncing = {"on": False}

            def parts_to_var(*a):
                if not syncing["on"]:
                    syncing["on"] = True
                    var.set(hv.get() + ":" + mv.get())
                    syncing["on"] = False

            def var_to_parts(*a):
                if not syncing["on"]:
                    syncing["on"] = True
                    text = normalize_time(var.get()) or "00:00"
                    hv.set(text[:2])
                    mv.set(text[3:])
                    syncing["on"] = False

            hv.trace_add("write", parts_to_var)
            mv.trace_add("write", parts_to_var)
            var.trace_add("write", var_to_parts)

            def go(entry, pos):
                """entry 칸의 pos 자리로 커서 이동 (선택 해제)."""
                for e in (hour, minute):
                    e.selection_clear()
                entry.focus_set()
                entry.icursor(pos)

            def focus_hour_all():
                wheel_target["box"] = None   # 코드가 커서를 옮긴 것: 클릭하기 전에는 휠로 안 바뀜
                hour.focus_set()
                hour.selection_range(0, "end")
                hour.icursor("end")

            # 오류 안내 때 ok()가 부르는 것: 시 칸에 포커스 + 전체 선택
            box.focus_set = focus_hour_all
            box.select_range = lambda *a: focus_hour_all()

            # 커서는 ':' 바로 뒤(분 칸 맨 앞)에는 서지 않는다. 그 자리는 시 끝(':' 앞)으로 대신함.
            # 빈 곳·':'를 눌러도 입력할 수 있게: 왼쪽 빈 곳·':'는 시 끝, 오른쪽 빈 곳은 분 끝
            box.bind("<Button-1>", lambda e: go(hour, "end") if e.x < box.winfo_width() / 2
                     else go(minute, "end"))
            inner.bind("<Button-1>", lambda e: go(hour, "end"))
            colon.bind("<Button-1>", lambda e: go(hour, "end"))

            def press_minute(e):
                """분 칸 맨 앞(':' 바로 뒤)을 누르면 기본 동작(커서를 거기 놓기) 대신 바로 시 끝으로.
                누르는 순간 막아야 커서가 ':' 뒤에 잠깐 보였다 옮겨지는 깜빡임이 없다."""
                # Tk처럼 가장 가까운 글자 사이를 고름: 첫 글자 왼쪽 절반(또는 그 앞 빈 곳)이면 맨 앞
                x, _, w, _ = map(int, minute.tk.splitlist(minute.tk.call(minute, "bbox", 0)))   # 첫 글자의 자리 (minute.bbox()는 grid용이라 직접 부름)
                if not minute.get() or e.x < x + w / 2:
                    go(hour, "end")
                    return "break"
                return None

            def pick(e):
                wheel_target["box"] = box

            # press_minute가 "break"를 돌려주면 뒤에 붙인 동작은 실행되지 않으므로 pick을 먼저 붙임
            minute.bind("<ButtonPress-1>", pick)
            minute.bind("<ButtonPress-1>", press_minute, add="+")
            for w in (box, inner, colon, hour):
                w.bind("<Button-1>", pick, add="+")

            def step_time(minutes):
                """휠·화살표로 시간 올리고 내리기 (자정을 넘으면 한 바퀴 돎)."""
                t = parse_time(normalize_time(var.get()) or "")
                if t is None:
                    return "break"
                total = (t[0] * 60 + t[1] + minutes) % (24 * 60)
                var.set("%02d:%02d" % divmod(total, 60))
                check_entries()
                return "break"   # 기본 동작(커서 이동 등)은 막음

            # ----- 시·분 칸 입력: 칸마다 숫자 2개를 덮어쓰며 입력, 칸 끝에서 옆 칸으로 넘어감 -----
            def on_key(e, entry, pv, is_hour):
                if e.state & 0x4:   # Ctrl 조합(복사·붙여넣기 등)은 기본 동작
                    return None
                def digits(v):
                    return v.get() if len(v.get()) == 2 and v.get().isdigit() else "00"

                def set_digit(v, i, ch):
                    t = digits(v)
                    v.set(t[:i] + ch + t[i + 1:])

                # 커서가 설 수 있는 자리: |08, 0|8, 08|(':' 앞), 3|0, 30|  — ':' 바로 뒤(분 칸 맨 앞)는 없음.
                # 분 칸 맨 앞에 커서가 있으면 시 끝(08|)에 있는 것으로 본다.
                sel = entry.selection_present()
                pos = entry.index("sel.first") if sel else entry.index("insert")
                shift = e.state & 0x1
                if not is_hour and pos == 0:
                    entry, pv, is_hour, pos = hour, hv, True, 2
                if e.keysym in ("Home", "KP_Home") and not shift:
                    go(hour, 0)
                    return "break"
                if e.keysym in ("End", "KP_End") and not shift:
                    go(minute, "end")
                    return "break"
                if e.keysym == "Right" and not shift and not sel:   # 08| → 08:3|0
                    if is_hour and pos >= 2:
                        go(minute, 1)
                        return "break"
                    return None
                if e.keysym == "Left" and not shift and not sel:    # 08:3|0 → 08|
                    if not is_hour and pos <= 1:
                        go(hour, "end")
                        return "break"
                    return None
                if e.keysym == "BackSpace":   # 왼쪽 숫자를 0으로 지우고 커서를 왼쪽으로
                    if not sel:
                        pos -= 1
                    if pos >= 0:
                        set_digit(pv, pos, "0")
                        if not is_hour and pos == 0:   # 분 첫 자리를 지웠으면 커서는 시 끝으로
                            go(hour, "end")
                        else:
                            go(entry, pos)
                    return "break"
                if e.keysym == "Delete":      # 커서 오른쪽 숫자를 0으로 (시 끝이면 분 첫 자리)
                    if is_hour and pos >= 2:
                        set_digit(mv, 0, "0")
                        go(hour, "end")
                    elif pos < 2:
                        set_digit(pv, pos, "0")
                        go(entry, pos)
                    return "break"
                if e.char == ":":             # ':'를 치면 시 끝으로 (다음 숫자부터 분)
                    go(hour, "end")
                    return "break"
                if len(e.char) == 1 and e.char.isdigit():
                    if pos >= 2:              # 칸이 끝났으면: 시 칸이면 분 첫 자리부터, 분 칸이면 무시
                        if not is_hour:
                            return "break"
                        entry, pv, is_hour, pos = minute, mv, False, 0
                    # 시 첫 자리에 3~9, 분 첫 자리에 6~9를 치면 앞에 0을 붙인 것으로 봄
                    if pos == 0 and e.char > ("2" if is_hour else "5"):
                        pv.set("0" + e.char)
                        pos = 2
                    else:
                        set_digit(pv, pos, e.char)
                        pos += 1
                    go(entry, pos)            # 시를 다 치면 시 끝(08|)에 섬
                    return "break"
                if e.char and e.char.isprintable():   # 그 밖의 글자는 무시
                    return "break"
                return None   # Tab·Enter 등은 원래대로

            def on_paste(e):
                """붙여넣기: 0930·9:30처럼 알아들을 수 있는 시간이면 통째로 바꿈."""
                try:
                    fixed = normalize_time(e.widget.clipboard_get().strip())
                except tk.TclError:
                    fixed = None
                if fixed is not None:
                    var.set(fixed)
                    go(minute, "end")
                return "break"

            def leave(e=None):
                """시간 칸 밖으로 포커스가 나갔을 때만 검사 (시 → 분 칸 이동은 무시)."""
                try:
                    if box.focus_get() not in (hour, minute):
                        if wheel_target["box"] is box:
                            wheel_target["box"] = None
                        check_entries(mark=True)
                except (tk.TclError, KeyError):   # 창이 닫히면서 포커스가 빠진 경우
                    pass

            for entry, pv, is_hour in ((hour, hv, True), (minute, mv, False)):
                entry.bind("<Key>", lambda e, a=entry, b=pv, h=is_hour: on_key(e, a, b, h))
                entry.bind("<<Paste>>", on_paste)
                entry.bind("<<Cut>>", lambda e: "break")
                entry.bind("<Up>", lambda e: step_time(10))
                entry.bind("<Down>", lambda e: step_time(-10))
                entry.bind("<Shift-Up>", lambda e: step_time(60))
                entry.bind("<Shift-Down>", lambda e: step_time(-60))
                entry.bind("<FocusOut>", lambda e: box.after_idle(leave))

            def on_time_wheel(e):
                """클릭해 둔 칸이면 시간을 바꾸고, 아니면 그대로 넘겨서 탭 내용이 스크롤되게 함."""
                if wheel_target["box"] is not box:
                    return None
                return step_time(10 if e.delta > 0 else -10)

            for w in (box, inner, colon, hour, minute):
                w.bind("<MouseWheel>", on_time_wheel)
                time_parts.add(w)
            time_entries.extend((hour, minute))
            return var, box

        today = datetime.now().weekday()
        rows = []   # 요일별 [(출근 var, 출근 칸), (퇴근 var, 퇴근 칸)]
        for d, name in enumerate(WEEKDAYS):
            is_today = d == today
            tk.Label(fields, text=name, font=(family, 10, "bold" if is_today else "normal"),
                     bg=c["bg"], fg=c["fg"] if is_today else c["dim"]).grid(
                row=d + 1, column=0, sticky="w", padx=(0, 12), pady=(3, 0))
            start, off = self.schedule[d]
            rows.append((time_entry(d + 1, 1, start), time_entry(d + 1, 3, off)))
            tk.Label(fields, text="~", font=(family, 10), bg=c["bg"], fg=c["dim"]).grid(
                row=d + 1, column=2, padx=6, pady=(3, 0))

        def blur_time(e):
            """시간 칸이 아닌 곳을 누르면 시간 칸에서 커서를 뺀다 (Label·Frame은 눌러도 포커스를 안 가져가서 직접)."""
            if e.widget not in time_parts and dlg.focus_get() in time_entries:
                for entry in time_entries:
                    entry.selection_clear()
                dlg.focus_set()   # 창 자체로: Enter·Esc는 그대로 먹음

        dlg.bind("<Button-1>", blur_time)

        def copy_monday(event=None):
            """월요일 시간을 화~금에 똑같이 넣기 (모든 요일이 같을 때 편하게)."""
            (sv, _), (ov, _) = rows[0]
            for (s, _), (o, _) in rows[1:]:
                s.set(sv.get())
                o.set(ov.get())

        # 취소 버튼과 같은 모양의 버튼 (입력 칸 폭에 맞춰 가로로 꽉 차게)
        flat_button(times_tab, "월요일 시간을 모든 요일에 적용", copy_monday, c,
                    (family, 9)).pack(fill="x", pady=(10, 0))

        error = tk.Label(times_tab, text="", font=(family, 9), bg=c["bg"], fg=c["error"],
                         justify="left", wraplength=300)
        error.pack(anchor="w", pady=(4, 0))
        bad = set()   # 빨간 테두리로 표시 중인 칸

        def check_entries(mark=False):
            """틀린 칸(형식이 틀림 / 출근이 퇴근보다 늦음)을 빨간 테두리로.
            mark=False(입력 중)면 이미 빨간 칸이 맞게 고쳐졌을 때 원래 색으로 되돌리기만 함
            (치는 도중 '18:'처럼 덜 쓴 값까지 빨갛게 하면 거슬려서). mark=True(칸을 벗어남)면 새로 표시."""
            for (sv, se), (ov, oe) in rows:
                s, o = parse_time(normalize_time(sv.get()) or ""), parse_time(normalize_time(ov.get()) or "")
                wrong = {se: s is None, oe: o is None}
                if s is not None and o is not None and s >= o:
                    wrong[se] = True
                for entry, is_wrong in wrong.items():
                    if is_wrong and (mark or entry in bad):
                        bad.add(entry)
                    else:
                        bad.discard(entry)
                    color = c["error"] if entry in bad else c["border"]
                    entry.configure(highlightbackground=color, highlightcolor=color)

        def on_time_edit(*a):
            error.config(text="")   # 입력을 고치면 지난 안내 문구는 지움
            check_entries()
            update_ok()

        for (sv, _), (ov, _) in rows:
            for var in (sv, ov):
                var.trace_add("write", on_time_edit)

        def read_schedule():
            """입력 칸을 읽어 (시간표, None, None) 또는 틀린 곳이 있으면 (None, 안내 문구, 틀린 칸).
            0900·930·9처럼 느슨하게 쓴 값도 HH:MM으로 알아듣는다 (normalize_time)."""
            schedule = []
            for name, ((sv, se), (ov, oe)) in zip(WEEKDAYS, rows):
                start = parse_time(normalize_time(sv.get()) or "")
                off = parse_time(normalize_time(ov.get()) or "")
                if start is None:
                    return None, f"{name}요일 출근: HH:MM 형식으로 입력해 주세요. (예: 09:00)", se
                if off is None:
                    return None, f"{name}요일 퇴근: HH:MM 형식으로 입력해 주세요. (예: 18:30)", oe
                if start >= off:
                    return None, f"{name}요일: 출근 시간은 퇴근 시간보다 빨라야 해요.", se
                schedule.append(("%02d:%02d" % start, "%02d:%02d" % off))
            return schedule, None, None

        # ----- 확인 / 취소 -----
        def ok(event=None):
            schedule, message, target = read_schedule()
            if schedule is None:   # 시간이 틀렸으면 닫지 않고 시간 변경 탭에서 알려줌
                select_tab("시간 변경")
                check_entries(mark=True)
                error.config(text=message)
                dlg.after_idle(lambda: scroll_by(9999))   # 안내 문구가 길어 넘치면 보이게 맨 아래로
                target.focus_set()
                target.select_range(0, "end")
                return
            self._close_dialog()
            if draft != self._display_state():
                self._apply_display_state(draft)
            if schedule != self.schedule:
                self.schedule = schedule
                save_config(schedule={str(d): list(p) for d, p in enumerate(schedule)})
                self.tick(reschedule=False)
            if start_choice["on"] != autostart_now:
                try:
                    set_autostart(start_choice["on"])
                except OSError:
                    log_error("자동 실행 설정 실패")   # 회사 보안 정책 등으로 레지스트리 쓰기가 막힌 경우

        buttons = tk.Frame(body, bg=c["bg"])
        buttons.pack(fill="x", pady=(18, 0))
        flat_button(buttons, "취소", cancel, c, (family, 10)).pack(side="right")
        ok_btn = flat_button(buttons, "확인", ok, c, (family, 10))
        ok_btn.pack(side="right", padx=(0, 6))
        # 왼쪽 아래: 프로그램 버전 (친구가 옛날 버전을 쓰는지 바로 알 수 있게). 새 버전이 있으면 그 표시로 바뀌고 누를 수 있음
        version_label = tk.Label(buttons, text=f"v{VERSION}", font=(family, 8), bg=c["bg"], fg=c["dim"])
        version_label.pack(side="left", anchor="s")
        version_label.bind("<ButtonRelease-1>", lambda e: press_update() if self._update_info else None)
        dlg.bind("<Return>", ok)

        initial_draft = dict(draft)   # 창을 열 때의 설정 (바뀐 게 있는지 비교용)

        def update_ok():
            """바뀐 게 하나라도 있을 때만 확인 버튼을 진하게 (없으면 취소와 같은 흐린 버튼)."""
            times = [((normalize_time(sv.get()) or sv.get()), (normalize_time(ov.get()) or ov.get()))
                     for (sv, _), (ov, _) in rows]
            dirty = (draft != initial_draft or times != [tuple(p) for p in self.schedule]
                     or start_choice["on"] != autostart_now)
            ok_btn.set_primary(dirty)

        refreshers.append(update_ok)

        def select_tab(name):
            finish_slide()   # 탭이 밀려나는 중이면 먼저 끝 상태로
            current["tab"] = name
            changed()
            if name == "시간 변경":   # 오늘(주말이면 월요일) 퇴근 칸에 바로 입력할 수 있게
                _, (_, entry) = rows[today if today < len(rows) else 0]
                entry.focus_set()
                entry.select_range(0, "end")

        def set_tab(name):
            """띄우기 전에 처음 보일 탭 정하기 (밑줄도 미끄러지지 않고 바로 그 자리로)."""
            finish_slide()
            current["tab"] = name
            changed()
            fit_pages()
            move_indicator(animate=False)

        fit_pages()
        return {"dlg": dlg, "select_tab": select_tab, "set_tab": set_tab, "draw": draw_once,
                "active": active, "key": key, "capture_pages": capture_all_pages, "auto_check": auto_check, "opened": opened}

    # ---------- 시간 변경 (위젯 더블클릭) ----------
    def change_time(self):
        self.open_settings("시간 변경")

    # ---------- 매초 갱신 ----------
    def clock_text(self, mode, schedule=None):
        """mode("time" 남은 시간 / "percent" 진행률 / "hidden" 숨김)로 표시했을 때 지금 위젯에 보일 글자.
        schedule: 계산에 쓸 시간표 (없으면 위젯의 시간표)."""
        if mode == "hidden":
            return ""
        now = datetime.now()
        times = self.today_times(now, schedule)
        if times is None:
            return WEEKEND_TEXT
        if mode == "percent":
            return self.percent_text(schedule)
        h, m = parse_time(times[1])
        target = now.replace(hour=h, minute=m, second=0, microsecond=0)
        secs = max(0, int((target - now).total_seconds()))   # 시간이 지나면 00:00:00 유지
        hh, rest = divmod(secs, 3600)
        mm, ss = divmod(rest, 60)
        return f"{hh:02d}:{mm:02d}:{ss:02d}"

    def tick(self, reschedule=True):
        self.clock.config(text=self.clock_text(self.display))

        # 퇴근 시각을 넘는 순간(진행률이 1 미만 → 1)에 게이지가 빠지는 효과. 퇴근 효과·진행도를 켰을 때만.
        # 처음 켤 때(_last_progress가 None)는 재생하지 않음: 퇴근 뒤에 PC를 켜면 바로 빈 게이지로 시작
        progress = self.work_progress()
        if (self._last_progress is not None and self._last_progress < 1 <= progress
                and self.show_progress and self.show_finish_fx):
            self.play_finish_fx(self.FINISH_FX_DELAY)   # 다 찬 모습을 잠깐 보여 준 뒤 빠지기 시작
        # 퇴근 10분 전: 고양이가 기지개를 켜고, 그 뒤로 그날은 잠들지 않음 (처음 켤 때는 기지개 없이 깨어만 있음)
        soon = self.leaving_soon()
        if self._cat is not None:
            self._cat.cat.set_lively(soon)
            if soon and self._was_soon is False:
                self._cat.cat.stretch()
        self._was_soon = soon
        self._last_progress = progress

        if reschedule:
            # 다음 정각 초에 맞춰 예약 (1000ms 고정이면 조금씩 밀려 가끔 초 하나를 건너뜀).
            # 그리기가 실패해도 시계가 멈추지 않도록 그리기보다 먼저 예약한다
            delay = 1000 - datetime.now().microsecond // 1000 + 5
            self.root.after(delay, self.tick)
        try:
            self.render()
        except Exception:
            log_error("1초 갱신 그리기")   # 이번 한 번 못 그려도 다음 초에 다시 그림
        if self._roller.moving:   # 방금 숫자가 바뀌었으면 다음 보통 프레임(50ms)을 기다리지 않고 바로 굴리기 시작
            self.root.after_cancel(self._anim_job)
            fast_timer("roll", True)
            self._anim_job = self.root.after(self.ROLL_FRAME_MS, self._animate_wave)

    # ---------- 온라인 업데이트 ----------
    UPDATE_RESULT_MS = 2500   # [업데이트 확인] 버튼에 결과(최신 버전 등)를 보여 주는 시간
    _update_info = None       # 찾아 둔 새 버전 정보 (없으면 None)

    def _in_background(self, work, done):
        """work()를 다른 스레드에서 하고 끝나면 done(결과, 에러)를 부른다 (인터넷을 기다리는 동안 위젯이 멈추지 않게)."""
        box = []

        def run():
            try:
                box.append((work(), None))
            except Exception as e:
                box.append((None, e))

        def poll():
            if box:
                done(*box[0])
            else:
                self.root.after(100, poll)
        threading.Thread(target=run, daemon=True).start()
        self.root.after(100, poll)

    def _restart_updated(self):
        try:
            restart()
        except OSError:
            log_error("업데이트 뒤 다시 켜기")   # 직접 다시 켜면 새 버전으로 켜짐
        self.quit()

    def _protect_internal(self):
        try:
            protect_internal()
        except Exception:
            log_error("_internal 폴더 보호")   # 실패해도 위젯 동작과는 상관없음

    def run(self):
        self._schedule_prebuild(2000)   # 켜지고 조금 뒤 한가할 때 설정 창을 미리 만들어 둠
        self.root.after(1500, self._protect_internal)   # 위젯이 뜬 뒤에 (시작을 늦추지 않게)
        self.root.after(10000, updater.settled)   # 이만큼 무사히 떠 있으면 업데이트 성공
        self.root.mainloop()


def main():
    if not acquire_single_instance():
        sys.exit(0)   # 이미 위젯이 떠 있으면 새로 띄우지 않고 조용히 종료
    try:
        updater.begin()
        CountdownWidget().run()
    except Exception:
        log_error("실행 중단 (위젯이 꺼짐)")
        if updater.failed():   # 업데이트한 코드가 문제면 원래 버전으로 다시 켬
            restart()
            return
        show_fatal_error()


if __name__ == "__main__":
    main()
