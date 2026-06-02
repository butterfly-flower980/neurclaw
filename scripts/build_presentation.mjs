import { createRequire } from "node:module";
import path from "node:path";
import { fileURLToPath } from "node:url";

const require = createRequire("C:/Users/lenovo/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/.pnpm/pptxgenjs@4.0.1/node_modules/pptxgenjs/package.json");
const pptxgen = require("pptxgenjs");

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const OUT = path.join(ROOT, "reports", "neuroclaw_eeg_cognitive_state_extension.pptx");
const pptx = new pptxgen();
pptx.layout = "LAYOUT_WIDE";
pptx.author = "NeuroClaw EEG Extension";
pptx.subject = "EEG cognitive state decoding";
pptx.title = "基于 NeuroClaw 的 EEG 认知状态识别扩展研究";
pptx.company = "Course Project";
pptx.lang = "zh-CN";
pptx.theme = {
  headFontFace: "Microsoft YaHei",
  bodyFontFace: "Microsoft YaHei",
  lang: "zh-CN",
};

const C = {
  ink: "162126",
  muted: "5F6B70",
  teal: "2F6F73",
  green: "7AA95C",
  amber: "D59C43",
  line: "D7E0DE",
  paper: "F7F8F5",
  white: "FFFFFF",
  pale: "EDF3F0",
};

function title(slide, kicker, heading, subtitle) {
  slide.addText(kicker, { x: 0.72, y: 0.45, w: 8.2, h: 0.25, fontSize: 10.5, bold: true, color: C.teal, margin: 0 });
  slide.addText(heading, { x: 0.72, y: 0.82, w: 9.2, h: 0.72, fontSize: 25, bold: true, color: C.ink, margin: 0, fit: "shrink" });
  if (subtitle) {
    slide.addText(subtitle, { x: 0.73, y: 1.66, w: 8.4, h: 0.45, fontSize: 13.5, color: C.muted, margin: 0, fit: "shrink" });
  }
}

function footer(slide, n) {
  slide.addShape(pptx.ShapeType.line, { x: 0.72, y: 6.3, w: 11.1, h: 0, line: { color: C.line, width: 1 } });
  slide.addText("NeuroClaw EEG Cognitive State Extension", { x: 0.72, y: 6.43, w: 5.8, h: 0.18, fontSize: 7.5, color: C.muted, margin: 0 });
  slide.addText(String(n).padStart(2, "0"), { x: 11.45, y: 6.43, w: 0.38, h: 0.18, fontSize: 7.5, color: C.muted, align: "right", margin: 0 });
}

function addRect(slide, x, y, w, h, fill, line = fill) {
  slide.addShape(pptx.ShapeType.rect, { x, y, w, h, fill: { color: fill }, line: { color: line, transparency: line === fill ? 0 : 15, width: 1 } });
}

{
  const s = pptx.addSlide();
  s.background = { color: C.paper };
  addRect(s, 0.78, 4.08, 11.0, 0.88, "E8EFEC");
  s.addText("基于 NeuroClaw 的 EEG 认知状态识别扩展研究", { x: 0.72, y: 1.1, w: 9.9, h: 1.05, fontSize: 30, bold: true, color: C.ink, margin: 0, fit: "shrink" });
  s.addText("从项目复现到可运行的脑电疲劳识别工作流", { x: 0.76, y: 2.35, w: 7.8, h: 0.35, fontSize: 15, color: C.muted, margin: 0 });
  s.addText("交付物：代码 pipeline / 实验图表 / 报告 / NeuroClaw skill 设计", { x: 0.84, y: 4.32, w: 8.8, h: 0.32, fontSize: 15, bold: true, color: C.teal, margin: 0 });
  s.addText("2026", { x: 10.72, y: 5.5, w: 0.95, h: 0.32, fontSize: 18, bold: true, color: C.amber, align: "right", margin: 0 });
}

{
  const s = pptx.addSlide();
  s.background = { color: C.white };
  title(s, "PROJECT FRAMING", "从“复现”推进到一个具体认知科学任务", "老师的期望是基于 NeuroClaw 做 EEG 或认知科学挖掘，因此本项目选择警觉性/疲劳识别作为切入点。");
  [
    ["上阶段", "完成 NeuroClaw 基础复现，理解其可执行科研工作流。"],
    ["本阶段", "构建 EEG 认知状态识别 pipeline，形成可运行原型。"],
    ["后续", "接入 SEED-VIG / SEED-IV，把演示流程替换为真实数据实验。"],
  ].forEach(([h, b], i) => {
    const y = 3.0 + i * 0.92;
    addRect(s, 0.9, y, 1.82, 0.58, i === 1 ? C.teal : C.pale);
    s.addText(h, { x: 1.05, y: y + 0.17, w: 1.52, h: 0.22, fontSize: 14, bold: true, color: i === 1 ? C.white : C.teal, align: "center", margin: 0 });
    s.addText(b, { x: 3.15, y: y + 0.1, w: 7.65, h: 0.36, fontSize: 15, color: C.ink, margin: 0, fit: "shrink" });
  });
  footer(s, 2);
}

