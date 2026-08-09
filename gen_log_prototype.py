# -*- coding: utf-8 -*-
"""生成 时间创作家·时间日志+自定义扩展层 单文件可交互原型。
复用规划版 app 的 design-system.css 与内联 SVG 精灵，保证品牌一致。"""
import re, os

ROOT = os.path.dirname(os.path.abspath(__file__))
CSS = open(os.path.join(ROOT, "assets/design-system.css"), encoding="utf-8").read()
HP = open(os.path.join(ROOT, "pages/05-home.html"), encoding="utf-8").read()
SPRITE = re.search(r'(<svg width="0" height="0".*?</svg>)', HP, re.S).group(1)
# 原型用到但规划版精灵里没有的下箭头图标，补一个
SPRITE = SPRITE.replace('</defs>', '<symbol id="ic-down" viewBox="0 0 24 24"><path d="M5 9.5l7 7 7-7"/></symbol></defs>')

OUT_DIR = os.path.join(ROOT, "log-prototype")
os.makedirs(OUT_DIR, exist_ok=True)

# ---------- 原型附加 CSS ----------
PROTOCSS = """
.screen{overflow:hidden}
.page{position:absolute;inset:0;overflow-y:auto;-webkit-overflow-scrolling:touch;overflow-x:hidden;
  display:none;z-index:1;background:var(--cream)}
.page.active{display:block}
.phone.no-tab .tabbar{display:none}
.rec{position:relative;cursor:pointer}
.cmark{position:absolute;right:2px;bottom:9px;width:20px;height:20px;border-radius:7px;
  background:var(--sageS);border:1px solid #CFE0D3;display:flex;align-items:center;justify-content:center}
.cmark svg{width:12px;height:12px;stroke:#5C7D67;fill:none;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.pulse{width:9px;height:9px;border-radius:50%;background:var(--peach);box-shadow:0 0 0 0 rgba(228,136,95,.5);
  animation:pulse 1.4s infinite}
@keyframes pulse{0%{box-shadow:0 0 0 0 rgba(228,136,95,.45)}70%{box-shadow:0 0 0 9px rgba(228,136,95,0)}100%{box-shadow:0 0 0 0 rgba(228,136,95,0)}}
.coll-body{display:none;margin-top:10px}
.coll.open .coll-body{display:block}
.coll.open .chev{transform:rotate(180deg)}
.chev{transition:transform .2s}
.seg>div{cursor:pointer}
.tog,.cbx,.rad,.chip,.ibtn,.btn{cursor:pointer}
.skel{background:linear-gradient(90deg,#F2E7DC 25%,#FAF1E8 37%,#F2E7DC 63%);background-size:400% 100%;
  animation:skel 1.3s infinite;border-radius:10px}
@keyframes skel{0%{background-position:100% 0}100%{background-position:0 0}}
#toast{position:absolute;left:50%;bottom:84px;transform:translateX(-50%) translateY(12px);
  background:rgba(74,59,50,.92);color:#fff;font-size:13px;padding:10px 16px;border-radius:13px;
  opacity:0;pointer-events:none;transition:.25s;z-index:20;white-space:nowrap}
#toast.show{opacity:1;transform:translateX(-50%) translateY(0)}
textarea,input{font-family:inherit;width:100%;border:1px solid var(--line);border-radius:13px;
  padding:11px 12px;font-size:13.5px;color:var(--ink);background:#fff;resize:none;outline:none}
textarea:focus,input:focus{border-color:var(--peachL)}
.ta{height:74px}
.ta.lg{height:150px}
.emochip{cursor:pointer}
.sht{display:flex;align-items:center;gap:8px;padding:9px 10px;border-radius:13px;background:var(--sageS);
  border:1px solid #DCE9DF;cursor:pointer;font-size:12.5px;color:#5C7D67}
.donut{transform:rotate(-90deg)}
#dirFab{position:absolute;right:12px;bottom:80px;height:34px;padding:0 12px;border-radius:99px;
  background:var(--peach);color:#fff;font-size:12.5px;font-weight:600;display:flex;align-items:center;gap:5px;
  z-index:6;box-shadow:0 6px 16px rgba(228,136,95,.34);cursor:pointer}
#dirFab svg{width:15px;height:15px;stroke:#fff;fill:none;stroke-width:2;stroke-linecap:round}
.dirtip{font-size:11.5px;color:var(--ink3);margin:2px 2px 6px}
.li .t11.mut3{font-variant-numeric:tabular-nums}
"""

# ---------- 基础组件 ----------
def sb():
    return ('<div class="sb"><span>9:41</span><span class="r">'
            '<svg class="i18" style="stroke:var(--ink2);fill:none;stroke-width:1.7" viewBox="0 0 24 24"><use href="#ic-wifi"/></svg>'
            '<svg class="i18" style="stroke:var(--ink2);fill:none;stroke-width:1.7" viewBox="0 0 24 24"><use href="#ic-batt"/></svg>'
            '</span></div>')

def nav(title, sub="", back=None, right=""):
    b = '<div class="ibtn" onclick="go(\'%s\')" style="margin-right:2px"><svg class="i20" style="stroke:var(--ink2);fill:none;stroke-width:1.8" viewBox="0 0 24 24"><use href="#ic-back"/></svg></div>' % back if back else ""
    r = '<div class="rt">%s</div>' % right if right else ""
    s = '<div class="sub">%s</div>' % sub if sub else ""
    return '<div class="nav">%s<div><div class="t">%s</div>%s</div>%s</div>' % (b, title, s, r)

