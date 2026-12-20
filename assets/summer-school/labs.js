(() => {
  "use strict";
  const base = new URL(".", document.currentScript.src);
  const labs = document.querySelectorAll(".school-lab");
  let worker = null, active = null, timeout = null, seq = 0;
  function finish() {
    clearTimeout(timeout);
    if (active) active.stop.disabled = true;
    active = null;
    for (const run of document.querySelectorAll(".school-run")) run.disabled = false;
  }
  function terminate(message) {
    if (active) active.output.textContent = message;
    if (worker) worker.terminate();
    worker = null;
    finish();
  }
  function getWorker() {
    if (worker) return worker;
    worker = new Worker(new URL("python-worker.js", base));
    worker.onmessage = ({data}) => {
      if (!active || data.id !== active.id) return;
      const out = active.output;
      if (data.status) {out.textContent = data.status; return;}
      out.replaceChildren();
      if (data.text || data.error) {
        const pre = document.createElement("pre");
        pre.textContent = [data.text, data.error].filter(Boolean).join("\n");
        out.append(pre);
      }
      for (const png of data.images || []) {
        const img = document.createElement("img");
        img.src = "data:image/png;base64," + png;
        img.alt = "Plot produced by the Python code above";
        out.append(img);
      }
      if (!out.childNodes.length) out.textContent = "Finished (no printed output or plots).";
      finish();
    };
    worker.onerror = () => terminate("Python could not start. Check your connection or download the notebook.");
    return worker;
  }
  for (const lab of labs) {
    const editor = lab.querySelector("textarea"), run = lab.querySelector(".school-run"),
      stop = lab.querySelector(".school-stop"), reset = lab.querySelector(".school-reset"),
      output = lab.querySelector(".school-output"), original = editor.value;
    reset.addEventListener("click", () => {editor.value = original;});
    stop.addEventListener("click", () => terminate("Stopped. Run again to restart Python."));
    run.addEventListener("click", () => {
      if (active) return;
      active = {id:++seq,output,stop};
      for (const button of document.querySelectorAll(".school-run")) button.disabled = true;
      stop.disabled = false;
      output.textContent = "Starting Python (the first run downloads the runtime)…";
      try {
        getWorker().postMessage({id:active.id,code:editor.value});
        timeout = setTimeout(() => terminate("Time limit reached. Try a smaller example or use Jupyter."), 150000);
      } catch (error) {
        terminate("This browser could not start Python. Download the notebook instead.");
      }
    });
  }
})();
