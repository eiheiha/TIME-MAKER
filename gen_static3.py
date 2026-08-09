# -*- coding: utf-8 -*-
import re, os

HP = "pages/05-home.html"
_s = open(HP, encoding="utf-8").read()
sprite = re.search(r'(<svg width="0" height="0".*?</svg>)', _s, re.S).group(1)

def status_bar():
    return ('<div class="sb"><span>9:41</span>'
            '<span class="r"><svg viewBox="0 0 24 24" class="i14" style="stroke:var(--ink);fill:none;stroke-width:1.6"><use href="#ic-wifi"/></svg>'
            '<svg viewBox="0 0 24 24" class="i14" style="stroke:var(--ink);fill:none;stroke-width:1.6"><use href="#ic-batt"/></svg></span></div>')

def tabbar(active):
    tabs = [("home", "日", "p-home"), ("target", "计划", "p-plan"),
            ("+", "", "p-add"), ("txt", "备忘", "p-memo"),
            ("me", "我的", "p-me")]
    out = ""
    for t in tabs:
        if t[0] == "+":
            out += ('<div class="tab-add"><svg viewBox="0 0 24 24" style="stroke:#fff;fill:none;stroke-width:2.1">'
                    '<use href="#ic-plus"/></svg></div>')
        else:
            ic, name, go = t
            on = " on" if go == active else ""
            out += ('<div class="tab%s"><svg viewBox="0 0 24 24"><use href="#ic-%s"/></svg>'
                    '<span>%s</span><span class="dot"></span></div>' % (on, ic, name))
    return '<div class="tabbar">%s</div>' % out

# ---------------- Page 1: 首页双列 ----------------
def p_home():
    inner = ''
    inner += ('<div class="c" style="margin:0 14px 12px;padding:14px 15px">'
              '<div class="row between">'
              '<div><div class="t20 b7">今天 · 8月8日 周六</div>'
              '<div class="t11 mut3" style="margin-top:3px">农历六月廿五 · 2026 第 32 周</div></div>'
              '<span class="chip p">专注日</span></div>'
              '<div class="row" style="gap:16px;margin-top:12px">'
              '<div class="t12 mut">计划 <b class="num" style="color:var(--ink)">7h20m</b></div>'
              '<div class="t12 mut">实际 <b class="num" style="color:var(--ink)">5h48m</b></div>'
              '<div class="t12 mut">偏差 <b class="num" style="color:var(--clay)">−1h32m</b></div>'
              '</div></div>')
    inner += ('<div class="c tint-p sm" style="margin:0 14px 12px;display:flex;gap:10px;align-items:center;padding:11px 13px">'
              '<svg viewBox="0 0 64 64" style="width:38px;height:38px;flex:none"><use href="#tt-hello"/></svg>'
              '<div class="t12" style="line-height:1.55">团团：今天排了 6 段，已完成 4 段。<br>'
              '<span style="color:var(--ink2)">下午「运动」还没动静，要现在开始吗？</span></div></div>')
    inner += ('<div class="ai-pill">'
              '<svg viewBox="0 0 24 24" class="i16" style="stroke:var(--peach);fill:none;stroke-width:1.8"><use href="#ic-sparkle"/></svg>'
              '<span class="t12 b6">跟 AI 说一句话，生成计划</span>'
              '<svg viewBox="0 0 24 24" class="i16" style="stroke:var(--ink3);fill:none;stroke-width:2"><use href="#ic-right"/></svg>'
              '</div>')
    inner += ('<div class="row between" style="margin:6px 18px 9px">'
              '<span class="t12 b6" style="color:var(--ink2);letter-spacing:.05em">计划 PLAN</span>'
              '<span class="t12 b6" style="color:var(--ink2);letter-spacing:.05em">实际 ACTUAL</span></div>')
    plan_blocks = [
        ("09:00–10:30", "阅读 · 1h30m", "lilac"),
        ("10:45–12:10", "写作 · 1h25m", "peach"),
        ("14:00–16:00", "工作 · 2h00m", "butter"),
        ("16:00–17:30", "运动 · 1h30m", "sage"),
        ("19:30–21:30", "学习 · 2h00m", "lilac"),
    ]
    actual_blocks = [
        ("09:05–10:20", "阅读 · 1h15m", "lilac", True, False),
        ("10:45–12:10", "写作 · 1h25m", "peach", True, True),
        ("14:30–16:10", "工作 · 1h40m", "butter", True, False),
        ("16:00–17:30", "运动 · 未记录", "sage", False, False),
        ("—", "学习 · 待开始", "lilac", False, False),
    ]
    def plan_blk(t, lbl, col):
        return ('<div class="blk plan" style="border-left:4px solid var(--%s)">'
                '<div class="t11 b6 num">%s</div><div class="t12" style="margin-top:2px">%s</div></div>' % (col, t, lbl))
    def act_blk(t, lbl, col, done, has_custom):
        if not done:
            return ('<div class="blk none"><div class="t11 mut3 num">%s</div>'
                    '<div class="t11 mut3" style="margin-top:2px">%s</div></div>' % (t, lbl))
        mk = ('<span class="mk"><svg viewBox="0 0 24 24" class="i13" style="stroke:var(--sage);fill:var(--sageS);stroke-width:1.5">'
              '<use href="#ic-leaf"/></svg></span>') if has_custom else ''
        return ('<div class="blk act tint-%s" style="border-left:4px solid var(--%s)">'
                '<div class="row between"><div class="t11 b6 num">%s</div>'
                '<svg viewBox="0 0 24 24" class="i15" style="stroke:var(--sage);fill:none;stroke-width:2.2">'
                '<use href="#ic-check"/></svg></div>'
                '<div class="t12" style="margin-top:2px">%s</div>%s</div>' % (col, col, t, lbl, mk))
    plan_html = "".join(plan_blk(*b) for b in plan_blocks)
    act_html = "".join(act_blk(*b) for b in actual_blocks)
    inner += ('<div class="dual"><div class="col">%s</div><div class="col">%s</div></div>' % (plan_html, act_html))
    inner += ('<div class="row" style="gap:7px;margin:11px 18px 0;align-items:center">'
              '<span class="mk2"><svg viewBox="0 0 24 24" class="i13" style="stroke:var(--sage);fill:var(--sageS);stroke-width:1.5"><use href="#ic-leaf"/></svg></span>'
              '<span class="t11 mut3">含自定义补充的记录</span></div>')
    screen = ('<div class="screen">%s</div>' % inner) + tabbar("p-home")
    return ('<div class="phone">%s%s</div>' % (status_bar(), screen))

