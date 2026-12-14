const form = document.querySelector("#prediction-form");
const hoursInput = document.querySelector("#hours");
const predictButton = document.querySelector("#predict-button");
const formMessage = document.querySelector("#form-message");
const resultPanel = document.querySelector("#result");
const chart = document.querySelector("#prediction-chart");

function svgElement(name, attributes, text) {
  const element = document.createElementNS("http://www.w3.org/2000/svg", name);
  for (const [key, value] of Object.entries(attributes)) {
    element.setAttribute(key, value);
  }
  if (text !== undefined) element.textContent = text;
  return element;
}

function drawChart(data, hoursRange, predictedHours) {
  const width = Math.max(chart.clientWidth, 320);
  const height = Math.max(chart.clientHeight, 275);
  const padding = { top: 18, right: 18, bottom: 35, left: 40 };
  const plotWidth = width - padding.left - padding.right;
  const plotHeight = height - padding.top - padding.bottom;
  const xMax = Math.max(hoursRange[1] + 1, predictedHours || 0, 7);
  const lineEnd = Math.max(hoursRange[1], predictedHours || 0);
  const yMax = Math.max(
    100,
    ...data.map((point) => point.marks),
    modelSummary.intercept + modelSummary.slope * lineEnd
  ) * 1.1;
  const x = (value) => padding.left + (value / xMax) * plotWidth;
  const y = (value) => padding.top + plotHeight - (value / yMax) * plotHeight;

  chart.replaceChildren();
  chart.setAttribute("viewBox", `0 0 ${width} ${height}`);

  for (let tick = 0; tick <= 4; tick += 1) {
    const value = (yMax / 4) * tick;
    const tickY = y(value);
    chart.append(
      svgElement("line", { x1: padding.left, y1: tickY, x2: width - padding.right, y2: tickY, class: "grid-line" }),
      svgElement("text", { x: padding.left - 9, y: tickY + 3, "text-anchor": "end", class: "axis-label" }, Math.round(value))
    );
  }

  for (let tick = 0; tick <= 4; tick += 1) {
    const value = (xMax / 4) * tick;
    const tickX = x(value);
    chart.append(
      svgElement("line", { x1: tickX, y1: padding.top, x2: tickX, y2: height - padding.bottom, class: "grid-line vertical" }),
      svgElement("text", { x: tickX, y: height - padding.bottom + 18, "text-anchor": "middle", class: "axis-label" }, value.toFixed(1).replace(/\.0$/, ""))
    );
  }

  const linePoints = [
    { hours: 0, marks: modelSummary.intercept },
    { hours: lineEnd, marks: modelSummary.intercept + modelSummary.slope * lineEnd }
  ];
  chart.append(svgElement("line", {
    x1: x(linePoints[0].hours),
    y1: y(linePoints[0].marks),
    x2: x(linePoints[1].hours),
    y2: y(linePoints[1].marks),
    class: "trend-line"
  }));

  for (const point of data) {
    chart.append(svgElement("circle", {
      cx: x(point.hours),
      cy: y(point.marks),
      r: 5,
      class: "data-point"
    }));
  }

  chart.append(
    svgElement("line", { x1: padding.left, y1: height - padding.bottom, x2: width - padding.right, y2: height - padding.bottom, class: "axis-line" }),
    svgElement("line", { x1: padding.left, y1: padding.top, x2: padding.left, y2: height - padding.bottom, class: "axis-line" })
  );
}

async function loadModelSummary() {
  const response = await fetch("/api/model");
  const summary = await response.json();
  if (!response.ok) throw new Error(summary.error || "Could not load model details.");

  document.querySelector("#mae-value").textContent = summary.mae.toFixed(2);
  document.querySelector("#r2-value").textContent = summary.r2.toFixed(2);
  document.querySelector("#sample-count").textContent = summary.sample_count;
  modelSummary = summary;
  drawChart(summary.data, summary.hours_range, 0);
  return summary;
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  formMessage.textContent = "";
  resultPanel.hidden = true;
  predictButton.disabled = true;
  predictButton.querySelector("span:first-child").textContent = "Calculating…";

  try {
    const response = await fetch("/api/predict", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ hours: Number(hoursInput.value) })
    });
    const result = await response.json();
    if (!response.ok) throw new Error(result.error || "Prediction failed.");

    document.querySelector("#predicted-marks").textContent = result.predicted_marks.toFixed(1);
    const notes = [];
    if (result.is_extrapolation) notes.push("Outside the observed study-hour range");
    if (result.exceeds_mark_scale) notes.push("Estimate is outside the 0–100 mark scale");
    document.querySelector("#result-note").textContent = notes.length ? notes.join(". ") + "." : "Based on the observed study-hour range.";
    resultPanel.hidden = false;
    drawChart(modelSummary.data, modelSummary.hours_range, result.hours);
  } catch (error) {
    formMessage.textContent = error.message;
  } finally {
    predictButton.disabled = false;
    predictButton.querySelector("span:first-child").textContent = "Calculate estimate";
  }
});

let modelSummary;
loadModelSummary()
  .then(() => {
    predictButton.disabled = false;
  })
  .catch((error) => { formMessage.textContent = error.message; });

window.addEventListener("resize", () => {
  if (modelSummary) drawChart(modelSummary.data, modelSummary.hours_range, Number(hoursInput.value) || 0);
});
