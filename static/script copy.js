let cityAreaMap = {};

// ================================
// Load RMSE + City–Area Data
// ================================
window.onload = function () {

    // Load RMSE
    fetch("/metrics")
        .then(res => res.json())
        .then(data => {
            document.getElementById("rmse").innerText =
                "Model RMSE: ₹ " + data.rmse;
        })
        .catch(() => {
            document.getElementById("rmse").innerText =
                "Model accuracy unavailable";
        });

    // Load city → area mapping from backend (CLEAN CSV)
    fetch("/locations")
        .then(res => res.json())
        .then(data => {
            cityAreaMap = data;
            populateCities();
        })
        .catch(err => {
            console.error("Failed to load locations", err);
        });
};

// ================================
// Populate City Dropdown
// ================================
function populateCities() {
    const citySelect = document.getElementById("city");

    citySelect.innerHTML = '<option value="">Select City</option>';

    Object.keys(cityAreaMap).forEach(city => {
        const option = document.createElement("option");
        option.value = city;          // EXACT cleaned value
        option.textContent = city;
        citySelect.appendChild(option);
    });
}

// ================================
// Update Areas strictly per city
// ================================
function updateAreas() {
    const city = document.getElementById("city").value;
    const areaSelect = document.getElementById("area");

    areaSelect.innerHTML = '<option value="">Select Area</option>';
    areaSelect.disabled = true;

    if (!city || !cityAreaMap[city]) return;

    cityAreaMap[city].forEach(area => {
        const option = document.createElement("option");
        option.value = area;       // EXACT dataset value
        option.textContent = area;
        areaSelect.appendChild(option);
    });

    areaSelect.disabled = false;
}

// ================================
// Predict Rent
// ================================
function predict() {

    const resultDiv = document.getElementById("result");
    resultDiv.style.color = "#333";
    resultDiv.innerText = "Predicting rent...";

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

    // Frontend validation
    if (
        !data.city || !data.area ||
        !data.furniture || !data.animal_allowance ||
        isNaN(data.rooms) || isNaN(data.bathroom) ||
        isNaN(data.parking_spaces) || isNaN(data.floor)
    ) {
        resultDiv.style.color = "red";
        resultDiv.innerText = "Please fill all fields correctly.";
        return;
    }

    fetch("/predict", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(data)
    })
    .then(res => res.json())
    .then(result => {
        if (result.error) {
            resultDiv.style.color = "red";
            resultDiv.innerText = "Error: " + result.error;
        } else {
            resultDiv.style.color = "#1f7a1f";
            resultDiv.innerText =
                "Estimated Monthly Rent: ₹ " + result.predicted_rent;
        }
    })
    .catch(() => {
        resultDiv.style.color = "red";
        resultDiv.innerText = "Server error. Please try again.";
    });
}