# ---------------- Page 2: 开始记录浮窗 ----------------
def p_start():
    backdrop = ('<div class="screen" style="filter:brightness(.97)">'
                '<div class="c" style="margin:14px;padding:14px 15px">'
                '<div class="t20 b7">今天 · 8月8日 周六</div>'
                '<div class="t11 mut3" style="margin-top:3px">农历六月廿五 · 2026 第 32 周</div></div>'
                '<div style="margin:0 14px;height:300px;border-radius:16px;background:#F4ECE4;border:1px dashed var(--line2)"></div>'
                '</div>')
    # 项目：小标签网格，可编辑，带子项目
    proj_groups = [
      ("生活", "rose", [("吃饭",False),("休息",False),("睡觉",False),("家务",False),("洗漱",False),("刷牙",False)]),
      ("学习", "lilac", [("学行测",True),("资料分析",True),("言语",True),("图推",True),("判断",True),("学申论",True),("学英语",True)]),
      ("工作", "butter", [("家教",True),("写作",True)]),
    ]
    proj_html = '<div class="pg-wrap">'
    for parent, col, subs in proj_groups:
        proj_html += ('<div class="pg-parent" style="background:var(--%sS);color:var(--%s);border-color:var(--%s30)">'
                      '<span>%s</span><svg viewBox="0 0 24 24" class="i12" style="stroke:currentColor;fill:none;stroke-width:2">'
                      '<use href="#ic-edit"/></svg></div>' % (col, col, col, parent))
        proj_html += '<div class="pg-subs">'
        for sub, has_more in subs:
            on = " on" if sub == "资料分析" else ""
            more = '<svg viewBox="0 0 24 24" class="i10" style="stroke:currentColor;fill:none;stroke-width:2"><use href="#ic-right"/></svg>' if has_more else ''
            proj_html += ('<div class="pg-sub%s" style="background:var(--%sS);color:var(--%s);border-color:var(--%s30)">'
                          '<span>%s</span>%s</div>' % (on, col, col, col, sub, more))
        proj_html += '</div>'
    proj_html += '</div>'
    tags = ["上午","专注","晚间","健康","复盘","冲刺"]
    tag_html = "".join('<span class="tg%s">%s</span>' % (" on" if t in ("上午","专注") else "", t) for t in tags)
    sheet = ('<div class="sheetmask"></div>'
             '<div class="sheet">'
             '<div class="grab"></div>'
             '<div class="row between" style="margin-bottom:4px">'
             '<div class="t17 b7">开始记录</div>'
             '<span class="t12 mut" style="color:var(--ink3)">轻点遮罩可关闭</span>'
             '</div>'
             '<div class="row between" style="align-items:center;margin:10px 0 6px">'
             '<span class="t12 mut">项目（单选 · 点铅笔编辑）</span>'
             '<span class="t11" style="color:var(--peach);font-weight:700">管理项目</span></div>'
             '%s'
             '<div class="row between" style="align-items:center;margin:14px 0 7px">'
             '<span class="t12 mut">标签（可多选）</span>'
             '<svg viewBox="0 0 24 24" class="i15" style="stroke:var(--peach);fill:none;stroke-width:1.8"><use href="#ic-edit"/></svg></div>'
             '<div class="tg-wrap">%s</div>'
             '<div class="t12 mut" style="margin:14px 0 4px">备注（可选）</div>'
             '<input placeholder="例如：写第 3 章" style="width:100%%;height:40px;border:1px solid var(--line2);'
             'border-radius:11px;padding:0 12px;font-size:13px;background:#FBF6F0;color:var(--ink)">'
             '<div class="row" style="gap:9px;margin-top:14px">'
             '<div class="btn sm ghost" style="flex:1">取消</div>'
             '<div class="btn sm" style="flex:1.3">开始</div></div>'
             '</div>')
    return ('<div class="phone">%s%s%s</div>' % (status_bar(), backdrop, sheet % (proj_html, tag_html)))

# ---------------- Page 3: 记录详情（分支A） ----------------
def p_detail():
    inner = ''
    inner += ('<div class="c tint-p" style="margin:0 14px 12px;padding:13px 15px">'
              '<div class="row between"><div class="row" style="gap:7px;align-items:center">'
              '<span style="width:9px;height:9px;border-radius:50%;background:var(--peach);flex:none"></span>'
              '<div class="t15 b7">写作</div></div>'
              '<span class="chip on">项目</span></div>'
              '<div class="row" style="gap:14px;margin-top:9px">'
              '<div class="t12 mut">⏱ 10:45–12:10</div>'
              '<div class="t12 mut">时长 <b class="num" style="color:var(--ink)">1h25m</b></div></div>'
              '<div class="row" style="gap:6px;margin-top:8px">'
              '<span class="chip">#上午</span><span class="chip">#专注</span></div>'
              '<div class="t12 mut" style="margin-top:8px">备注：写第 3 章初稿</div></div>')
    inner += ('<div class="sec"><h3>自定义补充</h3>'
              '<svg viewBox="0 0 24 24" class="i18" style="stroke:var(--ink3);fill:none;stroke-width:1.8;transform:rotate(90deg)"><use href="#ic-right"/></svg></div>')
    fields = [
        ("产出结果", "完成第 3 章初稿，约 1800 字，结构比昨天顺。"),
        ("遇到的问题", "中段卡壳，参考资料不够，临时查了 20 分钟。"),
        ("情绪状态", "平静 · 专注", "rose"),
        ("下一步行动", "明天补案例，再润色开头两段。"),
    ]
    for k, v, *rest in fields:
        col = rest[0] if rest else ""
        col_cls = (' tint-%s' % col) if col else ""
        v_html = ('<div class="row" style="gap:7px;flex-wrap:wrap;margin-top:5px"><span class="chip r">平静</span><span class="chip p">专注</span></div>'
                  if k == "情绪状态" else '<div class="t13" style="margin-top:5px;line-height:1.55">%s</div>' % v)
        inner += ('<div class="c sm%s" style="margin:0 14px 9px;padding:11px 13px">'
                  '<div class="t12 b6" style="color:var(--ink2)">%s</div>%s</div>'
                  % (col_cls, k, v_html))
    inner += ('<div class="c tint-s sm" style="margin:0 14px 11px;display:flex;gap:9px;align-items:center;padding:10px 12px">'
              '<span class="mk2"><svg viewBox="0 0 24 24" class="i14" style="stroke:var(--sage);fill:var(--sageS);stroke-width:1.5"><use href="#ic-leaf"/></svg></span>'
              '<div class="t11" style="line-height:1.5">这条记录已挂载自定义补充 · 时间轴会点亮小叶子标记</div></div>')
    inner += ('<div class="btn sm soft" style="margin:0 14px 11px;width:auto">写长复盘 →</div>')
    inner += ('<div class="btn" style="margin:4px 14px 14px">完成</div>')
    nav = ('<div class="nav"><svg viewBox="0 0 24 24" class="i20" style="stroke:var(--ink2);fill:none;stroke-width:1.8"><use href="#ic-back"/></svg>'
           '<div class="t">记录详情</div>'
           '<div class="rt"><svg viewBox="0 0 24 24" class="i20" style="stroke:var(--ink2);fill:none;stroke-width:1.8"><use href="#ic-more"/></svg></div></div>')
    return ('<div class="phone">%s%s<div class="screen">%s</div></div>' % (status_bar(), nav, inner))

