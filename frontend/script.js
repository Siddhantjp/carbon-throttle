const API_URL = "http://127.0.0.1:8000/predict";

function generateRandomData() {
    return {
        load_level: Math.floor(Math.random() * 100),
        traffic_density: Math.floor(Math.random() * 100),
        resource_availability: Math.floor(Math.random() * 100),
        delay_risk: Math.floor(Math.random() * 100)
    };
}

async function runSimulationStep() {
    const data = generateRandomData();

    try {
        const response = await fetch(API_URL, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        });

        const result = await response.json();

        updateUI(data, result.decision);

    } catch (err) {
        console.error("Backend not running", err);
    }
}

function updateUI(data, decision) {
    document.getElementById("load").innerText = data.load_level;
    document.getElementById("traffic").innerText = data.traffic_density;
    document.getElementById("resource").innerText = data.resource_availability;
    document.getElementById("delay").innerText = data.delay_risk;

    document.getElementById("decision").innerText = decision;
}

// Run every 2 seconds
setInterval(runSimulationStep, 2000);