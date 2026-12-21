import assert from 'node:assert/strict';
import fs from 'node:fs/promises';
import path from 'node:path';
import { FileBlob, SpreadsheetFile } from '@oai/artifact-tool';

const folder = 'E:/GeoAI–MLOps–SDSS/outputs/2027_labor_cost_estimate';
const source = path.join(folder, '2027년도_그린블루_사업계획_인건비예상.xlsx');
const original = 'C:/Users/최준오/Downloads/2027년도_그린블루_사업계획.xlsx';
const destination = path.join(folder, '2027년도_그린블루_사업계획_인건비_산정근거.xlsx');
const readBook = async (file) => SpreadsheetFile.importXlsx(await FileBlob.load(file));
const workbook = await readBook(source);
const initial = await readBook(original);
const plan = workbook.worksheets.getItem('27사업계획');
const prior = workbook.worksheets.getItem('OLD_26사업계획');
const planName = "'27사업계획'";
const priorName = "'OLD_26사업계획'";
const current = (cell) => `${planName}!${cell}`;
const old = (cell) => `${priorName}!${cell}`;
const historicalRate = (row) => `${old(`S${row}`)}/${old(`Q${row}`)}`;
const marineRate = `SUM(${current('J3:J5')})/SUM(${current('H3:H5')})`;
const researchRate = `(${current('J29')}+${current('J31')})/(${current('H29')}+${current('H31')})`;

const hist = (row, base, reference, assumption, expected) => ({
  row, calculation: `${current(`H${row}`)}*${historicalRate(base)}`,
  reference: `${reference}\n26년 계획 Q${base}, S${base}`, assumption, expected,
});
const lines = [
  { row: 8, calculation: `${current('I8')}*(1-40%)*${historicalRate(10)}`,
    reference: '해양예보 서비스 유지관리\n26년 계획 Q10, S10 / 27년 계획 I8, N8',
    assumption: '비엔티 40%를 제외한 60%를 당사 몫으로 가정하고 전년도 같은 사업의 인건비율 적용.', expected: 1.4 },
  { row: 9, calculation: `${current('H9')}*${current('J11')}/${current('H11')}`,
    reference: '해안침수예상도 제작\n27년 계획 H11, J11',
    assumption: '해양 분야의 기존 계획 인건비율 80% 적용. 서비스 유지관리와 조사·제작의 업무 범위가 다름.', expected: 0.8 },
  { row: 10, calculation: `${current('I10')}*(${old('I11')}/${old('H11')})*${historicalRate(11)}`,
    reference: '종합해양정보 시스템 유지관리 2차년도\n26년 계획 H11, I11, Q11, S11 / 27년 계획 I10',
    assumption: '2026년 당사 지분율 33%와 인건비율 적용. 전체 사업비의 연차 범위와 2027년 당사 지분율 확인 필요.', expected: 2.6 },
  hist(12, 13, '해안침수 실시간 모니터링 체계 구축', '유사 SW 구축의 인건비율 적용. 의사결정·서비스 개선 범위는 별도 확인 필요.', 1.7),
  hist(13, 13, '해안침수 실시간 모니터링 체계 구축', '유사 모니터링 시스템의 전년도 인건비율 적용.', 0.7),
  { row: 14, calculation: `${current('H14')}*(${marineRate})`,
    reference: '조사원 수로사업 3건\n27년 계획 H3:H5, J3:J5',
    assumption: '해양 분야 3건의 당사 사업비 가중 인건비율 적용. 조사와 예측·분석의 업무 범위가 다름.', expected: 1.4 },
  { row: 15, calculation: `${current('H15')}*(${marineRate})`,
    reference: '조사원 수로사업 3건\n27년 계획 H3:H5, J3:J5',
    assumption: '해양 분야 3건의 당사 사업비 가중 인건비율 적용. 관측정보 분석의 투입 규모 확인 필요.', expected: 1.2 },
  hist(20, 17, '항행통보·경보 관리체계 유지관리', '전년도 같은 시스템 유지관리 사업의 인건비율 적용.', 0.7),
  hist(21, 16, '해도제작 인프라 개선(SW)', '전년도 유사 사업의 인건비율 적용. 스마트차트 연구와 기존 SW 개선의 과업 차이 확인 필요.', 0.3),
  hist(22, 24, '차세대 수로정보 표준연구', '전년도 같은 표준연구 사업의 인건비율 적용.', 0.4),
  hist(23, 19, 'IHO 업무지원시스템 유지관리', '전년도 같은 시스템 유지관리 사업의 인건비율 적용.', 1.5),
  hist(24, 20, 'IHO 국제협력 및 홍보전략 연구', '전년도 같은 연구의 인건비율 적용. 당사 수행 범위 확인 필요.', 1.1),
  hist(25, 22, '항해용 간행물 통합 공급·관리시스템 구축', '전년도 자료에 수록된 같은 시스템 구축 사업의 인건비율 적용.', 0.9),
  hist(26, 21, '글로벌 해양정보 공유 네트워크 구축', '전년도 공유 네트워크 구축 사업의 인건비율 적용. 2년차 개선 규모 확인 필요.', 1.8),
  hist(27, 25, '항해용 간행물 국제기술표준 대응 연구', '같은 발주기관의 유사 간행물·표준 연구 인건비율 적용.', 1.4),
  hist(28, 17, '항행통보·경보 관리체계 유지관리', '유사 항행통보 사업의 인건비율 적용. 품질관리와 시스템 운영의 인력 구성 차이 확인 필요.', 0.9),
  hist(30, 18, '스마트선박용 수로정보 표준 검증', '전년도 표준검증 부문의 인건비율 적용. 5년차 담당 범위와 외주 분담 확인 필요.', 0.1),
  { row: 32, calculation: `${current('H32')}*(${researchRate})`,
    reference: '데이터 지능형 플랫폼, CDX 기술 개발\n27년 계획 H29, J29, H31, J31',
    assumption: '전년도 같은 사업의 인건비가 미기재되어 2027년 유사 R&D 2건의 가중 인건비율 75% 적용.', expected: 5.3 },
  { row: 33, calculation: `${current('H33')}*(${researchRate})`,
    reference: '데이터 지능형 플랫폼, CDX 기술 개발\n27년 계획 H29, J29, H31, J31',
    assumption: '신규 데이터 플랫폼 사업으로 보아 유사 R&D 2건의 가중 인건비율 75% 적용.', expected: 1.5 },
];