# ---------------- Page 4: 跟 AI 说一句话（计划浮窗） ----------------
def p_ai():
    backdrop = ('<div class="screen" style="filter:brightness(.97)">'
                '<div class="c" style="margin:14px;padding:14px 15px">'
                '<div class="t20 b7">今天 · 8月8日 周六</div>'
                '<div class="t11 mut3" style="margin-top:3px">农历六月廿五 · 2026 第 32 周</div></div>'
                '<div class="ai-pill" style="margin:0 14px 12px">'
                '<svg viewBox="0 0 24 24" class="i16" style="stroke:var(--peach);fill:none;stroke-width:1.8"><use href="#ic-sparkle"/></svg>'
                '<span class="t12 b6">跟 AI 说一句话，生成今日计划</span>'
                '<svg viewBox="0 0 24 24" class="i16" style="stroke:var(--ink3);fill:none;stroke-width:2"><use href="#ic-right"/></svg></div>'
                '<div style="margin:0 14px;height:280px;border-radius:16px;background:#F4ECE4;border:1px dashed var(--line2)"></div>'
                '</div>')
    entries = [
        ("09:00", "背单词 · 1h00m", "lilac"),
        ("14:00", "写论文 · 2h00m", "peach"),
        ("20:00", "跑步 · 40m", "sage"),
    ]
    prev = ""
    for t, lbl, col in entries:
        prev += ('<div class="li" style="padding:10px 2px">'
                 '<span class="rad on" style="border-color:var(--%s);border-width:5.5px"></span>'
                 '<div style="flex:1"><div class="t11 b6 num">%s</div>'
                 '<div class="t12" style="margin-top:1px">%s</div></div>'
                 '<svg viewBox="0 0 24 24" class="i16" style="stroke:var(--sage);fill:none;stroke-width:2.2"><use href="#ic-check"/></svg>'
                 '</div>' % (col, t, lbl))
    sheet = ('<div class="sheetmask"></div>'
             '<div class="sheet" style="padding-bottom:18px">'
             '<div class="grab"></div>'
             '<div class="row between" style="margin-bottom:10px">'
             '<div class="row" style="gap:7px"><svg viewBox="0 0 24 24" class="i20" style="stroke:var(--peach);fill:none;stroke-width:1.7"><use href="#ic-sparkle"/></svg>'
             '<div class="t16 b7">跟 AI 说一句话</div></div>'
             '<span class="t12 mut3">轻点遮罩关闭</span></div>'
             '<div class="row" style="gap:9px;margin-bottom:9px;align-items:center">'
             '<span class="t12 mut" style="width:40px;flex:none">加为</span>'
             '<div class="seg" style="flex:1">'
             '<div class="seg-on">计划</div><div>实际</div></div></div>'
             '<div class="row" style="gap:9px;margin-bottom:7px;align-items:center">'
             '<span class="t12 mut" style="width:40px;flex:none">日期</span>'
             '<div class="row" style="gap:6px;flex:1">'
             '<span class="chip on">今天 8/8</span><span class="chip">未来某天</span><span class="chip">过去某天</span>'
             '</div></div>'
             '<input placeholder="指定日期（选未来/过去时填写，如 2026-08-10）" style="width:100%;height:36px;border:1px solid var(--line2);'
             'border-radius:10px;padding:0 11px;font-size:12px;background:#FBF6F0;color:var(--ink);margin-bottom:10px">'
             '<div class="upzone">'
             '<svg viewBox="0 0 24 24" class="i18"><use href="#ic-book"/></svg>'
             '<div style="flex:1"><div class="t13">上传你的计划文件 / 图片</div>'
             '<div class="t11" style="margin-top:1px">团团读取后自动识别各科老师、课时长、时间节点 → 生成参考方案</div></div>'
             '<svg viewBox="0 0 24 24" class="i16" style="stroke:var(--ink3);fill:none;stroke-width:2"><use href="#ic-right"/></svg></div>'
             '<div class="att">'
             '<svg viewBox="0 0 24 24" class="i18" style="stroke:var(--peach);fill:none;stroke-width:1.8"><use href="#ic-book"/></svg>'
             '<div style="flex:1"><div class="nm">我的考公计划.docx</div>'
             '<div class="sub">✓ 已识别 · 资料分析→花生十三 · 判断推理→钩不了沉 · 言语→欣说 · 申论→站长</div></div>'
             '<span class="ok">✓ 已读</span></div>'
             '<div class="chat">'
             '<div class="bubble me">明早9点背单词1小时，下午写论文2小时，晚上8点跑步40分钟</div>'
             '<div class="bubble ai"><svg viewBox="0 0 24 24" style="width:22px;height:22px;flex:none"><use href="#tt-hello"/></svg>'
             '<div class="t12" style="line-height:1.5">识别到 <b>3 条</b>，确认就加入计划 👇<br><span style="color:var(--ink2)">没识别对的，点右侧 ✓ 可去掉</span></div></div>'
             '<div class="bubble ai"><svg viewBox="0 0 24 24" style="width:22px;height:22px;flex:none"><use href="#tt-hello"/></svg>'
             '<div class="t12" style="line-height:1.5">根据你上传的「我的考公计划.docx」，已更新<b>参考方案</b>：把各科老师换成你写的（花生十三 / 钩不了沉 / 欣说 / 高照 / 站长 / 李梦娇）。<br>'
             '<span style="color:var(--ink2)">点「计划」板块 → 参考方案即可看到，团团据此重排每日配额。</span></div></div>'
             '</div>'
             '<div class="list" style="border-top:1px solid var(--line);margin-top:4px">%s</div>'
             '<div class="row" style="gap:8px;margin-top:12px">'
             '<input placeholder="再跟团团说说想安排什么…" style="flex:1;height:40px;border:1px solid var(--line2);'
             'border-radius:11px;padding:0 12px;font-size:13px;background:#FBF6F0;color:var(--ink)">'
             '<div class="sendbtn"><svg viewBox="0 0 24 24" class="i18" style="stroke:#fff;fill:none;stroke-width:2"><use href="#ic-sparkle"/></svg></div>'
             '</div>'
             '<div class="row" style="gap:9px;margin-top:13px">'
             '<div class="btn sm ghost" style="flex:1">再改改</div>'
             '<div class="btn sm" style="flex:1.4">添加 3 条</div></div>'
             '</div>')
    return ('<div class="phone">%s%s%s</div>' % (status_bar(), backdrop, sheet))

