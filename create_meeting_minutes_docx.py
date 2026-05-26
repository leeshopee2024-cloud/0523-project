from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


OUT = "5.26周例会会议纪要-整理版.docx"


def set_cell_shading(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = tc_pr.find(qn("w:shd"))
    if shd is None:
        shd = OxmlElement("w:shd")
        tc_pr.append(shd)
    shd.set(qn("w:fill"), fill)


def set_cell_margins(cell, top=80, start=120, bottom=80, end=120):
    tc = cell._tc
    tc_pr = tc.get_or_add_tcPr()
    tc_mar = tc_pr.first_child_found_in("w:tcMar")
    if tc_mar is None:
        tc_mar = OxmlElement("w:tcMar")
        tc_pr.append(tc_mar)
    for m, v in (("top", top), ("start", start), ("bottom", bottom), ("end", end)):
        node = tc_mar.find(qn(f"w:{m}"))
        if node is None:
            node = OxmlElement(f"w:{m}")
            tc_mar.append(node)
        node.set(qn("w:w"), str(v))
        node.set(qn("w:type"), "dxa")


def set_table_widths(table, widths):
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
            set_cell_margins(cell)


def add_page_number(paragraph):
    paragraph.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    run = paragraph.add_run("第 ")
    fld_char1 = OxmlElement("w:fldChar")
    fld_char1.set(qn("w:fldCharType"), "begin")
    instr_text = OxmlElement("w:instrText")
    instr_text.set(qn("xml:space"), "preserve")
    instr_text.text = "PAGE"
    fld_char2 = OxmlElement("w:fldChar")
    fld_char2.set(qn("w:fldCharType"), "end")
    run._r.append(fld_char1)
    run._r.append(instr_text)
    run._r.append(fld_char2)
    paragraph.add_run(" 页")


def set_run_east_asia(run, font_name="Microsoft YaHei"):
    r_pr = run._r.get_or_add_rPr()
    r_fonts = r_pr.rFonts
    if r_fonts is None:
        r_fonts = OxmlElement("w:rFonts")
        r_pr.append(r_fonts)
    r_fonts.set(qn("w:eastAsia"), font_name)


def add_heading(doc, text, level=1):
    p = doc.add_paragraph(style=f"Heading {level}")
    p.add_run(text)
    return p


def add_bullet(doc, text):
    p = doc.add_paragraph(style="List Bullet")
    p.add_run(text)
    return p


def add_number(doc, text):
    p = doc.add_paragraph(style="List Number")
    p.add_run(text)
    return p


def add_callout(doc, title, body):
    table = doc.add_table(rows=1, cols=1)
    table.style = "Table Grid"
    set_table_widths(table, [6.5])
    cell = table.cell(0, 0)
    set_cell_shading(cell, "F4F6F9")
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(3)
    r = p.add_run(title)
    r.bold = True
    r.font.color.rgb = RGBColor(31, 77, 120)
    p2 = cell.add_paragraph()
    p2.paragraph_format.space_after = Pt(0)
    p2.add_run(body)
    doc.add_paragraph()


doc = Document()
section = doc.sections[0]
section.page_width = Inches(8.5)
section.page_height = Inches(11)
for attr in ("top_margin", "right_margin", "bottom_margin", "left_margin"):
    setattr(section, attr, Inches(1))
section.header_distance = Inches(0.492)
section.footer_distance = Inches(0.492)

styles = doc.styles
normal = styles["Normal"]
normal.font.name = "Calibri"
normal._element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft YaHei")
normal.font.size = Pt(11)
normal.paragraph_format.space_after = Pt(6)
normal.paragraph_format.line_spacing = 1.10

for name, size, color, before, after in [
    ("Heading 1", 16, "2E74B5", 16, 8),
    ("Heading 2", 13, "2E74B5", 12, 6),
    ("Heading 3", 12, "1F4D78", 8, 4),
]:
    style = styles[name]
    style.font.name = "Calibri"
    style._element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft YaHei")
    style.font.size = Pt(size)
    style.font.color.rgb = RGBColor.from_string(color)
    style.font.bold = True
    style.paragraph_format.space_before = Pt(before)
    style.paragraph_format.space_after = Pt(after)

for name in ("List Bullet", "List Number"):
    style = styles[name]
    style.font.name = "Calibri"
    style._element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft YaHei")
    style.font.size = Pt(11)
    style.paragraph_format.space_after = Pt(6)
    style.paragraph_format.line_spacing = 1.10

footer_p = section.footer.paragraphs[0]
footer_p.style = normal
add_page_number(footer_p)

title = doc.add_paragraph()
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
title.paragraph_format.space_after = Pt(6)
title_run = title.add_run("5.26 周例会会议纪要")
title_run.bold = True
title_run.font.size = Pt(20)
title_run.font.name = "Calibri"
set_run_east_asia(title_run)
title_run.font.color.rgb = RGBColor(11, 37, 69)

sub = doc.add_paragraph()
sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
sub.paragraph_format.space_after = Pt(14)
sub_run = sub.add_run("整理版 | 重点：儿童杯库存与广告跟进、冰霸杯图片审核")
sub_run.font.size = Pt(10)
sub_run.font.color.rgb = RGBColor(85, 85, 85)
set_run_east_asia(sub_run)

add_heading(doc, "一、会议基本信息", 1)
info = doc.add_table(rows=5, cols=2)
info.style = "Table Grid"
set_table_widths(info, [1.5, 5.0])
info_rows = [
    ("会议时间", "2024年5月26日晚"),
    ("会议主题", "项目推进、库存与广告复盘、图片审核、平台ROI/ROSI优化、工具协同"),
    ("会议形式", "线上会议"),
    ("会议输出", "明确本周关键跟进项、审核项、风险项及责任分工"),
    ("备注", "本纪要根据会议AI摘要与会后口径校正整理，个别经营数据以后台和财务复核结果为准。"),
]
for i, (k, v) in enumerate(info_rows):
    info.cell(i, 0).text = k
    info.cell(i, 1).text = v
    set_cell_shading(info.cell(i, 0), "F2F4F7")
    for cell in info.row_cells(i):
        for p in cell.paragraphs:
            p.paragraph_format.space_after = Pt(0)
        if i == 0:
            pass

add_callout(
    doc,
    "会议结论",
    "本次会议的执行重点不是泛泛复盘，而是聚焦三件事：第一，持续跟进儿童杯库存，确认现货、待入库、待出库与补货节奏；第二，持续跟进儿童杯广告，围绕ROI/ROSI、预算、订单量和转化效率做日常监控；第三，集中审核冰霸杯图片，确保主图、白底图、颜色、质感、反光、水印和尺寸表达符合上线要求。",
)

add_heading(doc, "二、核心结论", 1)
for item in [
    "儿童杯库存为本周重点跟进对象，需要明确现货、待入库、待出库、补货批次、生产进度和预计到货时间。",
    "儿童杯广告为本周重点运营对象，需要持续关注广告花费、订单量、点击率、转化率、ROI/ROSI和优惠券使用情况。",
    "冰霸杯图片为本周重点审核对象，需要在上线或替换前完成主图、白底图、颜色、质感、反光、水印、尺寸展示和细节图检查。",
    "平台经营数据口径需要统一，尤其是ROI、ROSI、库存、销量、广告费用、优惠券和佣金等指标，最终以后台与BI系统复核为准。",
    "协议、财务模型与采购节点仍需同步推进，涉及出资上限、违约条款、采购计划和利润模型的内容应形成书面确认。",
]:
    add_bullet(doc, item)

add_heading(doc, "三、重点跟进事项", 1)
add_heading(doc, "1. 儿童杯库存", 2)
for item in [
    "核对儿童杯各颜色、各SKU的现货库存，区分可售库存、锁定库存、待出库库存和异常库存。",
    "确认儿童杯补货批次，包括生产进度、预计入库时间、物流节点和可能影响销售连续性的缺口。",
    "重点关注白色等高动销款式是否存在断货风险，提前判断是否需要补货或调整广告节奏。",
    "库存跟进结果需与广告投放节奏联动，避免广告放量后库存承接不足。",
]:
    add_bullet(doc, item)

add_heading(doc, "2. 儿童杯广告", 2)
for item in [
    "每日跟进儿童杯广告投放数据，重点查看花费、曝光、点击、点击率、转化率、订单量、ROI/ROSI。",
    "结合售价、佣金、优惠券、物流成本和广告费用复核实际利润，避免只看订单增长而忽略利润质量。",
    "关注TK平台儿童杯ROSI目标，若数据波动明显，需要及时调整预算、素材、关键词或优惠券策略。",
    "广告数据需沉淀到固定表格或BI系统，便于横向比较不同日期、不同SKU、不同素材的表现。",
]:
    add_bullet(doc, item)

add_heading(doc, "四、重点审核事项：冰霸杯图片", 1)
for item in [
    "审核对象明确为冰霸杯图片，不是儿童杯图片。",
    "审核范围包括主图、白底图、场景图、细节图、颜色图、尺寸展示图及平台要求的其他素材。",
    "重点检查图片是否存在水印、尺寸不清、颜色偏差、反光过强、材质质感不一致、构图不统一、白底不干净等问题。",
    "白色、奶油黄、蓝色等款式需要保持风格统一，避免同一产品系列呈现出明显的色差或质感差异。",
    "图片审核通过后再进行平台替换；替换后继续观察点击率、转化率和广告表现是否改善。",
]:
    add_bullet(doc, item)

add_heading(doc, "五、协议与财务相关事项", 1)
for item in [
    "会议明确不再继续推进中品项目沟通，转向落实整套新协议方案。",
    "新协议需明确项目出资上限、采购节点、执行权安排、违约责任、费用归属和财务模型口径。",
    "涉及20万元出资上限、延长销售周期目标、图片质量不达标等条款，需在协议中形成书面约束。",
    "财务模型需要与利润测算表、平台费用、广告费用、优惠券、佣金和实际成交数据保持一致。",
]:
    add_bullet(doc, item)

add_heading(doc, "六、平台运营与数据口径", 1)
for item in [
    "TK平台儿童杯仍需关注ROI/ROSI表现，目标数据需要以后台实际结果复核。",
    "单品售价、优惠券、佣金、广告费用和物流成本需要统一纳入利润模型。",
    "ROSI提升、广告放量、优惠券配置等结论，不能只依据单次会议口径，需结合后台连续数据判断。",
    "BI系统应作为后续利润核算和经营复盘的统一基准，避免多版本表格造成口径不一致。",
]:
    add_bullet(doc, item)

add_heading(doc, "七、行动项", 1)
action = doc.add_table(rows=1, cols=5)
action.style = "Table Grid"
set_table_widths(action, [1.15, 2.7, 1.25, 0.95, 0.45])
headers = ["负责人/部门", "具体任务", "截止时间", "状态", "优先级"]
for j, h in enumerate(headers):
    cell = action.cell(0, j)
    cell.text = h
    set_cell_shading(cell, "E8EEF5")
    for p in cell.paragraphs:
        p.runs[0].bold = True
        p.paragraph_format.space_after = Pt(0)
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER

rows = [
    ("运营团队", "跟进儿童杯库存，核对现货、待入库、待出库、补货批次、生产进度及预计到货时间。", "5月28日", "进行中", "高"),
    ("运营团队", "跟进儿童杯广告数据，复盘广告花费、点击率、转化率、订单量、ROI/ROSI及优惠券效果。", "持续跟进", "进行中", "高"),
    ("图片/设计团队", "审核冰霸杯全部图片，重点检查主图、白底图、颜色、质感、反光、水印、尺寸表达和细节图。", "5月27日", "待完成", "高"),
    ("运营团队", "冰霸杯图片审核通过后完成平台替换，并观察替换后的点击率、转化率和广告表现。", "审核后", "待开始", "中"),
    ("采购/财务", "复核采购计划、出资上限、协议条款和利润模型，确保关键数据进入书面文件。", "5月28日", "进行中", "高"),
    ("运营/数据", "统一ROI、ROSI、库存、销量、佣金、广告费、优惠券等数据口径，沉淀至BI或固定复盘表。", "本周内", "进行中", "中"),
]
for row in rows:
    cells = action.add_row().cells
    for j, text in enumerate(row):
        cells[j].text = text
        for p in cells[j].paragraphs:
            p.paragraph_format.space_after = Pt(0)
            if j in (2, 3, 4):
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER

add_heading(doc, "八、风险与待确认事项", 1)
risks = [
    ("库存风险", "儿童杯若广告继续放量，需要提前确认高动销颜色和关键SKU库存是否足够，避免出现广告有效但库存承接不足。"),
    ("广告风险", "儿童杯广告不能只看花费和订单量，还需结合利润、优惠券、佣金和物流成本复核真实ROI/ROSI。"),
    ("图片风险", "冰霸杯图片若存在反光、色差、水印、质感不一致等问题，可能影响点击率、转化率及平台审核。"),
    ("数据风险", "不同表格、后台和会议口径可能不一致，需要以BI系统和后台原始数据为准。"),
    ("协议风险", "涉及出资上限、执行权、违约责任、采购计划等事项必须写入协议，避免后续口头理解不一致。"),
]
for title_text, body in risks:
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run(f"{title_text}：")
    r.bold = True
    p.add_run(body)

add_heading(doc, "九、会议总结", 1)
summary = (
    "本次会议围绕项目推进、库存与广告、图片质量、平台经营数据和工具协同进行了集中复盘。"
    "后续执行重点应聚焦在三条主线上：一是持续跟进儿童杯库存，确保销售和广告放量有库存支撑；"
    "二是持续跟进儿童杯广告，围绕ROI/ROSI和利润质量进行日常复盘；三是完成冰霸杯图片审核，"
    "确保素材质量满足平台上线和转化要求。协议与财务相关事项需同步形成书面确认，经营数据需统一沉淀到BI或固定复盘表中。"
)
doc.add_paragraph(summary)

add_heading(doc, "十、下次会议建议检查清单", 1)
for item in [
    "儿童杯库存是否已完成分SKU核对，是否存在断货风险。",
    "儿童杯广告ROI/ROSI是否达到预期，预算是否需要调整。",
    "冰霸杯图片是否已全部审核通过，是否已完成平台替换。",
    "冰霸杯图片替换后点击率、转化率是否有变化。",
    "协议关键条款是否已书面确认，财务模型是否完成复核。",
    "BI系统或固定复盘表是否已更新本周数据。",
]:
    add_bullet(doc, item)

doc.core_properties.title = "5.26 周例会会议纪要"
doc.core_properties.subject = "儿童杯库存与广告跟进、冰霸杯图片审核"
doc.core_properties.author = "Codex"
doc.core_properties.keywords = "会议纪要, 儿童杯, 冰霸杯, 库存, 广告, 图片审核"

doc.save(OUT)
print(OUT)
