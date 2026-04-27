on:
  schedule:
    - cron: '0 23 * * *'  # 日本時間8時
    from selenium import webdriver
from selenium.webdriver.common.by import By
import pandas as pd
import time
from datetime import datetime

# ヘッドレスブラウザ設定
options = webdriver.ChromeOptions()
options.add_argument("--headless")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")

driver = webdriver.Chrome(options=options)

url = "https://www.dynam-data.jp/h/a725303/cgi-bin/nc-v03-001.php?cd_ps=2&bai=21.739"
driver.get(url)

time.sleep(5)  # 読み込み待ち

rows = driver.find_elements(By.CSS_SELECTOR, "table tr")

target = "LミリオンゴッドCX"
result = None

for row in rows:
    if target in row.text:
        cols = row.text.split()
        result = cols
        break

driver.quit()

if result:
    data = {
        "日付": datetime.now().strftime("%Y-%m-%d"),
        "機種名": target,
        "データ": result
    }

    df = pd.DataFrame([data])

    try:
        old = pd.read_excel("data.xlsx")
        df = pd.concat([old, df])
    except:
        pass

    df.to_excel("data.xlsx", index=False)
    name: scraping

on:
  schedule:
    - cron: '0 23 * * *'  # 日本時間8時
  workflow_dispatch:

jobs:
  run:
    runs-on: ubuntu-latest

    steps:
      - uses: actions/checkout@v3

      - name: Pythonセットアップ
        uses: actions/setup-python@v4
        with:
          python-version: '3.10'

      - name: ライブラリインストール
        run: |
          pip install selenium pandas openpyxl

      - name: Chromeインストール
        run: |
          sudo apt-get update
          sudo apt-get install -y chromium-browser chromium-chromedriver

      - name: 実行
        run: python main.py

      - name: 保存
        uses: actions/upload-artifact@v4
        with:
          name: data
          path: data.xlsx
          from selenium import webdriver
from selenium.webdriver.common.by import By
import pandas as pd
import time
from datetime import datetime
import re

options = webdriver.ChromeOptions()
options.add_argument("--headless")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")

driver = webdriver.Chrome(options=options)

url = "https://www.dynam-data.jp/h/a725303/cgi-bin/nc-v03-001.php?cd_ps=2&bai=21.739"
driver.get(url)

time.sleep(5)

# 機種名確認
machine_name = "LミリオンゴッドCX"

cards = driver.find_elements(By.CSS_SELECTOR, "div")  # 仮（後で絞る）

data_list = []

for card in cards:
    text = card.text

    # 台番号があるカードだけ拾う
    if re.search(r"\d{4}", text) and "BONUS" in text:
        try:
            lines = text.split("\n")

            台番号 = lines[0]
            BONUS = re.search(r"BONUS\s*(\d+)", text).group(1)
            BIG = re.search(r"BIG\s*(\d+)", text).group(1)
            REG = re.search(r"REG\s*(\d+)", text).group(1)
            BIG確率 = re.search(r"BIG確率\s*([\d/]+)", text)
            REG確率 = re.search(r"REG確率\s*([\d/]+)", text)
            合成確率 = re.search(r"合成確率\s*([\d/]+)", text)
            累計ゲーム = re.search(r"累計ゲーム\s*(\d+)", text)

            data_list.append({
                "日付": datetime.now().strftime("%Y-%m-%d"),
                "機種名": machine_name,
                "台番号": 台番号,
                "BONUS": BONUS,
                "BIG": BIG,
                "REG": REG,
                "BIG確率": BIG確率.group(1) if BIG確率 else "",
                "REG確率": REG確率.group(1) if REG確率 else "",
                "合成確率": 合成確率.group(1) if 合成確率 else "",
                "累計ゲーム": 累計ゲーム.group(1) if 累計ゲーム else ""
            })
        except:
            pass

driver.quit()

df = pd.DataFrame(data_list)

# 追記保存
try:
    old = pd.read_excel("data.xlsx")
    df = pd.concat([old, df])
except:
    pass

df.to_excel("data.xlsx", index=False)
from selenium import webdriver
from selenium.webdriver.common.by import By
import pandas as pd
import time
from datetime import datetime
import re

options = webdriver.ChromeOptions()
options.add_argument("--headless")
options.add_argument("--no-sandbox")

driver = webdriver.Chrome(options=options)

machines = {
    "LミリオンゴッドCX": "https://www.dynam-data.jp/h/a725303/cgi-bin/nc-v03-001.php?cd_ps=2&bai=21.739",
    # ここに追加していく
}

all_data = []