# ---------------- Page 5: 计划主板（参考方案 / 资料 / 节点 / 计划） ----------------
def p_plan():
    inner = ''
    # 宏观目标 banner —— 一句话启动
    inner += ('<div class="c macro" style="margin:0 14px 10px;padding:14px">'
              '<div class="row between">'
              '<div class="row" style="gap:9px">'
              '<svg viewBox="0 0 24 24" style="width:36px;height:36px;flex:none"><use href="#tt-bust"/></svg>'
              '<div><div class="t15 b7">考公 · 一句话启动</div>'
              '<div class="t11 mut3" style="margin-top:2px">你说「我要考公」，团团已查资料并排出全部计划</div></div></div>'
              '<span class="chip" style="background:var(--lilacS);color:#6E5FA8;border-color:#E0D6F2">进行中</span></div>'
              '<div class="row" style="gap:16px;margin-top:13px">'
              '<div><div class="t11 mut3">最近目标</div><div class="t14 b7" style="margin-top:2px">国考 11/29</div></div>'
              '<div><div class="t11 mut3">国考倒计时</div><div class="t14 b7 num" style="margin-top:2px;color:var(--clay)">113 天</div></div>'
              '<div><div class="t11 mut3">广东/陕西考</div><div class="t14 b7 num" style="margin-top:2px">12月/3月</div></div>'
              '</div>'
              '<div class="btn sm soft" style="margin-top:12px;width:100%">让团团重新规划 / 调整方案</div>'
              '</div>')
    # 计划板块 · 上传入口（重要：与 AI 浮窗同源）
    inner += ('<div class="upzone" style="margin:0 14px 10px">'
              '<svg viewBox="0 0 24 24" class="i18"><use href="#ic-book"/></svg>'
              '<div style="flex:1"><div class="t13">上传你的计划文件 / 图片</div>'
              '<div class="t11" style="margin-top:1px">团团读取后自动识别各科老师、课时长、时间节点 → 更新下方参考方案</div></div>'
              '<svg viewBox="0 0 24 24" class="i16" style="stroke:var(--ink3);fill:none;stroke-width:2"><use href="#ic-right"/></svg></div>')
    # 子 tab（点哪个看哪个；静态全展开供预览）
    inner += ('<div class="row subtabs" style="margin:0 14px 10px">'
              '<span class="vt on">参考方案</span><span class="vt">资料</span>'
              '<span class="vt">节点</span><span class="vt">计划</span></div>')

    # ===== 参考方案（核心：先定方案，再生成每日计划） =====
    inner += ('<div class="sec"><h3>参考方案 · 先定方案，再生成每日计划</h3>'
              '<span class="t11 mut3">团团按「我要考公」聚合课程，可随时改</span></div>')
    subjects = [
      ("资料分析", "高照 · 资料分析（3+2 实战班 16 节）", "约 1.5–2.5h/节", "16 节 + 夸夸刷 12 章 + 超大杯 100 篇", "理论第 8–16 节 → 8/15 前完 + 夸夸刷每日", "夸夸刷 / 真题", "lilac"),
      ("判断推理", "花生十三(逻辑)+刘义恒(图推)+程意(定义类比)", "约 2–3h/节", "逻辑 12 节 + 图推 10 节 + 定义类比", "图推 7/10 → 8/10 达标；程意进行中", "真题 / 模块专项", "peach"),
      ("言语理解", "张弓 · 方法精讲（已完成✅）", "约 40 分钟/节", "12 节 ✅ 已完成", "每日 40 题保温", "真题 / 成语积累", "butter"),
      ("申论", "白鹭(小题)+袁东(大作文)", "约 1h/节", "小题 40 节 + 大作文 19 节", "小题精读进行中；大作文后期", "范文库 / 半月谈", "sage"),
      ("数量关系", "花生(数量)+小p老师(数推)", "约 1.5h/节", "数量 22 节 + 数推 29h", "8/9 启动；每日 1 节 + 速算", "真题 / 速算", "rose"),
      ("常识/政治", "超格 · 政治早自习 + 常识", "约 20 分钟/节", "政治 28 节 + 常识 14 节", "每日 20min 保温（早自习）", "时政月刊", "lilac"),
    ]
    refhtml = ""
    for name, course, dur, total, quota, bank, col in subjects:
        refhtml += ('<div class="ref" style="border-left:4px solid var(--%s)">'
                    '<div class="row between" style="align-items:center">'
                    '<div class="t14 b7">%s</div>'
                    '<span class="ref-edit"><svg viewBox="0 0 24 24" class="i13" style="stroke:#fff;fill:none;stroke-width:1.8">'
                    '<use href="#ic-edit"/></svg>编辑</span></div>'
                    '<div class="ref-grid">'
                    '<div><span class="k">课程</span><span class="v">%s</span></div>'
                    '<div><span class="k">单节时长</span><span class="v">%s</span></div>'
                    '<div><span class="k">总节数</span><span class="v">%s</span></div>'
                    '<div><span class="k">每日配额</span><span class="v b6" style="color:var(--clay)">%s</span></div>'
                    '</div>'
                    '<div class="ref-bank"><span class="k">题库 / 资料</span> %s</div>'
                    '<div class="ref-foot">依据此方案，团团自动生成每日计划 →</div>'
                    '</div>' % (col, name, course, dur, total, quota, bank))
    inner += ('<div class="ref-wrap">%s</div>' % refhtml)
    inner += ('<div class="c tint-p sm" style="margin:0 14px 12px;display:flex;gap:9px;align-items:center;padding:10px 12px">'
              '<span class="mk2"><svg viewBox="0 0 24 24" class="i14" style="stroke:var(--sage);fill:var(--sageS);stroke-width:1.5"><use href="#ic-leaf"/></svg></span>'
              '<div class="t11" style="line-height:1.5">换老师或调整课时长，<b>每日计划会随之重算</b>。例如资料分析换老师 → 单节时长与结束时间改变 → 团团重排后续节点。</div></div>')

    # ===== 资料（团团查的 + 用户可加 / 可改） =====
    inner += ('<div class="sec"><h3>团团查到的资料</h3>'
              '<span class="t11 mut3">联网核实 · 点「编辑」可纠错 · 也能加你自己的</span></div>')
    res = [
      ("国考 · 2027", "公告 10/14｜报名 10/15–24｜笔试 11/29", "科目：行测(6模块)+申论｜70% 岗位面向应届", "lilac"),
      ("广东省考 · 2027", "公告年底｜笔试 12 月上旬（单招省）", "科目：行测+申论｜与国考不冲突可兼报", "peach"),
      ("陕西省考 · 2027", "公告年初｜笔试 3 月中旬（多省联考）", "科目：行测+申论｜与国考不冲突可兼报", "butter"),
    ]
    rhtml = ""
    for name, tl, sub, col in res:
        rhtml += ('<div class="res" style="border-left:4px solid var(--%s)">'
                  '<div class="row between" style="align-items:center">'
                  '<div class="t13 b7">%s</div>'
                  '<span class="res-edit"><svg viewBox="0 0 24 24" class="i13" style="stroke:var(--ink2);fill:none;stroke-width:1.8">'
                  '<use href="#ic-edit"/></svg>编辑</span></div>'
                  '<div class="t12" style="margin-top:5px;line-height:1.5"><b style="color:var(--ink)">时间</b> %s</div>'
                  '<div class="t12" style="margin-top:3px;line-height:1.5;color:var(--ink2)">%s</div>'
                  '<div class="row" style="margin-top:9px;gap:6px">'
                  '<span class="chip" style="background:var(--%sS)">官方来源</span>'
                  '<span class="chip">加入提醒</span></div></div>' % (col, name, tl, sub, col))
    inner += ('<div class="res-wrap">%s</div>' % rhtml)
    inner += ('<div class="btn sm ghost" style="margin:0 14px 12px;width:100%%;display:flex;align-items:center;justify-content:center;gap:6px">'
              '<svg viewBox="0 0 24 24" class="i15" style="stroke:var(--peach);fill:none;stroke-width:2"><use href="#ic-plus"/></svg>'
              '<span>添加我的资料</span></div>')

    # ===== 节点（卡死：大节点 + 小节点） =====
    inner += ('<div class="sec"><h3>时间节点 · 卡死</h3>'
              '<span class="t11 mut3">小节点是计划核心，已预留缓冲，不可随意顺延</span></div>')
    # 大节点（外部）
    big = [
      ("国考 · 报名", "10/15–24", "公告 10/14 · bm.scs.gov.cn/kl2027", "must"),
      ("国考 · 笔试", "11/29", "行测+申论 · 70% 岗位面向应届", "must"),
      ("广东省考 · 笔试", "12 月上旬", "单招省 · 与国考不冲突可兼报", "imp"),
      ("陕西省考 · 笔试", "次年 3 月中旬", "多省联考 · 与国考不冲突可兼报", "imp"),
    ]
    bhtml = ""
    for name, date, note, imp in big:
        bhtml += ('<div class="node big">'
                  '<span class="dot-imp %s"></span>'
                  '<div style="flex:1"><div class="row between"><div class="t13 b7">%s</div>'
                  '<span class="t12 b6 num">%s</span></div>'
                  '<div class="t11 mut3" style="margin-top:2px">%s</div></div>'
                  '<span class="rem-on">⏰已设</span></div>' % (imp, name, date, note))
    inner += ('<div class="node-grp">%s</div>' % bhtml)
    inner += ('<div class="t11 mut3" style="margin:6px 16px 4px;color:var(--clay)">— 小节点（自定义 · 最重要 · 卡死）—</div>')
    # 小节点（自定义，卡死）
    small = [
      ("8/8 前", "资料分析 · 理论部分完", "未完→顺延判断推理节点", "must"),
      ("8/10 前", "判断推理 · 理论部分完", "未完→影响 8 月刷题启动", "must"),
      ("8/15 前", "数量关系 · 理论部分完", "未完→申论被挤占", "must"),
      ("8/31 前", "全部 · 基础理论学完", "卡死大界，进入刷题阶段", "must"),
      ("9/1 起", "刷题阶段启动", "按参考方案每日配额推进", "imp"),
    ]
    shtml = ""
    for dl, nm, risk, imp in small:
        shtml += ('<div class="node small">'
                  '<span class="dot-imp %s"></span>'
                  '<div style="flex:1"><div class="row between"><div class="t13 b7">%s</div>'
                  '<span class="lock">🔒 卡死</span></div>'
                  '<div class="t11 mut3" style="margin-top:2px">%s</div>'
                  '<div class="t11" style="margin-top:2px;color:var(--clay)">⚠ %s</div></div>'
                  '<span class="t12 b6 num" style="color:var(--ink)">%s</span></div>' % (imp, nm, dl, risk, dl))
    inner += ('<div class="node-grp">%s</div>' % shtml)
    inner += ('<div class="c tint-s sm" style="margin:0 14px 12px;display:flex;gap:9px;align-items:center;padding:10px 12px">'
              '<span class="mk2"><svg viewBox="0 0 24 24" class="i14" style="stroke:var(--sage);fill:var(--sageS);stroke-width:1.5"><use href="#ic-leaf"/></svg></span>'
              '<div class="t11" style="line-height:1.5">已预留 <b>8/15 · 8/22 · 8/29</b> 为休息/缓冲日。节点仅在极端情况下调整，调整后团团会重排后续并提醒。</div></div>')

    # ===== 计划钻取 年/月/周/日 =====
    inner += ('<div class="sec"><h3>计划钻取 · 年 / 月 / 周 / 日</h3>'
              '<span class="t11 mut3">由参考方案 + 小节点自动生成</span></div>')
    inner += ('<div class="drill"><div class="drill-h"><span class="t12 b6">📅 2026 年计划</span>'
              '<span class="t11 mut3">4 场考试 · 全年上岸路径</span></div>'
              '<div class="drill-b">国考 11/29 → 广东省考 12月上旬 → 陕西省考 3月中旬 → 次年调剂</div></div>')
    months = [("8月","基础学完·理论","must"),("9月","强化·刷题启动","must"),
              ("10月","国考报名·广东省考冲刺","imp"),("11月","国考笔试冲刺","must"),("12月","广东省考笔试","imp")]
    mhtml2 = ""
    for nm, goal, imp in months:
        mhtml2 += ('<span class="mchip %s">%s<small>%s</small></span>' % (imp, nm, goal))
    inner += ('<div class="drill"><div class="drill-h"><span class="t12 b6">🗓 月计划</span>'
              '<span class="t11 mut3">8–12 月</span></div>'
              '<div class="row" style="gap:7px;flex-wrap:wrap;margin-top:3px">%s</div></div>' % mhtml2)
    week = [("8/10 前","资料分析第三章习题","must"),("8/12","言语理解系统课 2 节","imp"),
            ("8/14","申论范文精读 1 篇","norm"),("本周","背单词 300 个","imp")]
    whtml = ""
    for dl, nm, imp in week:
        whtml += ('<div class="li" style="padding:9px 2px;border-bottom:1px solid var(--line)">'
                  '<span class="dot-imp %s"></span><div style="flex:1">'
                  '<div class="t12 b6">%s</div><div class="t11 mut3" style="margin-top:2px">%s</div></div>'
                  '<span class="tag-imp %s">%s</span></div>'
                  % (imp, nm, dl, imp, {"must":"必须","imp":"重要","norm":"常规"}[imp]))
    inner += ('<div class="drill"><div class="drill-h"><span class="t12 b6">📆 周计划</span>'
              '<span class="t11 mut3">本周（8/8 那周）</span></div>'
              '<div class="c sm" style="padding:4px 13px;margin-top:2px">%s</div></div>' % whtml)
    day = [("09:00","背单词 50 个","imp"),("14:00","资料分析习题","must"),("20:00","申论范文 1 篇","norm")]
    dhtml = ""
    for t, nm, imp in day:
        dhtml += ('<div class="li" style="padding:9px 2px;border-bottom:1px solid var(--line)">'
                  '<span class="dot-imp %s"></span><div style="flex:1">'
                  '<div class="t12 b6">%s</div><div class="t11 mut3" style="margin-top:2px">%s</div></div>'
                  '<span class="tag-imp %s">%s</span></div>'
                  % (imp, nm, t, imp, {"must":"必须","imp":"重要","norm":"常规"}[imp]))
    inner += ('<div class="drill"><div class="drill-h"><span class="t12 b6">📍 日计划</span>'
              '<span class="t11 mut3">今日 8/8 · 与「日」板块打通</span></div>'
              '<div class="c sm" style="padding:4px 13px;margin-top:2px">%s</div></div>' % dhtml)
    inner += ('<div class="t11 mut3" style="margin:0 18px 18px;line-height:1.6">'
              '你只说一句「我要考公」，团团负责查资料、定参考方案、排大小节点、倒推每日计划、到点提醒。</div>')
    screen = ('<div class="screen">%s</div>' % inner) + tabbar("p-plan")
    return ('<div class="phone">%s%s</div>' % (status_bar(), screen))

