
def analyze_impact(category, disposal_method, environment, database):

    category = category.lower().strip()
    disposal_method = disposal_method.lower().strip()
    environment = environment.lower().strip()

    if category not in database:
        return {
            "error": "Material information not found."
        }

    material = database[category]

    result = {
        "material": material["name"],
        "soil": material["soil_impact"],
        "water": material["water_impact"],
        "air": material["air_impact"],
        "human": material["human_impact"],
        "animal": material["animal_impact"],
        "recycling": material["recycling"],
        "scenario_warnings": []
    }

    if disposal_method in ["open burning", "burning"]:
        result["scenario_warnings"].append(
            "Open burning can release harmful air pollutants."
        )

    if environment in ["water", "river", "lake"]:
        result["scenario_warnings"].append(
            "Waste entering water bodies can affect aquatic environments."
        )

    if disposal_method in ["outdoor disposal", "littering"]:
        result["scenario_warnings"].append(
            "Outdoor disposal can expose waste to weather and wildlife."
        )

    if disposal_method in ["recycling", "reuse"]:
        result["scenario_warnings"].append(
            "Proper reuse or recycling can reduce the need for new materials."
        )

    if disposal_method in ["composting"] and category != "organic":
        result["scenario_warnings"].append(
            "Check material compatibility before composting."
        )

    return result
    