for machine_name, url in machines.items():
    driver.get(url)
    time.sleep(5)

    cards = driver.find_elements(By.CSS_SELECTOR, "div")

    for card in cards:
        text = card.text

        if re.search(r"\d{4}", text) and "BONUS" in text:
            try:
                台番号 = re.search(r"\d{4}", text).group()

                BONUS = re.search(r"BONUS\s*(\d+)", text).group(1)
                BIG = re.search(r"BIG\s*(\d+)", text).group(1)
                REG = re.search(r"REG\s*(\d+)", text).group(1)

                BIG確率 = re.search(r"BIG確率\s*([\d/]+)", text)
                REG確率 = re.search(r"REG確率\s*([\d/]+)", text)
                合成確率 = re.search(r"合成確率\s*([\d/]+)", text)
                累計ゲーム = re.search(r"累計ゲーム\s*(\d+)", text)

                all_data.append({
                    "日付": datetime.now().strftime("%Y-%m-%d"),
                    "機種名": machine_name,
                    "台番号": 台番号,
                    "BONUS": BONUS,
                    "BIG": BIG,
                    "REG": REG,
                    "BIG確率": BIG確率.group(1) if BIG確率 else "",
                    "REG確率": REG確率.group(1) if REG確率 else "",
                    "合成確率": 合成確率.group(1) if 合成確率 else "",
                    "累計ゲーム": 累計ゲーム.group(1) if 累計ゲーム else ""
                })

            except:
                pass

driver.quit()

df = pd.DataFrame(all_data)

# 保存（追記）
try:
    old = pd.read_excel("data.xlsx")
    df = pd.concat([old, df])
except:
    pass

df.to_excel("data.xlsx", index=False)
from selenium import webdriver
from selenium.webdriver.common.by import By
import pandas as pd
import time
from datetime import datetime
import re

# ===== 設定 =====
BASE_URL = "https://www.dynam-data.jp/h/a725303/cgi-bin/nc-v03-001.php?cd_ps=2&bai=21.739#3;0"

# LINE通知（後で設定）
LINE_NOTIFY_TOKEN = "ここにトークン"

# ===== ブラウザ起動 =====
options = webdriver.ChromeOptions()
options.add_argument("--headless")
options.add_argument("--no-sandbox")
driver = webdriver.Chrome(options=options)

# ===== 機種一覧取得 =====
driver.get(BASE_URL)
time.sleep(5)

machines = []

links = driver.find_elements(By.TAG_NAME, "a")

for link in links:
    name = link.text.strip()
    url = link.get_attribute("href")

    if name and "javascript" not in str(url):
        machines.append((name, url))

print("取得機種数:", len(machines))

# ===== データ取得 =====
all_data = []

for machine_name, url in machines:
    try:
        driver.get(url)
        time.sleep(5)

        cards = driver.find_elements(By.CSS_SELECTOR, "div")

        for card in cards:
            text = card.text

            if re.search(r"\d{4}", text) and "BONUS" in text:
                台番号 = re.search(r"\d{4}", text).group()

                def get(pattern):
                    m = re.search(pattern, text)
                    return m.group(1) if m else ""

                data = {
                    "日付": datetime.now().strftime("%Y-%m-%d"),
                    "機種名": machine_name,
                    "台番号": 台番号,
                    "BONUS": get(r"BONUS\s*(\d+)"),
                    "BIG": get(r"BIG\s*(\d+)"),
                    "REG": get(r"REG\s*(\d+)"),
                    "BIG確率": get(r"BIG確率\s*([\d/]+)"),
                    "REG確率": get(r"REG確率\s*([\d/]+)"),
                    "合成確率": get(r"合成確率\s*([\d/]+)"),
                    "累計ゲーム": get(r"累計ゲーム\s*(\d+)")
                }

                all_data.append(data)

    except:
        continue

driver.quit()

# ===== Excel保存 =====
df = pd.DataFrame(all_data)

try:
    old = pd.read_excel("data.xlsx")
    df = pd.concat([old, df])
except:
    pass

df.to_excel("data.xlsx", index=False)

# ===== 異常検知 =====
alerts = []

for d in all_data:
    try:
        if int(d["BONUS"]) > 15:
            alerts.append(f'{d["機種名"]} 台{d["台番号"]} BONUS多い')
    except:
        pass

# ===== LINE通知 =====
if alerts:
    import requests

    msg = "\n".join(alerts)

    requests.post(
        "https://notify-api.line.me/api/notify",
        headers={"Authorization": f"Bearer {LINE_NOTIFY_TOKEN}"},
        data={"message": msg}
    )
    from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pandas as pd
