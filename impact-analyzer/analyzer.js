import { pythonEngine } from "./engine-bridge.js";
import { generateImpactReport } from "./report.js";

export async function runWasteAnalysis(input) {

    const { run_analysis } = await pythonEngine;

    const result = await run_analysis(input);

    return generateImpactReport(result, input);
}
