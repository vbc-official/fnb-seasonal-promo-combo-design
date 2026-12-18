#!/usr/bin/env python3
"""Python runner and input validator for fnb-seasonal-promo-combo-design."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "323",
  "slug": "fnb-seasonal-promo-combo-design",
  "title": "Thiết kế Combo theo mùa và chương trình khuyến mãi tăng khách giờ thấp điểm",
  "description": "Xây dựng chiến lược khuyến mãi thông minh trong ngành F&B: thiết kế các gói Combo theo mùa/dịp lễ (Tết, Mùa hè, Giáng sinh) và chương trình kích cầu giờ thấp điểm (Happy Hour, Afternoon Tea) giúp tăng doanh thu và tận dụng công suất dư thừa mà không phá vỡ định vị giá.",
  "category": "F&B, Nhà hàng, Khách sạn & Du lịch",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Khung giờ/ngày thấp điểm cần kéo khách",
      "detail": "Khung giờ vắng khách cụ thể (ví dụ 14h-17h) và tệp khách hàng tiềm năng quanh khu vực vào giờ đó (nhân viên văn phòng, sinh viên, mẹ bỉm sữa)."
    },
    {
      "field": "Danh sách món & biên lợi nhuận",
      "detail": "Giá vốn và lãi gộp của các món định đưa vào Combo (nên kết hợp món chính hút khách + món phụ/đồ uống có biên lãi cao)."
    },
    {
      "field": "Mùa vụ hoặc dịp lễ mục tiêu",
      "detail": "Sự kiện/mùa cụ thể (Mùa xoài/vải, Mùa mưa, Mùa lễ hội cuối năm) và thời gian chạy chương trình."
    },
    {
      "field": "Ngân sách & mục tiêu doanh thu",
      "detail": "Mức Food Cost tối đa cho phép của Combo (thường <= 32-35%) và số lượng Combo kỳ vọng bán được."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Xác định mục tiêu khuyến mãi và đối tượng khách hàng theo khung giờ",
      "actions": [
        "Đo lường chỉ số RevPASH (Doanh thu trên mỗi ghế khả dụng theo giờ) để khoanh vùng chính xác khung giờ cần kích cầu (chỉ khuyến mãi đúng khung giờ thấp điểm, không áp dụng tràn lan sang giờ cao điểm đang kín bàn).",
        "Xác định đúng tệp khách xuất hiện vào giờ đó (ví dụ: 14h-17h là dân văn phòng họp nhóm cần Set Trà chiều, hoặc sinh viên cần Combo đồng giá nhẹ nhàng)."
      ]
    },
    {
      "stepTitle": "Thiết kế cấu trúc Combo tối ưu Lãi gộp bằng tiền (Bundle Engineering)",
      "actions": [
        "Ghép cặp thông minh: 1 món chủ lực có độ nhận diện cao (nhưng Food Cost trung bình) + 1 đồ uống hoặc món ăn kèm có Food Cost rất thấp (15-20%) để kéo biên lợi nhuận chung của cả Combo lên mức an toàn.",
        "Áp dụng hiệu ứng mồi nhử (Decoy Effect) với 3 lựa chọn: Combo 1 người, Combo 2 người và Combo Nhóm 4 người có mức tiết kiệm tăng dần để hướng khách chọn gói lớn hơn."
      ]
    },
    {
      "stepTitle": "Lựa chọn hình thức khuyến mãi bảo vệ thương hiệu thay vì giảm giá trực tiếp",
      "actions": [
        "Ưu tiên các hình thức giữ nguyên giá trị cảm nhận: Tặng kèm món phụ (Free Dessert/Drink), Mua 1 Tặng 1 cho nhóm đồ uống lãi cao vào Happy Hour, hoặc Nâng cấp size miễn phí.",
        "Gắn điều kiện giới hạn rõ ràng (Time-boxed & Scarcity): chỉ áp dụng từ 14h-17h Thứ 2 đến Thứ 5, hoặc chỉ bán 30 phần mỗi ngày với món theo mùa."
      ]
    },
    {
      "stepTitle": "Kiểm tra tuân thủ pháp luật về Khuyến mãi (Nghị định 81/2018 & 128/2024)",
      "actions": [
        "Đảm bảo mức giảm giá không vượt quá hạn mức tối đa 50% (trừ các chương trình khuyến mãi tập trung theo quy định nhà nước).",
        "Kiểm tra xem chương trình có thuộc diện phải thông báo hoạt động khuyến mãi trực tuyến đến Sở Công Thương trước khi thực hiện hay được miễn thông báo (như khuyến mãi có tổng giá trị giải thưởng dưới 100 triệu đồng hoặc bán hàng qua sàn TMĐT tùy trường hợp theo Nghị định 128/2024/NĐ-CP)."
      ]
    },
    {
      "stepTitle": "Truyền thông tại điểm bán và đo lường hiệu quả sau chiến dịch",
      "actions": [
        "Đặt Tent-card tại bàn, Standee ngoài cửa và chạy bài quảng cáo bán kính 2-3km quanh quán nhắm vào khung giờ trước giờ thấp điểm 1-2 tiếng.",
        "Đánh giá hiệu quả sau 14-30 ngày dựa trên Lãi gộp tăng thêm (Incremental Profit) và Tỷ lệ khách quay lại vào giờ bình thường."
      ]
    }
  ],
  "rules": [
    "RevPASH (Doanh thu trên mỗi ghế mỗi giờ) = Tổng doanh thu trong khung giờ / (Số lượng ghế x Số giờ hoạt động).",
    "Food Cost % của Combo = (Tổng giá vốn tất cả các món trong Combo / Giá bán Combo chưa VAT) x 100%.",
    "Quy tắc hòa vốn khuyến mãi: Nếu giảm giá 20% trên một món có lãi gộp ban đầu 60%, bạn phải bán được số lượng tăng thêm tối thiểu 50% chỉ để giữ nguyên tổng tiền lãi như cũ (vì 60% giảm 20% còn 40%; 60/40 = 1.5)."
  ],
  "pitfalls": [
    "Chạy chương trình giảm giá sốc vào cả giờ cao điểm Thứ 7 - Chủ nhật khiến khách quen trả tiền full bị mất bàn, làm doanh thu thực tế giảm sút.",
    "Tính sai bài toán sản lượng khi giảm giá sâu: giảm giá 25% mà không tính xem cần tăng bao nhiêu % số khách mới bù lại được phần lãi bị mất.",
    "Tổ chức bốc thăm trúng thưởng hoặc giảm giá lớn nhưng quên kiểm tra quy định thông báo Sở Công Thương theo Nghị định 81/2018/NĐ-CP & 128/2024/NĐ-CP."
  ],
  "checklist": [
    "Bảng tính thiết kế Combo theo mùa & Giờ thấp điểm (tính sẵn Food Cost % và Lãi gộp bằng tiền).",
    "Lịch khuyến mãi 12 tháng gắn với các dịp lễ và mùa vụ nguyên liệu tại Việt Nam.",
    "Kịch bản chạy chương trình Happy Hour / Afternoon Tea tăng doanh thu giờ vắng.",
    "Checklist kiểm tra tuân thủ pháp lý xúc tiến thương mại trước khi tung chiến dịch."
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