def tabbar(active):
    tabs = [("ic-home", "计时", "p2"), ("ic-board", "时间轴", "p7"),
            ("+", "", "p3"), ("ic-chart", "统计", "p9"), ("ic-me", "我的", "p12")]
    out = ""
    for t in tabs:
        if t[0] == "+":
            out += '<div class="tab-add" onclick="openSheet(\'p3\')"><svg style="stroke:#fff;fill:none;stroke-width:2.1" viewBox="0 0 24 24"><use href="#ic-plus"/></svg></div>'
        else:
            ic, name, go = t
            on = " on" if go == active else ""
            out += ('<div class="tab%s" data-go="%s" onclick="go(\'%s\')">'
                    '<svg style="stroke:currentColor;fill:none;stroke-width:1.6" viewBox="0 0 24 24"><use href="#%s"/></svg>'
                    '<span>%s</span><span class="dot"></span></div>' % (on, go, go, ic, name))
    return '<div class="tabbar" id="tabbar">%s</div>' % out

def marker():
    return '<span class="cmark" title="含自定义补充"><svg viewBox="0 0 24 24"><use href="#ic-sparkle"/></svg></span>'

def rec(t, title, meta, custom, dur, target="p4"):
    m = marker() if custom else ""
    return ('<div class="li rec" onclick="go(\'%s\')">'
            '<div class="ico tint-s"><svg class="i18" style="stroke:#5C7D67;fill:none;stroke-width:1.7" viewBox="0 0 24 24"><use href="#ic-book"/></svg></div>'
            '<div style="flex:1;min-width:0"><div class="row between"><b class="t13">%s</b>'
            '<span class="t11 mut3 num">%s</span></div>'
            '<div class="t11 mut" style="margin-top:3px">%s</div></div>%s</div>' % (target, title, dur, meta, m))

def page(pid, tab, inner):
    return '<div class="page" id="page-%s" data-tab="%s">%s</div>' % (pid, tab, inner)

# ================= 各页面 =================
def p1():
    return page("p1", "",
        '<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;padding:0 30px;text-align:center">'
        '<svg viewBox="0 0 64 64" style="width:74px;height:74px"><use href="#logo-mark"/></svg>'
        '<svg viewBox="0 0 200 214" style="width:140px;height:150px"><use href="#tt-hello"/></svg>'
        '<div><div class="t24 b7" style="letter-spacing:.06em">时间创作家</div>'
        '<div class="t12 mut" style="margin-top:5px;letter-spacing:.22em">TIME MAKER</div></div>'
        '<div class="t12 mut3" style="line-height:1.7">记录时间，也记录时间里的你</div>'
        '<div class="btn" style="width:200px;margin-top:10px" onclick="go(\'p2\')">进入</div>'
        '<div class="t11 mut3" style="margin-top:6px">右下角「目录」可一键跳到任意页面查看</div>'
        '</div>')

def p2():
    inner = sb() + nav("今日", "8月8日 周六 · 林小满", None,
        '<div class="ibtn" onclick="toast(\'已是今日\')"><svg class="i20" style="stroke:var(--ink2);fill:none;stroke-width:1.8" viewBox="0 0 24 24"><use href="#ic-bell"/></svg></div>')
    inner += '<div class="pad" style="padding-top:6px">'
    # 进行中卡
    inner += ('<div class="c tint-p">'
              '<div class="row between"><div class="row" style="gap:8px"><span class="pulse"></span>'
              '<div><div class="t14 b6">记录中 00:12:34</div>'
              '<div class="t11 mut" style="margin-top:2px">阅读《认知觉醒》· 学习 · 上午</div></div></div>'
              '<div class="row" style="gap:8px"><div class="chip" onclick="toast(\'已暂停\')">暂停</div>'
              '<div class="chip p" onclick="openSheet(\'p5\')">结束</div></div></div></div>')
    # 快速开始
    inner += ('<div class="btn" style="margin-top:11px" onclick="openSheet(\'p3\')">'
              '<svg class="i18" style="stroke:#fff;fill:none;stroke-width:2.1" viewBox="0 0 24 24"><use href="#ic-plus"/></svg>开始记录</div>')
    inner += ('<div class="row" style="gap:8px;margin-top:10px;flex-wrap:wrap">'
              '<div class="chip" onclick="openSheet(\'p3\')">↻ 继续上次：阅读</div>'
              '<div class="chip" onclick="openSheet(\'p3\')">开会</div>'
              '<div class="chip" onclick="openSheet(\'p3\')">运动</div></div>')
    # 今日时间块
    inner += ('<div class="sec"><h3>今日时间块</h3><span>已记录 4h20m</span></div>'
              '<div class="c sm"><div style="position:relative;height:34px">'
              '<div style="position:absolute;inset:0;display:flex;gap:2px">'
              + ''.join('<div style="flex:1;background:%s;border-radius:4px"></div>' %
                        ('#F3E6CF' if i in (2,3,5,6,9,10,13,14) else '#F6EEE5')
                        for i in range(16)) +
              '</div></div>'
              '<div class="row between t10 mut3" style="margin-top:6px"><span>0</span><span>6</span><span>12</span><span>18</span><span>24</span></div></div>')
    # 记录列表
    inner += '<div class="sec"><h3>今日记录</h3><span>4 条</span></div><div class="c sm list">'
    inner += rec("09:00–10:30", "阅读《认知觉醒》", "学习 · 上午", True, "1h30m")
    inner += rec("11:00–12:00", "写作周报", "工作 · 专注", False, "1h00m")
    inner += rec("14:00–15:20", "跑步 + 拉伸", "健康 · 运动", False, "1h20m")
    inner += rec("21:00–22:30", "阅读《思考快与慢》", "学习 · 晚间", True, "1h30m")
    inner += '</div></div>'
    return page("p2", "p2", inner)
