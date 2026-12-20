/* Runs independent classroom Python cells in a dedicated browser worker. */
const CDN = "https://cdn.jsdelivr.net/pyodide/v0.27.7/full/";
let runtime;
self.onmessage = async ({data:{id,code}}) => {
  let output = [], images = [], scope, result, error;
  try {
    if (!runtime) {
      postMessage({id,status:"Downloading the Python runtime…"});
      importScripts(CDN + "pyodide.js");
      runtime = await loadPyodide({indexURL:CDN});
    }
    const py = runtime;
    py.setStdout({batched:s=>output.push(s)});
    py.setStderr({batched:s=>output.push(s)});
    postMessage({id,status:"Loading required Python packages…"});
    await py.loadPackagesFromImports(code);
    // Use a non-interactive backend; return figures as PNG rather than DOM canvases.
    py.runPython("import sys, os\nos.environ['MPLBACKEND'] = 'Agg'\nif 'matplotlib.pyplot' in sys.modules:\n    sys.modules['matplotlib.pyplot'].close('all')");
    scope = py.runPython("dict()");
    postMessage({id,status:"Running Python…"});
    result = await py.runPythonAsync(code,{globals:scope});
    if (result && typeof result.destroy === "function") result.destroy();
    const figs = py.runPython(`import sys
_school_pngs = []
if 'matplotlib.pyplot' in sys.modules:
    import io, base64
    import matplotlib.pyplot as _school_plt
    for _school_n in _school_plt.get_fignums():
        _school_buf = io.BytesIO()
        _school_plt.figure(_school_n).savefig(_school_buf, format='png', dpi=110, bbox_inches='tight')
        _school_pngs.append(base64.b64encode(_school_buf.getvalue()).decode('ascii'))
    _school_plt.close('all')
_school_pngs`);
    images = figs.toJs();
    figs.destroy();
  } catch (e) {error = String(e);}
  finally {if (scope) scope.destroy();}
  postMessage({id,text:output.join("\n"),images,error});
};
