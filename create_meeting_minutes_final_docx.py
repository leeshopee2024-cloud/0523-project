from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


OUT = "5.26周例会会议纪要-正式版.docx"


def set_east_asia(run, font="Microsoft YaHei"):
    r_pr = run._r.get_or_add_rPr()
    r_fonts = r_pr.rFonts
    if r_fonts is None:
        r_fonts = OxmlElement("w:rFonts")
        r_pr.append(r_fonts)
    r_fonts.set(qn("w:eastAsia"), font)


def shade(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = tc_pr.find(qn("w:shd"))
    if shd is None:
        shd = OxmlElement("w:shd")
        tc_pr.append(shd)
    shd.set(qn("w:fill"), fill)


def margins(cell, top=80, start=120, bottom=80, end=120):
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_mar = tc_pr.first_child_found_in("w:tcMar")
    if tc_mar is None:
        tc_mar = OxmlElement("w:tcMar")
        tc_pr.append(tc_mar)
    for name, value in (("top", top), ("start", start), ("bottom", bottom), ("end", end)):
        node = tc_mar.find(qn(f"w:{name}"))
        if node is None:
            node = OxmlElement(f"w:{name}")
            tc_mar.append(node)
        node.set(qn("w:w"), str(value))
        node.set(qn("w:type"), "dxa")


def table_widths(table, widths):
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    for row in table.rows:
        for idx, width in enumerate(widths):
            cell = row.cells[idx]
            cell.width = Inches(width)
            tc_pr = cell._tc.get_or_add_tcPr()
            tc_w = tc_pr.find(qn("w:tcW"))
            if tc_w is None:
                tc_w = OxmlElement("w:tcW")
                tc_pr.append(tc_w)
            tc_w.set(qn("w:w"), str(int(width * 1440)))
            tc_w.set(qn("w:type"), "dxa")
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            margins(cell)


def para(doc, text="", bold_prefix=None):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(6)
    if bold_prefix and text.startswith(bold_prefix):
        r = p.add_run(bold_prefix)
        r.bold = True
        set_east_asia(r)
        rest = p.add_run(text[len(bold_prefix):])
        set_east_asia(rest)
    else:
        r = p.add_run(text)
        set_east_asia(r)
    return p


def bullet(doc, text):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run(text)
    set_east_asia(r)
    return p


def heading(doc, text, level=1):
    p = doc.add_paragraph(style=f"Heading {level}")
    r = p.add_run(text)
    set_east_asia(r)
    return p


def add_table(doc, headers, rows, widths):
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = "Table Grid"
    table_widths(table, widths)
    for i, h in enumerate(headers):
        c = table.cell(0, i)
        c.text = h
        shade(c, "E8EEF5")
        for p in c.paragraphs:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_after = Pt(0)
            if p.runs:
                p.runs[0].bold = True
                set_east_asia(p.runs[0])
    for row in rows:
        cells = table.add_row().cells
        for i, text in enumerate(row):
            cells[i].text = text
            for p in cells[i].paragraphs:
                p.paragraph_format.space_after = Pt(0)
                if i in (0, 2, 3):
                    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                for r in p.runs:
                    set_east_asia(r)
    return table


doc = Document()
section = doc.sections[0]
section.page_width = Inches(8.5)
section.page_height = Inches(11)
for name in ("top_margin", "right_margin", "bottom_margin", "left_margin"):
    setattr(section, name, Inches(1))

styles = doc.styles
normal = styles["Normal"]
normal.font.name = "Calibri"
normal._element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft YaHei")
normal.font.size = Pt(11)
normal.paragraph_format.space_after = Pt(6)
normal.paragraph_format.line_spacing = 1.12

for style_name, size, color, before, after in [
    ("Heading 1", 16, "2E74B5", 14, 7),
    ("Heading 2", 13, "2E74B5", 10, 5),
    ("Heading 3", 12, "1F4D78", 8, 4),
]:
    s = styles[style_name]
    s.font.name = "Calibri"
    s._element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft YaHei")
    s.font.size = Pt(size)
    s.font.bold = True
    s.font.color.rgb = RGBColor.from_string(color)
    s.paragraph_format.space_before = Pt(before)
    s.paragraph_format.space_after = Pt(after)

for style_name in ("List Bullet", "List Number"):
    s = styles[style_name]
    s.font.name = "Calibri"
    s._element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft YaHei")
    s.font.size = Pt(11)
    s.paragraph_format.space_after = Pt(4)
    s.paragraph_format.line_spacing = 1.12

title = doc.add_paragraph()
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = title.add_run("5.26 周例会会议纪要")
r.bold = True
r.font.size = Pt(20)
r.font.color.rgb = RGBColor(11, 37, 69)
set_east_asia(r)

sub = doc.add_paragraph()
sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
sub.paragraph_format.space_after = Pt(12)
r = sub.add_run("录音时间：05/26 22:30 | 整理口径：简要详细版")
r.font.size = Pt(10)
r.font.color.rgb = RGBColor(85, 85, 85)
set_east_asia(r)

heading(doc, "一、会议基本信息", 1)
add_table(
    doc,
    ["项目", "内容"],
    [
        ("会议时间", "2026年5月26日晚"),
        ("录音时间", "05/26 22:30"),
        ("会议主题", "项目方向决策、协议签署前确认、儿童杯库存与广告跟进、冰霸杯图片审核、平台ROI/ROSI优化"),
        ("会议依据", "以2026年5月13日晚沟通结果及本次会议录音为基准，所有协议与执行安排需逐条确认。"),
    ],
    [1.35, 5.15],
)

heading(doc, "二、会议结论摘要", 1)
for item in [
    "项目不选择清盘路径，采用继续项目并签署新协议的方案；旧协议已失效，新协议需重新约定权责。",
    "20万元出资上限为合作方不可逾越的财务红线，超出部分由主理人承担；所有权转让违约金条款需写入新协议。",
    "当前最高优先级为儿童杯库存危机，所有广告与促销动作需服从“延长销售周期、避免断货”的目标。",
    "儿童杯广告需重点跟进ROI/ROSI、预算、订单量、点击率、转化率和优惠券效果，不能只看出单量。",
    "冰霸杯图片为重点审核对象，需解决反光、色差、质感、水印、白底图和主图表现问题，审核通过后再替换上线。",
    "BI系统作为唯一利润核算基准，库存以千亿ERP预警为准，避免人工账目和多版本表格造成口径偏差。",
]:
    bullet(doc, item)

heading(doc, "三、项目决策与协议安排", 1)
para(
    doc,
    "会议确认，项目原一年期协议已超期，本次会议的核心是对5月13日沟通结论进行正式确认并推进落地。"
    "截至会议当日，项目累计亏损约24万元，扣除已回款11000元后净亏损约23万元。继续拖延会导致亏损、回款周期和执行成本继续扩大，因此必须完成方向决策。"
)
for item in [
    "协议路径：不选择项目终止清盘协议，选择继续项目并签署新运营协议。",
    "协议效力：新协议为正式法律文件，不是意向书或备忘录；签署前必须逐条确认。",
    "核心条款：合作方出资责任以20万元为绝对上限；若主理人达成盈利目标后拒绝履行转让义务，需承担违约金。",
    "文本依据：协议文本以AI基于5月13日会议录音生成的版本为蓝本，各方需核对其与原始共识一致。",
]:
    bullet(doc, item)

heading(doc, "四、儿童杯库存跟进", 1)
para(
    doc,
    "儿童杯库存是当前最大经营风险。粉色款进入红色预警，按近三天日均销量测算约剩6天；黄色款仅余100多个，预计6月底断货；蓝色款约可支撑30天，是当前相对安全库存；白色款约300个，但因色号太白、反光严重、质感偏弱，转化率较低，需配合清仓策略。"
)
for item in [
    "立即核对儿童杯各颜色、各SKU的可售库存、锁定库存、待出库库存和异常库存。",
    "以千亿ERP库存预警和时间轴为准，重点查看可售天数、订单占用和补货到货时间。",
    "第二批补货已启动，预计需增补1500个以上；生产约15天，物流约15天，常规周期20天以上，需倒排计划。",
    "库存策略以“控速、保链、延寿”为原则：控制ROSI增幅，保留至少一个安全链接，延长整体销售周期。",
    "理想状态为每日出单不超过50单，避免广告起量后库存承接不足、权重归零和客户流失。",
]:
    bullet(doc, item)

heading(doc, "五、儿童杯广告跟进", 1)
para(
    doc,
    "儿童杯广告的核心不是盲目放量，而是在库存紧张的前提下控制节奏、稳定利润、延长销售周期。会议决定围绕ROSI、预算和优惠券进行即时调整。"
)
for item in [
    "将粉色儿童杯ROSI从5.4调整至6，次日观察效果后再判断是否继续追加。",
    "广告预算从3300比索降至2800比索，并关停“极速起量”功能，避免进一步加速断货。",
    "粉色款启用50比索专项优惠券激活链接，设置一周有效期。",
    "儿童杯在TK平台ROSI目标锁定10；虾皮平台ROSI仅4，当前仍低于健康水平，需要重点改善。",
    "广告复盘需同时看花费、订单、点击率、转化率、ROI/ROSI、优惠券和毛利，最终以BI利润模型为准。",
]:
    bullet(doc, item)

heading(doc, "六、冰霸杯图片审核", 1)
para(
    doc,
    "图片审核重点为冰霸杯。当前冰霸杯图片质量是影响转化和ROSI提升的关键瓶颈之一，需优先解决图片呈现问题，再进行平台替换和后续投放。"
)
for item in [
    "审核范围包括主图、白底图、场景图、颜色图、尺寸图和细节图。",
    "重点检查反光、色差、质感、水印、白底干净度、构图统一性、尺寸表达和细节清晰度。",
    "图片风格对标阿明团队成熟打法，重点解决反光与色差问题，避免图片显得廉价或失真。",
    "审核通过后当晚执行替换；替换后继续观察点击率、转化率、ROSI和广告表现。",
    "新品开发与儿童杯扩色均需在冰霸杯基本盘立住后再推进。",
]:
    bullet(doc, item)

heading(doc, "七、平台策略与价格体系", 1)
for item in [
    "TK平台流量爆发力强，儿童杯在TK具备较大潜力，未来可作为增长主引擎。",
    "虾皮仍是当前主战场，但ROSI仅4，需优先提升单平台效率。",
    "TT平台因无平台服务费，天然成本优势更明显，可作为利润补充渠道。",
    "儿童杯定价锚定竞品霹雳福特378比索，我方坚持369比索策略。",
    "冰霸杯维持499比索标价，通过100比索优惠券实现399比索展示价，用于权重拉升与库存周转。",
    "价格调整遵循“先提ROSI、再控销量、后稳利润”，避免低价倾销吸引非精准人群。",
]:
    bullet(doc, item)

heading(doc, "八、竞品动态与市场判断", 1)
for item in [
    "阿明团队TK店铺近七日销量从3000+单回落至2600+单，主要原因是断货严重，前四爆款断三款。",
    "竞品冰霸杯券后价约409比索，我方399比索形成直接竞争；竞品缺货为我方创造窗口期。",
    "儿童杯市场当前份额小、玩家少、竞争弱，但一旦起量容易被盯上，因此不宜过早冲量。",
    "冰霸杯市场已由竞品教育成熟，我方切入更容易获客，应先稳固冰霸杯基本盘。",
    "真正旺季预计在9月之后，当前库存不足的情况下，开学季不宜强行放量。",
]:
    bullet(doc, item)

heading(doc, "九、工具与团队协作", 1)
for item in [
    "全面启用BI系统作为唯一利润核算基准，自动接入ERP与销售数据，替代人工粗算。",
    "AI工具用于协议文本、利润测算、图片生成和文案优化，形成“深夜生成、白天决策”的工作流。",
    "所有会议录音、协议文本、AI生成版本和最终确认版本需归档，便于后续追溯。",
    "团队对外保持低调，避免过早暴露销售数据和策略，引发竞品围剿。",
]:
    bullet(doc, item)

heading(doc, "十、争议点与处理结果", 1)
add_table(
    doc,
    ["争议/讨论点", "处理结果"],
    [
        ("协议瑕疵", "AI初版中关于合作方承担前期20%亏损的条款被认为不合理，最终删除。"),
        ("ROSI调整幅度", "运营方主张0.5增幅，主理人认为0.8更稳妥，最终采纳0.5并约定次日看效果。"),
        ("是否关停极速起量", "基于库存断货倒计时，一致同意立即关停。"),
        ("白色款是否保留", "虽存在审美分歧，但基于清仓目标达成一致。"),
        ("新品开发节奏", "有拓展意愿，但一致同意冰霸杯先立住，再考虑儿童杯扩色和新品。"),
    ],
    [2.0, 4.5],
)

heading(doc, "十一、关键决议", 1)
for item in [
    "项目方向：继续项目并签署新协议，固化20万元出资上限与所有权转让违约金条款。",
    "库存应急：ROSI从5.4调至6，预算从3300比索降至2800比索，关停极速起量，启动粉色款50比索优惠券链接。",
    "图片审核：冰霸杯图片次日白天完成终审，重点解决反光、色差、质感问题，确认后当晚替换。",
    "平台运营：TK平台儿童杯ROSI目标为10；虾皮维持399+30比索组合；TT平台直接标价399比索。",
    "工具应用：BI系统作为唯一利润核算基准，AI生成内容与录音互为印证，所有版本归档备查。",
]:
    bullet(doc, item)

heading(doc, "十二、行动项", 1)
add_table(
    doc,
    ["执行人", "具体任务", "截止时间", "优先级"],
    [
        ("全体", "完成新协议文本逐条确认，重点核验20万元上限条款与所有权转让违约金条款。", "2026年5月26日", "高"),
        ("运营团队", "跟进儿童杯库存，核对粉/黄/蓝/白各SKU库存、订单占用、可售天数和补货周期。", "2026年5月26日", "高"),
        ("运营团队", "调整儿童杯广告：粉色ROSI从5.4调至6，预算从3300调至2800，关停极速起量。", "2026年5月26日", "高"),
        ("运营团队", "启用50比索优惠券激活粉色儿童杯链接，设置7天有效期并跟踪效果。", "2026年5月内", "高"),
        ("设计/图片团队", "完成冰霸杯全套图片审核，重点检查反光、色差、质感、水印、白底图、尺寸和细节图。", "2026年5月27日", "高"),
        ("运营团队", "冰霸杯图片审核通过后执行平台替换，并跟进点击率、转化率和ROSI变化。", "审核后当晚", "高"),
        ("采购团队", "确认第二批补货数量不低于1500个，并倒排生产与物流周期。", "2026年5月内", "高"),
        ("运营团队", "补足Star Shop考核缺口13单，确保口头确认单达标。", "2026年5月底", "中"),
        ("数据/财务", "统一ROI、ROSI、库存、销量、广告费、佣金、优惠券和毛利口径，全部沉淀至BI或固定复盘表。", "本周内", "中"),
    ],
    [1.05, 3.95, 1.05, 0.45],
)

heading(doc, "十三、会议总结", 1)
para(
    doc,
    "本次会议是一次围绕项目是否继续、如何继续以及如何止损增效展开的决策会。会议将问题拆解为协议边界、财务底线、儿童杯库存、儿童杯广告、冰霸杯图片、平台策略、竞品动态和工具协作八个维度，并形成了可执行的行动项。"
)
para(
    doc,
    "后续重点是：以新协议锁定权责边界，以BI系统统一利润口径，以千亿ERP监控儿童杯库存，以广告数据控制儿童杯放量节奏，以冰霸杯图片整改承接后续转化。当前所有动作均服务于“不亏钱、不断货、不盲目放量、先稳基本盘”的经营目标。"
)

doc.core_properties.title = "5.26 周例会会议纪要"
doc.core_properties.subject = "简要详细版会议纪要"
doc.core_properties.author = "Codex"
doc.core_properties.keywords = "会议纪要, 儿童杯库存, 儿童杯广告, 冰霸杯图片, ROSI, BI"
doc.save(OUT)
print(OUT)
