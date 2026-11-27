(() => {
      "use strict";

      const TAU = Math.PI * 2;
      const EPS = 1e-9;

      const state = {
        n: 5,
        t: [],
        alive: new Set(),
        generation: 0,
        running: false,
        timer: null,
        speed: 420,
        adjacencyMode: "edge",
        ruleMode: "weighted",
        geometryDrift: false,
        showLabels: true,
        selected: null,
        history: new Map(),
        lastPeriod: null,
        geom: null
      };

      const el = {};

      function qs(id) {
        return document.getElementById(id);
      }

      function svgEl(name) {
        return document.createElementNS("http://www.w3.org/2000/svg", name);
      }

      function clamp(x, a, b) {
        return Math.max(a, Math.min(b, x));
      }

      function lerp(a, b, t) {
        return {
          x: (1 - t) * a.x + t * b.x,
          y: (1 - t) * a.y + t * b.y
        };
      }

      function dist(a, b) {
        return Math.hypot(a.x - b.x, a.y - b.y);
      }

      function polygonArea(points) {
        let s = 0;
        for (let i = 0; i < points.length; i++) {
          const p = points[i];
          const q = points[(i + 1) % points.length];
          s += p.x * q.y - p.y * q.x;
        }
        return Math.abs(s) / 2;
      }

      function centroid(points) {
        const c = points.reduce((acc, p) => {
          acc.x += p.x;
          acc.y += p.y;
          return acc;
        }, { x: 0, y: 0 });
        return { x: c.x / points.length, y: c.y / points.length };
      }

      function regularPolygon(n, radius = 1) {
        const start = -Math.PI / 2;
        return Array.from({ length: n }, (_, i) => {
          const a = start + i * TAU / n;
          return { x: radius * Math.cos(a), y: radius * Math.sin(a) };
        });
      }

      function pointsString(points) {
        return points.map(p => `${p.x.toFixed(5)},${p.y.toFixed(5)}`).join(" ");
      }

      function initDefaultT(n) {
        state.t = Array.from({ length: n }, (_, i) => {
          const wave = 0.5 + 0.22 * Math.sin(i * 1.71 + 0.4);
          return clamp(wave, 0.12, 0.88);
        });
      }

      function syncAliveWithCells(triangles) {
        const ids = new Set(triangles.map(t => t.id));
        for (const id of [...state.alive]) {
          if (!ids.has(id)) state.alive.delete(id);
        }
      }

      function computeGeometry() {
        const n = state.n;
        const V = regularPolygon(n, 1);
        const P = [];
        const coords = {};

        for (let i = 0; i < n; i++) {
          coords[`V${i}`] = V[i];
        }

        for (let i = 0; i < n; i++) {
          P[i] = lerp(V[i], V[(i + 1) % n], state.t[i]);
          coords[`P${i}`] = P[i];
        }

        const triangles = [];

        for (let i = 0; i < n; i++) {
          const prev = (i - 1 + n) % n;
          const labels = [`V${i}`, `P${i}`, `P${prev}`];
          triangles.push({
            id: `E${i}`,
            label: `Exterior ${i + 1}`,
            kind: "exterior",
            index: i,
            vlabels: labels,
            points: labels.map(k => coords[k])
          });
        }

        for (let k = 1; k <= n - 2; k++) {
          const labels = [`P0`, `P${k}`, `P${k + 1}`];
          triangles.push({
            id: `C${k - 1}`,
            label: `Central ${k}`,
            kind: "central",
            index: k - 1,
            vlabels: labels,
            points: labels.map(v => coords[v])
          });
        }

        const outerArea = polygonArea(V);
        const centralPolygonArea = polygonArea(P);

        for (const tri of triangles) {
          tri.area = polygonArea(tri.points);
          tri.normArea = tri.area / Math.max(outerArea, EPS);
          tri.centroid = centroid(tri.points);
        }

        const adjacency = computeAdjacency(triangles, coords, state.adjacencyMode);
        const geom = { V, P, coords, triangles, adjacency, outerArea, centralPolygonArea };
        syncAliveWithCells(triangles);
        return geom;
      }

      function commonLabels(a, b) {
        const bs = new Set(b.vlabels);
        return a.vlabels.filter(x => bs.has(x));
      }

      function computeAdjacency(triangles, coords, mode) {
        const adjacency = Array.from({ length: triangles.length }, () => []);
        for (let i = 0; i < triangles.length; i++) {
          for (let j = i + 1; j < triangles.length; j++) {
            const common = commonLabels(triangles[i], triangles[j]);
            const isEdge = common.length >= 2;
            const isVertex = common.length >= 1;

            if ((mode === "edge" && !isEdge) || (mode === "vertex" && !isVertex)) {
              continue;
            }

            let contactWeight = 0;
            let contactKind = "vertex";

            if (isEdge) {
              contactKind = "edge";
              contactWeight = dist(coords[common[0]], coords[common[1]]);
            } else {
              const d = dist(triangles[i].centroid, triangles[j].centroid);
              contactWeight = 0.18 / Math.max(d, 0.08);
            }

            adjacency[i].push({ to: j, baseWeight: contactWeight, kind: contactKind });
            adjacency[j].push({ to: i, baseWeight: contactWeight, kind: contactKind });
          }
        }
        return adjacency;
      }

      function neighborStats(index, geom, aliveSet = state.alive) {
        const tri = geom.triangles[index];
        const neighbors = geom.adjacency[index] || [];
        let liveCount = 0;
        let weightedLive = 0;
        let totalWeight = 0;

        for (const edge of neighbors) {
          const other = geom.triangles[edge.to];
          const areaFactor = Math.sqrt((other.area + EPS) / (tri.area + EPS));
          const w = edge.baseWeight * clamp(areaFactor, 0.25, 4);
          totalWeight += w;
          if (aliveSet.has(other.id)) {
            liveCount += 1;
            weightedLive += w;
          }
        }

        return {
          degree: neighbors.length,
          liveCount,
          pressure: totalWeight > EPS ? weightedLive / totalWeight : 0,
          totalWeight
        };
      }

      function entropyOfAliveArea(geom) {
        const aliveAreas = geom.triangles
          .filter(t => state.alive.has(t.id))
          .map(t => t.area);

        const total = aliveAreas.reduce((a, b) => a + b, 0);
        if (total <= EPS || aliveAreas.length <= 1) return 0;

        let h = 0;
        for (const a of aliveAreas) {
          const p = a / total;
          h -= p * Math.log(p);
        }
        return h / Math.log(aliveAreas.length);
      }

      function aliveSignature(geom) {
        const ids = geom.triangles.filter(t => state.alive.has(t.id)).map(t => t.id);
        return ids.length ? ids.join(" · ") : "∅";
      }

      function bitKey(geom, aliveSet = state.alive) {
        return geom.triangles.map(t => aliveSet.has(t.id) ? "1" : "0").join("");
      }

      function updateHistory(geom) {
        if (state.geometryDrift && state.ruleMode === "weighted") {
          state.lastPeriod = null;
          return;
        }
        const key = bitKey(geom);
        const previous = state.history.get(key);
        state.lastPeriod = previous === undefined ? null : state.generation - previous;
        state.history.delete(key);
        state.history.set(key, state.generation);

        if (state.history.size > 500) {
          const firstKey = state.history.keys().next().value;
          state.history.delete(firstKey);
        }
      }

      function nextGeneration() {
        const geom = computeGeometry();
        if (!state.history.size) updateHistory(geom);
        const next = new Set();

        for (let i = 0; i < geom.triangles.length; i++) {
          const tri = geom.triangles[i];
          const alive = state.alive.has(tri.id);
          const stats = neighborStats(i, geom);

          let willLive = false;

          if (state.ruleMode === "classic") {
            willLive = alive
              ? (stats.liveCount === 2 || stats.liveCount === 3)
              : (stats.liveCount === 3);
          } else {
            const a = tri.normArea;
            const mean = 1 / geom.triangles.length;
            const bias = clamp((a - mean) * 1.2, -0.08, 0.08);
            const pressure = stats.pressure;

            if (alive) {
              const low = 0.24 + Math.max(0, bias);
              const high = 0.76 + Math.min(0, bias);
              willLive = pressure >= low && pressure <= high;
            } else {
              const low = 0.43 + bias * 0.55;
              const high = 0.64 + bias * 0.35;
              willLive = pressure >= low && pressure <= high;
            }
          }

          if (willLive) next.add(tri.id);
        }

        state.alive = next;
        state.generation += 1;
        if (state.geometryDrift) driftT();
        const nextGeom = computeGeometry();
        updateHistory(nextGeom);
        render();
      }

      function driftT() {
        for (let i = 0; i < state.n; i++) {
          const pulse = Math.sin(state.generation * 0.075 + i * 1.618);
          const local = Math.cos(state.generation * 0.041 + i * 0.77);
          state.t[i] = clamp(state.t[i] + 0.0042 * pulse + 0.0015 * local, 0.06, 0.94);
        }
        updateTSliders(false);
      }

      function seedRandom(density = 0.38) {
        const geom = computeGeometry();
        state.alive.clear();
        for (const tri of geom.triangles) {
          const p = tri.kind === "central" ? density + 0.08 : density;
          if (Math.random() < p) state.alive.add(tri.id);
        }
        state.generation = 0;
        state.history.clear();
        state.lastPeriod = null;
        updateHistory(geom);
        render();
      }

      function clearAlive() {
        state.alive.clear();
        state.generation = 0;
        state.history.clear();
        state.lastPeriod = null;
        render();
      }

      function fillAlive() {
        const geom = computeGeometry();
        state.alive = new Set(geom.triangles.map(t => t.id));
        state.generation = 0;
        state.history.clear();
        state.lastPeriod = null;
        updateHistory(geom);
        render();
      }

      function setSymmetricT() {
        state.t = Array.from({ length: state.n }, () => 0.5);
        state.generation = 0;
        state.history.clear();
        state.lastPeriod = null;
        updateTSliders();
        render();
      }

      function setRandomT() {
        state.t = Array.from({ length: state.n }, () => 0.12 + Math.random() * 0.76);
        state.generation = 0;
        state.history.clear();
        state.lastPeriod = null;
        updateTSliders();
        render();
      }

      function resetAll() {
        stop();
        initDefaultT(state.n);
        state.alive.clear();
        state.generation = 0;
        state.selected = null;
        state.history.clear();
        state.lastPeriod = null;
        updateTSliders();
        seedRandom(0.34);
      }

      function start() {
        if (state.running) return;
        state.running = true;
        el.playBtn.textContent = "Pausar";
        el.runState.textContent = "corriendo";
        state.timer = setInterval(nextGeneration, state.speed);
      }

      function stop() {
        state.running = false;
        el.playBtn.textContent = "Iniciar";
        el.runState.textContent = "pausado";
        if (state.timer) clearInterval(state.timer);
        state.timer = null;
      }

      function toggleRun() {
        if (state.running) stop();
        else start();
      }

      function restartTimerIfNeeded() {
        if (state.running) {
          stop();
          start();
        }
      }

      function updateTSliders(rebuild = true) {
        if (rebuild) {
          el.tSliders.innerHTML = "";
          for (let i = 0; i < state.n; i++) {
            const wrap = document.createElement("div");
            wrap.className = "field";
            wrap.innerHTML = `
              <div class="label-row">
                <strong>t${subIndex(i)}</strong>
                <span id="tValue${i}">${state.t[i].toFixed(3)}</span>
              </div>
              <input id="tRange${i}" type="range" min="0.04" max="0.96" value="${state.t[i]}" step="0.001" />
            `;
            el.tSliders.appendChild(wrap);
            const input = qs(`tRange${i}`);
            input.addEventListener("input", () => {
              state.t[i] = Number(input.value);
              qs(`tValue${i}`).textContent = state.t[i].toFixed(3);
              state.generation = 0;
              state.history.clear();
              state.lastPeriod = null;
              render();
            });
          }
        } else {
          for (let i = 0; i < state.n; i++) {
            const range = qs(`tRange${i}`);
            const value = qs(`tValue${i}`);
            if (range) range.value = state.t[i];
            if (value) value.textContent = state.t[i].toFixed(3);
          }
        }
      }

      function subIndex(i) {
        const digits = String(i).split("");
        const sub = { "0": "₀", "1": "₁", "2": "₂", "3": "₃", "4": "₄", "5": "₅", "6": "₆", "7": "₇", "8": "₈", "9": "₉" };
        return digits.map(d => sub[d] || d).join("");
      }

      function render() {
        const geom = computeGeometry();
        state.geom = geom;
        el.scene.innerHTML = "";

        const outer = svgEl("polygon");
        outer.setAttribute("points", pointsString(geom.V));
        outer.setAttribute("class", "outer-outline");
        el.scene.appendChild(outer);

        for (const tri of geom.triangles) {
          const poly = svgEl("polygon");
          poly.setAttribute("points", pointsString(tri.points));
          const selected = state.selected === tri.id ? " selected" : "";
          const alive = state.alive.has(tri.id) ? "alive" : "dead";
          poly.setAttribute("class", `cell ${alive} ${tri.kind}${selected}`);
          poly.setAttribute("data-id", tri.id);

          poly.addEventListener("click", () => {
            if (state.alive.has(tri.id)) state.alive.delete(tri.id);
            else state.alive.add(tri.id);
            state.selected = tri.id;
            state.generation = 0;
            state.history.clear();
            state.lastPeriod = null;
            updateHistory(computeGeometry());
            render();
          });

          poly.addEventListener("mousemove", (event) => showTooltip(event, tri, geom));
          poly.addEventListener("mouseleave", hideTooltip);
          poly.addEventListener("mouseenter", () => {
            state.selected = tri.id;
            updateSelectedInfo(geom);
          });

          el.scene.appendChild(poly);
        }

        const inner = svgEl("polygon");
        inner.setAttribute("points", pointsString(geom.P));
        inner.setAttribute("class", "inner-outline");
        el.scene.appendChild(inner);

        for (let i = 0; i < geom.P.length; i++) {
          const p = geom.P[i];
          const dot = svgEl("circle");
          dot.setAttribute("cx", p.x);
          dot.setAttribute("cy", p.y);
          dot.setAttribute("r", 0.018);
          dot.setAttribute("class", "point");
          el.scene.appendChild(dot);
        }

        if (state.showLabels) {
          for (const tri of geom.triangles) {
            const text = svgEl("text");
            text.setAttribute("x", tri.centroid.x);
            text.setAttribute("y", tri.centroid.y);
            text.setAttribute("class", "label");
            text.textContent = tri.id;
            el.scene.appendChild(text);
          }
        }

        updateMetrics(geom);
        updateSelectedInfo(geom);
      }

      function showTooltip(event, tri, geom) {
        const index = geom.triangles.findIndex(t => t.id === tri.id);
        const stats = neighborStats(index, geom);
        const alive = state.alive.has(tri.id) ? "viva" : "muerta";
        el.tooltip.style.display = "block";
        el.tooltip.innerHTML = `
          <strong>${tri.id} · ${tri.label}</strong><br>
          Estado: ${alive}<br>
          Área relativa: ${(tri.normArea * 100).toFixed(2)}%<br>
          Vecinos vivos: ${stats.liveCount}/${stats.degree}<br>
          Presión geométrica: ${(stats.pressure * 100).toFixed(1)}%
        `;

        const box = el.svgWrap.getBoundingClientRect();
        el.tooltip.style.left = `${event.clientX - box.left + 14}px`;
        el.tooltip.style.top = `${event.clientY - box.top + 14}px`;
      }

      function hideTooltip() {
        el.tooltip.style.display = "none";
      }

      function updateMetrics(geom) {
        const aliveTris = geom.triangles.filter(t => state.alive.has(t.id));
        const aliveArea = aliveTris.reduce((s, t) => s + t.area, 0);
        const centralArea = geom.centralPolygonArea;
        const signature = aliveSignature(geom);

        el.nValue.textContent = String(state.n);
        el.cellCount.textContent = String(geom.triangles.length);
        el.aliveCount.textContent = String(aliveTris.length);
        el.aliveArea.textContent = `${(100 * aliveArea / geom.outerArea).toFixed(1)}%`;
        el.centralArea.textContent = `${(100 * centralArea / geom.outerArea).toFixed(1)}%`;
        el.entropy.textContent = entropyOfAliveArea(geom).toFixed(3);
        el.period.textContent = state.geometryDrift && state.ruleMode === "weighted"
          ? "Geometría variable" : state.lastPeriod ? String(state.lastPeriod) : "—";
        el.signature.textContent = signature.length > 38 ? `${signature.slice(0, 38)}…` : signature;
        el.genPill.textContent = String(state.generation);

        renderAreaBars(geom);
      }

      function renderAreaBars(geom) {
        const top = [...geom.triangles]
          .sort((a, b) => b.normArea - a.normArea)
          .slice(0, 8);

        el.areaBars.innerHTML = "";
        for (const tri of top) {
          const row = document.createElement("div");
          row.className = "bar-row";
          const pct = tri.normArea * 100;
          row.innerHTML = `
            <span>${tri.id}</span>
            <div class="bar-shell"><div class="bar-fill" style="width:${Math.min(100, pct * 4).toFixed(1)}%"></div></div>
            <span>${pct.toFixed(1)}%</span>
          `;
          el.areaBars.appendChild(row);
        }
      }

      function updateSelectedInfo(geom) {
        const selected = geom.triangles.find(t => t.id === state.selected);
        if (!selected) {
          el.selectedInfo.innerHTML = "Seleccione un triángulo para ver área, vecinos, presión geométrica y tipo de región.";
          return;
        }

        const index = geom.triangles.findIndex(t => t.id === selected.id);
        const stats = neighborStats(index, geom);
        const neighbors = geom.adjacency[index]
          .map(e => geom.triangles[e.to].id + (state.alive.has(geom.triangles[e.to].id) ? "*" : ""))
          .join(", ") || "sin vecinos";

        el.selectedInfo.innerHTML = `
          <strong>${selected.id} · ${selected.label}</strong><br>
          Tipo: ${selected.kind === "central" ? "triangulación interior" : "triángulo exterior"}<br>
          Estado: ${state.alive.has(selected.id) ? "viva" : "muerta"}<br>
          Área: ${selected.area.toFixed(5)} · relativa ${(selected.normArea * 100).toFixed(2)}%<br>
          Vecinos: ${neighbors}<br>
          Vecinos vivos: ${stats.liveCount}/${stats.degree}<br>
          Presión geométrica: ${(stats.pressure * 100).toFixed(1)}%
        `;
      }

      function exportData() {
        const geom = computeGeometry();
        const payload = {
          title: "Vida geométrica poligonal",
          generation: state.generation,
          n: state.n,
          t: state.t,
          ruleMode: state.ruleMode,
          adjacencyMode: state.adjacencyMode,
          alive: [...state.alive],
          outerArea: geom.outerArea,
          centralPolygonArea: geom.centralPolygonArea,
          triangles: geom.triangles.map((tri, i) => ({
            id: tri.id,
            kind: tri.kind,
            vertices: tri.vlabels,
            area: tri.area,
            normalizedArea: tri.normArea,
            alive: state.alive.has(tri.id),
            neighbors: geom.adjacency[i].map(e => ({
              id: geom.triangles[e.to].id,
              contact: e.kind,
              baseWeight: e.baseWeight
            }))
          }))
        };

        const blob = new Blob([JSON.stringify(payload, null, 2)], { type: "application/json" });
        const url = URL.createObjectURL(blob);
        const a = document.createElement("a");
        a.href = url;
        a.download = `vida-geometrica-n${state.n}-gen${state.generation}.json`;
        document.body.appendChild(a);
        a.click();
        a.remove();
        URL.revokeObjectURL(url);
      }

      function bind() {
        el.nRange.addEventListener("input", () => {
          const oldN = state.n;
          state.n = Number(el.nRange.value);
          if (state.n !== oldN) {
            initDefaultT(state.n);
            state.alive.clear();
            state.generation = 0;
            state.selected = null;
            state.history.clear();
            state.lastPeriod = null;
            updateTSliders();
            seedRandom(0.34);
          }
          render();
        });

        el.speedRange.addEventListener("input", () => {
          state.speed = Number(el.speedRange.value);
          el.speedValue.textContent = `${state.speed} ms`;
          restartTimerIfNeeded();
        });

        el.ruleMode.addEventListener("change", () => {
          state.ruleMode = el.ruleMode.value;
          state.history.clear();
          state.lastPeriod = null;
          render();
        });

        el.adjacencyMode.addEventListener("change", () => {
          state.adjacencyMode = el.adjacencyMode.value;
          state.history.clear();
          state.lastPeriod = null;
          render();
        });

        el.geometryDrift.addEventListener("change", () => {
          state.geometryDrift = el.geometryDrift.checked;
          state.history.clear();
          state.lastPeriod = null;
          render();
        });

        el.showLabels.addEventListener("change", () => {
          state.showLabels = el.showLabels.checked;
          render();
        });

        el.playBtn.addEventListener("click", toggleRun);
        el.stepBtn.addEventListener("click", nextGeneration);
        el.randomSeedBtn.addEventListener("click", () => seedRandom(0.38));
        el.clearBtn.addEventListener("click", clearAlive);
        el.fillBtn.addEventListener("click", fillAlive);
        el.resetBtn.addEventListener("click", resetAll);
        el.symmetricTBtn.addEventListener("click", setSymmetricT);
        el.randomTBtn.addEventListener("click", setRandomT);
        el.exportBtn.addEventListener("click", exportData);
      }

      function collectElements() {
        [
          "runState", "genPill", "nRange", "nValue", "speedRange", "speedValue",
          "ruleMode", "adjacencyMode", "geometryDrift", "showLabels", "playBtn",
          "stepBtn", "randomSeedBtn", "clearBtn", "fillBtn", "resetBtn", "symmetricTBtn",
          "randomTBtn", "exportBtn", "tSliders", "scene", "tooltip", "svgWrap",
          "cellCount", "aliveCount", "aliveArea", "centralArea", "entropy",
          "period", "signature", "areaBars", "selectedInfo"
        ].forEach(id => { el[id] = qs(id); });
      }

      function init() {
        collectElements();
        initDefaultT(state.n);
        bind();
        updateTSliders();
        seedRandom(0.36);
        render();
      }

      init();
    })();
