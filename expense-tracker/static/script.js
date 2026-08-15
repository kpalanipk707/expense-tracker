// ==========================================
// EXPENSE TRACKER - JAVASCRIPT
// ==========================================


// ------------------------------------------
// DELETE CONFIRMATION
// ------------------------------------------

function confirmDelete() {
    return confirm("Are you sure you want to delete this transaction?");
}


// ------------------------------------------
// ANALYTICS CHART
// ------------------------------------------

function createExpenseChart(categories, amounts) {

    const canvas = document.getElementById("expenseChart");

    if (!canvas) {
        return;
    }

    new Chart(canvas, {

        type: "doughnut",

        data: {

            labels: categories,

            datasets: [
                {
                    data: amounts,

                    borderWidth: 2,

                    hoverOffset: 8
                }
            ]

        },

        options: {

            responsive: true,

            maintainAspectRatio: false,

            plugins: {

                legend: {

                    position: "bottom",

                    labels: {

                        padding: 20,

                        usePointStyle: true

                    }

                }

            }
        }

    });
}