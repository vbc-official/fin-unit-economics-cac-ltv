#!/usr/bin/env python3
"""Python runner and input validator for fin-unit-economics-cac-ltv."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "228",
  "slug": "fin-unit-economics-cac-ltv",
  "title": "Phân tích Unit Economics (CAC, LTV, Contribution Margin, Payback)",
  "description": "Đo lường và tối ưu hiệu quả kinh tế trên từng đơn vị khách hàng hoặc đơn hàng (Unit Economics) thông qua CAC, LTV, Biên đóng góp (Contribution Margin) và Thời gian hoàn vốn CAC Payback Period.",
  "category": "Tài chính Doanh nghiệp, Dòng tiền & Gọi vốn",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Chi phí thu hút khách hàng (S&M)",
      "detail": "Tổng chi phí quảng cáo, hoa hồng bán hàng, lương đội ngũ sales/marketing, khuyến mãi khách mới trong kỳ."
    },
    {
      "field": "Số lượng khách hàng mới",
      "detail": "Số khách hàng thực sự phát sinh giao dịch trả tiền lần đầu trong cùng kỳ tính chi phí."
    },
    {
      "field": "Giá trị đơn hàng & Tần suất mua",
      "detail": "AOV (Average Order Value), số lần mua lặp lại trung bình hoặc vòng đời khách hàng (Lifespan / Churn Rate)."
    },
    {
      "field": "Biên lợi nhuận gộp & Biến phí",
      "detail": "Giá vốn hàng bán, phí sàn/thanh toán, phí vận chuyển, đóng gói, tỷ lệ hoàn hàng."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Chuẩn hóa phạm vi đơn vị phân tích và kỳ dữ liệu",
      "actions": [
        "Xác định đơn vị đo lường phù hợp: theo từng Khách hàng (Customer-level) cho mô hình lặp lại/SaaS, hoặc theo từng Đơn hàng (Order-level) cho bán lẻ.",
        "Đồng bộ kỳ ghi nhận chi phí S&M và số khách hàng mới, có xét độ trễ chu kỳ bán hàng (Sales Cycle Lag) nếu là B2B."
      ]
    },
    {
      "stepTitle": "Tính Chi phí thu hút khách hàng (Blended CAC & Paid CAC)",
      "actions": [
        "Tính Paid CAC (chỉ gồm chi phí quảng cáo trả phí / khách từ kênh trả phí) và Fully-loaded CAC (gồm cả lương đội ngũ S&M, công cụ, agency).",
        "Phân tách CAC theo từng kênh (Facebook, Google, TikTok, Sales trực tiếp) để phát hiện kênh đang đốt tiền."
      ]
    },
    {
      "stepTitle": "Tính Biên đóng góp (Contribution Margin) ở 3 cấp độ",
      "actions": [
        "CM1: Doanh thu thuần trừ Giá vốn hàng bán (Gross Profit).",
        "CM2: CM1 trừ chi phí biến đổi thực hiện đơn hàng (vận chuyển, đóng gói, phí cổng thanh toán, hoàn hủy).",
        "CM3: CM2 trừ chi phí marketing biến đổi để tạo ra đơn hàng đó."
      ]
    },
    {
      "stepTitle": "Tính Giá trị vòng đời khách hàng (LTV) và Thời gian hoàn vốn (Payback)",
      "actions": [
        "Tính LTV dựa trên Biên lợi nhuận gộp hoặc CM2 (TUYỆT ĐỐI không tính trên Doanh thu gộp) nhân với vòng đời khách hàng thực tế.",
        "Tính tỷ lệ LTV/CAC và số tháng cần thiết để thu hồi lại chi phí CAC ban đầu (CAC Payback Period)."
      ]
    },
    {
      "stepTitle": "Phân tích độ nhạy và đề xuất ngưỡng ra quyết định",
      "actions": [
        "Chạy phân tích nhóm khách hàng (Cohort) theo tháng gia nhập để kiểm tra xu hướng LTV có bị suy giảm khi scale hay không.",
        "Đề xuất các đòn bẩy cải thiện: tăng AOV qua bán chéo, giảm tỷ lệ rời bỏ (Churn), hoặc cắt giảm kênh có Payback vượt ngưỡng."
      ]
    }
  ],
  "rules": [
    "Fully-loaded CAC = (Tổng chi phí Sales + Marketing trong kỳ) / (Số khách hàng mới trả tiền trong kỳ).",
    "LTV (mô hình định kỳ) = (ARPU x Biên lợi nhuận gộp %) / Tỷ lệ rời bỏ hàng tháng (Monthly Churn Rate).",
    "LTV (mô hình bán lẻ) = AOV x Tần suất mua/năm x Số năm gắn bó x Biên đóng góp CM2 (%).",
    "CAC Payback (tháng) = CAC / (Doanh thu bình quân tháng x Biên lợi nhuận gộp %).",
    "Ngưỡng chuẩn lành mạnh: LTV / CAC >= 3.0x và CAC Payback <= 12 tháng (hoặc ngay trên đơn đầu tiên với D2C vốn mỏng)."
  ],
  "pitfalls": [
    "Tính LTV bằng Doanh thu thay vì Lợi nhuận gộp/Biên đóng góp, dẫn đến ảo tưởng tỷ lệ LTV/CAC rất cao dù đang lỗ.",
    "Chỉ lấy chi phí chạy Ads chia cho tổng khách hàng (kể cả khách tự nhiên/giới thiệu) làm CAC bị làm đẹp giả tạo.",
    "Quên trừ tỷ lệ hoàn hàng, mã giảm giá và phí sàn TMĐT khiến CM2 thực tế thấp hơn nhiều so với tính toán trên giấy."
  ],
  "checklist": [
    "Bảng tính Unit Economics chi tiết theo kênh bán hàng và theo nhóm khách hàng (Cohort).",
    "Thác nước Biên đóng góp (Contribution Margin Waterfall) từ Doanh thu gộp đến CM1, CM2, CM3.",
    "Bảng so sánh các chỉ số thực tế (CAC, LTV, LTV/CAC, Payback) với chuẩn ngành.",
    "Danh sách khuyến nghị tối ưu kênh marketing và chính sách giá/khuyến mãi."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
