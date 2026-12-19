export function generateImpactReport(result, input) {

    if (result.error) {
        return {
            success: false,
            message: result.error
        };
    }

    const analysis = result.analysis;

    return {
        success: true,
        title: "Environmental Impact Report",

        material: analysis.material,

        input_details: {
            category: input.category,
            quantity: input.quantity,
            unit: input.unit,
            disposal_method: input.disposal_method,
            environment: input.environment
        },

        environmental_impact: {
            soil: analysis.soil,
            water: analysis.water,
            air: analysis.air,
            human: analysis.human,
            animal: analysis.animal
        },

        recycling_information: analysis.recycling,

        warnings: analysis.scenario_warnings,

        scenario_comparison: result.comparison.results
    };
}
