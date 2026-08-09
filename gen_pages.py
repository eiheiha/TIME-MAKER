# -*- coding: utf-8 -*-
"""生成阶段二：18 张独立、可交互、可复刻的手机页面 + 总览 hub。
源：preview-all-pages.html（统一设计系统 + 团团/图标精灵 + 各页 .phone 内容）。
输出：assets/design-system.css, assets/app.js, pages/NN-slug.html, pages/index.html
"""
import re, os

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC  = os.path.join(ROOT, "preview-all-pages.html")
OUT_PAGES = os.path.join(ROOT, "pages")
OUT_ASSETS = os.path.join(ROOT, "assets")
os.makedirs(OUT_PAGES, exist_ok=True)
os.makedirs(OUT_ASSETS, exist_ok=True)

text = open(SRC, encoding="utf-8").read()

# ---- 提取设计系统 CSS ----
m = re.search(r"<style>(.*?)</style>", text, re.S)
css = m.group(1)

# ---- 提取隐藏 SVG 精灵（团团 + 图标）----
m = re.search(r'(<svg width="0" height="0"[^>]*>.*?</svg>)', text, re.S)
sprite = m.group(1)

# ---- 提取 18 个 slot ----
slots = re.findall(r'<figure class="slot">(.*?)</figure>', text, re.S)
assert len(slots) == 18, f"slot 数量异常: {len(slots)}"

# 页面元信息
SLUG = {1:"launch",2:"stage",3:"goals",4:"preferences",5:"home",6:"overview",
        7:"project",8:"timeline",9:"ai-plan",10:"milestone",11:"quick-add",
        12:"insights",13:"daily-review",14:"weekly-review",15:"mine",
        16:"workbench",17:"theme",18:"settings"}
TAB_ON = {5:"home",6:"overview",12:"insights",15:"mine"}
GUIDE  = {1,2,3,4}
NEXT_GUIDE = {1:2,2:3,3:4,4:5}

def tabbar(tab_on):
    def on(k): return " on" if tab_on == k else ""
    return (f'<nav class="tabbar">'
        f'<div class="tab{on("home")}" data-href="./05-home.html"><svg viewBox="0 0 24 24"><use href="#ic-home"/></svg>今日<i class="dot"></i></div>'
        f'<div class="tab{on("overview")}" data-href="./06-overview.html"><svg viewBox="0 0 24 24"><use href="#ic-board"/></svg>总览</div>'
        f'<div class="tab-add" data-href="./11-quick-add.html" title="快速记录"><svg viewBox="0 0 24 24"><use href="#ic-plus"/></svg></div>'
        f'<div class="tab{on("insights")}" data-href="./12-insights.html"><svg viewBox="0 0 24 24"><use href="#ic-chart"/></svg>洞察<i class="dot"></i></div>'
        f'<div class="tab{on("mine")}" data-href="./15-mine.html"><svg viewBox="0 0 24 24"><use href="#ic-me"/></svg>我的</div>'
        f'</nav>')

def add_attr(html, cls, attr, val, count=0):
    pat = re.compile(r'(<div class="[^"]*\b' + cls + r'\b[^"]*")>', re.S)
    repl = r'\1 ' + attr + '="' + val + '"'
    return pat.sub(repl, html, count=count) if count else pat.sub(repl, html)

pages_meta = []  # (num, slug, title, subtitle, href)