def p7():
    inner = sb() + nav("时间轴", "8月8日 周六", None, "")
    inner += '<div class="pad" style="padding-top:8px"><div class="seg" style="margin:4px 0 12px">'
    inner += '<div class="on">时间轴</div><div onclick="toast(\'切换到日历视图\')">日历</div></div>'
    inner += '<div class="c sm list">'
    inner += rec("09:00–10:30", "阅读《认知觉醒》", "学习 · 上午", True, "1h30m")
    inner += rec("11:00–12:00", "写作周报", "工作", False, "1h00m")
    inner += rec("14:00–15:20", "跑步 + 拉伸", "健康", False, "1h20m")
    inner += rec("16:00–17:30", "项目会议", "工作", False, "1h30m")
    inner += rec("19:30–20:30", "做饭", "生活", False, "1h00m")
    inner += rec("21:00–22:30", "阅读《思考快与慢》", "学习 · 晚间", True, "1h30m")
    inner += '</div></div>'
    return page("p7", "p7", inner)
def p4():
    inner = sb() + nav("记录详情", "阅读《认知觉醒》", "p2",
        '<div class="ibtn" onclick="toast(\'更多\')"><svg class="i20" style="stroke:var(--ink2);fill:none;stroke-width:1.8" viewBox="0 0 24 24"><use href="#ic-more"/></svg></div>')
    inner += '<div class="pad" style="padding-top:6px">'
    # 原生区
    inner += ('<div class="c"><div class="t13 b6" style="margin-bottom:8px">原生记录</div>'
              '<div class="row between" style="padding:8px 0;border-bottom:1px solid var(--line)"><span class="t12 mut">时间</span><span class="t13 num">09:00 – 10:30</span></div>'
              '<div class="row between" style="padding:8px 0;border-bottom:1px solid var(--line)"><span class="t12 mut">时长</span><span class="t13 num">1h30m</span></div>'
              '<div class="row between" style="padding:8px 0;border-bottom:1px solid var(--line)"><span class="t12 mut">项目</span><span class="chip l">阅读</span></div>'
              '<div class="row between" style="padding:8px 0;border-bottom:1px solid var(--line)"><span class="t12 mut">标签</span><span class="row" style="gap:5px"><span class="chip">学习</span><span class="chip">上午</span></span></div>'
              '<div class="row between" style="padding:8px 0"><span class="t12 mut">原生备注</span><span class="t12 mut3" style="max-width:200px;text-align:right">读到第 5 章</span></div>'
              '</div>')
    # 自定义补充（分支A，默认收起，含内容）
    inner += ('<div class="c tint-s coll open" style="margin-top:11px" id="collA">'
              '<div class="row between" onclick="toggleColl(\'collA\')" style="cursor:pointer">'
              '<div class="row" style="gap:7px"><svg class="i18 chev" style="stroke:#5C7D67;fill:none;stroke-width:1.8" viewBox="0 0 24 24"><use href="#ic-down"/></svg>'
              '<span class="t13 b6">自定义补充</span><span class="chip s" style="margin-left:2px">已填 4 项</span></div>'
              + marker() +
              '</div>'
              '<div class="coll-body">'
              '<div class="t12 mut" style="margin:4px 0 5px">产出结果</div>'
              '<textarea class="ta" disabled>梳理出「注意力管理」三要点，写了 800 字笔记。</textarea>'
              '<div class="t12 mut" style="margin:10px 0 5px">遇到的问题</div>'
              '<textarea class="ta" disabled>中间被手机通知打断两次，专注度下降。</textarea>'
              '<div class="t12 mut" style="margin:10px 0 5px">情绪状态</div>'
              '<div class="row" style="gap:6px;flex-wrap:wrap">'
              '<span class="chip r on">专注</span><span class="chip">平静</span><span class="chip">愉悦</span><span class="chip">疲惫</span><span class="chip">焦虑</span><span class="chip">充实</span></div>'
              '<div class="t12 mut" style="margin:10px 0 5px">下一步行动</div>'
              '<textarea class="ta" disabled>明天继续第 6 章，先关通知再开始。</textarea>'
              '<div class="row" style="gap:9px;margin-top:12px">'
              '<div class="btn sm" style="flex:1" onclick="toast(\'已保存补充\')">保存补充</div>'
              '<div class="btn sm soft" style="flex:1" onclick="go(\'p6\')">写长复盘 →</div></div>'
              '</div></div>')
    inner += ('<div class="c sm" style="margin-top:11px" onclick="go(\'p6\')">'
              '<div class="row between"><div class="row" style="gap:8px"><svg class="i18" style="stroke:#5C7D67;fill:none;stroke-width:1.7" viewBox="0 0 24 24"><use href="#ic-txt"/></svg>'
              '<span class="t13">已有长复盘笔记</span></div>'
              '<svg class="i18" style="stroke:var(--ink3);fill:none;stroke-width:1.8" viewBox="0 0 24 24"><use href="#ic-right"/></svg></div></div>')
    inner += '</div>'
    return page("p4", "p2", inner)