from datetime import datetime
import re
import time

BASE_URL = "https://www.dynam-data.jp/h/a725303/cgi-bin/nc-v03-001.php?cd_ps=2&bai=21.739#3;0"

options = webdriver.ChromeOptions()
options.add_argument("--headless=new")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")

driver = webdriver.Chrome(options=options)
wait = WebDriverWait(driver, 15)

# =========================
# ① 機種一覧取得（精度UP）
# =========================
driver.get(BASE_URL)

# 機種一覧が出るまで待つ
wait.until(EC.presence_of_element_located((By.XPATH, "//a")))

machine_elements = driver.find_elements(By.XPATH, "//a[contains(@href,'nc-v03-001.php')]")

machines = []
for el in machine_elements:
    name = el.text.strip()
    url = el.get_attribute("href")

    # フィルタ（重要）
    if name and "TOP" not in name and "一覧" not in name:
        machines.append((name, url))

print("対象機種数:", len(machines))

# =========================
# ② 各機種データ取得
# =========================
all_data = []

for machine_name, url in machines:
    try:
        driver.get(url)

        # 台データ表示待ち
        wait.until(EC.presence_of_element_located((By.XPATH, "//*[contains(text(),'BONUS')]")))

        # 台カード取得（BONUSを含むブロック）
        cards = driver.find_elements(By.XPATH, "//*[contains(text(),'BONUS')]/ancestor::div[1]")

        for card in cards:
            text = card.text

            # 台番号取得
            m_id = re.search(r"\b\d{4}\b", text)
            if not m_id:
                continue

            台番号 = m_id.group()

            def get(pattern):
                m = re.search(pattern, text)
                return m.group(1) if m else ""

            data = {
                "日付": datetime.now().strftime("%Y-%m-%d"),
                "機種名": machine_name,
                "台番号": 台番号,
                "BONUS": get(r"BONUS\s*(\d+)"),
                "BIG": get(r"BIG\s*(\d+)"),
                "REG": get(r"REG\s*(\d+)"),
                "BIG確率": get(r"BIG確率\s*([\d/]+)"),
                "REG確率": get(r"REG確率\s*([\d/]+)"),
                "合成確率": get(r"合成確率\s*([\d/]+)"),
                "累計ゲーム": get(r"累計ゲーム\s*(\d+)")
            }

            all_data.append(data)

    except Exception as e:
        print("取得失敗:", machine_name, e)
        continue

driver.quit()

# =========================
# ③ データ整形（精度UP）
# =========================
df = pd.DataFrame(all_data)

# 空行削除
df = df[df["台番号"] != ""]

# 重複削除（同日同台）
df = df.drop_duplicates(subset=["日付", "機種名", "台番号"])

# =========================
# ④ Excel保存
# =========================
try:
    old = pd.read_excel("data.xlsx")
    df = pd.concat([old, df])
except:
    pass

df.to_excel("data.xlsx", index=False)
wait.until(EC.presence_of_element_located(...))
//*[contains(text(),'BONUS')]
ancestor::div[1]
r"\b\d{4}\b"
drop_duplicates
import os
import re
import time
from datetime import datetime

import pandas as pd
import requests
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

BASE_URL = "https://www.dynam-data.jp/h/a725303/cgi-bin/nc-v03-001.php?cd_ps=2&bai=21.739#3;0"

LINE_NOTIFY_TOKEN = os.getenv("LINE_NOTIFY_TOKEN")  # GitHub Secrets

# =====================
# ブラウザ設定
# =====================
options = webdriver.ChromeOptions()
options.add_argument("--headless=new")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")

driver = webdriver.Chrome(options=options)
wait = WebDriverWait(driver, 15)

# =====================
# 機種一覧取得
# =====================
driver.get(BASE_URL)
wait.until(EC.presence_of_element_located((By.TAG_NAME, "a")))

machine_elements = driver.find_elements(By.XPATH, "//a[contains(@href,'nc-v03-001.php')]")

machines = []
for el in machine_elements:
    name = el.text.strip()
    url = el.get_attribute("href")

    if name and "TOP" not in name and "一覧" not in name:
        machines.append((name, url))

print("機種数:", len(machines))

# =====================
# データ取得
# =====================
all_data = []

