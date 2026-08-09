# -*- coding: utf-8 -*-
# 交互原型生成器：把 7 页静态稿升级为可点击单文件原型
import re, os

HP = "pages/05-home.html"
_s = open(HP, encoding="utf-8").read()
sprite = re.search(r'(<svg width="0" height="0".*?</svg>)', _s, re.S).group(1)

# 复用 gen_static3.py 的组件 CSS（不执行模块，仅正则提取）
src = open("gen_static3.py", encoding="utf-8").read()
COMP_CSS = re.search(r'CSS = """(.*?)"""', src, re.S).group(1)

# ---------------- 组件 CSS（从 gen_static3 提取） ----------------
# 下面 SHELL_CSS 负责交互外壳（手机壳/页面叠放/浮窗/导航/ toast），并覆盖 design-system 的定高
SHELL_CSS = """
.phone{position:relative;width:375px;height:812px;background:var(--cream);border-radius:42px;overflow:hidden;
  box-shadow:0 30px 70px rgba(120,80,55,.28);border:1px solid rgba(150,110,80,.18)}
.sb{position:absolute;top:0;left:0;right:0;height:34px;z-index:6;display:flex;align-items:center;justify-content:space-between;
  padding:0 22px;font-size:13px;font-weight:600;color:var(--ink);background:transparent;pointer-events:none}
.sb .r{display:flex;align-items:center;gap:6px}
.screen{position:absolute;top:34px;bottom:64px;left:0;right:0;overflow:hidden!important;z-index:2}
.page{position:absolute;inset:0;overflow-y:auto;display:none;padding:6px 0 14px;-webkit-overflow-scrolling:touch}
.page.active{display:block}
.tabbar{position:absolute;bottom:0;left:0;right:0;height:64px;z-index:6;background:rgba(255,255,255,.96);
  backdrop-filter:blur(8px);border-top:1px solid var(--line2);display:flex;justify-content:space-around;align-items:flex-start;
  padding-top:7px;user-select:none}
.tab{width:auto;flex:1;display:flex;flex-direction:column;align-items:center;gap:3px;cursor:pointer;color:var(--ink3)}
.tab svg{width:23px;height:23px;stroke:var(--ink3);fill:none;stroke-width:1.8}
.tab span{font-size:10.5px;font-weight:600}
.tab.on svg{stroke:var(--peach)}
.tab.on span{color:var(--peach)}
.tab .dot{display:none}
.tab.on .dot{display:block;width:4px;height:4px;border-radius:50%;background:var(--peach);margin-top:1px}
.tab-add{width:auto;flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-start;height:auto;
  margin-top:0;gap:3px;padding-top:0;cursor:pointer;background:none}
.tab-add svg{width:46px;height:46px;stroke:#fff;fill:none;stroke-width:2.1;border-radius:50%;
  background:linear-gradient(135deg,var(--peach),#E08A5B);box-shadow:0 8px 18px rgba(228,136,95,.4)}
.tab-add span{font-size:10.5px;font-weight:600;color:var(--peach);margin-top:-2px}
/* 浮窗 */
.mask{position:absolute;inset:0;background:rgba(45,30,20,.45);z-index:20;opacity:0;pointer-events:none;transition:opacity .25s}
.mask.show{opacity:1;pointer-events:auto}
.sheet{position:absolute;left:0;right:0;bottom:0;z-index:30;background:#fff;border-radius:24px 24px 0 0;
  transform:translateY(102%);transition:transform .3s cubic-bezier(.22,.9,.3,1);max-height:90%;overflow-y:auto;
  padding:14px 16px 22px;box-shadow:0 -10px 30px rgba(80,50,30,.18)}
.sheet.show{transform:translateY(0)}
.grab{width:38px;height:4px;border-radius:3px;background:var(--line2);margin:0 auto 12px}
/* toast */
#toast{position:absolute;left:50%;top:46%;transform:translate(-50%,-50%) scale(.96);z-index:50;
  background:rgba(40,28,20,.92);color:#fff;font-size:13px;font-weight:600;padding:11px 18px;border-radius:13px;
  opacity:0;pointer-events:none;transition:opacity .2s,transform .2s;max-width:80%;text-align:center}
#toast.show{opacity:1;transform:translate(-50%,-50%) scale(1)}
/* 计划主板 子tab 面板切换 */
.plan-panel{display:none}
.plan-panel.on{display:block}
.vt{cursor:pointer}
/* 备忘录筛选 */
.memo-chip{cursor:pointer}
/* 补充尺寸类（避免巨大图标） */
.i10{width:10px;height:10px}.i12{width:12px;height:12px}.i13{width:13px;height:13px}.i15{width:15px;height:15px}
.i16{width:16px;height:16px}.i18{width:18px;height:18px}.i20{width:20px;height:20px}.i24{width:24px;height:24px}
"""

# ============================ 页面内容 ============================
def status_bar():
    return ('<div class="sb"><span>9:41</span>'
            '<span class="r"><svg viewBox="0 0 24 24" class="i14" style="stroke:var(--ink);fill:none;stroke-width:1.6"><use href="#ic-wifi"/></svg>'
            '<svg viewBox="0 0 24 24" class="i14" style="stroke:var(--ink);fill:none;stroke-width:1.6"><use href="#ic-batt"/></svg></span></div>')

def tabbar():
    tabs = [("home","日","ic-home","p-home"),("plan","计划","ic-target","p-plan"),
            ("+","","ic-plus",None),("memo","备忘","ic-txt","p-memo"),
            ("me","我","ic-me","p-me")]
    out = ""
    for ic, name, icon, go in tabs:
        if ic == "+":
            out += ('<div class="tab-add" id="tab-add"><svg viewBox="0 0 24 24"><use href="#ic-plus"/></svg>'
                    '<span>开始</span></div>')
        else:
            out += ('<div class="tab" data-go="page-%s"><svg viewBox="0 0 24 24"><use href="#%s"/></svg>'
                    '<span>%s</span><span class="dot"></span></div>' % (go, icon, name))
    return '<div class="tabbar">%s</div>' % out