def p6():
    inner = sb() + nav("长复盘", "", "p4",
        '<div class="ibtn" onclick="toast(\'已自动保存草稿\')"><svg class="i20" style="stroke:var(--ink2);fill:none;stroke-width:1.8" viewBox="0 0 24 24"><use href="#ic-check"/></svg></div>')
    inner += '<div class="pad" style="padding-top:6px">'
    inner += ('<div class="c sm tint-s" style="cursor:pointer" onclick="go(\'p4\')">'
              '<div class="row between"><div class="row" style="gap:8px"><svg class="i18" style="stroke:#5C7D67;fill:none;stroke-width:1.7" viewBox="0 0 24 24"><use href="#ic-pin"/></svg>'
              '<div><div class="t12 b6">关联：今日 09:00–10:30</div><div class="t11 mut" style="margin-top:2px">阅读《认知觉醒》· 学习</div></div></div>'
              '<span class="chip s">点击查看</span></div></div>')
    inner += '<div class="t12 mut" style="margin:12px 3px 6px">复盘笔记</div>'
    inner += '<textarea class="ta lg" placeholder="写下你的复盘笔记…（分支B：大段、自由、双向绑定）"></textarea>'
    inner += '<div class="t12 mut" style="margin:10px 3px 6px">快捷带入</div>'
    inner += '<div class="row" style="gap:7px;flex-wrap:wrap">'
    inner += '<div class="sht" onclick="toast(\'已带入：产出结果\')">＋ 带入产出</div>'
    inner += '<div class="sht" onclick="toast(\'已带入：遇到的问题\')">＋ 带入问题</div>'
    inner += '<div class="sht" onclick="toast(\'已带入：情绪\')">＋ 带入情绪</div>'
    inner += '<div class="sht" onclick="toast(\'已带入：下一步\')">＋ 带入下一步</div></div>'
    inner += ('<div class="row" style="gap:9px;margin-top:16px">'
              '<div class="btn sm ghost" style="flex:1" onclick="toast(\'已保存复盘\')">保存复盘</div>'
              '<div class="btn sm" style="flex:1.3" onclick="go(\'p4\')">保存并回到记录</div></div>')
    inner += '</div>'
    return page("p6", "p2", inner)
def p8():
    inner = sb() + nav("项目 / 标签", "", "p12", "")
    inner += '<div class="pad" style="padding-top:6px">'
    inner += '<div class="sec"><h3>项目</h3><span id="projCount">6 个</span></div><div id="projList" class="c sm list" style="padding:4px 2px"></div>'
    inner += '<div class="row" style="gap:9px;margin-top:12px">'
    inner += '<input id="newProj" placeholder="新增项目名（如：副业 / 陪娃）" style="flex:1">'
    inner += '<div class="btn sm ghost" style="flex:none" onclick="addProject()">添加</div></div>'
    inner += '<div class="sec" style="margin-top:16px"><h3>标签</h3><span>原生字段</span></div><div class="c sm" style="display:flex;gap:7px;flex-wrap:wrap;padding:12px">'
    for t in ["学习","上午","专注","晚间","健康","运动","工作","生活","会议","灵感","阅读","写作"]:
        inner += '<span class="chip">#%s</span>' % t
    inner += '</div>'
    inner += '<div class="t11 mut3" style="margin-top:6px">标签为原生时间日志字段，保持只读、不重复录入；项目由你自定义。</div>'
    inner += '</div>'
    return page("p8", "p12", inner)