# ---------------- Page 6: 备忘录（可读性重做 v3 · 分类分组 + 紧迫提醒） ----------------
def p_memo():
    inner = ''
    inner += ('<div class="row between" style="margin:4px 16px 10px;align-items:center">'
              '<div class="t17 b7">备忘录</div>'
              '<div class="btn sm soft" style="display:flex;align-items:center;gap:5px">'
              '<svg viewBox="0 0 24 24" class="i15" style="stroke:var(--peach);fill:none;stroke-width:1.9"><use href="#ic-edit"/></svg>'
              '<span>写一条</span></div></div>')
    # 紧迫提醒（来自小节点卡死）
    inner += ('<div class="memo-urgent">'
              '<svg viewBox="0 0 24 24" class="i18" style="stroke:#fff;fill:none;stroke-width:1.9;flex:none"><use href="#ic-flag"/></svg>'
              '<div style="flex:1"><div class="row between"><div class="t13 b7" style="color:#fff">⏰ 紧迫 · 资料分析理论 8/8 前必须完成</div>'
              '<span class="t12" style="color:#FFE3D6">剩 1 天</span></div>'
              '<div class="t11" style="margin-top:3px;color:#FCE0D5">再不做将顺延「判断推理 8/10」节点，并吃掉 8/15 休息日。</div></div></div>')
    # 分类筛选
    inner += ('<div class="row" style="gap:7px;margin:0 14px 12px;flex-wrap:wrap">'
              '<span class="chip on">全部</span><span class="chip">复盘</span><span class="chip">风险</span>'
              '<span class="chip">计划</span><span class="chip">提醒</span><span class="chip">亮点</span></div>')
    # 分组渲染
    cat_def = [("复盘","lilac"),("风险","clay"),("计划","peach"),("提醒","sage"),("亮点","butter")]
    catc = {"lilac":("#6E5FA8","#F1EBFB"),"clay":("#C0533B","#FBEDE9"),"peach":("#B5643C","#FCF1EA"),
            "sage":("#5E8C6A","#EEF4EF"),"butter":("#B5962F","#FBF6E6")}
    memos = {
      "复盘":[
        ("8/5","8/5 复盘 · 完成情况",
         '<div class="ml">'
         '<div class="ml-i ok">程意(判断推理) 两大主菜全部拿下</div>'
         '<div class="ml-i ok">图推 7/10 进度达标</div>'
         '<div class="ml-i warn">warmup 三兄弟 连续 2 天崩（延 2）· 最大隐患</div>'
         '<div class="ml-i warn">资料复盘 Day2 连续 2 天没做</div>'
         '<div class="ml-cmp">对比 8/4 👆 明显提升</div></div>',
         "来自 8/5 每日计划"),
        ("8/6","半休日节奏",
         '<div class="ml"><div class="ml-i ok">早间紧凑 → 下午放空 → 晚间 1 任务 → 早睡</div>'
         '<div class="ml-i">不追进度，只保底线</div></div>',
         "来自 8/6 每日计划"),
      ],
      "风险":[
        ("8/6","8/6 风险预警",
         '<div class="ml">'
         '<div class="ml-i warn">warmup 三兄弟延 2 → 早间再崩进延 3 危险区</div>'
         '<div class="ml-i warn">资料复盘 Day2 今晚最后机会 → 否则延 3 影响专项启动</div></div>',
         "关联：资料复盘Day2"),
      ],
      "计划":[
        ("8/8","8/8 节点冲刺",
         '<div class="ml">'
         '<div class="ml-i">图推 7/10 → 8/7 做第 8 节 → 8/10 达标 ✅</div>'
         '<div class="ml-i">程意 5+ 已达标 ✅</div>'
         '<div class="ml-i warn">今日守半休，明后两天冲刺 8/8</div></div>',
         "来自 国考方案"),
      ],
      "提醒":[
        ("8/6","用户留言 · 8/6 指令",
         '<div class="ml">'
         '<div class="ml-i">健身做三天休息一天 → 8/6 健身休息</div>'
         '<div class="ml-i">可开始两位数×15 速算升级</div>'
         '<div class="ml-i warn">第三天还没学完 → 申论进度需核实</div></div>',
         "来自 8/6 每日计划"),
      ],
      "亮点":[
        ("8/5","8/5 亮点",
         '<div class="ml">'
         '<div class="ml-i ok">图推 7/10 + 程意 5/n 达成</div>'
         '<div class="ml-i ok">8/8 节点：图推差 1 节（8/7 补）· 程意 5+ 已达标 ✅</div></div>',
         "来自 8/5 每日计划"),
      ],
    }
    mhtml = ""
    for cat, col in cat_def:
        items = memos.get(cat, [])
        if not items:
            continue
        fg, bg = catc[col]
        mhtml += ('<div class="memo-sec-h"><span class="memo-dot" style="background:%s"></span>'
                  '%s <span class="memo-cnt">%d</span></div>' % (fg, cat, len(items)))
        for date, title, body, link in items:
            mhtml += ('<div class="memo-card" style="border-left:4px solid %s">'
                      '<div class="memo-top"><span class="memo-cat" style="background:%s;color:%s">%s</span>'
                      '<span class="memo-date num">%s</span></div>'
                      '<div class="memo-title">%s</div>'
                      '<div class="memo-body">%s</div>'
                      '<div class="memo-foot"><span class="memo-link">🔗 %s</span>'
                      '<div class="memo-acts">'
                      '<svg viewBox="0 0 24 24" class="i15" style="stroke:var(--ink3);fill:none;stroke-width:1.7"><use href="#ic-edit"/></svg>'
                      '<svg viewBox="0 0 24 24" class="i15" style="stroke:var(--ink3);fill:none;stroke-width:1.7"><use href="#ic-trash"/></svg>'
                      '</div></div></div>' % (fg, bg, fg, cat, date, title, body, link))
    inner += ('<div class="memo-list">%s</div>' % mhtml)
    screen = ('<div class="screen">%s</div>' % inner) + tabbar("p-memo")
    return ('<div class="phone">%s%s</div>' % (status_bar(), screen))