# ---- Page 1 首页双列 ----
def page_home():
    h = ''
    h += ('<div class="c" style="margin:0 14px 12px;padding:14px 15px">'
          '<div class="row between">'
          '<div><div class="t20 b7">今天 · 8月8日 周六</div>'
          '<div class="t11 mut3" style="margin-top:3px">农历六月廿五 · 2026 第 32 周</div></div>'
          '<span class="chip p">专注日</span></div>'
          '<div class="row" style="gap:16px;margin-top:12px">'
          '<div class="t12 mut">计划 <b class="num" style="color:var(--ink)">7h20m</b></div>'
          '<div class="t12 mut">实际 <b class="num" style="color:var(--ink)">5h48m</b></div>'
          '<div class="t12 mut">偏差 <b class="num" style="color:var(--clay)">−1h32m</b></div></div></div>')
    h += ('<div class="c tint-p sm" style="margin:0 14px 12px;display:flex;gap:10px;align-items:center;padding:11px 13px">'
          '<svg viewBox="0 0 64 64" style="width:38px;height:38px;flex:none"><use href="#tt-hello"/></svg>'
          '<div class="t12" style="line-height:1.55">团团：今天排了 6 段，已完成 4 段。<br>'
          '<span style="color:var(--ink2)">下午「运动」还没动静，要现在开始吗？</span></div></div>')
    h += ('<div class="ai-pill" id="ai-pill">'
          '<svg viewBox="0 0 24 24" class="i16" style="stroke:var(--peach);fill:none;stroke-width:1.8"><use href="#ic-sparkle"/></svg>'
          '<span class="t12 b6">跟 AI 说一句话，生成计划</span>'
          '<svg viewBox="0 0 24 24" class="i16" style="stroke:var(--ink3);fill:none;stroke-width:2"><use href="#ic-right"/></svg>'
          '</div>')
    h += ('<div class="row between" style="margin:6px 18px 9px">'
          '<span class="t12 b6" style="color:var(--ink2);letter-spacing:.05em">计划 PLAN</span>'
          '<span class="t12 b6" style="color:var(--ink2);letter-spacing:.05em">实际 ACTUAL</span></div>')
    plan_blocks = [("09:00–10:30","阅读 · 1h30m","lilac"),("10:45–12:10","写作 · 1h25m","peach"),
                   ("14:00–16:00","工作 · 2h00m","butter"),("16:00–17:30","运动 · 1h30m","sage"),
                   ("19:30–21:30","学习 · 2h00m","lilac")]
    actual_blocks = [("09:05–10:20","阅读 · 1h15m","lilac",True,False),("10:45–12:10","写作 · 1h25m","peach",True,True),
                     ("14:30–16:10","工作 · 1h40m","butter",True,False),("16:00–17:30","运动 · 未记录","sage",False,False),
                     ("—","学习 · 待开始","lilac",False,False)]
    def pblk(t,lbl,col): return ('<div class="blk plan" style="border-left:4px solid var(--%s)">'
        '<div class="t11 b6 num">%s</div><div class="t12" style="margin-top:2px">%s</div></div>'%(col,t,lbl))
    def ablk(t,lbl,col,done,custom):
        if not done: return ('<div class="blk none"><div class="t11 mut3 num">%s</div>'
            '<div class="t11 mut3" style="margin-top:2px">%s</div></div>'%(t,lbl))
        mk=('<span class="mk"><svg viewBox="0 0 24 24" class="i13" style="stroke:var(--sage);fill:var(--sageS);stroke-width:1.5"><use href="#ic-leaf"/></svg></span>') if custom else ''
        return ('<div class="blk act tint-%s" style="border-left:4px solid var(--%s)">'
            '<div class="row between"><div class="t11 b6 num">%s</div>'
            '<svg viewBox="0 0 24 24" class="i15" style="stroke:var(--sage);fill:none;stroke-width:2.2"><use href="#ic-check"/></svg></div>'
            '<div class="t12" style="margin-top:2px">%s</div>%s</div>'%(col,col,t,lbl,mk))
    ph="".join(pblk(*b) for b in plan_blocks); ah="".join(ablk(*b) for b in actual_blocks)
    h += ('<div class="dual"><div class="col">%s</div><div class="col">%s</div></div>'%(ph,ah))
    h += ('<div class="row" style="gap:7px;margin:11px 18px 0;align-items:center">'
          '<span class="mk2"><svg viewBox="0 0 24 24" class="i13" style="stroke:var(--sage);fill:var(--sageS);stroke-width:1.5"><use href="#ic-leaf"/></svg></span>'
          '<span class="t11 mut3">含自定义补充的记录</span></div>')
    h += ('<div class="btn sm soft go-detail" style="margin:14px 14px 4px;width:auto;display:flex;align-items:center;justify-content:center;gap:6px">'
          '查看记录详情示例 →</div>')
    return h