def p9():
    inner = sb() + nav("数据统计", "本周", None, "")
    inner += '<div class="pad" style="padding-top:8px"><div class="seg" style="margin:4px 0 12px">'
    inner += '<div class="on" onclick="toast(\'显示全部记录\')">全部</div>'
    inner += '<div onclick="go(\'p10\')">仅含自定义补充</div></div>'
    # 时长分布柱状
    inner += '<div class="c sm"><div class="t13 b6" style="margin-bottom:8px">每日时长（小时）</div>'
    inner += '<div style="display:flex;align-items:flex-end;gap:9px;height:96px">'
    for h in [3.2,4.5,2.8,5.1,4.0,4.3,3.6]:
        inner += '<div style="flex:1;display:flex;flex-direction:column;align-items:center;gap:4px"><span class="t10 mut3">%s</span><div style="width:100%%;background:var(--peach);border-radius:6px 6px 3px 3px;height:%spx"></div></div>' % (h, int(h*17))
    inner += '</div><div class="row between t10 mut3" style="margin-top:4px"><span>一</span><span>日</span></div></div>'
    # 项目占比 环形
    inner += '<div class="c sm" style="margin-top:11px;display:flex;align-items:center;gap:14px">'
    inner += ('<svg width="86" height="86" viewBox="0 0 36 36"><circle cx="18" cy="18" r="15.5" fill="none" stroke="#F0E6DB" stroke-width="7"/>'
              '<circle class="donut" cx="18" cy="18" r="15.5" fill="none" stroke="var(--lilac)" stroke-width="7" stroke-dasharray="34 63" stroke-linecap="round"/>'
              '<circle class="donut" cx="18" cy="18" r="15.5" fill="none" stroke="var(--peach)" stroke-width="7" stroke-dasharray="22 63" stroke-dashoffset="-34" stroke-linecap="round"/>'
              '<circle class="donut" cx="18" cy="18" r="15.5" fill="none" stroke="var(--sage)" stroke-width="7" stroke-dasharray="14 63" stroke-dashoffset="-56" stroke-linecap="round"/></svg>')
    inner += '<div style="flex:1"><div class="t13 b6" style="margin-bottom:6px">项目占比</div>'
    inner += '<div class="t12" style="line-height:1.9">阅读 38%<br>工作 24%<br>健康 16%<br>其他 22%</div></div></div>'
    # 入口
    inner += ('<div class="c sm tint-s" style="margin-top:11px;cursor:pointer" onclick="go(\'p10\')">'
              '<div class="row between"><div class="row" style="gap:8px"><svg class="i18" style="stroke:#5C7D67;fill:none;stroke-width:1.7" viewBox="0 0 24 24"><use href="#ic-sparkle"/></svg>'
              '<span class="t13">查看自定义记录</span></div>'
              '<svg class="i18" style="stroke:var(--ink3);fill:none;stroke-width:1.8" viewBox="0 0 24 24"><use href="#ic-right"/></svg></div>'
              '<div class="t11 mut" style="margin-top:4px">共 2 条带补充 / 本周</div></div>')
    inner += '</div>'
    return page("p9", "p9", inner)
def p10():
    inner = sb() + nav("带自定义补充的记录", "", "p9", "")
    inner += '<div class="pad" style="padding-top:6px"><div class="c sm list">'
    inner += ('<div class="li rec" onclick="go(\'p4\')"><div class="ico tint-s"><svg class="i18" style="stroke:#5C7D67;fill:none;stroke-width:1.7" viewBox="0 0 24 24"><use href="#ic-book"/></svg></div>'
              '<div style="flex:1"><div class="row between"><b class="t13">阅读《认知觉醒》</b><span class="chip r on" style="height:20px">专注</span></div>'
              '<div class="t11 mut" style="margin-top:3px">09:00–10:30 · 产出：注意力管理三要点…</div></div></div>')
    inner += ('<div class="li rec" onclick="go(\'p4\')"><div class="ico tint-s"><svg class="i18" style="stroke:#5C7D67;fill:none;stroke-width:1.7" viewBox="0 0 24 24"><use href="#ic-book"/></svg></div>'
              '<div style="flex:1"><div class="row between"><b class="t13">阅读《思考快与慢》</b><span class="chip r on" style="height:20px">充实</span></div>'
              '<div class="t11 mut" style="margin-top:3px">21:00–22:30 · 已写长复盘 620 字</div></div></div>')
    inner += '</div>'
    inner += '<div class="t11 mut3" style="text-align:center;margin-top:12px">仅汇总带自定义附加内容的记录</div></div>'
    return page("p10", "p9", inner)
def p11():
    inner = sb() + nav("导出", "", "p12", "")
    inner += '<div class="pad" style="padding-top:6px">'
    inner += '<div class="sec"><h3>导出模式</h3></div>'
    inner += ('<div class="c sm" style="display:flex;flex-direction:column;gap:11px">'
              '<div class="row" onclick="setRad(\'exp\',this)"><span class="rad on"></span><div style="flex:1"><div class="t13 b6">仅时间日志数据</div><div class="t11 mut">CSV/JSON，不含自定义内容</div></div></div>'
              '<div class="row" onclick="setRad(\'exp\',this)"><span class="rad"></span><div style="flex:1"><div class="t13 b6">原生数据 + 全部自定义补充</div><div class="t11 mut">自定义内容单独成列/成段</div></div></div></div>')
    inner += '<div class="sec"><h3>格式</h3></div><div class="row" style="gap:8px;flex-wrap:wrap">'
    inner += '<span class="chip on" onclick="chipToggle(this)">CSV</span><span class="chip" onclick="chipToggle(this)">JSON</span><span class="chip" onclick="chipToggle(this)">Markdown</span></div>'
    inner += ('<div class="c sm tint-p" style="margin-top:14px"><div class="row" style="gap:8px">'
              '<svg class="i18" style="stroke:#BE6238;fill:none;stroke-width:1.7" viewBox="0 0 24 24"><use href="#ic-shield"/></svg>'
              '<span class="t12">自定义内容将单独成列 / 成段，不与原生字段混淆</span></div></div>')
    inner += '<div class="btn" style="margin-top:16px" onclick="toast(\'已导出 time-maker-2026-08-08.csv\')">导出</div>'
    inner += '</div>'
    return page("p11", "p12", inner)
