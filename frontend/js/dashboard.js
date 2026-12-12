
// =====================================
// BIKE ANALYSIS DASHBOARD
// FRONTEND API CONNECTIVITY
// =====================================

// Flask Backend API URL
const API_BASE_URL = "http://127.0.0.1:5000/api";

// =====================================
// 1. LOAD DASHBOARD SUMMARY
// =====================================

async function loadDashboardSummary() {

    try {

        const response = await fetch(
            `${API_BASE_URL}/dashboard/summary`
        );

        if (!response.ok) {
            throw new Error("Unable to load dashboard summary");
        }

        const data = await response.json();

        document.getElementById("totalBikes").textContent =
            data.total_bikes;

        document.getElementById("totalBrands").textContent =
            data.total_brands;

        document.getElementById("avgMileage").textContent =
            Number(data.avg_mileage).toFixed(2);

        document.getElementById("avgPrice").textContent =
            Number(data.avg_on_road_price).toLocaleString("en-IN", {
                style: "currency",
                currency: "INR",
                maximumFractionDigits: 0
            });

    } catch (error) {

        console.error("Summary API Error:", error);

        document.getElementById("totalBikes").textContent = "API unavailable";
        document.getElementById("totalBrands").textContent = "API unavailable";
        document.getElementById("avgMileage").textContent = "API unavailable";
        document.getElementById("avgPrice").textContent = "API unavailable";
    }
}


// =====================================
// 2. LOAD BIKE DATA TABLE
// =====================================

async function loadBikeTable() {

    try {

        const response = await fetch(
            `${API_BASE_URL}/bikes`
        );

        if (!response.ok) {
            throw new Error("Unable to load bike records");
        }

        const result = await response.json();

        const bikes = result.data;

        const table = document.getElementById("bikeTable");

        table.innerHTML = "";

        bikes.forEach(bike => {

            const row = document.createElement("tr");

            const values = [
                bike.brand,
                bike.model,
                bike.cc,
                bike.segment,
                bike.mileage_kmpl,
                Number(bike.on_road_price_inr).toLocaleString("en-IN")
            ];

            values.forEach(value => {

                const cell = document.createElement("td");

                cell.textContent = value ?? "N/A";

                row.appendChild(cell);

            });

            table.appendChild(row);

        });

    } catch (error) {

        console.error("Bike Table API Error:", error);

        document.getElementById("bikeTable").innerHTML = `
            <tr>
                <td colspan="6">
                    Unable to load bike data. Check Flask API.
                </td>
            </tr>
        `;

    }
}


// =====================================
// 3. INITIALIZE DASHBOARD
// =====================================

async function initializeDashboard() {

    console.log("Bike Dashboard Initializing...");

    await Promise.all([
        loadDashboardSummary(),
        loadBikeTable()
    ]);

    console.log("Dashboard API requests completed.");

}


// =====================================
// 4. START DASHBOARD
// =====================================

document.addEventListener("DOMContentLoaded", () => {

    initializeDashboard();

});