# ---- Page 2 计划主板（4 面板） ----
def page_plan():
    inner = ''
    inner += ('<div class="c macro" style="margin:0 14px 10px;padding:14px">'
              '<div class="row between"><div class="row" style="gap:9px">'
              '<svg viewBox="0 0 24 24" style="width:36px;height:36px;flex:none"><use href="#tt-bust"/></svg>'
              '<div><div class="t15 b7">考公 · 一句话启动</div>'
              '<div class="t11 mut3" style="margin-top:2px">你说「我要考公」，团团已查资料并排出全部计划</div></div></div>'
              '<span class="chip" style="background:var(--lilacS);color:#6E5FA8;border-color:#E0D6F2">进行中</span></div>'
              '<div class="row" style="gap:16px;margin-top:13px">'
              '<div><div class="t11 mut3">最近目标</div><div class="t14 b7" style="margin-top:2px">国考 11/29</div></div>'
              '<div><div class="t11 mut3">国考倒计时</div><div class="t14 b7 num" style="margin-top:2px;color:var(--clay)">113 天</div></div>'
              '<div><div class="t11 mut3">广东/陕西考</div><div class="t14 b7 num" style="margin-top:2px">12月/3月</div></div></div>'
              '<div class="btn sm soft" style="margin-top:12px;width:100%">让团团重新规划 / 调整方案</div></div>')
    inner += ('<div class="upzone" id="plan-up" style="margin:0 14px 10px">'
              '<svg viewBox="0 0 24 24" class="i18"><use href="#ic-book"/></svg>'
              '<div style="flex:1"><div class="t13">上传你的计划文件 / 图片</div>'
              '<div class="t11" style="margin-top:1px">团团读取后自动识别各科老师、课时长、时间节点 → 更新下方参考方案</div></div>'
              '<svg viewBox="0 0 24 24" class="i16" style="stroke:var(--ink3);fill:none;stroke-width:2"><use href="#ic-right"/></svg></div>')
    inner += ('<div class="row subtabs" style="margin:0 14px 10px">'
              '<span class="vt on" data-panel="ref">参考方案</span><span class="vt" data-panel="res">资料</span>'
              '<span class="vt" data-panel="node">节点</span><span class="vt" data-panel="plan">计划</span></div>')
    # 面板：参考方案
    inner += ('<div class="plan-panel on" id="panel-ref">')
    inner += ('<div class="sec"><h3>参考方案 · 先定方案，再生成每日计划</h3>'
              '<span class="t11 mut3">团团按「我要考公」聚合课程，可随时改</span></div>')
    subjects = [("资料分析","高照 · 资料分析（3+2 实战班 16 节）","约 1.5–2.5h/节","16 节 + 夸夸刷 12 章 + 超大杯 100 篇","理论第 8–16 节 → 8/15 前完 + 夸夸刷每日","夸夸刷 / 真题","lilac"),
                ("判断推理","花生十三(逻辑)+刘义恒(图推)+程意(定义类比)","约 2–3h/节","逻辑 12 节 + 图推 10 节 + 定义类比","图推 7/10 → 8/10 达标；程意进行中","真题 / 模块专项","peach"),
                ("言语理解","张弓 · 方法精讲（已完成✅）","约 40 分钟/节","12 节 ✅ 已完成","每日 40 题保温","真题 / 成语积累","butter"),
                ("申论","白鹭(小题)+袁东(大作文)","约 1h/节","小题 40 节 + 大作文 19 节","小题精读进行中；大作文后期","范文库 / 半月谈","sage"),
                ("数量关系","花生(数量)+小p老师(数推)","约 1.5h/节","数量 22 节 + 数推 29h","8/9 启动；每日 1 节 + 速算","真题 / 速算","rose"),
                ("常识/政治","超格 · 政治早自习 + 常识","约 20 分钟/节","政治 28 节 + 常识 14 节","每日 20min 保温（早自习）","时政月刊","lilac")]
    rh=""
    for name,course,dur,total,quota,bank,col in subjects:
        rh += ('<div class="ref" style="border-left:4px solid var(--%s)">'
            '<div class="row between" style="align-items:center">'
            '<div class="t14 b7">%s</div>'
            '<span class="ref-edit"><svg viewBox="0 0 24 24" class="i13" style="stroke:#fff;fill:none;stroke-width:1.8"><use href="#ic-edit"/></svg>编辑</span></div>'
            '<div class="ref-grid">'
            '<div><span class="k">课程</span><span class="v">%s</span></div>'
            '<div><span class="k">单节时长</span><span class="v">%s</span></div>'
            '<div><span class="k">总节数</span><span class="v">%s</span></div>'
            '<div><span class="k">每日配额</span><span class="v b6" style="color:var(--clay)">%s</span></div></div>'
            '<div class="ref-bank"><span class="k">题库 / 资料</span> %s</div>'
            '<div class="ref-foot">依据此方案，团团自动生成每日计划 →</div></div>'%(col,name,course,dur,total,quota,bank))
    inner += ('<div class="ref-wrap">%s</div>'%rh)
    inner += ('<div class="c tint-p sm" style="margin:0 14px 12px;display:flex;gap:9px;align-items:center;padding:10px 12px">'
              '<span class="mk2"><svg viewBox="0 0 24 24" class="i14" style="stroke:var(--sage);fill:var(--sageS);stroke-width:1.5"><use href="#ic-leaf"/></svg></span>'
              '<div class="t11" style="line-height:1.5">换老师或调整课时长，<b>每日计划会随之重算</b>。例如资料分析换老师 → 单节时长与结束时间改变 → 团团重排后续节点。</div></div>')
    inner += '</div>'
    # 面板：资料
    inner += ('<div class="plan-panel" id="panel-res">')
    inner += ('<div class="sec"><h3>团团查到的资料</h3>'
              '<span class="t11 mut3">联网核实 · 点「编辑」可纠错 · 也能加你自己的</span></div>')
    res=[("国考 · 2027","公告 10/14｜报名 10/15–24｜笔试 11/29","科目：行测(6模块)+申论｜70% 岗位面向应届","lilac"),
         ("广东省考 · 2027","公告年底｜笔试 12 月上旬（单招省）","科目：行测+申论｜与国考不冲突可兼报","peach"),
         ("陕西省考 · 2027","公告年初｜笔试 3 月中旬（多省联考）","科目：行测+申论｜与国考不冲突可兼报","butter")]
    rr=""
    for name,tl,sub,col in res:
        rr += ('<div class="res" style="border-left:4px solid var(--%s)">'
            '<div class="row between" style="align-items:center">'
            '<div class="t13 b7">%s</div>'
            '<span class="res-edit"><svg viewBox="0 0 24 24" class="i13" style="stroke:var(--ink2);fill:none;stroke-width:1.8"><use href="#ic-edit"/></svg>编辑</span></div>'
            '<div class="t12" style="margin-top:5px;line-height:1.5"><b style="color:var(--ink)">时间</b> %s</div>'
            '<div class="t12" style="margin-top:3px;line-height:1.5;color:var(--ink2)">%s</div>'
            '<div class="row" style="margin-top:9px;gap:6px"><span class="chip" style="background:var(--%sS)">官方来源</span>'
            '<span class="chip">加入提醒</span></div></div>'%(col,name,tl,sub,col))
    inner += ('<div class="res-wrap">%s</div>'%rr)
    inner += ('<div class="btn sm ghost" style="margin:0 14px 12px;width:100%%;display:flex;align-items:center;justify-content:center;gap:6px">'
              '<svg viewBox="0 0 24 24" class="i15" style="stroke:var(--peach);fill:none;stroke-width:2"><use href="#ic-plus"/></svg>'
              '<span>添加我的资料</span></div>')
    inner += '</div>'
    # 面板：节点
    inner += ('<div class="plan-panel" id="panel-node">')
    inner += ('<div class="sec"><h3>时间节点 · 卡死</h3>'
              '<span class="t11 mut3">小节点是计划核心，已预留缓冲，不可随意顺延</span></div>')
    big=[("国考 · 报名","10/15–24","公告 10/14 · bm.scs.gov.cn/kl2027","must"),
         ("国考 · 笔试","11/29","行测+申论 · 70% 岗位面向应届","must"),
         ("广东省考 · 笔试","12 月上旬","单招省 · 与国考不冲突可兼报","imp"),
         ("陕西省考 · 笔试","次年 3 月中旬","多省联考 · 与国考不冲突可兼报","imp")]
    bh=""
    for name,date,note,imp in big:
        bh += ('<div class="node big"><span class="dot-imp %s"></span>'
            '<div style="flex:1"><div class="row between"><div class="t13 b7">%s</div>'
            '<span class="t12 b6 num">%s</span></div>'
            '<div class="t11 mut3" style="margin-top:2px">%s</div></div>'
            '<span class="rem-on">⏰已设</span></div>'%(imp,name,date,note))
    inner += ('<div class="node-grp">%s</div>'%bh)
    inner += ('<div class="t11 mut3" style="margin:6px 16px 4px;color:var(--clay)">— 小节点（自定义 · 最重要 · 卡死）—</div>')
    small=[("8/8 前","资料分析 · 理论部分完","未完→顺延判断推理节点","must"),
           ("8/10 前","判断推理 · 理论部分完","未完→影响 8 月刷题启动","must"),
           ("8/15 前","数量关系 · 理论部分完","未完→申论被挤占","must"),
           ("8/31 前","全部 · 基础理论学完","卡死大界，进入刷题阶段","must"),
           ("9/1 起","刷题阶段启动","按参考方案每日配额推进","imp")]
    sh=""
    for dl,nm,risk,imp in small:
        sh += ('<div class="node small"><span class="dot-imp %s"></span>'
            '<div style="flex:1"><div class="row between"><div class="t13 b7">%s</div>'
            '<span class="lock">🔒 卡死</span></div>'
            '<div class="t11 mut3" style="margin-top:2px">%s</div>'
            '<div class="t11" style="margin-top:2px;color:var(--clay)">⚠ %s</div></div>'
            '<span class="t12 b6 num" style="color:var(--ink)">%s</span></div>'%(imp,nm,dl,risk,dl))
    inner += ('<div class="node-grp">%s</div>'%sh)
    inner += ('<div class="c tint-s sm" style="margin:0 14px 12px;display:flex;gap:9px;align-items:center;padding:10px 12px">'
              '<span class="mk2"><svg viewBox="0 0 24 24" class="i14" style="stroke:var(--sage);fill:var(--sageS);stroke-width:1.5"><use href="#ic-leaf"/></svg></span>'
              '<div class="t11" style="line-height:1.5">已预留 <b>8/15 · 8/22 · 8/29</b> 为休息/缓冲日。节点仅在极端情况下调整，调整后团团会重排后续并提醒。</div></div>')
    inner += '</div>'
    # 面板：计划钻取
    inner += ('<div class="plan-panel" id="panel-plan">')
    inner += ('<div class="sec"><h3>计划钻取 · 年 / 月 / 周 / 日</h3>'
              '<span class="t11 mut3">由参考方案 + 小节点自动生成</span></div>')
    inner += ('<div class="drill"><div class="drill-h"><span class="t12 b6">📅 2026 年计划</span>'
              '<span class="t11 mut3">4 场考试 · 全年上岸路径</span></div>'
              '<div class="drill-b">国考 11/29 → 广东省考 12月上旬 → 陕西省考 3月中旬 → 次年调剂</div></div>')
    months=[("8月","基础学完·理论","must"),("9月","强化·刷题启动","must"),("10月","国考报名·广东省考冲刺","imp"),("11月","国考笔试冲刺","must"),("12月","广东省考笔试","imp")]
    mh="".join('<span class="mchip %s">%s<small>%s</small></span>'%(imp,nm,goal) for nm,goal,imp in months)
    inner += ('<div class="drill"><div class="drill-h"><span class="t12 b6">🗓 月计划</span><span class="t11 mut3">8–12 月</span></div>'
              '<div class="row" style="gap:7px;flex-wrap:wrap;margin-top:3px">%s</div></div>'%mh)
    week=[("8/10 前","资料分析第三章习题","must"),("8/12","言语理解系统课 2 节","imp"),("8/14","申论范文精读 1 篇","norm"),("本周","背单词 300 个","imp")]
    wh="".join('<div class="li" style="padding:9px 2px;border-bottom:1px solid var(--line)"><span class="dot-imp %s"></span>'
        '<div style="flex:1"><div class="t12 b6">%s</div><div class="t11 mut3" style="margin-top:2px">%s</div></div>'
        '<span class="tag-imp %s">%s</span></div>'%(imp,nm,dl,imp,{"must":"必须","imp":"重要","norm":"常规"}[imp]) for dl,nm,imp in week)
    inner += ('<div class="drill"><div class="drill-h"><span class="t12 b6">📆 周计划</span><span class="t11 mut3">本周（8/8 那周）</span></div>'
              '<div class="c sm" style="padding:4px 13px;margin-top:2px">%s</div></div>'%wh)
    day=[("09:00","背单词 50 个","imp"),("14:00","资料分析习题","must"),("20:00","申论范文 1 篇","norm")]
    dh=""
    for t,nm,imp in day:
        dh += ('<div class="li day-item" style="padding:9px 2px;border-bottom:1px solid var(--line)">'
            '<span class="clbox" data-imp="%s"></span><div style="flex:1">'
            '<div class="t12 b6">%s</div><div class="t11 mut3" style="margin-top:2px">%s</div></div>'
            '<span class="tag-imp %s">%s</span></div>'%(imp,nm,t,imp,{"must":"必须","imp":"重要","norm":"常规"}[imp]))
    inner += ('<div class="drill"><div class="drill-h"><span class="t12 b6">📍 日计划</span>'
              '<span class="t11 mut3">今日 8/8 · 点方框打勾</span></div>'
              '<div class="c sm" style="padding:4px 13px;margin-top:2px">%s</div></div>'%dh)
    inner += ('<div class="t11 mut3" style="margin:0 18px 18px;line-height:1.6">'
              '你只说一句「我要考公」，团团负责查资料、定参考方案、排大小节点、倒推每日计划、到点提醒。</div>')
    inner += '</div>'
    return inner