def p12():
    inner = sb() + nav("设置", "", "p2", "")
    inner += '<div class="pad" style="padding-top:6px">'
    inner += '<div class="sec"><h3>扩展层</h3></div><div class="c sm" style="display:flex;flex-direction:column;gap:13px">'
    inner += '<div class="row between"><div><div class="t13 b6">结束后询问添加补充</div><div class="t11 mut">结束计时弹出轻量提示</div></div><span class="tog on" onclick="toggleTog(this)"><i></i></span></div>'
    inner += '<div class="row between"><div><div class="t13 b6">自定义补充默认展开</div><div class="t11 mut">关闭则默认收起</div></div><span class="tog" onclick="toggleTog(this)"><i></i></span></div>'
    inner += '<div><div class="t13 b6">复盘提示语气</div><div class="seg" style="margin-top:8px"><div class="on" onclick="seg(this)">标准</div><div onclick="seg(this)">温柔</div><div onclick="seg(this)">简洁</div></div></div>'
    inner += '</div>'
    inner += '<div class="sec"><h3>原生</h3></div><div class="c sm list">'
    for n in ["计时精度","默认视图","安静提醒","数据管理"]:
        go = "p11" if n == "数据管理" else None
        oc = 'onclick="go(\'p11\')"' if go else 'onclick="toast(\'%s\')"' % n
        inner += ('<div class="li" %s><span class="t13" style="flex:1">%s</span>'
                  '<svg class="i18" style="stroke:var(--ink3);fill:none;stroke-width:1.8" viewBox="0 0 24 24"><use href="#ic-right"/></svg></div>' % (oc, n))
    inner += '</div>'
    inner += ('<div class="c sm" style="margin-top:11px;display:flex;align-items:center;gap:10px">'
              '<svg viewBox="0 0 64 64" style="width:34px;height:34px"><use href="#logo-mark"/></svg>'
              '<div style="flex:1"><div class="t13 b6">时间创作家</div><div class="t11 mut">v1.0 · 团团陪你记录</div></div>'
              '<svg class="i18" style="stroke:var(--ink3);fill:none;stroke-width:1.8" viewBox="0 0 24 24"><use href="#ic-lock"/></svg></div>')
    inner += '</div>'
    # 我的快捷
    inner += ('<div class="sec"><h3>我的</h3></div><div class="c sm list">'
              '<div class="li" onclick="go(\'p8\')"><span class="ico tint-l"><svg class="i18" style="stroke:#6E5FA0;fill:none;stroke-width:1.7" viewBox="0 0 24 24"><use href="#ic-tag"/></svg></span><span class="t13" style="flex:1">项目 / 标签</span><svg class="i18" style="stroke:var(--ink3);fill:none;stroke-width:1.8" viewBox="0 0 24 24"><use href="#ic-right"/></svg></div>'
              '<div class="li" onclick="go(\'p11\')"><span class="ico tint-p"><svg class="i18" style="stroke:#BE6238;fill:none;stroke-width:1.7" viewBox="0 0 24 24"><use href="#ic-export"/></svg></span><span class="t13" style="flex:1">导出</span><svg class="i18" style="stroke:var(--ink3);fill:none;stroke-width:1.8" viewBox="0 0 24 24"><use href="#ic-right"/></svg></div>'
              '<div class="li" onclick="toast(\'无障碍设置\')"><span class="ico tint-s"><svg class="i18" style="stroke:#5C7D67;fill:none;stroke-width:1.7" viewBox="0 0 24 24"><use href="#ic-sun"/></svg></span><span class="t13" style="flex:1">无障碍 · 大字号</span><svg class="i18" style="stroke:var(--ink3);fill:none;stroke-width:1.8" viewBox="0 0 24 24"><use href="#ic-right"/></svg></div>'
              '</div>')
    inner += '</div>'
    return page("p12", "p12", inner)
def p13():
    inner = sb() + nav("今日", "8月8日 周六", None, "")
    inner += ('<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;padding:0 36px;text-align:center">'
              '<svg viewBox="0 0 200 214" style="width:128px;height:138px"><use href="#tt-cozy"/></svg>'
              '<div class="t15 b6">今天还没开始</div>'
              '<div class="t12 mut3" style="line-height:1.7">点下面的按钮，记录第一笔时间<br>团团已经准备好陪你了</div>'
              '<div class="btn" style="width:200px;margin-top:6px" onclick="openSheet(\'p3\')">开始记录</div></div>')
    return page("p13", "p2", inner)
def p14():
    inner = sb() + nav("今日", "加载中…", None, "")
    inner += '<div class="pad" style="padding-top:14px">'
    inner += '<div class="c"><div class="row" style="gap:10px"><div class="skel" style="width:42px;height:42px;border-radius:13px"></div><div style="flex:1"><div class="skel" style="height:13px;width:46%%"></div><div class="skel" style="height:10px;width:64%%;margin-top:7px"></div></div></div></div>'
    for _ in range(3):
        inner += ('<div class="c sm" style="margin-top:11px"><div class="skel" style="height:13px;width:50%%;margin-bottom:9px"></div>'
                  '<div class="skel" style="height:10px;width:80%%;margin-bottom:7px"></div>'
                  '<div class="skel" style="height:10px;width:60%%"></div></div>')
    inner += ('<div class="row" style="gap:9px;margin-top:16px"><div class="btn sm ghost" style="flex:1" onclick="reloadSkel()">重新加载</div></div>'
              '<div class="t11 mut3" style="text-align:center;margin-top:12px">团团正在搬运你的数据…</div></div>')
    return page("p14", "p2", inner)
