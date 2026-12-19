from calculator import analyze_impact
def compare_scenarios(category, environment, database):

    scenarios = [
        "recycling",
        "reuse",
        "composting",
        "landfill",
        "open burning",
        "outdoor disposal"
    ]

    comparison_results = []

    for method in scenarios:

        result = analyze_impact(
            category,
            method,
            environment,
            database
        )

        comparison_results.append({
            "disposal_method": method,
            "material": result.get("material", ""),
            "warnings": result.get("scenario_warnings", []),
            "error": result.get("error", None)
        })

    return {
        "title": "Waste Disposal Scenario Comparison",
        "category": category,
        "results": comparison_results
    }