# ---- Page 3 记录详情（分支A） ----
def page_detail():
    inner = ''
    inner += ('<div class="nav" style="display:flex;align-items:center;gap:10px;margin:4px 14px 10px">'
              '<svg id="detail-back" viewBox="0 0 24 24" class="i22" style="stroke:var(--ink2);fill:none;stroke-width:1.8;cursor:pointer"><use href="#ic-back"/></svg>'
              '<div class="t15 b7">记录详情</div></div>')
    inner += ('<div class="c tint-p" style="margin:0 14px 12px;padding:13px 15px">'
              '<div class="row between"><div class="row" style="gap:7px;align-items:center">'
              '<span style="width:9px;height:9px;border-radius:50%;background:var(--peach);flex:none"></span>'
              '<div class="t15 b7">写作</div></div><span class="chip on">项目</span></div>'
              '<div class="row" style="gap:14px;margin-top:9px">'
              '<div class="t12 mut">⏱ 10:45–12:10</div>'
              '<div class="t12 mut">时长 <b class="num" style="color:var(--ink)">1h25m</b></div></div>'
              '<div class="row" style="gap:6px;margin-top:8px"><span class="chip">#上午</span><span class="chip">#专注</span></div>'
              '<div class="t12 mut" style="margin-top:8px">备注：写第 3 章初稿</div></div>')
    inner += ('<div class="sec"><h3>自定义补充</h3>'
              '<svg viewBox="0 0 24 24" class="i18" style="stroke:var(--ink3);fill:none;stroke-width:1.8;transform:rotate(90deg)"><use href="#ic-right"/></svg></div>')
    fields=[("产出结果","完成第 3 章初稿，约 1800 字，结构比昨天顺。","",""),
            ("遇到的问题","中段卡壳，参考资料不够，临时查了 20 分钟。","",""),
            ("情绪状态","","rose",'<div class="row" style="gap:7px;flex-wrap:wrap;margin-top:5px"><span class="chip r">平静</span><span class="chip p">专注</span></div>'),
            ("下一步行动","明天补案例，再润色开头两段。","","")]
    for k,v,col,vh in fields:
        cls=(' tint-%s'%col) if col else ""
        inner += ('<div class="c sm%s" style="margin:0 14px 9px;padding:11px 13px">'
            '<div class="t12 b6" style="color:var(--ink2)">%s</div>%s</div>'%(cls,k,vh if vh else '<div class="t13" style="margin-top:5px;line-height:1.55">%s</div>'%v))
    inner += ('<div class="c tint-s sm" style="margin:0 14px 11px;display:flex;gap:9px;align-items:center;padding:10px 12px">'
              '<span class="mk2"><svg viewBox="0 0 24 24" class="i14" style="stroke:var(--sage);fill:var(--sageS);stroke-width:1.5"><use href="#ic-leaf"/></svg></span>'
              '<div class="t11" style="line-height:1.5">这条记录已挂载自定义补充 · 时间轴会点亮小叶子标记</div></div>')
    inner += ('<div class="btn sm soft" style="margin:0 14px 11px;width:auto">写长复盘 →</div>')
    inner += ('<div class="btn" style="margin:4px 14px 14px">完成</div>')
    return inner