{
  const s = pptx.addSlide();
  s.background = { color: C.white };
  title(s, "WORKFLOW", "一条命令跑完 EEG 认知状态识别闭环", "数据输入、特征工程、模型训练、图表输出和报告生成被组织成可复现流程。");
  ["EEG epochs", "PSD", "Bandpower", "Classifier", "Report"].forEach((step, i) => {
    const x = 0.9 + i * 2.18;
    addRect(s, x, 3.35, 1.55, 0.85, i === 2 ? "E9F2D9" : C.pale, "B7C9C3");
    s.addText(step, { x: x + 0.12, y: 3.67, w: 1.3, h: 0.22, fontSize: 13.5, bold: true, color: C.ink, align: "center", margin: 0, fit: "shrink" });
    if (i < 4) s.addShape(pptx.ShapeType.line, { x: x + 1.72, y: 3.78, w: 0.45, h: 0, line: { color: C.amber, width: 2.5, beginArrowType: "none", endArrowType: "triangle" } });
  });
  s.addText("特征包括 theta、alpha、beta、gamma 相对功率，左右脑不对称，以及 fatigue ratio。", { x: 1.15, y: 4.9, w: 9.7, h: 0.36, fontSize: 15, color: C.muted, align: "center", margin: 0, fit: "shrink" });
  footer(s, 3);
}

{
  const s = pptx.addSlide();
  s.background = { color: C.white };
  title(s, "RESULT", "分类结果稳定，但不过分完美", "默认 demo 使用带噪声的合成 EEG 数据，保留真实 EEG 中常见的不确定性。");
  s.addText("95.56%", { x: 1.05, y: 2.8, w: 2.55, h: 0.72, fontSize: 34, bold: true, color: C.teal, margin: 0 });
  s.addText("留出测试集准确率", { x: 1.12, y: 3.62, w: 2.4, h: 0.24, fontSize: 12.5, color: C.muted, margin: 0 });
  s.addText("93.89% ± 2.08%", { x: 1.05, y: 4.35, w: 3.8, h: 0.52, fontSize: 23, bold: true, color: C.amber, margin: 0 });
  s.addText("五折交叉验证准确率", { x: 1.12, y: 4.98, w: 2.65, h: 0.24, fontSize: 12.5, color: C.muted, margin: 0 });
  s.addImage({ path: path.join(ROOT, "outputs", "confusion_matrix.png"), x: 6.08, y: 2.25, w: 4.35, h: 3.65 });
  footer(s, 4);
}

{
  const s = pptx.addSlide();
  s.background = { color: C.white };
  title(s, "INTERPRETATION", "模型学到的特征符合 EEG 疲劳解释", "重要特征集中在 frontal theta、global beta 和 theta/alpha-beta ratio。");
  s.addImage({ path: path.join(ROOT, "outputs", "feature_importance.png"), x: 0.78, y: 2.18, w: 5.75, h: 3.85 });
  s.addImage({ path: path.join(ROOT, "outputs", "feature_summary.png"), x: 7.05, y: 2.55, w: 4.45, h: 2.85 });
  s.addText("解释路径：疲劳状态下 theta/alpha 增强，beta 降低，可作为警觉性下降的频域证据。", { x: 7.05, y: 5.55, w: 4.25, h: 0.42, fontSize: 12.2, color: C.muted, margin: 0, fit: "shrink" });
  footer(s, 5);
}

{
  const s = pptx.addSlide();
  s.background = { color: C.paper };
  title(s, "DELIVERABLE", "这不是只跑 demo，而是一个可继续扩展的项目", "当前版本能独立运行；拿到真实 EEG 数据后，只需要替换数据读取层。");
  [
    ["代码", "src/neuroclaw_eeg_cog + scripts/run_demo.py"],
    ["结果", "metrics.json、特征表、混淆矩阵、特征重要性图"],
    ["报告", "experiment_report.md + presentation_outline.md"],
    ["扩展", "EEG Cognitive State Decoding Skill"],
  ].forEach(([a, b], i) => {
    const y = 2.78 + i * 0.7;
    addRect(s, 1.0, y, 2.05, 0.45, C.white, C.line);
    s.addText(a, { x: 1.25, y: y + 0.12, w: 1.55, h: 0.18, fontSize: 11.5, bold: true, color: C.teal, align: "center", margin: 0 });
    s.addText(b, { x: 3.38, y: y + 0.1, w: 7.2, h: 0.24, fontSize: 13.5, color: C.ink, margin: 0, fit: "shrink" });
  });
  footer(s, 6);
}

await pptx.writeFile({ fileName: OUT });
console.log(OUT);