const oldPlan = initial.worksheets.getItem('27사업계획');
const changes = plan.getRange('J3:J40').values.flat().flatMap((value, index) =>
  typeof value === 'number' && oldPlan.getRange(`J${index + 3}`).values[0][0] == null ? [index + 3] : []);
assert.deepEqual(changes, lines.map(({ row }) => row));
assert.equal(prior.getRange('Q2:S2').values[0][0], '0. 계약금액');
assert.equal(prior.getRange('S2').values[0][0], '2. 인건비');

const sheet = workbook.worksheets.add('인건비 산정 근거');
for (const address of ['A1:G1', 'A2:G2', 'A3:G3', 'A4:G4', 'A5:G5']) sheet.getRange(address).merge();
sheet.getRange('A1:A5').values = [
  ['2027년 인건비 산정 근거'],
  ['추가 입력한 19건의 원래 산식은 기록에 없습니다. 아래는 사업계획서 자료를 이용한 검토용 재산정입니다.'],
  ['금액 단위 억 원 · 차이 = 검토 추정 − 기존 입력 · 행 번호는 27사업계획 시트 기준'],
  ['2026년 비교는 인건비(S) ÷ 계약금액(Q), 2027년 비교는 인건비 예상(J) ÷ 당사 사업비(H)를 사용했습니다.'],
  ['2027년 당사 사업비(부가세 포함)에 비교 비율을 적용하고 0.1억 원 단위로 반올림했습니다. 비교자료의 부가세 기준과 투입 인월은 별도 확인이 필요합니다.'],
];
sheet.getRange('A6:G6').values = [['계획 행', '사업명', '기존 입력', '검토 추정', '차이', '비교 사업 및 참조 셀', '적용 기준 및 가정']];
sheet.getRange('A7:A25').values = lines.map(({ row }) => [row]);
sheet.getRange('B7:E25').formulas = lines.map(({ row, calculation }, index) => {
  const reportRow = index + 7;
  return [`=${current(`E${row}`)}`, `=${current(`J${row}`)}`, `=ROUND(${calculation},1)`, `=ROUND(D${reportRow}-C${reportRow},1)`];
});
sheet.getRange('F7:G25').values = lines.map(({ reference, assumption }) => [reference, assumption]);
sheet.getRange('B26').values = [['추가 입력 19건 합계']];
sheet.getRange('C26:E26').formulas = [['=SUM(C7:C25)', '=SUM(D7:D25)', '=ROUND(D26-C26,1)']];

