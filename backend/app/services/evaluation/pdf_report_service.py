from __future__ import annotations

import json
import logging
from html import escape
from pathlib import Path
from typing import Any, Dict, List
from datetime import datetime

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.graphics.shapes import Drawing, Line, Polygon, String

logger = logging.getLogger("evaluation")


def _project_root() -> Path:
    # backend/app/services/evaluation/pdf_report_service.py -> 根目录 .../服创
    return Path(__file__).resolve().parents[4]


def _output_dir() -> Path:
    out = _project_root() / "output"
    out.mkdir(parents=True, exist_ok=True)
    return out


def _register_chinese_font() -> str:
    """
    在 Windows 上优先注册一个常见中文字体，避免中文变成小方块。
    返回可用的字体名称。
    """
    # 常见中文字体文件名（优先顺序）
    candidates = [
        ("MSYH", r"C:\Windows\Fonts\msyh.ttc"),
        ("SimSun", r"C:\Windows\Fonts\simsun.ttc"),
        ("SimHei", r"C:\Windows\Fonts\simhei.ttf"),
    ]
    for name, path_str in candidates:
        path = Path(path_str)
        if path.is_file():
            try:
                pdfmetrics.registerFont(TTFont(name, str(path)))
                logger.info("评分：已注册中文字体 %s", name)
                return name
            except Exception as e:
                logger.warning("评分：注册字体失败 %s (%s)", path, e)
                continue
    logger.warning("评分：未找到可用中文字体，将使用默认字体（中文可能显示异常）")
    return "Helvetica"


def _safe(text: Any) -> str:
    return escape(str(text or ""))


def _body_html_paragraphs(text: str) -> str:
    """ReportLab Paragraph 可用的换行：先转义再 <br/>。"""
    raw = str(text or "").strip()
    if not raw:
        return ""
    return _safe(raw).replace("\n", "<br/>")


def _reasoning_plain_zh(reasoning: str) -> str:
    """若模型把整段结论误输出为 JSON，转为可读中文段落；普通中文综述原样返回。"""
    s = str(reasoning or "").strip()
    if not s:
        return ""
    # 避免正文里偶发「{」被误解析成 JSON
    if not s.startswith("{"):
        return s

    def _parse_json_object(text: str) -> dict | None:
        try:
            o = json.loads(text)
            return o if isinstance(o, dict) else None
        except Exception:
            pass
        start = text.find("{")
        if start == -1:
            return None
        depth = 0
        for i in range(start, len(text)):
            if text[i] == "{":
                depth += 1
            elif text[i] == "}":
                depth -= 1
                if depth == 0:
                    try:
                        o = json.loads(text[start : i + 1])
                        return o if isinstance(o, dict) else None
                    except Exception:
                        return None
        return None

    obj = _parse_json_object(s)
    if obj is None:
        return s
    if "dimensions" not in obj and "reasoning" not in obj and "next_plan" not in obj:
        return s
    lines: list[str] = []
    if obj.get("reasoning"):
        lines.append(str(obj["reasoning"]).strip())
    dims = obj.get("dimensions")
    if isinstance(dims, dict) and dims:
        lines.append("各维度得分（模型原始输出）：")
        for k, v in dims.items():
            lines.append(f"· {k}：{v}")
    if obj.get("next_plan"):
        lines.append(str(obj["next_plan"]).strip())
    for k, v in obj.items():
        if k in ("reasoning", "dimensions", "next_plan"):
            continue
        if v is None or v == "":
            continue
        if isinstance(v, (dict, list)):
            lines.append(f"{k}：{json.dumps(v, ensure_ascii=False)}")
        else:
            lines.append(f"{k}：{v}")
    return "\n".join(lines) if lines else s


def _candidate_answers(transcript: List[Dict[str, str]]) -> List[str]:
    answers: List[str] = []
    for item in transcript:
        role = str(item.get("role", "")).lower()
        if role != "user":
            continue
        content = str(item.get("content", "")).strip()
        if content:
            answers.append(content)
    return answers


def _pick_evidence(answers: List[str], keywords: List[str], fallback_idx: int = -1) -> str:
    if not answers:
        return "无有效回答样本。"
    # Prefer answers containing dimension keywords.
    for ans in answers:
        if any(k in ans for k in keywords):
            return ans[:260]
    # Fallback to most informative (longer) answer.
    sorted_answers = sorted(answers, key=len, reverse=True)
    if sorted_answers:
        return sorted_answers[max(min(fallback_idx, len(sorted_answers) - 1), 0)][:260]
    return answers[0][:260]


def _score_band(score: float | int | None) -> str:
    if score is None:
        return "未评估"
    s = float(score)
    if s >= 85:
        return "优秀"
    if s >= 70:
        return "良好"
    if s >= 60:
        return "合格"
    return "需提升"


