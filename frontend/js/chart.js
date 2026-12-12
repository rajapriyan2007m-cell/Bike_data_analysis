
// ==========================================
// BIKE ANALYSIS - CHART VISUALIZATION
// Chart.js + Flask API
// ==========================================

const CHART_API_URL = "http://127.0.0.1:5000/api/analytics";

let bikeCharts = {};


// ==========================================
// COMMON CHART FUNCTION
// ==========================================

async function fetchChartData(endpoint) {

    const response = await fetch(
        `${CHART_API_URL}/${endpoint}`
    );

    if (!response.ok) {
        throw new Error(`API Error: ${endpoint}`);
    }

    return await response.json();
}


// ==========================================
// 1. BRAND-WISE BIKE COUNT
// BAR CHART
// ==========================================

async function loadBrandChart() {

    try {

        const result = await fetchChartData("brand-count");

        const labels = result.data.map(item => item.brand);
        const values = result.data.map(item => item.total_bikes);

        if (bikeCharts.brand) {
            bikeCharts.brand.destroy();
        }

        bikeCharts.brand = new Chart(
            document.getElementById("brandChart"),
            {
                type: "bar",

                data: {
                    labels: labels,

                    datasets: [{
                        label: "Number of Bikes",
                        data: values,
                        backgroundColor: "#2563eb",
                        borderRadius: 6
                    }]
                },

                options: {
                    responsive: true,
                    maintainAspectRatio: false,

                    plugins: {
                        legend: {
                            display: false
                        }
                    },

                    scales: {
                        y: {
                            beginAtZero: true
                        }
                    }
                }
            }
        );

    } catch (error) {
        console.error("Brand Chart Error:", error);
    }
}


// ==========================================
// 2. SEGMENT-WISE PRICE ANALYSIS
// BAR CHART
// ==========================================

async function loadPriceChart() {

    try {

        const result = await fetchChartData("segment-price");

        const labels = result.data.map(item => item.segment);
        const values = result.data.map(item => item.avg_price);

        if (bikeCharts.price) {
            bikeCharts.price.destroy();
        }

        bikeCharts.price = new Chart(
            document.getElementById("priceChart"),
            {
                type: "bar",

                data: {
                    labels: labels,

                    datasets: [{
                        label: "Average On Road Price",
                        data: values,
                        backgroundColor: "#16a34a",
                        borderRadius: 6
                    }]
                },

                options: {
                    responsive: true,
                    maintainAspectRatio: false,

                    plugins: {
                        legend: {
                            display: true
                        }
                    }
                }
            }
        );

    } catch (error) {
        console.error("Price Chart Error:", error);
    }
}


// ==========================================
// 3. MILEAGE ANALYSIS
// LINE CHART
// ==========================================

async function loadMileageChart() {

    try {

        const result = await fetchChartData("mileage");

        const labels = result.data.map(item => item.brand);
        const values = result.data.map(item => item.avg_mileage);

        if (bikeCharts.mileage) {
            bikeCharts.mileage.destroy();
        }

        bikeCharts.mileage = new Chart(
            document.getElementById("mileageChart"),
            {
                type: "line",

                data: {
                    labels: labels,

                    datasets: [{
                        label: "Average Mileage",
                        data: values,
                        borderColor: "#9333ea",
                        backgroundColor: "rgba(147,51,234,0.15)",
                        fill: true,
                        tension: 0.3
                    }]
                },

                options: {
                    responsive: true,
                    maintainAspectRatio: false
                }
            }
        );

    } catch (error) {
        console.error("Mileage Chart Error:", error);
    }
}


// ==========================================
// 4. BUYER PREFERENCE
// DOUGHNUT CHART
// ==========================================

async function loadPreferenceChart() {

    try {

        const result = await fetchChartData("buyer-preference");

        const labels = result.data.map(item => item.preference);
        const values = result.data.map(item => item.total_bikes);

        if (bikeCharts.preference) {
            bikeCharts.preference.destroy();
        }

        bikeCharts.preference = new Chart(
            document.getElementById("preferenceChart"),
            {
                type: "doughnut",

                data: {
                    labels: labels,

                    datasets: [{
                        label: "Buyer Preference",
                        data: values,
                        backgroundColor: [
                            "#2563eb",
                            "#16a34a",
                            "#f59e0b",
                            "#9333ea",
                            "#ef4444"
                        ]
                    }]
                },

                options: {
                    responsive: true,
                    maintainAspectRatio: false
                }
            }
        );

    } catch (error) {
        console.error("Preference Chart Error:", error);
    }
}


// ==========================================
// 5. INITIALIZE ALL CHARTS
// ==========================================

async function initializeCharts() {

    console.log("Loading Bike Analytics Charts...");

    await Promise.all([
        loadBrandChart(),
        loadPriceChart(),
        loadMileageChart(),
        loadPreferenceChart()
    ]);

    console.log("Chart loading completed.");

}


// ==========================================
// 6. START CHARTS
// ==========================================

document.addEventListener("DOMContentLoaded", () => {

    initializeCharts();

});
