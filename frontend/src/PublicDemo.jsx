import { useEffect, useMemo, useState } from "react";
import "./public-demo.css";

const pct = (n) => `${(n * 100).toFixed(1)}%`;

function PublicDemo() {
  const [data, setData] = useState(null);
  const [threshold, setThreshold] = useState(0.5);

  useEffect(() => {
    fetch(`${import.meta.env.BASE_URL}demo/metrics.json`)
      .then((response) => {
        if (!response.ok) throw new Error("No se pudo cargar la evaluación");
        return response.json();
      })
      .then(setData)
      .catch(() => setData({ error: true }));
  }, []);

  const selected = useMemo(
    () => data?.thresholds?.find((row) => row.threshold === threshold),
    [data, threshold],
  );

  if (!data) return <main className="demo-shell">Cargando evaluación…</main>;
  if (data.error)
    return <main className="demo-shell">No se pudo cargar la evaluación. Intenta actualizar la página.</main>;

  return (
    <main className="demo-shell">
      <header className="demo-nav">
        <a className="demo-brand" href="#inicio"><span>PK</span> PROTECKEY</a>
        <a href="https://github.com/luisrendcn/ProtectKey" target="_blank" rel="noreferrer">Código fuente ↗</a>
      </header>

      <section className="demo-hero" id="inicio">
        <p className="demo-kicker">LABORATORIO INTERACTIVO · IDS + MACHINE LEARNING</p>
        <h1>Una alerta también<br /><em>se mide.</em></h1>
        <p className="demo-intro">Explora cómo cambia la clasificación de tráfico cuando ajustas el umbral de decisión del modelo LightGBM de ProtecKey.</p>
        <a className="demo-button" href="#laboratorio">Explorar la evaluación <span>↓</span></a>
        <div className="demo-orbit" aria-hidden="true"><div className="demo-orbit-inner">PK</div><i>01</i><b>42<br />features</b><small>UNSW-NB15</small></div>
      </section>

      <section className="demo-context">
        <div><span className="demo-kicker">EL PROBLEMA</span><h2>Muchos registros.<br />Poco contexto.</h2></div>
        <p>Revisar manualmente grandes volúmenes de tráfico hace difícil priorizar qué conexiones merecen atención. ProtecKey procesa características de cada flujo y señala patrones que el equipo puede investigar. La clasificación ayuda a enfocar la revisión, pero no confirma por sí sola un ataque.</p>
      </section>

      <section className="demo-lab" id="laboratorio">
        <div className="demo-lab-heading"><div><span className="demo-kicker">PRUEBA EL MODELO</span><h2>Ajusta el umbral</h2><p>Al mover el control, cambia el punto a partir del cual el modelo marca un registro como potencialmente malicioso.</p></div><div className="demo-count"><strong>{data.records.toLocaleString("es-CO")}</strong><span>registros de prueba</span></div></div>
        <div className="demo-slider-card">
          <div className="demo-slider-value"><span>Umbral de decisión</span><strong>{pct(threshold)}</strong></div>
          <input aria-label="Umbral de decisión" type="range" min="0.05" max="0.95" step="0.05" value={threshold} onChange={(event) => setThreshold(Number(event.target.value))} />
          <div className="demo-range-labels"><span>Más alertas</span><span>Menos alertas</span></div>
          <p>Un umbral más bajo suele aumentar las detecciones y también las falsas alarmas. Un umbral más alto reduce alertas, pero puede dejar más casos positivos sin marcar.</p>
        </div>

        {selected && <>
          <div className="demo-metrics">
            {[["Precisión", selected.precision, "De las alertas, cuántas fueron positivas"], ["Sensibilidad", selected.recall, "De los positivos, cuántos detectó"], ["F1", selected.f1, "Balance entre precisión y sensibilidad"], ["Falsas alarmas", selected.fpr, "Registros normales marcados como positivos"]].map(([label, value, hint]) => <article key={label}><span>{label}</span><strong>{pct(value)}</strong><small>{hint}</small></article>)}
          </div>
          <div className="demo-matrix-wrap"><div><span className="demo-kicker">RESULTADOS</span><h3>Matriz de confusión</h3><p>Comparación con las etiquetas reales del conjunto de prueba.</p></div><div className="demo-matrix"><div></div><b>Pred. normal</b><b>Pred. malicioso</b><span>Real normal</span><strong>{selected.tn.toLocaleString("es-CO")}<small>Verdadero negativo</small></strong><strong className="demo-fp">{selected.fp.toLocaleString("es-CO")}<small>Falso positivo</small></strong><span>Real malicioso</span><strong className="demo-fn">{selected.fn.toLocaleString("es-CO")}<small>Falso negativo</small></strong><strong className="demo-tp">{selected.tp.toLocaleString("es-CO")}<small>Verdadero positivo</small></strong></div></div>
        </>}
        <p className="demo-method">Evaluación estática del artefacto <code>{data.model}</code> sobre UNSW-NB15 testing set ({data.records.toLocaleString("es-CO")} filas). La puntuación <code>predict_proba</code> del modelo se usa para aplicar los umbrales; no está calibrada como probabilidad de ataque. Estos resultados describen este conjunto de prueba y no predicen el rendimiento en redes reales.</p>
      </section>

      <section className="demo-paper"><span className="demo-kicker">INVESTIGACIÓN</span><h2>Del trabajo de grado al prototipo</h2><p>El artículo documenta el problema, la arquitectura de ProtecKey y el proceso de evaluación desarrollado.</p><a className="demo-button" href="https://github.com/luisrendcn/ProtectKey/blob/main/docs/paper/articulo-proteckey.pdf" target="_blank" rel="noreferrer">Leer artículo <span>↗</span></a></section>
      <footer className="demo-footer"><span>PROTECKEY · LUIS FERNANDO RENDÓN LÓPEZ</span><a href="https://github.com/luisrendcn/ProtectKey">GitHub ↗</a></footer>
    </main>
  );
}

export default PublicDemo;