# ================= 弹层 =================
def sheet_p3():
    return ('<div class="sheetmask hidden" id="mask-p3" onclick="closeSheet(\'p3\')"></div>'
            '<div class="sheet hidden" id="sheet-p3">'
            '<div class="grab"></div><div class="t15 b6" style="margin-bottom:10px">开始记录</div>'
            '<div class="t12 mut" style="margin-bottom:6px">项目（单选）</div>'
            '<div id="projPicker" class="c sm list" style="margin-bottom:12px;padding:4px 2px"></div>'
            '<div class="t11 mut3" style="margin:-6px 0 12px">只能选一个项目 · 想增删项目去「我的 → 项目/标签」</div>'
            '<div class="t12 mut" style="margin-bottom:6px">标签（可多选）</div>'
            '<div class="row" style="gap:7px;flex-wrap:wrap;margin-bottom:12px">'
            '<span class="chip" onclick="chipToggle(this)">#上午</span><span class="chip" onclick="chipToggle(this)">#专注</span><span class="chip" onclick="chipToggle(this)">#晚间</span></div>'
            '<div class="t12 mut" style="margin-bottom:6px">备注（可选）</div>'
            '<input id="recNote" placeholder="例如：读到第 5 章">' 
            '<div class="row" style="gap:9px;margin-top:16px">'
            '<div class="btn sm ghost" style="flex:1" onclick="closeSheet(\'p3\')">取消</div>'
            '<div class="btn sm" style="flex:1.3" onclick="closeSheet(\'p3\');toast(\'已开始记录 · \'+selProj)">开始</div>'
            '<div class="btn sm soft" style="flex:1" onclick="closeSheet(\'p3\');openSheet(\'p5\')">结束</div></div>'
            '</div>')

def sheet_p5():
    return ('<div class="sheetmask hidden" id="mask-p5" onclick="closeSheet(\'p5\')"></div>'
            '<div class="sheet hidden" id="sheet-p5" style="border-radius:26px">'
            '<div class="grab"></div><div class="row" style="gap:12px;align-items:center">'
            '<svg viewBox="0 0 200 214" style="width:62px;height:66px"><use href="#tt-lens"/></svg>'
            '<div style="flex:1"><div class="t15 b6">要给它加点什么吗？</div>'
            '<div class="t12 mut" style="margin-top:4px;line-height:1.6">补充产出、问题、情绪和下一步，<br>之后也能随时添加</div></div></div>'
            '<div class="row" style="gap:9px;margin-top:16px">'
            '<div class="btn sm soft" style="flex:1" onclick="closeSheet(\'p5\');go(\'p2\')">不用了，保存</div>'
            '<div class="btn sm" style="flex:1.3" onclick="closeSheet(\'p5\');go(\'p6\')">添加自定义补充</div></div>'
            '</div>')

def sheet_dir():
    groups=[("引导与记录",[("p1","启动页","page"),("p2","计时主页","page"),("p3","开始记录（浮层）","sheet"),("p5","结束提示（弹窗）","sheet")]),
            ("自定义补充层",[("p4","记录详情 · 分支A","page"),("p6","长复盘笔记 · 分支B","page"),("p10","带自定义补充的记录","page")]),
            ("查看与管理",[("p7","时间轴 / 日历","page"),("p8","项目 / 标签","page"),("p9","数据统计","page"),("p11","导出","page"),("p12","设置","page")]),
            ("状态演示",[("p13","空状态","page"),("p14","加载","page")])]
    out=('<div class="sheetmask hidden" id="mask-dir" onclick="closeSheet(\'dir\')"></div>'
         '<div class="sheet hidden" id="sheet-dir" style="border-radius:26px">'
         '<div class="grab"></div><div class="t15 b6">页面目录</div>'
         '<div class="dirtip">点任意一项，直接跳到该页面查看 · 共 14 屏</div>')
    for g,items in groups:
        out+='<div class="sec" style="margin-top:10px"><h3>%s</h3></div>'%g
        out+='<div class="c sm list" style="padding:2px">'
        for pid,name,kind in items:
            on = "openSheet('%s')" % pid if kind == "sheet" else "go('%s')" % pid
            out+=('<div class="li" onclick="%s;closeSheet(\'dir\')">'
                  '<span class="t13" style="flex:1">%s</span>'
                  '<span class="t11 mut3" style="margin-right:6px">%s</span>'
                  '<svg class="i18" style="stroke:var(--ink3);fill:none;stroke-width:1.8" viewBox="0 0 24 24"><use href="#ic-right"/></svg></div>'
                  % (on, name, pid))
        out+='</div>'
    out+='</div>'
    return out

# ================= 组装 =================
PAGES = [p1(), p2(), p7(), p4(), p6(), p8(), p9(), p10(), p11(), p12(), p13(), p14()]
TAB = tabbar("p2")
OVERLAYS = sheet_p3() + sheet_p5() + sheet_dir()

