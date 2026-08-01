// Construcción y actualización de los gráficos con Chart.js.

const CHART_COLORS = {
  series1: getCssVar("--series-1", "#2a78d6"),
  series2: getCssVar("--series-2", "#eb6834"),
  gridline: getCssVar("--gridline", "#e1e0d9"),
  textSecondary: getCssVar("--text-secondary", "#52514e"),
};

function getCssVar(name, fallback) {
  const value = getComputedStyle(document.documentElement).getPropertyValue(name);
  return value ? value.trim() : fallback;
}

let classificationChart = null;
let regressionChart = null;

/**
 * Dibuja/actualiza el gráfico de probabilidades por categoría (clasificación).
 * probabilidades: { "Pichincha": 0.29, "Guayas": 0.12, ... }
 * categoriaPredicha: nombre de la clase ganadora, resaltada con otro color.
 */
function renderClassificationChart(probabilidades, categoriaPredicha) {
  const entries = Object.entries(probabilidades).sort((a, b) => b[1] - a[1]);
  const labels = entries.map(([label]) => label);
  const values = entries.map(([, value]) => value);
  const colors = labels.map((label) =>
    label === categoriaPredicha ? CHART_COLORS.series2 : CHART_COLORS.series1
  );

  const ctx = document.getElementById("chartClasificacion").getContext("2d");

  if (classificationChart) {
    classificationChart.data.labels = labels;
    classificationChart.data.datasets[0].data = values;
    classificationChart.data.datasets[0].backgroundColor = colors;
    classificationChart.update();
    return;
  }

  classificationChart = new Chart(ctx, {
    type: "bar",
    data: {
      labels,
      datasets: [
        {
          label: "Probabilidad",
          data: values,
          backgroundColor: colors,
          borderRadius: 4,
          maxBarThickness: 36,
        },
      ],
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: {
        legend: { display: false },
        tooltip: {
          callbacks: {
            label: (item) => `${(item.raw * 100).toFixed(1)}%`,
          },
        },
      },
      scales: {
        y: {
          beginAtZero: true,
          max: 1,
          ticks: {
            callback: (value) => `${Math.round(value * 100)}%`,
            color: CHART_COLORS.textSecondary,
          },
          grid: { color: CHART_COLORS.gridline },
        },
        x: {
          ticks: { color: CHART_COLORS.textSecondary },
          grid: { display: false },
        },
      },
    },
  });
}

/**
 * Dibuja/actualiza el gráfico comparando el presupuesto estimado
 * contra el promedio del dataset de referencia.
 */
function renderRegressionChart(presupuestoEstimado, presupuestoPromedio) {
  const ctx = document.getElementById("chartRegresion").getContext("2d");
  const labels = ["Estimado", "Promedio dataset"];
  const values = [presupuestoEstimado, presupuestoPromedio];
  const colors = [CHART_COLORS.series1, CHART_COLORS.series2];

  if (regressionChart) {
    regressionChart.data.datasets[0].data = values;
    regressionChart.update();
    return;
  }

  regressionChart = new Chart(ctx, {
    type: "bar",
    data: {
      labels,
      datasets: [
        {
          label: "Presupuesto (USD)",
          data: values,
          backgroundColor: colors,
          borderRadius: 4,
          maxBarThickness: 60,
        },
      ],
    },
    options: {
      indexAxis: "y",
      responsive: true,
      maintainAspectRatio: false,
      plugins: {
        legend: { display: false },
        tooltip: {
          callbacks: {
            label: (item) => `$${item.raw.toLocaleString("es-EC")}`,
          },
        },
      },
      scales: {
        x: {
          beginAtZero: true,
          ticks: {
            callback: (value) => `$${Number(value).toLocaleString("es-EC")}`,
            color: CHART_COLORS.textSecondary,
          },
          grid: { color: CHART_COLORS.gridline },
        },
        y: {
          ticks: { color: CHART_COLORS.textSecondary },
          grid: { display: false },
        },
      },
    },
  });
}