for machine_name, url in machines:
    try:
        driver.get(url)

        wait.until(EC.presence_of_element_located((By.XPATH, "//*[contains(text(),'BONUS')]")))

        cards = driver.find_elements(By.XPATH, "//*[contains(text(),'BONUS')]/ancestor::div[1]")

        for card in cards:
            text = card.text

            m_id = re.search(r"\b\d{4}\b", text)
            if not m_id:
                continue

            台番号 = m_id.group()

            def get(pattern):
                m = re.search(pattern, text)
                return m.group(1) if m else ""

            data = {
                "日付": datetime.now().strftime("%Y-%m-%d"),
                "機種名": machine_name,
                "台番号": 台番号,
                "BONUS": get(r"BONUS\s*(\d+)"),
                "BIG": get(r"BIG\s*(\d+)"),
                "REG": get(r"REG\s*(\d+)"),
                "BIG確率": get(r"BIG確率\s*([\d/]+)"),
                "REG確率": get(r"REG確率\s*([\d/]+)"),
                "合成確率": get(r"合成確率\s*([\d/]+)"),
                "累計ゲーム": get(r"累計ゲーム\s*(\d+)")
            }

            all_data.append(data)

    except Exception as e:
        print("取得失敗:", machine_name, e)

driver.quit()

# =====================
# データ整理
# =====================
df = pd.DataFrame(all_data)
df = df[df["台番号"] != ""]
df = df.drop_duplicates(subset=["日付", "機種名", "台番号"])

# =====================
# 保存
# =====================
file_name = "data.xlsx"

if os.path.exists(file_name):
    old = pd.read_excel(file_name)
    df = pd.concat([old, df])

df.to_excel(file_name, index=False)

# =====================
# 異常検知 & LINE通知
# =====================
alerts = []

for _, row in df.iterrows():
    try:
        if int(row["BONUS"]) >= 15:
            alerts.append(f"{row['機種名']} 台{row['台番号']} BONUS多い")
    except:
        pass

if alerts and LINE_NOTIFY_TOKEN:
    msg = "\n".join(alerts)

    requests.post(
        "https://notify-api.line.me/api/notify",
        headers={"Authorization": f"Bearer {LINE_NOTIFY_TOKEN}"},
        data={"message": msg}
    )
    selenium
pandas
openpyxl
requests
name: auto-scraping

on:
  schedule:
    - cron: '0 23 * * *'  # 日本時間 8:00
  workflow_dispatch:

jobs:
  run:
    runs-on: ubuntu-latest

    steps:
      - name: チェックアウト
        uses: actions/checkout@v3

      - name: Pythonセットアップ
        uses: actions/setup-python@v4
        with:
          python-version: '3.10'

      - name: Chromeインストール
        run: |
          sudo apt-get update
          sudo apt-get install -y chromium-browser chromium-chromedriver

      - name: ライブラリインストール
        run: pip install -r requirements.txt

      - name: 実行
        run: python scraper.py

      - name: 成果物アップロード
        uses: actions/upload-artifact@v4
        with:
          name: result
          path: data.xlsx
          import os
import re
from datetime import datetime

import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

BASE_URL = "https://www.dynam-data.jp/h/a725303/cgi-bin/nc-v03-001.php?cd_ps=2&bai=21.739#3;0"

# ===== ブラウザ設定 =====
options = webdriver.ChromeOptions()
options.add_argument("--headless=new")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")

driver = webdriver.Chrome(options=options)
wait = WebDriverWait(driver, 15)

# ===== 機種一覧取得 =====
driver.get(BASE_URL)
wait.until(EC.presence_of_element_located((By.TAG_NAME, "a")))

machine_elements = driver.find_elements(By.XPATH, "//a[contains(@href,'nc-v03-001.php')]")

machines = []
for el in machine_elements:
    name = el.text.strip()
    url = el.get_attribute("href")

    if name and "TOP" not in name and "一覧" not in name:
        machines.append((name, url))

print("機種数:", len(machines))

# ===== データ取得 =====
all_data = []

for machine_name, url in machines:
    try:
        driver.get(url)

        wait.until(EC.presence_of_element_located((By.XPATH, "//*[contains(text(),'BONUS')]")))

        cards = driver.find_elements(By.XPATH, "//*[contains(text(),'BONUS')]/ancestor::div[1]")

        for card in cards:
            text = card.text

            m_id = re.search(r"\b\d{4}\b", text)
            if not m_id:
                continue

            台番号 = m_id.group()

            def get(pattern):
                m = re.search(pattern, text)
                return m.group(1) if m else ""

            data = {
                "日付": datetime.now().strftime("%Y-%m-%d"),
                "機種名": machine_name,
                "台番号": 台番号,
                "BONUS": get(r"BONUS\s*(\d+)"),
                "BIG": get(r"BIG\s*(\d+)"),
                "REG": get(r"REG\s*(\d+)"),
                "BIG確率": get(r"BIG確率\s*([\d/]+)"),
                "REG確率": get(r"REG確率\s*([\d/]+)"),
                "合成確率": get(r"合成確率\s*([\d/]+)"),
                "累計ゲーム": get(r"累計ゲーム\s*(\d+)")
            }

            all_data.append(data)

    except Exception as e:
        print("取得失敗:", machine_name, e)

