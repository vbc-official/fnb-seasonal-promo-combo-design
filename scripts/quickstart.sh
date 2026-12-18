#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="323"
SKILL_SLUG="fnb-seasonal-promo-combo-design"
REPO_URL="https://github.com/vbc-official/fnb-seasonal-promo-combo-design.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Khung giờ/ngày thấp điểm cần kéo khách" "Khung giờ vắng khách cụ thể (ví dụ 14h-17h) và tệp khách hàng tiềm năng quanh khu vực vào giờ đó (nhân viên văn phòng, sinh viên, mẹ bỉm sữa)."
  printf '  - %s: %s\n' "Danh sách món & biên lợi nhuận" "Giá vốn và lãi gộp của các món định đưa vào Combo (nên kết hợp món chính hút khách + món phụ/đồ uống có biên lãi cao)."
  printf '  - %s: %s\n' "Mùa vụ hoặc dịp lễ mục tiêu" "Sự kiện/mùa cụ thể (Mùa xoài/vải, Mùa mưa, Mùa lễ hội cuối năm) và thời gian chạy chương trình."
  printf '  - %s: %s\n' "Ngân sách & mục tiêu doanh thu" "Mức Food Cost tối đa cho phép của Combo (thường <= 32-35%) và số lượng Combo kỳ vọng bán được."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bảng tính thiết kế Combo theo mùa & Giờ thấp điểm (tính sẵn Food Cost % và Lãi gộp bằng tiền)."
  printf '%s\n' "2. [ ] Lịch khuyến mãi 12 tháng gắn với các dịp lễ và mùa vụ nguyên liệu tại Việt Nam."
  printf '%s\n' "3. [ ] Kịch bản chạy chương trình Happy Hour / Afternoon Tea tăng doanh thu giờ vắng."
  printf '%s\n' "4. [ ] Checklist kiểm tra tuân thủ pháp lý xúc tiến thương mại trước khi tung chiến dịch."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