for i, chunk in enumerate(slots, start=1):
    fc = re.search(r'<figcaption class="cap"><b>(.*?)</b><span>(.*?)</span>', chunk, re.S)
    title, subtitle = (fc.group(1).strip(), fc.group(2).strip()) if fc else (f"页面{i}", "")
    ph = re.search(r'<div class="phone"[^>]*>(.*?)</div>\s*<figcaption[^>]*>', chunk, re.S)
    inner = ph.group(1)

    # 1) 返回按钮 → 首页
    inner = add_attr(inner, "ibtn", "data-href", "./05-home.html")
    # 2) 快速添加弹层：点击遮罩关闭
    if "sheetmask" in inner:
        inner = inner.replace('<div class="sheetmask"', '<div class="sheetmask" data-close-sheet', 1)
    # 3) 底部导航
    if i in GUIDE:
        # 引导页：主按钮进入下一页
        nxt = NEXT_GUIDE.get(i, 5)
        inner = add_attr(inner, "btn", "data-href", f"./{nxt:02d}-{SLUG[nxt]}.html", count=1)
    else:
        if '<nav class="tabbar"' in inner:
            inner = re.sub(r'<nav class="tabbar".*?</nav>', tabbar(TAB_ON.get(i)), inner, flags=re.S)
        else:
            inner = inner.rstrip() + "\n" + tabbar(TAB_ON.get(i))

    pages_meta.append((i, SLUG[i], title, subtitle, f"./{i:02d}-{SLUG[i]}.html"))

    html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no">