def _dimension_analysis(
    dimensions: Dict[str, Any],
    answers: List[str],
    fluency: Dict[str, Any] | None,
    emotion: Dict[str, Any] | None,
    interview_type: str,
) -> List[Dict[str, str]]:
    base_defs = [
        ("岗位匹配度", "岗位匹配度", ["岗位", "项目", "职责", "业务", "匹配"]),
        ("专业硬实力", "专业硬实力", ["技术", "实现", "方案", "算法", "架构", "数据库"]),
        ("逻辑与思维", "逻辑与思维", ["首先", "其次", "最后", "步骤", "流程", "结构"]),
    ]
    extra_defs = [
        ("语言表达力", "语言表达力", ["嗯", "呃", "就是", "然后", "表达"]),
        ("情感与仪态", "情感与仪态", ["紧张", "自信", "状态", "情绪"]),
    ]
    dim_defs = base_defs if interview_type == "text" else [*base_defs, *extra_defs]

    results: List[Dict[str, str]] = []
    for idx, (key, label, kw) in enumerate(dim_defs):
        raw_score = dimensions.get(key, "-")
        try:
            score_val = float(raw_score)
            score_text = f"{int(round(score_val))}"
        except Exception:
            score_val = None
            score_text = str(raw_score)

        evidence = _pick_evidence(answers, kw, fallback_idx=idx if answers else -1)
        band = _score_band(score_val)

        extra = ""
        if key == "语言表达力" and fluency:
            extra = (
                f"语速约 {fluency.get('net_wpm', 'N/A')} 字/分钟，"
                f"口头禅 {fluency.get('filler_count', 'N/A')} 次，"
                f"停顿 {fluency.get('pause_count', 'N/A')} 次。"
            )
        elif key == "情感与仪态" and emotion:
            extra = (
                f"主导情绪：{emotion.get('dominant', 'N/A')}；"
                f"稳定性：{emotion.get('stability', 'N/A')}。"
            )

        suggestion = {
            "岗位匹配度": "回答中补充岗位关键职责与项目成果的直接映射，突出业务价值。",
            "专业硬实力": "补充技术选型依据（性能、成本、可维护性）和量化结果。",
            "逻辑与思维": "建议使用“背景-方案-结果-复盘”四段式，减少跳跃叙述。",
            "语言表达力": "控制语速并减少口头禅，关键句适当停顿提升信息密度。",
            "情感与仪态": "保持稳定语气和镜头互动，遇到追问先复述问题再回答。",
        }[key]

        results.append(
            {
                "label": label,
                "score": score_text,
                "band": band,
                "evidence": evidence,
                "analysis": f"{label}维度表现为「{band}」。{extra}".strip(),
                "suggestion": suggestion,
            }
        )
    return results


