const mapNodes = document.querySelectorAll("[data-map-root]");
const htmlEscapes = {
  "&": "&amp;",
  "<": "&lt;",
  ">": "&gt;",
  '"': "&quot;",
  "'": "&#39;",
};

const escapeHtml = (value) =>
  String(value || "").replace(/[&<>"']/g, (char) => htmlEscapes[char]);

mapNodes.forEach((node) => {
  const lat = parseFloat(node.dataset.lat || "");
  const lng = parseFloat(node.dataset.lng || "");

  if (!Number.isFinite(lat) || !Number.isFinite(lng)) {
    node.innerHTML = '<div class="map-placeholder">緯度・経度を入力すると地図を表示できます。</div>';
    return;
  }

  const map = L.map(node).setView([lat, lng], 15);

  L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
    attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>',
  }).addTo(map);

  const title = escapeHtml(node.dataset.title);
  const address = escapeHtml(node.dataset.address);
  const popupHtml = [title ? `<strong>${title}</strong>` : "", address]
    .filter(Boolean)
    .join("<br>");

  L.marker([lat, lng])
    .addTo(map)
    .bindPopup(popupHtml || "スポット位置");

  if (node.dataset.mapEditor === "true") {
    const latInput = document.querySelector(node.dataset.latInput);
    const lngInput = document.querySelector(node.dataset.lngInput);
    const syncMap = () => {
      const nextLat = parseFloat(latInput?.value || "");
      const nextLng = parseFloat(lngInput?.value || "");
      if (Number.isFinite(nextLat) && Number.isFinite(nextLng)) {
        map.setView([nextLat, nextLng], 15);
      }
    };
    latInput?.addEventListener("change", syncMap);
    lngInput?.addEventListener("change", syncMap);
  }
});
