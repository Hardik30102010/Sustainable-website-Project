export function getWasteCategory(prediction) {

    const categoryMap = {
        plastic: "plastic",
        paper: "paper_cardboard",
        cardboard: "paper_cardboard",
        glass: "glass",
        metal: "metal",
        organic: "organic",
        food: "organic",
        battery: "e_waste",
        electronic: "e_waste",
        textile: "textile"
    };

    const label = prediction.toLowerCase().trim();

    return categoryMap[label] || "other";
}