# ---------------- Page 7: 我的（AI 模块 / API 设置） ----------------
def p_me():
    inner = ''
    # 顶部标题
    inner += ('<div class="me-head"><div class="t20 b7">我的</div>'
              '<svg viewBox="0 0 24 24" class="i20" style="stroke:var(--ink);fill:none;stroke-width:1.7"><use href="#ic-set"/></svg></div>')
    # 个人资料（紧凑）
    inner += ('<div class="c" style="margin:0 14px 12px;padding:13px 14px;display:flex;align-items:center;gap:12px">'
              '<svg viewBox="0 0 64 64" style="width:46px;height:46px;flex:none"><use href="#tt-bust"/></svg>'
              '<div style="flex:1"><div class="t16 b7">团团</div>'
              '<div class="t11 mut3" style="margin-top:2px">你的时间规划搭子 · 已陪你 12 天</div></div>'
              '<svg viewBox="0 0 24 24" class="i16" style="stroke:var(--ink3);fill:none;stroke-width:2"><use href="#ic-right"/></svg></div>')
    # AI 模块入口（保留核心设置，作为一行入口）
    inner += ('<div class="c" style="margin:0 14px 12px;padding:0;overflow:hidden">'
              '<div class="me-ai">'
              '<div class="me-ai-l"><div style="width:34px;height:34px;border-radius:10px;background:var(--peachS);display:flex;align-items:center;justify-content:center;flex:none">'
              '<svg viewBox="0 0 24 24" class="i18" style="stroke:var(--peach);fill:none;stroke-width:1.9"><use href="#ic-sparkle"/></svg></div>'
              '<div><div class="t14 b7">AI 模块</div><div class="t11 mut3" style="margin-top:1px">DeepSeek · 已启用 · 仅存本机</div></div></div>'
              '<svg viewBox="0 0 24 24" class="i15" style="stroke:var(--ink3);fill:none;stroke-width:2"><use href="#ic-right"/></svg></div>'
              '</div>')
    # 顶部 4×2 图标网格
    grids = [
        ("项目/标签","ic-tag","#FFF1EA","#E4885F"),
        ("提醒设置","ic-bell","#F4EFFA","#A78CD6"),
        ("外观主题","ic-palette","#FFF8E7","#D4A843"),
        ("数据备份","ic-cloud","#EDF5EE","#6FAE7B"),
        ("分类管理","ic-board","#F7F1EA","#B88D72"),
        ("统计总结","ic-chart","#FBEFF3","#D67A9A"),
        ("计划","ic-target","#EAF3F7","#6BA3C7"),
        ("行为链","ic-flag","#F7F1EA","#B88D72"),
    ]
    ghtml = ""
    for nm, ic, bg, col in grids:
        ghtml += ('<div class="me-gitem">'
                  '<div class="me-gicon" style="background:%s;--gcol:%s">'
                  '<svg viewBox="0 0 24 24" style="width:22px;height:22px;stroke:%s;fill:none;stroke-width:1.9"><use href="#%s"/></svg></div>'
                  '<span class="me-gtxt">%s</span></div>' % (bg, col, col, ic, nm))
    inner += ('<div class="c" style="margin:0 14px 12px;padding:14px"><div class="me-grid">%s</div></div>' % ghtml)
    # 分组列表：快捷计时
    inner += me_sect("快捷计时", [
        ("ic-cal","小部件","在桌面查看今日时间块"),
        ("ic-pin","悬浮窗","计时悬浮球与快捷操作"),
        ("ic-bell","通知栏","提醒样式与免打扰"),
        ("ic-sparkle","快捷指令","Siri / 小爱 / 捷径接入"),
        ("ic-wave","NFC","贴纸一碰开始计时"),
    ])
    # 分组列表：其他
    inner += me_sect("其他", [
        ("ic-bulb","意见反馈","遇到问题告诉我们"),
        ("ic-book","帮助手册","功能说明与使用技巧"),
        ("ic-heart","关于","版本 · 隐私 · 协议"),
    ])
    screen = ('<div class="screen">%s</div>' % inner) + tabbar("p-me")
    return ('<div class="phone">%s%s</div>' % (status_bar(), screen))

def me_sect(title, rows):
    rhtml = ""
    for ic, nm, sub in rows:
        rhtml += ('<div class="me-row">'
                  '<svg viewBox="0 0 24 24" class="i18" style="stroke:var(--ink2);fill:none;stroke-width:1.8;flex:none"><use href="#%s"/></svg>'
                  '<div class="me-row-t"><div class="t13 b7">%s</div><div class="t11 mut3">%s</div></div>'
                  '<svg viewBox="0 0 24 24" class="i15" style="stroke:var(--ink3);fill:none;stroke-width:2;flex:none"><use href="#ic-right"/></svg></div>' % (ic, nm, sub))
    return ('<div class="me-sect"><div class="me-sect-title">%s</div><div class="me-sect-body">%s</div></div>' % (title, rhtml))