<title>时间创作家 · {title}</title>
<link rel="stylesheet" href="../assets/design-system.css">
</head>
<body>
{sprite}
<div class="phone">
{inner}
</div>
<script src="../assets/app.js"></script>
</body>
</html>
"""
    with open(os.path.join(OUT_PAGES, f"{i:02d}-{SLUG[i]}.html"), "w", encoding="utf-8") as f:
        f.write(html)
    print("written", f"{i:02d}-{SLUG[i]}.html", "-", title)

# ---- 共享交互脚本 ----
app_js = r"""// 时间创作家 · 独立页面共享交互
(function(){
  // 通用跳转（底部导航 / 引导主按钮 / 返回）
  document.querySelectorAll('[data-href]').forEach(function(el){
    el.addEventListener('click', function(e){
      e.preventDefault();
      var h = el.getAttribute('data-href');
      if(h && h !== '#') location.href = h;
    });
  });
  // 开关
  document.querySelectorAll('.tog').forEach(function(t){
    t.addEventListener('click', function(){ t.classList.toggle('on'); });
  });
  // 复选框
  document.querySelectorAll('.cbx').forEach(function(c){
    c.addEventListener('click', function(){ c.classList.toggle('on'); });
  });
  // 单选
  document.querySelectorAll('.rad').forEach(function(r){
    r.addEventListener('click', function(){
      var p = r.parentElement;
      p.querySelectorAll('.rad').forEach(function(x){ x.classList.remove('on'); });
      r.classList.add('on');
    });
  });
  // 分段控件
  document.querySelectorAll('.seg').forEach(function(s){
    s.querySelectorAll(':scope > div').forEach(function(d){
      d.addEventListener('click', function(){
        s.querySelectorAll(':scope > div').forEach(function(x){ x.classList.remove('on'); });
        d.classList.add('on');
      });
    });
  });
  // 底部弹层：关闭（遮罩 / 取消）
  document.querySelectorAll('[data-close-sheet]').forEach(function(el){
    el.addEventListener('click', function(e){
      e.preventDefault();
      var phone = el.closest('.phone'); if(!phone) return;
      var sm = phone.querySelector('.sheetmask'), sh = phone.querySelector('.sheet');
      if(sm) sm.classList.add('hidden'); if(sh) sh.classList.add('hidden');
    });
  });
  // 底部弹层：打开（带 data-open-sheet 的入口）
  document.querySelectorAll('[data-open-sheet]').forEach(function(el){
    el.addEventListener('click', function(e){
      e.preventDefault();
      var phone = el.closest('.phone'); if(!phone) return;
      var sm = phone.querySelector('.sheetmask'), sh = phone.querySelector('.sheet');
      if(sm) sm.classList.remove('hidden'); if(sh) sh.classList.remove('hidden');
    });
  });
})();
"""
with open(os.path.join(OUT_ASSETS, "app.js"), "w", encoding="utf-8") as f:
    f.write(app_js)

# ---- 外壳 CSS（追加到设计系统后）----
shell = """
/* ===== 阶段二 · 独立页面外壳 ===== */
body{display:block;text-align:center;padding:48px 16px;min-height:100vh;
  background:radial-gradient(130% 120% at 50% -10%, #FFF8F1 0%, #F4E8DD 55%, #EBDBCB 100%);}
.phone{margin:0 auto;text-align:left}
.phone .screen{overflow-y:auto!important;overflow-x:hidden!important;-webkit-overflow-scrolling:touch}
a{color:inherit;text-decoration:none}
.tog,.cbx,.rad,.seg>div,.tab,.ibtn,.btn,.chip,.tab-add{cursor:pointer;transition:transform .15s,background .15s,box-shadow .15s}
.tog:active{transform:scale(.94)} .btn:active{transform:translateY(1px)} .tab:active{opacity:.65}
.tab .dot{display:none} .tab.on .dot{display:block}
.sheetmask.hidden,.sheet.hidden{display:none!important}
.tabbar{user-select:none}
"""
with open(os.path.join(OUT_ASSETS, "design-system.css"), "w", encoding="utf-8") as f:
    f.write(css + shell)

# ---- 总览 hub ----
cards = ""
for num, slug, title, subtitle, href in pages_meta:
    cards += f'''<a class="pc" href="{href}">
      <span class="pn">{num:02d}</span>
      <span class="pt">{title}</span>
      <span class="ps">{subtitle}</span>
      <span class="arrow"><svg viewBox="0 0 24 24" style="width:16px;height:16px;stroke:#B7A797;fill:none;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round"><use href="#ic-right"/></svg></span>
    </a>\n'''
hub = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>时间创作家 · 全部页面总览（18 页）</title>
<link rel="stylesheet" href="../assets/design-system.css">
<style>
  .hub{max-width:1080px;margin:0 auto;padding:54px 26px 80px;text-align:left}
  .hub-h{display:flex;align-items:center;gap:16px;margin-bottom:8px}
  .hub-h svg{width:54px;height:54px;flex:none}
  .hub-h h1{font-size:26px;letter-spacing:.04em}
  .hub-h p{font-size:13px;color:#8A7767;margin-top:4px}
  .hub-sub{color:#8A7767;font-size:13px;margin:18px 0 22px}
  .grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:14px}
  .pc{position:relative;display:block;background:#fff;border:1px solid #F1E6DB;border-radius:18px;
    padding:16px 18px;box-shadow:0 2px 9px rgba(155,115,85,.05);transition:.18s;text-decoration:none;color:#4A3B32}
  .pc:hover{transform:translateY(-3px);box-shadow:0 10px 22px rgba(155,115,85,.12);border-color:#F6E0D0}
  .pc .pn{display:inline-block;font-size:12px;font-weight:700;color:#BE6238;background:#FCEFE6;
    border-radius:8px;padding:2px 8px;letter-spacing:.04em}
  .pc .pt{display:block;font-size:15px;font-weight:600;margin-top:9px}
  .pc .ps{display:block;font-size:12px;color:#B7A797;margin-top:4px;line-height:1.5}
  .pc .arrow{position:absolute;top:18px;right:16px}
</style>
</head>
<body>
__SPRITE__
<div class="hub">
  <div class="hub-h">
    <svg viewBox="0 0 64 64"><use href="#logo-mark"/></svg>
    <div><h1>时间创作家 · 页面总览</h1><p>TIME MAKER — 18 个高保真手机页面（阶段二）</p></div>
  </div>
  <div class="hub-sub">点击任意卡片打开独立页面。底部导航、开关、引导流程、快速记录弹层均已接入真实交互逻辑。</div>
  <div class="grid">
__CARDS__  </div>
</div>
</body>
</html>
"""
hub = hub.replace("__SPRITE__", sprite).replace("__CARDS__", cards)
with open(os.path.join(OUT_PAGES, "index.html"), "w", encoding="utf-8") as f:
    f.write(hub)
print("written pages/index.html")
print("DONE")
