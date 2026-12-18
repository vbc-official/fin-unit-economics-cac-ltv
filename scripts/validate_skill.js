#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function renderFullPlaybook(payload) {
  const val = validateInput(payload || {});
  const out = [
    `# Playbook: [${SKILL_SPEC.id}] ${SKILL_SPEC.title}`,
    `Ready: ${val.ready} (${val.readinessPercent}%)`,
    "",
    "## Steps",
  ];
  SKILL_SPEC.workflowSteps.forEach((s, i) => {
    out.push(`${i + 1}. ${s.stepTitle}`);
    s.actions.forEach((a) => out.push(`   - ${a}`));
  });
  out.push("", "## Rules");
  SKILL_SPEC.rules.forEach((r) => out.push(`- ${r}`));
  return out.join("\n");
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
