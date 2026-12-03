
if ("serviceWorker" in navigator) {
  window.addEventListener("load", () => {
    navigator.serviceWorker
      .register("/sw.js")
      .then((reg) => console.log("SW зарегистрирован, scope:", reg.scope))
      .catch((err) => console.error("Ошибка регистрации SW:", err));
  });
}


const badge = document.getElementById("net-status");
function updateNetStatus() {
  if (!badge) return;
  const online = navigator.onLine;
  badge.textContent = online ? "онлайн" : "офлайн";
  badge.classList.toggle("offline", !online);
}
window.addEventListener("online", updateNetStatus);
window.addEventListener("offline", updateNetStatus);
updateNetStatus();


const form = document.getElementById("greet-form");
const result = document.getElementById("result");
const requestUrl = document.getElementById("request-url");

function show(data, isError) {
  result.textContent = JSON.stringify(data, null, 2);
  result.classList.toggle("error", isError);
}

async function callApi(url) {
  requestUrl.textContent = url;
  try {
    const res = await fetch(url);
    const data = await res.json();
    show({ status: res.status, ...data }, !res.ok);
  } catch (err) {
    show({ error: "Нет соединения с сервером" }, true);
  }
}

if (form) {
  form.addEventListener("submit", (e) => {
    e.preventDefault();
    const name = document.getElementById("name").value.trim();
    const lang = document.getElementById("lang").value;
    // name -> параметр маршрута, lang -> query-параметр
    callApi(`/api/greet/${encodeURIComponent(name)}?lang=${lang}`);
  });

  document.getElementById("status-btn").addEventListener("click", () => {
    callApi("/api/status");
  });
}
