// Config y lógica de la interfaz: llama al backend FastAPI y pinta los resultados.

const API_BASE_URL = "http://127.0.0.1:8000";

// Promedio de Presupuesto_USD en el dataset de entrenamiento, usado como
// referencia visual junto al valor estimado por el modelo de regresión.
const PRESUPUESTO_PROMEDIO_DATASET = 2988.79;

const apiDot = document.getElementById("apiDot");
const apiStatusText = document.getElementById("apiStatusText");

async function checkApiHealth() {
  try {
    const res = await fetch(`${API_BASE_URL}/health`);
    if (!res.ok) throw new Error("API respondió con error");
    apiDot.className = "dot dot-ok";
    apiStatusText.textContent = "API conectada";
  } catch (err) {
    apiDot.className = "dot dot-error";
    apiStatusText.textContent = "API no disponible";
  }
}

async function loadProvincias() {
  const select = document.getElementById("selectProvincia");
  try {
    const res = await fetch(`${API_BASE_URL}/predict/provincias`);
    if (!res.ok) throw new Error("No se pudo obtener la lista de provincias");
    const data = await res.json();

    select.innerHTML = "";
    data.provincias.forEach((provincia) => {
      const option = document.createElement("option");
      option.value = provincia;
      option.textContent = provincia;
      select.appendChild(option);
    });
  } catch (err) {
    select.innerHTML = '<option value="">No se pudo cargar</option>';
  }
}

function showError(el, message) {
  el.textContent = message;
  el.classList.remove("hidden");
}

function hideError(el) {
  el.classList.add("hidden");
}

function formToPayload(form, numericFields) {
  const formData = new FormData(form);
  const payload = {};
  for (const [key, value] of formData.entries()) {
    payload[key] = numericFields.includes(key) ? Number(value) : value;
  }
  return payload;
}

const formClasificacion = document.getElementById("formClasificacion");
const resultClasificacion = document.getElementById("resultClasificacion");
const errorClasificacion = document.getElementById("errorClasificacion");
const categoriaPredichaEl = document.getElementById("categoriaPredicha");

formClasificacion.addEventListener("submit", async (event) => {
  event.preventDefault();
  hideError(errorClasificacion);

  const submitButton = formClasificacion.querySelector("button");
  submitButton.disabled = true;

  const payload = formToPayload(formClasificacion, [
    "presupuesto_usd",
    "impacto_social",
    "edad_promedio",
  ]);

  try {
    const res = await fetch(`${API_BASE_URL}/predict/clasificacion`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });

    if (!res.ok) {
      const errBody = await res.json().catch(() => ({}));
      throw new Error(errBody.detail || "Error al predecir la categoría");
    }

    const data = await res.json();
    categoriaPredichaEl.textContent = data.categoria;
    resultClasificacion.classList.remove("hidden");
    renderClassificationChart(data.probabilidades, data.categoria);
  } catch (err) {
    resultClasificacion.classList.add("hidden");
    showError(errorClasificacion, err.message);
  } finally {
    submitButton.disabled = false;
  }
});

const formRegresion = document.getElementById("formRegresion");
const resultRegresion = document.getElementById("resultRegresion");
const errorRegresion = document.getElementById("errorRegresion");
const presupuestoPredichoEl = document.getElementById("presupuestoPredicho");

formRegresion.addEventListener("submit", async (event) => {
  event.preventDefault();
  hideError(errorRegresion);

  const submitButton = formRegresion.querySelector("button");
  submitButton.disabled = true;

  const payload = formToPayload(formRegresion, ["impacto_social", "edad_promedio"]);

  try {
    const res = await fetch(`${API_BASE_URL}/predict/regresion`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });

    if (!res.ok) {
      const errBody = await res.json().catch(() => ({}));
      throw new Error(errBody.detail || "Error al estimar el presupuesto");
    }

    const data = await res.json();
    presupuestoPredichoEl.textContent = `$${data.presupuesto_estimado.toLocaleString("es-EC")}`;
    resultRegresion.classList.remove("hidden");
    renderRegressionChart(data.presupuesto_estimado, PRESUPUESTO_PROMEDIO_DATASET);
  } catch (err) {
    resultRegresion.classList.add("hidden");
    showError(errorRegresion, err.message);
  } finally {
    submitButton.disabled = false;
  }
});

checkApiHealth();
loadProvincias();
