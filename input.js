
const wasteInput = {
    category: "",
    material: "",
    quantity: 1,
    unit: "item",
    disposal_method: "",
    environment: ""
};

function setWasteInput(data) {
    Object.assign(wasteInput, data);
}

function getWasteInput() {
    return { ...wasteInput };
}

function resetWasteInput() {
    wasteInput.category = "";
    wasteInput.material = "";
    wasteInput.quantity = 1;
    wasteInput.unit = "item";
    wasteInput.disposal_method = "";
    wasteInput.environment = "";
}

