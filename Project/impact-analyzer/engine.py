import json
from calculator import analyze_impact
from comparison import compare_scenarios

with open("database.json", "r") as file:
    DATABASE = json.load(file)


def run_analysis(input_data):

    category = input_data.get("category", "")
    disposal_method = input_data.get("disposal_method", "")
    environment = input_data.get("environment", "")

    analysis = analyze_impact(
        category,
        disposal_method,
        environment,
        DATABASE
    )

    if analysis.get("error"):
        return analysis

    comparison = compare_scenarios(
        category,
        environment,
        DATABASE
    )

    return {
        "analysis": analysis,
        "comparison": comparison
    }