# ---- Page 4 备忘录 ----
def page_memo():
    inner = ''
    inner += ('<div class="row between" style="margin:4px 16px 10px;align-items:center">'
              '<div class="t17 b7">备忘录</div>'
              '<div class="btn sm soft memo-new" style="display:flex;align-items:center;gap:5px">'
              '<svg viewBox="0 0 24 24" class="i15" style="stroke:var(--peach);fill:none;stroke-width:1.9"><use href="#ic-edit"/></svg>'
              '<span>写一条</span></div></div>')
    inner += ('<div class="memo-urgent">'
              '<svg viewBox="0 0 24 24" class="i18" style="stroke:#fff;fill:none;stroke-width:1.9;flex:none"><use href="#ic-flag"/></svg>'
              '<div style="flex:1"><div class="row between"><div class="t13 b7" style="color:#fff">⏰ 紧迫 · 资料分析理论 8/8 前必须完成</div>'
              '<span class="t12" style="color:#FFE3D6">剩 1 天</span></div>'
              '<div class="t11" style="margin-top:3px;color:#FCE0D5">再不做将顺延「判断推理 8/10」节点，并吃掉 8/15 休息日。</div></div></div>')
    inner += ('<div class="row" style="gap:7px;margin:0 14px 12px;flex-wrap:wrap">'
              '<span class="chip memo-chip on" data-cat="all">全部</span><span class="chip memo-chip" data-cat="复盘">复盘</span>'
              '<span class="chip memo-chip" data-cat="风险">风险</span><span class="chip memo-chip" data-cat="计划">计划</span>'
              '<span class="chip memo-chip" data-cat="提醒">提醒</span><span class="chip memo-chip" data-cat="亮点">亮点</span></div>')
    cats=[("复盘","lilac"),("风险","clay"),("计划","peach"),("提醒","sage"),("亮点","butter")]
    catc={"lilac":("#6E5FA8","#F1EBFB"),"clay":("#C0533B","#FBEDE9"),"peach":("#B5643C","#FCF1EA"),"sage":("#5E8C6A","#EEF4EF"),"butter":("#B5962F","#FBF6E6")}
    memos={"复盘":[("8/5","8/5 复盘 · 完成情况",'<div class="ml"><div class="ml-i ok">程意(判断推理) 两大主菜全部拿下</div>'
                 '<div class="ml-i ok">图推 7/10 进度达标</div><div class="ml-i warn">warmup 三兄弟 连续 2 天崩（延 2）· 最大隐患</div>'
                 '<div class="ml-i warn">资料复盘 Day2 连续 2 天没做</div><div class="ml-cmp">对比 8/4 👆 明显提升</div></div>',"来自 8/5 每日计划"),
                ("8/6","半休日节奏",'<div class="ml"><div class="ml-i ok">早间紧凑 → 下午放空 → 晚间 1 任务 → 早睡</div><div class="ml-i">不追进度，只保底线</div></div>',"来自 8/6 每日计划")],
            "风险":[("8/6","8/6 风险预警",'<div class="ml"><div class="ml-i warn">warmup 三兄弟延 2 → 早间再崩进延 3 危险区</div>'
                 '<div class="ml-i warn">资料复盘 Day2 今晚最后机会 → 否则延 3 影响专项启动</div></div>',"关联：资料复盘Day2")],
            "计划":[("8/8","8/8 节点冲刺",'<div class="ml"><div class="ml-i">图推 7/10 → 8/7 做第 8 节 → 8/10 达标 ✅</div>'
                 '<div class="ml-i">程意 5+ 已达标 ✅</div><div class="ml-i warn">今日守半休，明后两天冲刺 8/8</div></div>',"来自 国考方案")],
            "提醒":[("8/6","用户留言 · 8/6 指令",'<div class="ml"><div class="ml-i">健身做三天休息一天 → 8/6 健身休息</div>'
                 '<div class="ml-i">可开始两位数×15 速算升级</div><div class="ml-i warn">第三天还没学完 → 申论进度需核实</div></div>',"来自 8/6 每日计划")],
            "亮点":[("8/5","8/5 亮点",'<div class="ml"><div class="ml-i ok">图推 7/10 + 程意 5/n 达成</div>'
                 '<div class="ml-i ok">8/8 节点：图推差 1 节（8/7 补）· 程意 5+ 已达标 ✅</div></div>',"来自 8/5 每日计划")]}
    mh=""
    for cat,col in cats:
        items=memos.get(cat,[])
        if not items: continue
        fg,bg=catc[col]
        mh += ('<div class="memo-sec-h"><span class="memo-dot" style="background:%s"></span>%s <span class="memo-cnt">%d</span></div>'%(fg,cat,len(items)))
        for date,title,body,link in items:
            mh += ('<div class="memo-card" data-cat="%s" style="border-left:4px solid %s">'
                '<div class="memo-top"><span class="memo-cat" style="background:%s;color:%s">%s</span>'
                '<span class="memo-date num">%s</span></div><div class="memo-title">%s</div><div class="memo-body">%s</div>'
                '<div class="memo-foot"><span class="memo-link">🔗 %s</span>'
                '<div class="memo-acts"><svg viewBox="0 0 24 24" class="i15" style="stroke:var(--ink3);fill:none;stroke-width:1.7"><use href="#ic-edit"/></svg>'
                '<svg viewBox="0 0 24 24" class="i15" style="stroke:var(--ink3);fill:none;stroke-width:1.7"><use href="#ic-trash"/></svg></div></div></div>'
                %(cat,fg,bg,fg,cat,date,title,body,link))
    inner += ('<div class="memo-list">%s</div>'%mh)
    return inner

