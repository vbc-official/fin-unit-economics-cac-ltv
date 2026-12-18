#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="228"
SKILL_SLUG="fin-unit-economics-cac-ltv"
REPO_URL="https://github.com/vbc-official/fin-unit-economics-cac-ltv.git"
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
  printf '  - %s: %s\n' "Chi phí thu hút khách hàng (S&M)" "Tổng chi phí quảng cáo, hoa hồng bán hàng, lương đội ngũ sales/marketing, khuyến mãi khách mới trong kỳ."
  printf '  - %s: %s\n' "Số lượng khách hàng mới" "Số khách hàng thực sự phát sinh giao dịch trả tiền lần đầu trong cùng kỳ tính chi phí."
  printf '  - %s: %s\n' "Giá trị đơn hàng & Tần suất mua" "AOV (Average Order Value), số lần mua lặp lại trung bình hoặc vòng đời khách hàng (Lifespan / Churn Rate)."
  printf '  - %s: %s\n' "Biên lợi nhuận gộp & Biến phí" "Giá vốn hàng bán, phí sàn/thanh toán, phí vận chuyển, đóng gói, tỷ lệ hoàn hàng."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bảng tính Unit Economics chi tiết theo kênh bán hàng và theo nhóm khách hàng (Cohort)."
  printf '%s\n' "2. [ ] Thác nước Biên đóng góp (Contribution Margin Waterfall) từ Doanh thu gộp đến CM1, CM2, CM3."
  printf '%s\n' "3. [ ] Bảng so sánh các chỉ số thực tế (CAC, LTV, LTV/CAC, Payback) với chuẩn ngành."
  printf '%s\n' "4. [ ] Danh sách khuyến nghị tối ưu kênh marketing và chính sách giá/khuyến mãi."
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