CSS = """
.grid3{display:flex;gap:42px;justify-content:center;flex-wrap:wrap;max-width:1400px;margin:0 auto}
.dual{display:flex;position:relative;margin:0 14px}
.dual::before{content:"";position:absolute;left:50%;top:2px;bottom:2px;width:1px;background:var(--line2)}
.col{flex:1;display:flex;flex-direction:column;gap:9px;padding:0 9px}
.blk{border-radius:12px;padding:8px 10px}
.blk.plan{background:#fff;border:1.5px dashed var(--line2)}
.blk.act{border:1px solid #F6E0D0}
.blk.none{background:#F7F1EA;border:1px dashed var(--line2);opacity:.72}
.mk{position:absolute;right:7px;bottom:6px;width:20px;height:20px;border-radius:7px;background:var(--sageS);
  border:1px solid #DCE9DF;display:flex;align-items:center;justify-content:center}
.blk.act{position:relative}
.mk2{width:20px;height:20px;border-radius:7px;background:var(--sageS);border:1px solid #DCE9DF;
  display:flex;align-items:center;justify-content:center;flex:none}
.phone .screen{overflow-y:auto;-webkit-overflow-scrolling:touch}
.ai-pill{display:flex;align-items:center;gap:8px;margin:0 14px 12px;padding:11px 13px;border-radius:14px;
  background:linear-gradient(100deg,var(--peachS),#FFF3E9);border:1px solid #F6E0D0;cursor:pointer}
.ai-pill span{flex:1}
.ai-pill svg:last-child{transform:rotate(0)}
.chat{display:flex;flex-direction:column;gap:9px;margin-top:2px}
.bubble{max-width:82%;padding:9px 12px;border-radius:14px;font-size:12.5px;line-height:1.5}
.bubble.me{align-self:flex-end;background:var(--peach);color:#fff;border-bottom-right-radius:5px}
.bubble.ai{align-self:flex-start;display:flex;gap:8px;align-items:flex-start;background:var(--cream2);
  border:1px solid var(--line);border-bottom-left-radius:5px;color:var(--ink)}
.sendbtn{width:40px;height:40px;border-radius:12px;background:var(--peach);display:flex;align-items:center;
  justify-content:center;flex:none;box-shadow:0 5px 12px rgba(228,136,95,.3)}
.seg{display:flex;background:#F2E9E0;border-radius:11px;padding:3px;gap:3px}
.seg>div{flex:1;text-align:center;padding:7px 0;font-size:12.5px;border-radius:9px;color:var(--ink2);cursor:pointer}
.seg-on{background:#fff;color:var(--peach);font-weight:700;box-shadow:0 1px 3px rgba(150,99,74,.12)}
.macro{background:linear-gradient(120deg,var(--lilacS),#F4EFFA);border:1px solid #E6DEF4}
.pbar{height:8px;border-radius:6px;background:#EAE1F4;overflow:hidden;margin-top:6px}
.pbar>i{display:block;height:100%;background:var(--lilac);width:42%}
.dot-imp{width:9px;height:9px;border-radius:50%;flex:none;margin-top:5px}
.dot-imp.must{background:var(--clay)}
.dot-imp.imp{background:var(--peach)}
.dot-imp.norm{background:#C9BCAE}
.tag-imp{font-size:10.5px;font-weight:700;padding:2px 7px;border-radius:7px;flex:none}
.tag-imp.must{background:#F6E2DC;color:var(--clay)}
.tag-imp.imp{background:var(--peachS);color:#B5643C}
.tag-imp.norm{background:#EFE7DD;color:#9A8775}
.clbox{width:20px;height:20px;border-radius:7px;border:2px solid var(--line2);flex:none}
.clbox.on{background:var(--sage);border-color:var(--sage)}
.vtog{display:flex;gap:5px}
.vtog span{font-size:11px;padding:4px 9px;border-radius:8px;background:#F2E9E0;color:var(--ink2)}
.vtog .on{background:#fff;color:var(--peach);font-weight:700;box-shadow:0 1px 3px rgba(150,99,74,.1)}
.warn-box{display:flex;gap:8px;align-items:flex-start;background:#FBEFE9;border:1px solid #F3D9CC;
  border-radius:12px;padding:10px 12px;color:var(--clay);font-size:12px;line-height:1.5}
/* 计划主板 子tab */
.subtabs{background:#F2E9E0;border-radius:12px;padding:3px;gap:2px!important}
.subtabs .vt{flex:1;text-align:center;padding:8px 0;font-size:12.5px;border-radius:9px;color:var(--ink2);cursor:pointer;font-weight:600}
.subtabs .vt.on{background:#fff;color:var(--peach);font-weight:700;box-shadow:0 1px 3px rgba(150,99,74,.12)}
/* 参考方案卡片 */
.ref-wrap{margin:0 14px 4px;display:flex;flex-direction:column;gap:10px}
.ref{background:#fff;border:1px solid var(--line);border-radius:13px;padding:12px 14px}
.ref-edit{display:inline-flex;align-items:center;gap:4px;background:var(--peach);color:#fff;font-size:11px;
  font-weight:700;padding:4px 9px;border-radius:8px;cursor:pointer}
.ref-grid{display:grid;grid-template-columns:1fr 1fr;gap:7px 14px;margin-top:9px}
.ref-grid>div{display:flex;flex-direction:column}
.ref-grid .k{font-size:10.5px;color:var(--ink3)}
.ref-grid .v{font-size:12.5px;color:var(--ink2);margin-top:1px}
.ref-bank{margin-top:9px;font-size:12px;color:var(--ink2);line-height:1.5}
.ref-bank .k{font-size:10.5px;color:var(--ink3);margin-right:4px}
.ref-foot{margin-top:9px;font-size:11.5px;color:var(--peach);font-weight:600}
/* 资料卡 */
.res-wrap{margin:0 14px 10px;display:flex;flex-direction:column;gap:10px}
.res{background:#fff;border:1px solid var(--line);border-radius:13px;padding:12px 14px}
.res-edit{display:inline-flex;align-items:center;gap:3px;font-size:11px;color:var(--ink2);font-weight:600;cursor:pointer}
/* 节点 卡死 */
.node-grp{margin:0 14px 4px;display:flex;flex-direction:column;gap:8px}
.node{background:#fff;border:1px solid var(--line);border-radius:12px;padding:10px 12px;display:flex;gap:10px;align-items:center}
.node.big{align-items:flex-start}
.node.small{align-items:flex-start;background:#FFFCF9;border:1px solid #F6E0D0}
.lock{font-size:10.5px;font-weight:700;color:var(--clay);background:#FBEDE9;border:1px solid #F3D9CC;
  padding:2px 7px;border-radius:7px;white-space:nowrap}
.rem-on{font-size:11px;color:var(--sage);font-weight:700;white-space:nowrap}
/* 计划钻取 */
.drill{margin:0 14px 10px;background:#fff;border:1px solid var(--line);border-radius:13px;padding:11px 13px}
.drill-h{display:flex;justify-content:space-between;align-items:center}
.drill-b{margin-top:6px;font-size:12px;color:var(--ink2);line-height:1.55}
.mchip{display:inline-flex;flex-direction:column;align-items:flex-start;padding:6px 10px;border-radius:10px;
  background:#F6F0E9;font-size:12px;font-weight:700;color:var(--ink);border:1px solid var(--line)}
.mchip small{font-size:10px;font-weight:500;color:var(--ink3);margin-top:2px}
.mchip.must{background:#FBEDE9;border-color:#F3D9CC}
.mchip.imp{background:var(--peachS);border-color:#F6E0D0}
.mchip.norm{background:#EFE7DD}
/* 备忘录 v3 */
.memo-urgent{display:flex;gap:10px;align-items:flex-start;margin:0 14px 12px;padding:12px 14px;border-radius:14px;
  background:linear-gradient(120deg,#D9644A,var(--clay));box-shadow:0 6px 16px rgba(192,83,59,.28)}
.memo-list{margin:0 14px 14px;display:flex;flex-direction:column;gap:14px}
.memo-sec-h{display:flex;align-items:center;gap:7px;font-size:13px;font-weight:800;color:var(--ink);
  letter-spacing:.04em;margin:2px 2px -2px}
.memo-dot{width:8px;height:8px;border-radius:50%}
.memo-cnt{font-size:11px;font-weight:700;color:var(--ink3);background:#F1E8DF;border-radius:8px;padding:0 7px}
.memo-card{background:#fff;border:1px solid var(--line);border-radius:13px;padding:13px 14px}
.memo-top{display:flex;justify-content:space-between;align-items:center}
.memo-cat{font-size:10.5px;font-weight:700;padding:2px 9px;border-radius:7px}
.memo-date{font-size:11px;color:var(--ink3)}
.memo-title{font-size:15px;font-weight:700;color:var(--ink);margin:7px 0 5px;line-height:1.35}
.memo-body{font-size:13px;color:var(--ink2);line-height:1.72}
.memo-foot{display:flex;justify-content:space-between;align-items:center;margin-top:11px;
  padding-top:9px;border-top:1px solid var(--line)}
.memo-link{font-size:11px;color:var(--ink3)}
.memo-acts{display:flex;gap:14px}
/* 备忘录 · 结构化状态清单（替代大段文字，直观看问题） */
.ml{display:flex;flex-direction:column;gap:6px;margin-top:2px}
.ml-i{display:flex;gap:7px;align-items:flex-start;font-size:12.5px;line-height:1.5;color:var(--ink2)}
.ml-i::before{content:"";width:7px;height:7px;border-radius:50%;margin-top:6px;flex:none;background:#C9BCAE}
.ml-i.ok::before{background:var(--sage)}
.ml-i.ok{color:var(--ink)}
.ml-i.warn{color:var(--clay);font-weight:600}
.ml-i.warn::before{background:var(--clay)}
.ml-cmp{font-size:11.5px;color:var(--sage);font-weight:700;margin-top:2px}
/* 我的 - AI 模块 */
.ai-mode{flex:1;border:1.5px solid var(--line2);border-radius:11px;padding:9px 11px;background:#fff;cursor:pointer}
.ai-mode b{display:block;font-size:13px;color:var(--ink)}
.ai-mode span{font-size:10.5px;color:var(--ink3);line-height:1.4;margin-top:2px;display:block}
.ai-mode.on{border-color:var(--peach);background:var(--peachS)}
/* 图标统一尺寸（补充 design-system.css 未覆盖的小尺寸，避免 SVG 回退成 300x150 巨大图标） */
.i10{width:10px;height:10px}.i12{width:12px;height:12px}.i13{width:13px;height:13px}.i15{width:15px;height:15px}
/* 我的 · 偏好（单行分段栏） */
.pref-bar{display:flex;border:1px solid var(--line2);border-radius:13px;overflow:hidden;background:#fff}
.pref-cell{flex:1;display:flex;align-items:center;justify-content:center;gap:3px;padding:12px 3px;border-right:1px solid var(--line2)}
.pref-cell:last-child{border-right:none}
.pref-nm{font-size:11px;font-weight:600;color:var(--ink);white-space:nowrap}
/* 我的 · 设置页（参考图：标题+网格+分组列表） */
.me-head{display:flex;justify-content:space-between;align-items:center;margin:10px 18px 12px}
.me-ai{display:flex;align-items:center;justify-content:space-between;padding:13px 14px;cursor:pointer}
.me-ai-l{display:flex;align-items:center;gap:12px}
.me-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:14px 6px}
.me-gitem{display:flex;flex-direction:column;align-items:center;gap:7px;cursor:pointer}
.me-gicon{width:46px;height:46px;border-radius:13px;display:flex;align-items:center;justify-content:center}
.me-gtxt{font-size:11.5px;font-weight:600;color:var(--ink);text-align:center}
.me-sect{margin:0 14px 12px}
.me-sect-title{font-size:12px;font-weight:700;color:var(--ink3);margin:0 4px 7px;letter-spacing:.02em}
.me-sect-body{background:#F7F4EF;border-radius:14px;overflow:hidden}
.me-row{display:flex;align-items:center;gap:12px;padding:12px 13px;border-bottom:1px solid var(--line);cursor:pointer}
.me-row:last-child{border-bottom:none}
.me-row-t{flex:1;display:flex;flex-direction:column;gap:1px}
.me-row-t .t13{color:var(--ink)}
.me-row-t .t11{line-height:1.4}
/* 导航 + 记一笔 标签（等高对称，＋严格居中） */
.tabbar{display:flex;justify-content:space-around;align-items:flex-start}
.tab{width:auto;flex:1}
.tab-add{width:auto;flex:1;flex-direction:column;align-items:center;justify-content:flex-start;height:auto;margin-top:0;gap:3px;padding-top:5px}
.tab-add svg{width:46px;height:46px}
/* 开始记录 · 项目小标签网格（可编辑 + 子项目） */
.pg-wrap{display:flex;flex-direction:column;gap:10px}
.pg-parent{display:inline-flex;align-self:flex-start;align-items:center;gap:5px;border:1px solid;border-radius:20px;padding:5px 11px;font-size:12.5px;font-weight:700;cursor:pointer}
.pg-parent svg{opacity:.8}
.pg-subs{display:flex;flex-wrap:wrap;gap:7px;padding-left:4px}
.pg-sub{display:inline-flex;align-items:center;gap:3px;border:1px solid;border-radius:16px;padding:5px 10px;font-size:12px;cursor:pointer}
.pg-sub.on{background:var(--peach)!important;color:#fff!important;border-color:var(--peach)!important;font-weight:700}
.pg-sub svg{width:10px;height:10px;opacity:.7}
.tg-wrap{display:flex;flex-wrap:wrap;gap:7px}
.tg{border:1px solid var(--line2);border-radius:15px;padding:5px 11px;font-size:12px;color:var(--ink2);background:#fff;cursor:pointer}
.tg.on{background:var(--lilacS);color:var(--lilac);border-color:#E0D6F2;font-weight:700}
/* 上传区（AI 生成计划） */
.upzone{display:flex;align-items:center;gap:9px;margin:0 0 10px;padding:11px 13px;border:1.5px dashed var(--line2);
  border-radius:13px;background:#FBF6F0;cursor:pointer}
.upzone .t13{font-size:13px;color:var(--ink)}
.upzone .t11{font-size:11px;color:var(--ink3)}
.att{display:flex;align-items:center;gap:9px;margin:0 0 11px;padding:10px 12px;border:1px solid #F6E0D0;
  border-radius:12px;background:var(--peachS)}
.att .nm{font-size:12.5px;font-weight:700;color:var(--ink)}
.att .sub{font-size:11px;color:var(--ink2);margin-top:2px;line-height:1.45}
.att .ok{margin-left:auto;color:var(--sage);font-weight:700;font-size:11px;white-space:nowrap}
"""