JS = """
var phone=document.querySelector('.phone');
function go(id){
  document.querySelectorAll('.page').forEach(function(p){p.classList.remove('active')});
  var pg=document.getElementById('page-'+id);
  if(pg){pg.classList.add('active');}
  var scr=document.querySelector('.screen'); if(scr) scr.scrollTop=0;
  var tab=pg?pg.getAttribute('data-tab'):'';
  document.querySelectorAll('#tabbar .tab').forEach(function(t){t.classList.remove('on')});
  if(tab){document.querySelectorAll('#tabbar .tab').forEach(function(t){if(t.getAttribute('data-go')===tab)t.classList.add('on')});}
  phone.classList.toggle('no-tab', id==='p1');
}
function openSheet(id){document.getElementById('sheet-'+id).classList.remove('hidden');document.getElementById('mask-'+id).classList.remove('hidden');}
function closeSheet(id){document.getElementById('sheet-'+id).classList.add('hidden');document.getElementById('mask-'+id).classList.add('hidden');}
function toggleTog(el){el.classList.toggle('on');}
function toggleColl(id){document.getElementById(id).classList.toggle('open');}
function seg(el){el.parentNode.querySelectorAll('div').forEach(function(d){d.classList.remove('on')});el.classList.add('on');}
function chipToggle(el){el.classList.toggle('on');}
function setRad(grp,el){el.parentNode.querySelectorAll('.rad').forEach(function(r){r.classList.remove('on')});el.querySelector('.rad').classList.add('on');}
var toastT;
function toast(msg){var t=document.getElementById('toast');t.textContent=msg;t.classList.add('show');clearTimeout(toastT);toastT=setTimeout(function(){t.classList.remove('show')},1500);}
function reloadSkel(){toast('已刷新');}
// ---- 自定义项目（单选 + 用户可增删改，实时同步到「开始记录」）----
var PROJECTS=[{name:'阅读',c:'l'},{name:'写作',c:'p'},{name:'工作',c:'b'},{name:'运动',c:'s'},{name:'学习',c:'l'},{name:'生活',c:'r'}];
var PROJ_PAL=['l','p','b','s','r'];
var selProj='阅读';
function renderProjects(){
  var box=document.getElementById('projPicker'); if(!box) return;
  box.innerHTML=PROJECTS.map(function(p,i){
    var on=(p.name===selProj);
    return '<div class="li" onclick="pickProj('+i+')">'
      +'<span class="rad'+(on?' on':'')+'" style="border-color:var(--'+p.c+');'+(on?'border-width:5.5px':'')+'"></span>'
      +'<span class="t13" style="flex:1">'+p.name+'</span></div>';
  }).join('');
}
function pickProj(i){selProj=PROJECTS[i].name;renderProjects();}
function renderProjList(){
  var box=document.getElementById('projList'); if(!box) return;
  box.innerHTML=PROJECTS.map(function(p,i){
    return '<div class="li"><span class="rad on" style="border-color:var(--'+p.c+');border-width:5.5px"></span>'
      +'<span class="t13" style="flex:1">'+p.name+'</span>'
      +'<svg class="i18" style="stroke:var(--ink3);fill:none;stroke-width:1.8;cursor:pointer" viewBox="0 0 24 24" onclick="editProject('+i+')"><use href="#ic-edit"/></svg>'
      +'<svg class="i18" style="stroke:var(--ink3);fill:none;stroke-width:1.8;cursor:pointer;margin-left:12px" viewBox="0 0 24 24" onclick="delProject('+i+')"><use href="#ic-trash"/></svg></div>';
  }).join('');
  var c=document.getElementById('projCount'); if(c)c.textContent=PROJECTS.length+' 个';
}
function addProject(){
  var inp=document.getElementById('newProj'); var v=(inp.value||'').trim(); if(!v){toast('先输入项目名');return;}
  if(PROJECTS.some(function(p){return p.name===v})){toast('已存在该项目');return;}
  PROJECTS.push({name:v,c:PROJ_PAL[PROJECTS.length%PROJ_PAL.length]}); inp.value=''; renderProjList(); renderProjects(); toast('已添加：'+v);
}
function editProject(i){
  var nv=prompt('修改项目名',PROJECTS[i].name); if(nv===null)return; nv=nv.trim(); if(!nv)return;
  if(PROJECTS.some(function(p,k){return k!==i&&p.name===nv})){toast('已存在该项目');return;}
  var wasSel=(PROJECTS[i].name===selProj); PROJECTS[i].name=nv; if(wasSel)selProj=nv;
  renderProjList(); renderProjects();
}
function delProject(i){
  if(PROJECTS.length<=1){toast('至少保留一个项目');return;}
  var nm=PROJECTS[i].name; PROJECTS.splice(i,1); if(nm===selProj)selProj=PROJECTS[0].name;
  renderProjList(); renderProjects(); toast('已删除：'+nm);
}
renderProjects(); renderProjList();
go('p1');
"""

HTML = ('<!DOCTYPE html><html lang="zh-CN"><head><meta charset="UTF-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        '<title>时间创作家 · 时间日志+自定义扩展层 交互原型</title><style>%s%s</style></head><body>'
        '%s'
        '<div class="phone">'
        '<div class="screen">%s</div>'
        '%s'
        '%s'
        '<div id="dirFab" onclick="openSheet(\'dir\')"><svg viewBox="0 0 24 24"><path d="M4 7h16M4 12h16M4 17h16" stroke="#fff" stroke-width="2" stroke-linecap="round" fill="none"/></svg>目录</div>'
        '<div id="toast"></div>'
        '</div>'
        '<script>%s</script>'
        '</body></html>') % (CSS, PROTOCSS, SPRITE, "".join(PAGES), TAB, OVERLAYS, JS)

open(os.path.join(OUT_DIR, "interactive.html"), "w", encoding="utf-8").write(HTML)
print("written", os.path.join(OUT_DIR, "interactive.html"), len(HTML), "bytes")