driver.quit()

# ===== データ整理 =====
df = pd.DataFrame(all_data)
df = df[df["台番号"] != ""]
df = df.drop_duplicates(subset=["日付", "機種名", "台番号"])

# ===== 保存 =====
file_name = "data.xlsx"

if os.path.exists(file_name):
    old = pd.read_excel(file_name)
    df = pd.concat([old, df])

df.to_excel(file_name, index=False)

print("保存完了")
selenium
pandas
openpyxl
name: auto-scraping

on:
  schedule:
    - cron: '0 23 * * *'  # 日本時間 8:00
  workflow_dispatch:

jobs:
  run:
    runs-on: ubuntu-latest

    steps:
      - uses: actions/checkout@v3

      - uses: actions/setup-python@v4
        with:
          python-version: '3.10'

      - name: Chromeインストール
        run: |
          sudo apt-get update
          sudo apt-get install -y chromium-browser chromium-chromedriver

      - name: ライブラリインストール
        run: pip install -r requirements.txt

      - name: 実行
        run: python scraper.py

      - name: Excel保存
        uses: actions/upload-artifact@v4
        with:
          name: result
          path: data.xlsx
          from openpyxl import load_workbook
from openpyxl.styles import Alignment, PatternFill, Font
from openpyxl.utils import get_column_letter

file_name = "data.xlsx"

# 既存データ結合
if os.path.exists(file_name):
    old = pd.read_excel(file_name)
    df = pd.concat([old, df])

# 保存
df.to_excel(file_name, index=False)

# ===== Excel整形 =====
wb = load_workbook(file_name)
ws = wb.active

# フィルター追加
ws.auto_filter.ref = ws.dimensions

# ヘッダー固定
ws.freeze_panes = "A2"

# スタイル
header_fill = PatternFill(start_color="CCCCCC", end_color="CCCCCC", fill_type="solid")
highlight_fill = PatternFill(start_color="FF9999", end_color="FF9999", fill_type="solid")

for col in ws.columns:
    max_length = 0
    col_letter = get_column_letter(col[0].column)

    for cell in col:
        # ヘッダー装飾
        if cell.row == 1:
            cell.fill = header_fill
            cell.font = Font(bold=True)

        # 中央 or 右寄せ
        if cell.column in [4,5,6,10]:  # 数値列
            cell.alignment = Alignment(horizontal="right")
        else:
            cell.alignment = Alignment(horizontal="center")

        # BONUS多い台を色付け
        if cell.column == 4 and cell.row != 1:  # BONUS列
            try:
                if int(cell.value) >= 15:
                    for c in ws[cell.row]:
                        c.fill = highlight_fill
            except:
                pass

        if cell.value:
            max_length = max(max_length, len(str(cell.value)))

    ws.column_dimensions[col_letter].width = max_length + 2

wb.save(file_name)

print("整形完了")
df = df.sort_values(by=["日付", "機種名", "台番号"])
"最大出玉": get(r"最大出玉\s*(\d+)")
data = {
    "日付": datetime.now().strftime("%Y-%m-%d"),
    "機種名": machine_name,
    "台番号": 台番号,
    "BONUS": get(r"BONUS\s*(\d+)"),
    "BIG": get(r"BIG\s*(\d+)"),
    "REG": get(r"REG\s*(\d+)"),
    "BIG確率": get(r"BIG確率\s*([\d/]+)"),
    "REG確率": get(r"REG確率\s*([\d/]+)"),
    "合成確率": get(r"合成確率\s*([\d/]+)"),
    "累計ゲーム": get(r"累計ゲーム\s*(\d+)"),
    "最大出玉": get(r"最大出玉\s*(\d+)")
}
# 最大出玉5000以上で色付け
if cell.column == 11 and cell.row != 1:  # 最大出玉列
    try:
        if int(cell.value) >= 5000:
            for c in ws[cell.row]:
                c.fill = highlight_fill
    except:
        pass
       3000 → 黄色
5000 → 赤
8000 → 濃い赤
 df = df.sort_values(by="最大出玉", ascending=False)
 pip install -r requirements.txt
 python scraper.py
 