import asyncio, os, subprocess, base64
from playwright.async_api import async_playwright

W = os.path.abspath(".")
FM = f"file://{W}/node_modules/@fontsource"
FONTS = f"""
@font-face{{font-family:'CaronFix';src:url({FM}/eb-garamond/files/eb-garamond-latin-ext-500-normal.woff2);font-weight:500;font-style:normal;unicode-range:U+0106-0107,U+010C-010D,U+0110-0111,U+0160-0161,U+017D-017E}}
@font-face{{font-family:'CaronFix';src:url({FM}/eb-garamond/files/eb-garamond-latin-ext-500-italic.woff2);font-weight:500;font-style:italic;unicode-range:U+0106-0107,U+010C-010D,U+0110-0111,U+0160-0161,U+017D-017E}}
@font-face{{font-family:'Corm';src:url({FM}/cormorant-garamond/files/cormorant-garamond-latin-500-normal.woff2);font-weight:500}}
@font-face{{font-family:'Corm';src:url({FM}/cormorant-garamond/files/cormorant-garamond-latin-ext-500-normal.woff2);font-weight:500;unicode-range:U+0100-024F}}
@font-face{{font-family:'Corm';src:url({FM}/cormorant-garamond/files/cormorant-garamond-latin-500-italic.woff2);font-weight:500;font-style:italic}}
@font-face{{font-family:'Corm';src:url({FM}/cormorant-garamond/files/cormorant-garamond-latin-ext-500-italic.woff2);font-weight:500;font-style:italic;unicode-range:U+0100-024F}}
@font-face{{font-family:'Int';src:url({FM}/inter/files/inter-latin-500-normal.woff2);font-weight:500}}
@font-face{{font-family:'Int';src:url({FM}/inter/files/inter-latin-ext-500-normal.woff2);font-weight:500;unicode-range:U+0100-024F}}
@font-face{{font-family:'Int';src:url({FM}/inter/files/inter-latin-600-normal.woff2);font-weight:600}}
@font-face{{font-family:'Int';src:url({FM}/inter/files/inter-latin-ext-600-normal.woff2);font-weight:600;unicode-range:U+0100-024F}}
"""
SERIF = "'CaronFix','Corm',Georgia,serif"
SANS = "'Int',Arial,sans-serif"

def img(path):
    return "data:image/png;base64," + base64.b64encode(open(path, "rb").read()).decode()

