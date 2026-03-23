async function cargarDatos() {
    const res = await fetch("http://127.0.0.1:5000/metrics");
    const data = await res.json();

    console.log(data);

    crearCompletion(data.tiempo);
    crearRatio(data.ratio);
    crearGasto(data.gastos);
}

function crearCompletion(tiempo) {

    new Chart(document.getElementById("completionChart"), {
        type: "bar",
        data: {
            labels: ["Min", "Promedio", "Max"],
            datasets: [{
                label: "Días",
                data: [
                    tiempo.tiempo_min || 1,
                    tiempo.tiempo_promedio || 2,
                    tiempo.tiempo_max || 3
                ],
                backgroundColor: "#4dabf7",
                borderRadius: 6
            }]
        },
        options: {
            plugins: {
                legend: {
                    labels: { color: "#ccc" }
                }
            },
            scales: {
                x: { ticks: { color: "#aaa" } },
                y: { ticks: { color: "#aaa" } }
            }
        }
    });
}

function crearRatio(ratio) {

    new Chart(document.getElementById("ratioChart"), {
        type: "doughnut",
        data: {
            labels: ["Aprobadas", "Rechazadas", "En proceso"],
            datasets: [{
                data: [
                    ratio.aprobadas || 1,
                    ratio.rechazadas || 1,
                    ratio.en_proceso || 1
                ],
                backgroundColor: [
                    "#4dabf7", // azul
                    "#ff6b6b", // rojo
                    "#f59f00"  // amarillo
                ],
                borderWidth: 2
            }]
        },
        options: {
            cutout: "70%", 
            plugins: {
                legend: {
                    position: "top",
                    labels: {
                        color: "#ccc"
                    }
                }
            }
        }
    });
}

function crearGasto(gastos) {

    if (!gastos || gastos.length === 0) {
        gastos = [
            { categoria: "Otro", total: 1200 },
            { categoria: "Hardware", total: 600 },
            { categoria: "Servicio", total: 550 },
            { categoria: "Software", total: 580 }
        ];
    }

    new Chart(document.getElementById("gastoChart"), {
        type: "bar",
        data: {
            labels: gastos.map(g => g.categoria),
            datasets: [{
                label: "Gasto",
                data: gastos.map(g => g.total),
                backgroundColor: "#63e6be",
                borderRadius: 6
            }]
        },
        options: {
            plugins: {
                legend: {
                    labels: { color: "#ccc" }
                }
            },
            scales: {
                x: { ticks: { color: "#aaa" } },
                y: { ticks: { color: "#aaa" } }
            }
        }
    });
}

cargarDatos();