# ---- Page 7 我的 ----
def page_me():
    inner = ''
    inner += ('<div class="me-head"><div class="t20 b7">我的</div>'
              '<svg viewBox="0 0 24 24" class="i20" style="stroke:var(--ink);fill:none;stroke-width:1.7"><use href="#ic-set"/></svg></div>')
    inner += ('<div class="c" style="margin:0 14px 12px;padding:13px 14px;display:flex;align-items:center;gap:12px">'
              '<svg viewBox="0 0 64 64" style="width:46px;height:46px;flex:none"><use href="#tt-bust"/></svg>'
              '<div style="flex:1"><div class="t16 b7">团团</div><div class="t11 mut3" style="margin-top:2px">你的时间规划搭子 · 已陪你 12 天</div></div>'
              '<svg viewBox="0 0 24 24" class="i16" style="stroke:var(--ink3);fill:none;stroke-width:2"><use href="#ic-right"/></svg></div>')
    inner += ('<div class="c" style="margin:0 14px 12px;padding:0;overflow:hidden"><div class="me-ai" data-toast="打开 AI 模块">'
              '<div class="me-ai-l"><div style="width:34px;height:34px;border-radius:10px;background:var(--peachS);display:flex;align-items:center;justify-content:center;flex:none">'
              '<svg viewBox="0 0 24 24" class="i18" style="stroke:var(--peach);fill:none;stroke-width:1.9"><use href="#ic-sparkle"/></svg></div>'
              '<div><div class="t14 b7">AI 模块</div><div class="t11 mut3" style="margin-top:1px">DeepSeek · 已启用 · 仅存本机</div></div></div>'
              '<svg viewBox="0 0 24 24" class="i15" style="stroke:var(--ink3);fill:none;stroke-width:2"><use href="#ic-right"/></svg></div></div>')
    grids=[("项目/标签","ic-tag","#FFF1EA","#E4885F"),("提醒设置","ic-bell","#F4EFFA","#A78CD6"),
           ("外观主题","ic-palette","#FFF8E7","#D4A843"),("数据备份","ic-cloud","#EDF5EE","#6FAE7B"),
           ("分类管理","ic-board","#F7F1EA","#B88D72"),("统计总结","ic-chart","#FBEFF3","#D67A9A"),
           ("计划","ic-target","#EAF3F7","#6BA3C7"),("行为链","ic-flag","#F7F1EA","#B88D72")]
    gh=""
    for nm,ic,bg,col in grids:
        gh += ('<div class="me-gitem" data-toast="打开 %s"><div class="me-gicon" style="background:%s">'
            '<svg viewBox="0 0 24 24" style="width:22px;height:22px;stroke:%s;fill:none;stroke-width:1.9"><use href="#%s"/></svg></div>'
            '<span class="me-gtxt">%s</span></div>'%(nm,bg,col,ic,nm))
    inner += ('<div class="c" style="margin:0 14px 12px;padding:14px"><div class="me-grid">%s</div></div>'%gh)
    def sect(title,rows):
        rh=""
        for ic,nm,sub in rows:
            rh += ('<div class="me-row" data-toast="打开 %s"><svg viewBox="0 0 24 24" class="i18" style="stroke:var(--ink2);fill:none;stroke-width:1.8;flex:none"><use href="#%s"/></svg>'
                '<div class="me-row-t"><div class="t13 b7">%s</div><div class="t11 mut3">%s</div></div>'
                '<svg viewBox="0 0 24 24" class="i15" style="stroke:var(--ink3);fill:none;stroke-width:2;flex:none"><use href="#ic-right"/></svg></div>'%(nm,ic,nm,sub))
        return ('<div class="me-sect"><div class="me-sect-title">%s</div><div class="me-sect-body">%s</div></div>'%(title,rh))
    inner += sect("快捷计时",[("ic-cal","小部件","在桌面查看今日时间块"),("ic-pin","悬浮窗","计时悬浮球与快捷操作"),
        ("ic-bell","通知栏","提醒样式与免打扰"),("ic-sparkle","快捷指令","Siri / 小爱 / 捷径接入"),("ic-wave","NFC","贴纸一碰开始计时")])
    inner += sect("其他",[("ic-bulb","意见反馈","遇到问题告诉我们"),("ic-book","帮助手册","功能说明与使用技巧"),("ic-heart","关于","版本 · 隐私 · 协议")])
    return inner

# ---- 开始记录浮窗（sheet） ----
def sheet_start():
    proj=[("生活","rose",[("吃饭",False),("休息",False),("睡觉",False),("家务",False),("洗漱",False),("刷牙",False)]),
          ("学习","lilac",[("学行测",True),("资料分析",True),("言语",True),("图推",True),("判断",True),("学申论",True),("学英语",True)]),
          ("工作","butter",[("家教",True),("写作",True)])]
    ph='<div class="pg-wrap">'
    for parent,col,subs in proj:
        ph += ('<div class="pg-parent" style="background:var(--%sS);color:var(--%s);border-color:var(--%s30)">'
            '<span>%s</span><svg viewBox="0 0 24 24" class="i12" style="stroke:currentColor;fill:none;stroke-width:2"><use href="#ic-edit"/></svg></div>'%(col,col,col,parent))
        ph += '<div class="pg-subs">'
        for sub,more in subs:
            on=" on" if sub=="资料分析" else ""
            m='<svg viewBox="0 0 24 24" class="i10" style="stroke:currentColor;fill:none;stroke-width:2"><use href="#ic-right"/></svg>' if more else ''
            ph += ('<div class="pg-sub%s" style="background:var(--%sS);color:var(--%s);border-color:var(--%s30)"><span>%s</span>%s</div>'%(on,col,col,col,sub,m))
        ph += '</div>'
    ph += '</div>'
    tags=["上午","专注","晚间","健康","复盘","冲刺"]
    th="".join('<span class="tg%s">%s</span>'%(" on" if t in ("上午","专注") else "",t) for t in tags)
    return ('<div class="grab"></div>'
        '<div class="row between" style="margin-bottom:4px"><div class="t17 b7">开始记录</div>'
        '<span class="t12 mut" style="color:var(--ink3)">轻点遮罩可关闭</span></div>'
        '<div class="row between" style="align-items:center;margin:10px 0 6px">'
        '<span class="t12 mut">项目（单选 · 点铅笔编辑）</span>'
        '<span class="manage-proj t11" style="color:var(--peach);font-weight:700">管理项目</span></div>%s'
        '<div class="row between" style="align-items:center;margin:14px 0 7px"><span class="t12 mut">标签（可多选）</span>'
        '<svg viewBox="0 0 24 24" class="i15" style="stroke:var(--peach);fill:none;stroke-width:1.8"><use href="#ic-edit"/></svg></div>'
        '<div class="tg-wrap">%s</div>'
        '<div class="t12 mut" style="margin:14px 0 4px">备注（可选）</div>'
        '<input placeholder="例如：写第 3 章" style="width:100%%;height:40px;border:1px solid var(--line2);border-radius:11px;padding:0 12px;font-size:13px;background:#FBF6F0;color:var(--ink)">'
        '<div class="row" style="gap:9px;margin-top:14px"><div class="btn sm ghost" id="start-cancel" style="flex:1">取消</div>'
        '<div class="btn sm" id="start-go" style="flex:1.3">开始</div></div>'%(ph,th))