def generate_evaluation_pdf(
    *,
    session_id: str | None,
    job: str | None,
    overall: Dict[str, Any],
    fluency: Dict[str, Any] | None,
    emotion: Dict[str, Any] | None,
    transcript: List[Dict[str, str]],
    interview_type: str = "video",
) -> str:
    """
    生成一份包含各维度评分与详细说明的 PDF 报告，并保存在项目根目录的 output/ 下。
    返回相对路径（形如 "output/session-xxx.pdf"），方便前端 / 日志引用。
    """
    output_dir = _output_dir()
    ts = datetime.now().strftime("%Y%m%d_%H%M")
    interview_type_text = "文字" if interview_type == "text" else "视频"
    safe_job = str(job or "未指定岗位").replace("/", "-").replace("\\", "-").strip() or "未指定岗位"
    pdf_filename = f"{safe_job}_{ts}_{interview_type_text}.pdf"
    pdf_path = output_dir / pdf_filename

    logger.info("评分：开始生成 PDF 报告 %s", pdf_path)

    font_name = _register_chinese_font()

    doc = SimpleDocTemplate(str(pdf_path), pagesize=A4, leftMargin=20 * mm, rightMargin=20 * mm, topMargin=20 * mm, bottomMargin=20 * mm)
    styles = getSampleStyleSheet()

    title_style = styles["Title"]
    h2 = styles["Heading2"]
    h3 = styles["Heading3"]
    body = styles["BodyText"]
    small = ParagraphStyle("Small", parent=body, fontSize=9, leading=13)

    # 更适合中文的简单设置
    title_style.fontSize = 20
    h2.fontSize = 14
    h3.fontSize = 12
    body.fontSize = 10.5
    body.leading = 14

    # 使用中文字体
    title_style.fontName = font_name
    h2.fontName = font_name
    h3.fontName = font_name
    body.fontName = font_name
    small.fontName = font_name

    story: list[Any] = []

    story.append(Paragraph("候选人综合面试评估报告", title_style))
    story.append(Spacer(1, 8 * mm))

    if interview_type == "text":
        report_desc = "本报告基于本次文字面试对话与评分模型生成；无语音与实时表情采集数据。"
    else:
        if emotion and (
            emotion.get("distribution")
            or emotion.get("dominant")
            or emotion.get("score") is not None
        ):
            report_desc = "本报告基于本次视频/数字人答辩对话、语言表达力客观指标与表情仪态分析生成。"
        else:
            report_desc = (
                "本报告基于本次视频/数字人答辩对话与语言表达力客观指标生成；"
                "本次未采集或未上报表情帧统计，故不含表情分布类客观数据。"
            )
    basic_info = (
        f"会话 ID：{_safe(session_id or 'N/A')}<br/>"
        f"岗位：{_safe(job or '未指定')}<br/>"
        f"报告说明：{report_desc}"
    )
    story.append(Paragraph(basic_info, body))
    story.append(Spacer(1, 6 * mm))

    dims = overall.get("dimensions", {}) or {}
    total = overall.get("total", 0)
    total_band = _score_band(total)

    # 雷达图（文字3维，视频5维）
    radar_keys = ["岗位匹配度", "专业硬实力", "逻辑与思维"]
    if interview_type != "text":
        radar_keys += ["语言表达力", "情感与仪态"]
    radar_values: List[float] = []
    for key in radar_keys:
        try:
            radar_values.append(max(0.0, min(100.0, float(dims.get(key, 0)))))
        except Exception:
            radar_values.append(0.0)
    if radar_values:
        story.append(Paragraph("维度雷达图", h3))
        drawing_size = 110 * mm
        center = float(drawing_size / 2)
        radius = float(drawing_size * 0.36)
        drawing = Drawing(drawing_size, drawing_size)
        import math

        # grid
        steps = 5
        n = len(radar_keys)
        for step in range(1, steps + 1):
            ratio = step / steps
            pts = []
            for i in range(n):
                angle = -math.pi / 2 + 2 * math.pi * i / n
                x = center + radius * ratio * math.cos(angle)
                y = center + radius * ratio * math.sin(angle)
                pts.extend([x, y])
            drawing.add(Polygon(pts, strokeColor=colors.HexColor("#DDE5F5"), fillColor=None, strokeWidth=0.8))

        # axes + labels
        for i, name in enumerate(radar_keys):
            angle = -math.pi / 2 + 2 * math.pi * i / n
            x = center + radius * math.cos(angle)
            y = center + radius * math.sin(angle)
            drawing.add(Line(center, center, x, y, strokeColor=colors.HexColor("#C9D4EE"), strokeWidth=0.5))
            lx = center + (radius + 10) * math.cos(angle)
            ly = center + (radius + 10) * math.sin(angle)
            drawing.add(String(lx, ly, name, fontName=font_name, fontSize=8, fillColor=colors.HexColor("#44516E")))

        # score polygon
        value_pts = []
        for i, val in enumerate(radar_values):
            ratio = val / 100.0
            angle = -math.pi / 2 + 2 * math.pi * i / n
            x = center + radius * ratio * math.cos(angle)
            y = center + radius * ratio * math.sin(angle)
            value_pts.extend([x, y])
        drawing.add(
            Polygon(
                value_pts,
                strokeColor=colors.HexColor("#4F7DFF"),
                fillColor=colors.Color(79 / 255, 125 / 255, 255 / 255, alpha=0.25),
                strokeWidth=1.6,
            )
        )
        story.append(drawing)
        story.append(Spacer(1, 4 * mm))

    # 总分 + 维度表格
    story.append(Paragraph("一、总评概览", h2))
    story.append(Paragraph(f"综合评分：<b>{_safe(total)}</b> / 100（等级：<b>{_safe(total_band)}</b>）", body))
    story.append(Spacer(1, 3 * mm))

    if dims:
        data = [["维度", "得分", "等级"]]
        for k, v in dims.items():
            data.append([str(k), str(v), _score_band(v)])
        table = Table(data, colWidths=[48 * mm, 24 * mm, 24 * mm])
        table.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#E8EEF7")),
                    ("TEXTCOLOR", (0, 0), (-1, 0), colors.black),
                    ("ALIGN", (0, 0), (-1, -1), "LEFT"),
                    ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
                    ("FONTNAME", (0, 0), (-1, -1), font_name),
                    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F8FAFD")]),
                ]
            )
        )
        story.append(table)
        story.append(Spacer(1, 6 * mm))

    # 面试结论（LLM 原始说明）
    reasoning = overall.get("reasoning") or ""
    story.append(Paragraph("二、综合结论与关键观察", h2))
    story.append(Spacer(1, 2 * mm))
    reasoning_display = _reasoning_plain_zh(reasoning) if reasoning else ""
    if reasoning_display.strip():
        story.append(Paragraph(_body_html_paragraphs(reasoning_display), body))
    else:
        story.append(
            Paragraph(
                _safe("本次未生成详细文字综述（模型无输出或解析为空），请以维度得分与逐条评估为准。"),
                body,
            )
        )
    story.append(Spacer(1, 6 * mm))

    # 逐维度详细评估（绑定作答证据）
    story.append(Paragraph("三、逐维度评分与作答证据", h2))
    story.append(Spacer(1, 2 * mm))
    answers = _candidate_answers(transcript)
    dim_rows = _dimension_analysis(dims, answers, fluency, emotion, interview_type)
    for row in dim_rows:
        story.append(Paragraph(f"{_safe(row['label'])}（{_safe(row['score'])}/100，{_safe(row['band'])}）", h3))
        story.append(Paragraph(f"评估说明：{_safe(row['analysis'])}", body))
        story.append(Paragraph(f"作答证据：{_safe(row['evidence'])}", body))
        story.append(Paragraph(f"改进建议：{_safe(row['suggestion'])}", body))
        story.append(Spacer(1, 3 * mm))

    # 客观指标区（语言/情绪）：文字面试不展示语速、口头禅等语音指标
    story.append(Paragraph("四、客观指标明细", h2))
    story.append(Spacer(1, 2 * mm))
    if interview_type == "text":
        story.append(Paragraph("本次为文字面试，无语音数据，不评估语速、口头禅、流畅度等语音相关指标。", body))
        story.append(Spacer(1, 3 * mm))
    else:
        if fluency:
            fillers = ", ".join(fluency.get("detected_fillers", []) or []) or "无"
            flu_lines = [
                f"语言表达力总分：{fluency.get('total_score', 'N/A')} / 100",
                f"净语速：{fluency.get('net_wpm', 'N/A')} 字/分钟",
                f"语速得分：{fluency.get('speed_score', 'N/A')}；流畅度得分：{fluency.get('fluency_score', 'N/A')}",
                f"口头禅次数：{fluency.get('filler_count', 'N/A')}（{fillers}）",
                f"停顿次数：{fluency.get('pause_count', 'N/A')}",
                f"系统评语：{fluency.get('evaluation', '')}",
            ]
            story.append(Paragraph("<br/>".join(_safe(x) for x in flu_lines), body))
            story.append(Spacer(1, 3 * mm))
        if emotion:
            dist = emotion.get("distribution") or {}
            dist_str = "；".join(f"{k}: {round(v * 100, 1)}%" for k, v in dist.items()) if dist else "N/A"
            emo_lines = [
                f"情绪得分：{emotion.get('score', 'N/A')} / 100",
                f"主导情绪：{emotion.get('dominant', 'N/A')}",
                f"情绪分布：{dist_str}",
                f"稳定性：{emotion.get('stability', 'N/A')}",
                f"说明：{emotion.get('notes', '')}",
            ]
            story.append(Paragraph("<br/>".join(_safe(x) for x in emo_lines), body))
            story.append(Spacer(1, 3 * mm))
        if not fluency and not emotion:
            story.append(Paragraph("本次未提供语言表达或情绪客观指标数据。", body))
            story.append(Spacer(1, 3 * mm))

    # 回答节选（保证每份报告都绑定真实作答）
    story.append(Paragraph("五、候选人作答节选（本次会话）", h2))
    story.append(Spacer(1, 2 * mm))
    if answers:
        for idx, ans in enumerate(answers[-8:], start=1):
            story.append(Paragraph(f"Q{idx} 回答：{_safe(ans[:420])}", small))
            story.append(Spacer(1, 1 * mm))
    else:
        story.append(Paragraph("未采集到有效作答内容。", body))

    story.append(Spacer(1, 5 * mm))
    story.append(Paragraph("六、下一步提升计划（建议）", h2))
    story.append(Spacer(1, 2 * mm))
    next_plan = str(overall.get("next_plan") or "").strip()
    next_display = _reasoning_plain_zh(next_plan) if next_plan else ""
    if next_display.strip():
        story.append(Paragraph(_body_html_paragraphs(next_display), body))
    else:
        story.append(
            Paragraph(
                _safe("（以下为通用建议模板，未命中个性化计划时展示）"),
                body,
            )
        )
        story.append(Spacer(1, 2 * mm))
        story.append(
            Paragraph(
                "短期（1周）：针对低分维度进行 3 次定向模拟问答，巩固薄弱环节。",
                body,
            )
        )
        story.append(Spacer(1, 2 * mm))
        story.append(
            Paragraph(
                "中期（1月）：建立「问题拆解-方案比较-结果复盘」答题模板，并在每次模拟后复盘改进。",
                body,
            )
        )

    doc.build(story)

    rel_path = f"output/{pdf_filename}"
    logger.info("评分：PDF 报告生成完成 %s", rel_path)
    return rel_path

