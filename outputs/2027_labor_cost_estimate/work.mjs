import fs from "node:fs/promises";
import path from "node:path";
import { FileBlob, SpreadsheetFile } from "@oai/artifact-tool";

const sourcePath = "C:/Users/최준오/Downloads/2027년도_그린블루_사업계획.xlsx";
const outputDir = "E:/GeoAI–MLOps–SDSS/outputs/2027_labor_cost_estimate";
const outputPath = path.join(outputDir, "2027년도_그린블루_사업계획_인건비예상.xlsx");

await fs.mkdir(outputDir, { recursive: true });
const input = await FileBlob.load(sourcePath);
const workbook = await SpreadsheetFile.importXlsx(input);
const sheet = workbook.worksheets.getItem("27사업계획");

// Existing 2027 estimates are retained. Missing project estimates are filled in
// units of KRW 100 million, matching the workbook's established convention.
sheet.getRange("J8:J10").values = [[1.2], [0.8], [1.8]];
sheet.getRange("J12:J15").values = [[1.9], [1.0], [1.5], [1.4]];
sheet.getRange("J20:J28").values = [[1.0], [0.4], [0.6], [2.3], [1.6], [1.4], [2.7], [2.1], [1.6]];
sheet.getRange("J30").values = [[0.1]];
sheet.getRange("J32:J33").values = [[5.3], [1.5]];
sheet.getRange("J41").formulas = [["=SUM(J3:J40)"]];

workbook.recalculate();

const check = await workbook.inspect({
  kind: "table",
  range: "27사업계획!A1:N44",
  include: "values,formulas",
  tableMaxRows: 44,
  tableMaxCols: 14,
  maxChars: 24000,
});
console.log("=== EDITED RANGE ===");
console.log(check.ndjson);

const errors = await workbook.inspect({
  kind: "match",
  searchTerm: "#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A|#NUM!|#NULL!|#SPILL!|#CALC!",
  options: { useRegex: true, maxResults: 300 },
  summary: "final formula error scan",
});
console.log("=== FORMULA ERROR SCAN ===");
console.log(errors.ndjson);

const preview = await workbook.render({
  sheetName: "27사업계획",
  range: "A1:N44",
  scale: 2,
  format: "png",
});
await fs.writeFile(path.join(outputDir, "preview_final.png"), new Uint8Array(await preview.arrayBuffer()));

const output = await SpreadsheetFile.exportXlsx(workbook);
await output.save(outputPath);

// Reopen the saved file and verify the edited values and total formula survived export.
const saved = await SpreadsheetFile.importXlsx(await FileBlob.load(outputPath));
saved.recalculate();
const savedCheck = await saved.inspect({
  kind: "table",
  range: "27사업계획!H2:J41",
  include: "values,formulas",
  tableMaxRows: 40,
  tableMaxCols: 3,
  maxChars: 12000,
});
console.log("=== SAVED FILE CHECK ===");
console.log(savedCheck.ndjson);

const savedErrors = await saved.inspect({
  kind: "match",
  searchTerm: "#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A|#NUM!|#NULL!|#SPILL!|#CALC!",
  options: { useRegex: true, maxResults: 300 },
  summary: "saved workbook formula error scan",
});
console.log("=== SAVED FILE ERROR SCAN ===");
console.log(savedErrors.ndjson);
console.log(`OUTPUT=${outputPath}`);