# ---- AI 一句话浮窗（sheet） ----
def sheet_ai():
    entries=[("09:00","背单词 · 1h00m","lilac"),("14:00","写论文 · 2h00m","peach"),("20:00","跑步 · 40m","sage")]
    prev=""
    for t,lbl,col in entries:
        prev += ('<div class="li" style="padding:10px 2px"><span class="rad on" style="border-color:var(--%s);border-width:5.5px"></span>'
            '<div style="flex:1"><div class="t11 b6 num">%s</div><div class="t12" style="margin-top:1px">%s</div></div>'
            '<svg viewBox="0 0 24 24" class="i16" style="stroke:var(--sage);fill:none;stroke-width:2.2"><use href="#ic-check"/></svg></div>'%(col,t,lbl))
    return ('<div class="grab"></div>'
        '<div class="row between" style="margin-bottom:10px"><div class="row" style="gap:7px">'
        '<svg viewBox="0 0 24 24" class="i20" style="stroke:var(--peach);fill:none;stroke-width:1.7"><use href="#ic-sparkle"/></svg>'
        '<div class="t16 b7">跟 AI 说一句话</div></div><span class="t12 mut3">轻点遮罩关闭</span></div>'
        '<div class="row" style="gap:9px;margin-bottom:9px;align-items:center"><span class="t12 mut" style="width:40px;flex:none">加为</span>'
        '<div class="seg" style="flex:1"><div class="seg-on">计划</div><div>实际</div></div></div>'
        '<div class="row" style="gap:9px;margin-bottom:7px;align-items:center"><span class="t12 mut" style="width:40px;flex:none">日期</span>'
        '<div class="row" style="gap:6px;flex:1"><span class="chip on">今天 8/8</span><span class="chip">未来某天</span><span class="chip">过去某天</span></div></div>'
        '<input placeholder="指定日期（选未来/过去时填写，如 2026-08-10）" style="width:100%%;height:36px;border:1px solid var(--line2);border-radius:10px;padding:0 11px;font-size:12px;background:#FBF6F0;color:var(--ink);margin-bottom:10px">'
        '<div class="upzone" id="ai-up"><svg viewBox="0 0 24 24" class="i18"><use href="#ic-book"/></svg>'
        '<div style="flex:1"><div class="t13">上传你的计划文件 / 图片</div>'
        '<div class="t11" style="margin-top:1px">团团读取后自动识别各科老师、课时长、时间节点 → 生成参考方案</div></div>'
        '<svg viewBox="0 0 24 24" class="i16" style="stroke:var(--ink3);fill:none;stroke-width:2"><use href="#ic-right"/></svg></div>'
        '<div class="att" id="ai-att" style="display:none"><svg viewBox="0 0 24 24" class="i18" style="stroke:var(--peach);fill:none;stroke-width:1.8"><use href="#ic-book"/></svg>'
        '<div style="flex:1"><div class="nm">我的考公计划.docx</div><div class="sub">✓ 已识别 · 资料分析→花生十三 · 判断推理→钩不了沉 · 言语→欣说 · 申论→站长</div></div>'
        '<span class="ok">✓ 已读</span></div>'
        '<div class="chat"><div class="bubble me">明早9点背单词1小时，下午写论文2小时，晚上8点跑步40分钟</div>'
        '<div class="bubble ai"><svg viewBox="0 0 24 24" style="width:22px;height:22px;flex:none"><use href="#tt-hello"/></svg>'
        '<div class="t12" style="line-height:1.5">识别到 <b>3 条</b>，确认就加入计划 👇<br><span style="color:var(--ink2)">没识别对的，点右侧 ✓ 可去掉</span></div></div>'
        '<div class="bubble ai"><svg viewBox="0 0 24 24" style="width:22px;height:22px;flex:none"><use href="#tt-hello"/></svg>'
        '<div class="t12" style="line-height:1.5">根据你上传的「我的考公计划.docx」，已更新<b>参考方案</b>：把各科老师换成你写的（花生十三 / 钩不了沉 / 欣说 / 高照 / 站长 / 李梦娇）。<br>'
        '<span style="color:var(--ink2)">点「计划」板块 → 参考方案即可看到，团团据此重排每日配额。</span></div></div></div>'
        '<div class="list" style="border-top:1px solid var(--line);margin-top:4px">%s</div>'
        '<div class="row" style="gap:8px;margin-top:12px"><input placeholder="再跟团团说说想安排什么…" style="flex:1;height:40px;border:1px solid var(--line2);border-radius:11px;padding:0 12px;font-size:13px;background:#FBF6F0;color:var(--ink)">'
        '<div class="sendbtn"><svg viewBox="0 0 24 24" class="i18" style="stroke:#fff;fill:none;stroke-width:2"><use href="#ic-sparkle"/></svg></div></div>'
        '<div class="row" style="gap:9px;margin-top:13px"><div class="btn sm ghost" style="flex:1">再改改</div>'
        '<div class="btn sm" id="ai-add" style="flex:1.4">添加 3 条</div></div>'%prev)

# ============================ 组装 ============================
phone = ('<div class="phone">'
    + status_bar()
    + '<div class="screen">'
      + '<div class="page active" id="page-home">%s</div>' % page_home()
      + '<div class="page" id="page-plan">%s</div>' % page_plan()
      + '<div class="page" id="page-memo">%s</div>' % page_memo()
      + '<div class="page" id="page-me">%s</div>' % page_me()
      + '<div class="page" id="page-detail">%s</div>' % page_detail()
    + '</div>'
    + tabbar()
    + '<div class="mask" id="mask-start"></div>'
    + '<div class="sheet" id="sheet-start">%s</div>' % sheet_start()
    + '<div class="mask" id="mask-ai"></div>'
    + '<div class="sheet" id="sheet-ai">%s</div>' % sheet_ai()
    + '<div id="toast"></div>'
    + '</div>')

head = ('<!DOCTYPE html><html lang="zh-CN"><head><meta charset="UTF-8">'
    '<meta name="viewport" content="width=device-width,initial-scale=1">'
    '<title>时间创作家 · 时间日志+扩展层 · 可点击原型</title>'
    '<link rel="stylesheet" href="../assets/design-system.css">'
    '<style>%s%s</style></head><body>' % (COMP_CSS, SHELL_CSS))