PAGES = [("01", "首页 · 双列时间轴", p_home()),
         ("02", "开始记录 · 底部浮窗", p_start()),
         ("03", "记录详情 · 分支A 自定义补充", p_detail()),
         ("04", "跟 AI 说一句话 · 生成计划", p_ai()),
         ("05", "计划主板 · 参考方案/资料/节点/计划", p_plan()),
         ("06", "备忘录 · 分类分组 + 紧迫提醒", p_memo()),
         ("07", "我的 · AI 模块 / API 设置", p_me())]

figs = ""
for num, name, phone in PAGES:
    figs += ('<figure class="slot">%s<figcaption class="cap"><b>%s</b><span>%s</span></figcaption></figure>'
             % (phone, num, name))

head = ('<!DOCTYPE html><html lang="zh-CN"><head><meta charset="UTF-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        '<title>时间创作家 · 时间日志+扩展层 · 静态高保真 7 页</title>'
        '<link rel="stylesheet" href="../assets/design-system.css">'
        '<style>%s</style></head><body>' % CSS)
board = ('<div class="board"><div class="board-head">'
         '<svg class="bh-logo" viewBox="0 0 64 64"><use href="#logo-mark"/></svg>'
         '<div class="bh-t"><h1>时间创作家 · 时间日志 + 扩展层</h1>'
         '<p>TIME MAKER — 静态高保真 7 页（首页双列 / 开始浮窗 / 记录详情 / AI生成计划 / 计划主板 / 备忘录 / 我的）</p></div>'
         '<div class="bh-meta">'
         '<span class="tagline"><span class="sw" style="background:var(--peach)"></span>统一品牌：团团 / 杏桃橙</span>'
         '<span class="tagline">分支A 内嵌补充 · 非必填</span>'
         '<span class="tagline">自定义内容独立存储</span>'
         '<span class="tagline"><span class="sw" style="background:var(--lilac)"></span>计划主板：参考方案→资料→节点(卡死)→计划</span>'
         '<span class="tagline"><span class="sw" style="background:var(--sage)"></span>备忘录：分类分组 + 紧迫提醒</span>'
         '<span class="tagline"><span class="sw" style="background:var(--clay)"></span>AI 模块：演示模式 / 自备 API Key</span>'
         '<span class="tagline"><span class="sw" style="background:var(--peach)"></span>底部导航：日 / 计划 / ＋(开始计时) / 备忘 / 我（5 项，＋居中）</span>'
         '</div></div>'
         '<div class="grid3">%s</div></div>' % figs)

html = head + sprite + board + "</body></html>"
os.makedirs("log-prototype", exist_ok=True)
open("log-prototype/static-3.html", "w", encoding="utf-8").write(html)
print("written log-prototype/static-3.html", len(html), "bytes")
