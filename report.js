function generateImpactReport(result, input) {

    if (result.error) {
        return {
            success: false,
            message: result.error
        };
    }

    const report = {
        title: "Environmental Impact Report",

        material: result.material,

        input_details: {
            category: input.category,
            quantity: input.quantity,
            unit: input.unit,
            disposal_method: input.disposal_method,
            environment: input.environment
        },

        environmental_impact: {
            soil: result.soil,
            water: result.water,
            air: result.air,
            human: result.human,
            animal: result.animal
        },

        recycling_information: result.recycling,

        warnings: result.scenario_warnings,

        conclusion: createConclusion(result)
    };

    return report;
}

function createConclusion(result) {

    if (result.scenario_warnings.length > 0) {
        return "This waste disposal scenario has environmental concerns. Consider a safer disposal or recovery method.";
    }

    return "Review the environmental impacts and choose an appropriate waste management method.";
}