JS = """
document.addEventListener('DOMContentLoaded', function(){
  function go(id){ document.querySelectorAll('.page').forEach(function(p){ p.classList.toggle('active', p.id==='page-'+id); });
    document.querySelectorAll('.tab').forEach(function(t){ t.classList.toggle('on', t.getAttribute('data-go')==='page-'+id); });
    closeAll(); }
  function openSheet(n){ var m=document.getElementById('mask-'+n), s=document.getElementById('sheet-'+n); if(m)m.classList.add('show'); if(s)s.classList.add('show'); }
  function closeAll(){ ['start','ai'].forEach(function(n){ var m=document.getElementById('mask-'+n), s=document.getElementById('sheet-'+n); if(m)m.classList.remove('show'); if(s)s.classList.remove('show'); }); }
  function toast(msg){ var t=document.getElementById('toast'); t.textContent=msg; t.classList.add('show'); clearTimeout(t._t); t._t=setTimeout(function(){ t.classList.remove('show'); },1600); }
  document.querySelectorAll('.tab').forEach(function(t){ t.addEventListener('click', function(){ var g=t.getAttribute('data-go'); if(g) go(g.replace('page-','')); }); });
  var add=document.getElementById('tab-add'); if(add) add.addEventListener('click', function(){ openSheet('start'); });
  document.querySelectorAll('.mask').forEach(function(m){ m.addEventListener('click', function(){ closeAll(); }); });
  var ap=document.getElementById('ai-pill'); if(ap) ap.addEventListener('click', function(){ openSheet('ai'); });
  document.querySelectorAll('.go-detail').forEach(function(b){ b.addEventListener('click', function(){ go('detail'); }); });
  var db=document.getElementById('detail-back'); if(db) db.addEventListener('click', function(){ go('home'); });
  document.querySelectorAll('#sheet-start .pg-sub').forEach(function(el){ el.addEventListener('click', function(){ var s=el.parentElement.children; for(var i=0;i<s.length;i++) s[i].classList.remove('on'); el.classList.add('on'); }); });
  document.querySelectorAll('#sheet-start .tg').forEach(function(el){ el.addEventListener('click', function(){ el.classList.toggle('on'); }); });
  var sg=document.getElementById('start-go'); if(sg) sg.addEventListener('click', function(){ toast('已开始计时 · 记录中…'); closeAll(); });
  var sc=document.getElementById('start-cancel'); if(sc) sc.addEventListener('click', function(){ closeAll(); });
  document.querySelectorAll('#sheet-start .pg-parent, #sheet-start .manage-proj, #plan-up').forEach(function(el){ el.addEventListener('click', function(){ toast('编辑（演示）'); }); });
  var aup=document.getElementById('ai-up'); if(aup) aup.addEventListener('click', function(){ var a=document.getElementById('ai-att'); if(a) a.style.display='flex'; toast('已选择文件 · 团团识别中…'); });
  document.querySelectorAll('#sheet-ai .li .rad').forEach(function(el){ el.addEventListener('click', function(){ el.classList.toggle('on'); el.parentElement.style.opacity = el.classList.contains('on')?'1':'.4'; }); });
  var aa=document.getElementById('ai-add'); if(aa) aa.addEventListener('click', function(){ toast('已添加 3 条到计划'); closeAll(); });
  document.querySelectorAll('.plan-page .vt').forEach(function(v){});
  document.querySelectorAll('.vt').forEach(function(v){ v.addEventListener('click', function(){ document.querySelectorAll('.vt').forEach(function(x){ x.classList.remove('on'); }); v.classList.add('on'); var t=v.getAttribute('data-panel'); document.querySelectorAll('.plan-panel').forEach(function(p){ p.style.display=(p.id==='panel-'+t)?'block':'none'; }); }); });
  document.querySelectorAll('.ref-edit').forEach(function(el){ el.addEventListener('click', function(e){ e.stopPropagation(); var card=el.closest('.ref'); var name=card.querySelector('.t14').textContent; var v=card.querySelector('.ref-grid .v'); var nv=prompt('修改「'+name+'」的参考方案（老师 / 单节时长 / 每日配额）：', v.textContent); if(nv!==null){ v.textContent=nv; toast('已更新参考方案'); } }); });
  document.querySelectorAll('.day-item .clbox').forEach(function(el){ el.addEventListener('click', function(){ el.classList.toggle('on'); }); });
  document.querySelectorAll('.memo-chip').forEach(function(c){ c.addEventListener('click', function(){ document.querySelectorAll('.memo-chip').forEach(function(x){ x.classList.remove('on'); }); c.classList.add('on'); var cat=c.getAttribute('data-cat'); document.querySelectorAll('.memo-card').forEach(function(card){ card.style.display=(cat==='all'||card.getAttribute('data-cat')===cat)?'':'none'; }); }); });
  document.querySelectorAll('.memo-new').forEach(function(b){ b.addEventListener('click', function(){ toast('打开新建备忘录'); }); });
  document.querySelectorAll('.memo-card .memo-acts svg').forEach(function(s){ s.addEventListener('click', function(e){ e.stopPropagation(); toast('操作（演示）'); }); });
  document.querySelectorAll('.me-gitem, .me-row, .me-ai').forEach(function(el){ el.addEventListener('click', function(){ toast(el.getAttribute('data-toast')||'打开（演示）'); }); });
});
"""

html = head + sprite + ('<div class="board"><div class="board-head">'
    '<svg class="bh-logo" viewBox="0 0 64 64"><use href="#logo-mark"/></svg>'
    '<div class="bh-t"><h1>时间创作家 · 时间日志 + 扩展层</h1>'
    '<p>TIME MAKER — 可点击原型（单手机壳 · 导航/浮窗/计划主板/备忘录 真实交互）</p></div>'
    '<div class="bh-meta">'
    '<span class="tagline"><span class="sw" style="background:var(--peach)"></span>底部导航 5 项真切换</span>'
    '<span class="tagline"><span class="sw" style="background:var(--lilac)"></span>＋ 弹出「开始记录」浮窗</span>'
    '<span class="tagline"><span class="sw" style="background:var(--sage)"></span>AI 浮窗：上传识别 + 勾选添加</span>'
    '<span class="tagline"><span class="sw" style="background:var(--clay)"></span>计划主板：子tab切换 / 参考方案编辑 / 节点卡死 / 日计划打勾</span>'
    '<span class="tagline"><span class="sw" style="background:var(--butter)"></span>备忘录：分类筛选 / 新建</span>'
    '</div></div><div class="grid3">'
    + '<figure class="slot">%s<figcaption class="cap"><b>交互原型</b><span>单手机壳 · 直接点</span></figcaption></figure>' % phone
    + '</div></div>'
    + '<script>%s</script>' % JS
    + '</body></html>')

os.makedirs("log-prototype", exist_ok=True)
open("log-prototype/interactive.html", "w", encoding="utf-8").write(html)
print("written log-prototype/interactive.html", len(html), "bytes")
