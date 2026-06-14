let cityAreaMap = {};

// ================================
// Initialize Page
// ================================
window.onload = function () {

    // 1. Fetch RMSE
    fetch("/metrics")
        .then(res => res.json())
        .then(data => {
            document.getElementById("rmse").innerText =
                "Model RMSE: ₹ " + data.RandomForest_RMSE;
        })
        .catch(() => {
            document.getElementById("rmse").innerText =
                "Model accuracy unavailable";
        });

    // 2. Fetch City-Area Data
    fetch("/locations")
        .then(res => {
            if (!res.ok) throw new Error("Backend error");
            return res.json();
        })
        .then(data => {
            cityAreaMap = data;
            populateCities();
        })
        .catch(err => {
            console.error("Failed to load locations:", err);
            document.getElementById("result").innerText =
                "Error loading city data.";
        });
};

// ================================
// Dropdown Logic
// ================================
function populateCities() {
    const citySelect = document.getElementById("city");
    citySelect.innerHTML = '<option value="">Select City</option>';

    Object.keys(cityAreaMap).forEach(city => {
        const option = document.createElement("option");
        option.value = city;
        option.textContent = city;
        citySelect.appendChild(option);
    });
}

function updateAreas() {
    const city = document.getElementById("city").value;
    const areaSelect = document.getElementById("area");

    areaSelect.innerHTML = '<option value="">Select Area</option>';

    if (city && cityAreaMap[city]) {
        cityAreaMap[city].forEach(area => {
            const option = document.createElement("option");
            option.value = area;
            option.textContent = area;
            areaSelect.appendChild(option);
        });
        areaSelect.disabled = false;
    } else {
        areaSelect.disabled = true;
    }
}

// ================================
// Prediction Logic
// ================================
function predict() {
    const resultDiv = document.getElementById("result");

    const data = {
        city: document.getElementById("city").value,
        area: document.getElementById("area").value,
        rooms: Number(document.getElementById("rooms").value),
        bathroom: Number(document.getElementById("bathroom").value),
        parking_spaces: Number(document.getElementById("parking_spaces").value),
        floor: Number(document.getElementById("floor").value),
        furniture: document.getElementById("furniture").value,
        animal_allowance: document.getElementById("animal_allowance").value
    };

    // Basic validation
    if (!data.city || !data.area) {
        resultDiv.innerText = "Please select both City and Area.";
        return;
    }

    if (isNaN(data.rooms) || isNaN(data.bathroom)) {
        resultDiv.innerText = "Please enter valid numeric values.";
        return;
    }

    resultDiv.innerText = "Calculating...";

    fetch("/predict", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(data)
    })
        .then(res => res.json())
        .then(result => {
            if (result.error) {
                resultDiv.innerText = "Error: " + result.error;
            } else {
                resultDiv.innerText =
                    "Estimated Rent: ₹ " +
                    result.predicted_rent.toLocaleString();
            }
        })
        .catch(err => {
            console.error(err);
            resultDiv.innerText =
                "Server error. Please try again.";
        });
}
