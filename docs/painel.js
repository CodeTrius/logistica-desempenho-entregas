const el = id => document.getElementById(id);
const fmt = (n, decimals = 0) => n == null || !Number.isFinite(n) ? "—" : n.toLocaleString("pt-BR", {minimumFractionDigits: decimals, maximumFractionDigits: decimals});
const rate = row => row.total ? 100 * row.atrasados / row.total : null;

async function start() {
  const response = await fetch("indicadores.json");
  if (!response.ok) throw Error("dados indisponíveis");
  const data = await response.json();
  for (const uf of Object.keys(data.estados)) el("destino").add(new Option(uf, uf));
  function showRegion() {
    const row = data.estados[el("destino").value] ?? data.brasil;
    el("total").textContent = fmt(row.total);
    el("prazo").textContent = row.total ? fmt(100 - rate(row), 1) + "%" : "—";
    el("atraso").textContent = row.atraso_mediano == null ? "—" : fmt(row.atraso_mediano) + " dias";
    el("etapas").replaceChildren();
    const scale = Math.max(row.compra_postagem, row.postagem_entrega);
    for (const [label, value] of [["Compra até postagem", row.compra_postagem], ["Postagem até entrega", row.postagem_entrega]]) {
      const caption = document.createElement("div");
      caption.className = "step";
      caption.textContent = label;
      const number = document.createElement("b");
      number.textContent = value == null ? "—" : fmt(value, 2) + " dias";
      caption.append(number);
      const bar = document.createElement("div");
      bar.className = "bar";
      bar.style.width = (value != null && scale > 0 ? 100 * value / scale : 0) + "%";
      el("etapas").append(caption, bar);
    }
    el("amostra").textContent = fmt(row.etapas_validas) + " pedidos com datas válidas para as duas etapas.";
  }
  function showRanking() {
    const key = el("ordem").value;
    const score = row => key === "taxa" ? rate(row) : row[key];
    el("ranking").replaceChildren();
    for (const [uf, row] of Object.entries(data.estados).sort((a,b) => score(b[1]) - score(a[1]))) {
      const tr = el("ranking").insertRow();
      for (const cell of [uf, fmt(row.total), fmt(row.atrasados), row.total ? fmt(rate(row), 1) + "%" : "—"]) tr.insertCell().textContent = cell;
    }
  }
  el("destino").addEventListener("change", showRegion);
  el("ordem").addEventListener("change", showRanking);
  showRegion();
  showRanking();
}
start().catch(() => { el("erro").textContent = "Falha ao carregar os indicadores. Atualize a página para tentar novamente."; });