sheet.showGridLines = false;
sheet.freezePanes.freezeRows(6);
sheet.tabColor = '#426A5F';
const table = sheet.getRange('A1:G26');
table.format.font = { name: '맑은 고딕', size: 11, color: '#172D29' };
table.format.verticalAlignment = 'center';
const widths = [76, 322, 95, 95, 78, 378, 493];
for (const [index, width] of widths.entries()) sheet.getRangeByIndexes(0, index, 26, 1).format.columnWidthPx = width;
sheet.getRange('A1:G1').format = { fill: '#214A40', font: { name: '맑은 고딕', size: 18, bold: true, color: '#FFFFFF' }, rowHeightPx: 44, verticalAlignment: 'center' };
sheet.getRange('A2:G5').format.rowHeightPx = 25;
sheet.getRange('A2:G5').format.fill = '#ECF4F0';
sheet.getRange('A2:G2').format.font.bold = true;
sheet.getRange('A6:G6').format = { fill: '#426A5F', font: { name: '맑은 고딕', size: 11, bold: true, color: '#FFFFFF' }, horizontalAlignment: 'center', verticalAlignment: 'center', rowHeightPx: 34 };
sheet.getRange('A7:G25').format.rowHeightPx = 46;
sheet.getRange('B7:B25').format.wrapText = true;
sheet.getRange('F7:G25').format.wrapText = true;
for (let row = 8; row <= 24; row += 2) sheet.getRange(`A${row}:G${row}`).format.fill = '#F3F7F5';
sheet.getRange('A7:A25').format.horizontalAlignment = 'center';
sheet.getRange('C7:E26').setNumberFormat('0.0');
sheet.getRange('E7:E26').setNumberFormat('+0.0;-0.0;0.0');
sheet.getRange('A26:G26').format.fill = '#DBEBE3';
sheet.getRange('A26:G26').format.font.bold = true;
sheet.getRange('A26:G26').format.rowHeightPx = 34;

workbook.recalculate();
const values = sheet.getRange('C7:E25').values;
for (const [index, [previous, calculated, difference]] of values.entries()) {
  const { row, expected } = lines[index];
  assert.equal(previous, plan.getRange(`J${row}`).values[0][0], `linked estimate at row ${row}`);
  assert.equal(calculated, expected, `benchmark at row ${row}`);
  assert.equal(difference, Math.round((calculated - previous) * 10) / 10, `difference at row ${row}`);
}
const totals = sheet.getRange('C26:E26').values[0];
assert.ok(Math.abs(totals[0] - 30.2) < 1e-9);
assert.ok(Math.abs(plan.getRange('J41').values[0][0] - 58.4) < 1e-9);
for (const [suffix, range] of [['top', 'A1:G15'], ['bottom', 'A16:G26']]) {
  const preview = await workbook.render({ sheetName: sheet.name, range, scale: 1, format: 'png' });
  await fs.writeFile(path.join(folder, `basis_${suffix}.png`), new Uint8Array(await preview.arrayBuffer()));
}
const output = await SpreadsheetFile.exportXlsx(workbook);
await output.save(destination);

const saved = await readBook(destination);
saved.recalculate();
const savedBasis = saved.worksheets.getItem(sheet.name);
assert.deepEqual(savedBasis.getRange('C7:E26').values, sheet.getRange('C7:E26').values);
assert.deepEqual(savedBasis.getRange('D7:D25').formulas, sheet.getRange('D7:D25').formulas);
const previous = await readBook(source);
previous.recalculate();
for (const [name, range] of [['27사업계획', 'A1:N44'], ['OLD_26사업계획', 'A1:AD41'], ['OLD_26팀개편', 'A1:AF47']]) {
  const left = previous.worksheets.getItem(name).getRange(range);
  const right = saved.worksheets.getItem(name).getRange(range);
  assert.deepEqual(right.formulas, left.formulas, `${name} formulas`);
  assert.deepEqual(right.values, left.values, `${name} values`);
}
console.log(JSON.stringify({ destination, lines: lines.length, totals, differences: values.filter(([, , difference]) => difference !== 0).length }));
