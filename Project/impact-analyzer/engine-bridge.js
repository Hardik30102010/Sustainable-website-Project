import bridge from "https://esm.run/@pyscript/bridge";

export const pythonEngine = bridge(import.meta.url, {
    type: "py",
    worker: false,
    config: {
        files: {
            "database.json": "./database.json",
            "calculator.py": "./calculator.py",
            "comparison.py": "./comparison.py"
        }
    }
});
