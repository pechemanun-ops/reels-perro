/* Santa: asistente con IA de la tienda. Su modelo corre en el teléfono del cliente; no manda lo que escribe a ningún lado
   (solo si en Configuración del tema se pone la dirección de una IA en internet, y nada más cuando él no sabe). */

const codifica = new TextEncoder();
const guarda = {
  lee() { try { return JSON.parse(sessionStorage.getItem('tp-santa')) || {}; } catch { return {}; } },
  pon(v) { try { sessionStorage.setItem('tp-santa', JSON.stringify(v)); } catch { /* sin almacenamiento sigue igual */ } },
};
const espera = (ms) => new Promise((r) => setTimeout(r, ms));
const quieto = matchMedia('(prefers-reduced-motion: reduce)');
const crea = (tag, clase, texto) => {
  const n = document.createElement(tag);
  if (clase) n.className = clase;
  if (texto) n.textContent = texto;
  return n;
};
const pesos = (centavos) => `$${(centavos / 100).toLocaleString('es-MX', { minimumFractionDigits: centavos % 100 ? 2 : 0, maximumFractionDigits: 2 })}`;

/* ---------- El cerebro: convierte la frase en rasgos y elige el tema más probable ---------- */
class Cerebro {
  constructor(j) {
    Object.assign(this, j);
    this.alto = new Set(j.st);
    const s = atob(j.w);
    this.pesos = new Uint8Array(s.length);
    for (let i = 0; i < s.length; i++) this.pesos[i] = s.charCodeAt(i);
  }

  norma(t) {
    const s = t.toLowerCase().normalize('NFD').replace(/n\u0303/g, '\u0001').replace(/\p{Mn}/gu, '').replace(/\u0001/g, 'ñ')
      .replace(/(.)\1{2,}/g, '$1').replace(/[^a-z0-9ñ$%]+/g, ' ').trim();
    return s.split(/\s+/).filter(Boolean).map((w) => (Object.hasOwn(this.ab, w) ? this.ab[w] : w)).join(' ');
  }

  rasgos(s) {
    const W = s.split(' ').filter(Boolean);
    const f = new Map();
    const suma = (k, v) => {
      let h = 2166136261;
      for (const b of codifica.encode(k)) h = Math.imul(h ^ b, 16777619) >>> 0;
      h = (h ^ (h >>> 15)) >>> 0;
      h = Math.imul(h, 2246822507) >>> 0;
      h = (h ^ (h >>> 13)) >>> 0;
      const i = h % this.dim;
      f.set(i, (f.get(i) || 0) + ((h >>> 24) & 1 ? v : -v));
    };
    for (const w of W) {
      if (this.alto.has(w)) { suma(`w${w}`, 0.4); continue; }
      suma(`w${w}`, 1.4);
      const z = `<${w}>`;
      for (const n of [3, 4, 5]) for (let i = 0; i + n <= z.length; i++) suma(z.slice(i, i + n), n < 5 ? 0.55 : 0.45);
    }
    for (let i = 1; i < W.length; i++) suma(`b${W[i - 1]}_${W[i]}`, this.alto.has(W[i - 1]) && this.alto.has(W[i]) ? 0.45 : 0.9);
    suma(`L${Math.min(W.length, 6)}`, 0.35);
    const n = Math.sqrt([...f.values()].reduce((a, v) => a + v * v, 0)) || 1;
    return [...f].map(([i, v]) => [i, v / n]);
  }

  temas(s) {
    const z = this.b.slice();
    for (const [i, v] of this.rasgos(s)) {
      for (let k = 0; k < z.length; k++) {
        const j = k * this.dim + i;
        const q = this.pesos[j >> 1];
        z[k] += v * this.e * ((j & 1 ? q & 15 : q >> 4) - 8);
      }
    }
    const m = Math.max(...z);
    const e = z.map((x) => Math.exp(x - m));
    const t = e.reduce((a, x) => a + x, 0);
    return e.map((x, k) => [this.k[k], x / t]).sort((a, b) => b[1] - a[1]);
  }

  /* Reglas que mandan sobre el modelo: lo urgente no se deja a la probabilidad */
  regla(s) {
    if (/\b(me quiero (morir|matar)|quiero (morirme|matarme)|suicid\w*|quitarme la vida|no quiero (seguir )?viv\w+|ganas de vivir)\b/.test(s)) return 'triste';
    const pregunta = /\b(puede|puedo|pueden|hace daño|hacen daño|malo|malos|mala|toxic\w+|no debe)\b/.test(s);
    const toxico = /\b(chocolates?|uvas?|pasas?|cebollas?|ajo|veneno|raticida|matarratas|cloro|pastillas?|medicinas?|xilitol|chicles?|pilas?|agujas?|huesos?|esferas?|anticongelante|marihuana|insecticida|moneda|anzuelo)\b/.test(s);
    if (toxico && !pregunta && /\b(comio|comieron|trago|tragaron|lamio|ingirio|mastico|mordio|acaba de (comer|tragar)|robo)\b/.test(s)) return 'emergencia';
    if (/\b(convulsi\w+|ahog\w+|atragant\w+|atropell\w+|envenen\w+|intoxic\w+|desmay\w+|inconsciente|no reacciona|espuma|electrocut\w+)\b|\bno (puede |le entra )?(respira\w*|aire)\b|\bsangr(a|e|ando) (mucho|por)\b|\bvomit\w+ sangre\b/.test(s)) return 'emergencia';
    if (/\b(murio|fallecio|murieron|sacrificar|dormirlo|dormirla)\b/.test(s) && /\b(perr\w+|mascota|peludo|cachorr\w+|el|ella)\b/.test(s)) return 'perdida';
    if (/\bme duelen?\b|\btengo (gripa|gripe|fiebre|tos|calentura|dolor)\b/.test(s)) return 'doctor';
    return null;
  }
}

/* ---------- Santa ---------- */
class TpSanta extends HTMLElement {
  connectedCallback() {
    if (this.listo) return;
    this.listo = true;
    this.d = JSON.parse(this.querySelector('script[type="application/json"]').textContent);
    this.q = (s) => this.querySelector(s);
    this.boton = this.q('.tps-btn');
    this.globo = this.q('.tps-globo');
    this.panel = this.q('.tps-panel');
    this.chat = this.q('.tps-chat');
    this.campo = this.q('.tps-campo');
    this.caras = [...this.querySelectorAll('.tps-cara')];
    this.m = { h: [], ...guarda.lee() };
    this.catalogo = new Map();

    this.boton.addEventListener('click', () => (this.panel.hidden ? this.abrir() : this.cerrar()));
    this.boton.addEventListener('pointerenter', () => this.cargar(), { once: true });
    this.q('.tps-cerrar').addEventListener('click', () => this.cerrar());
    this.q('.tps-fondo').addEventListener('click', () => this.cerrar());
    this.q('.tps-globo__txt').addEventListener('click', () => this.abrir());
    this.q('.tps-globo__x').addEventListener('click', () => { this.globo.hidden = true; this.m.callado = 2; this.guardar(); this.boton.focus(); });
    this.addEventListener('keydown', (e) => { if (e.key === 'Escape' && !this.panel.hidden) this.cerrar(); });
    this.q('.tps-form').addEventListener('submit', (e) => {
      e.preventDefault();
      const t = this.campo.value.trim();
      if (!t) return;
      this.campo.value = '';
      this.pregunta(t);
    });
    this.ponVoz(this.m.voz, false);
    this.q('.tps-voz').addEventListener('click', () => this.ponVoz(!this.m.voz, true));
    this.microfono();
    this.teclado();
    document.addEventListener('shopify:cart:lines-update', (e) => this.alAgregar(e));
    this.hidden = false;
    this.parpadear();
    if (!this.m.callado) setTimeout(() => this.avisar(this.d.aviso), this.d.pagina === 'product' ? 9000 : 5000);
  }

  guardar() { guarda.pon({ ...this.m, h: this.m.h.slice(-10) }); }

  /* ----- cara ----- */
  cara(n) { for (const c of this.caras) c.style.setProperty('--f', n); }

  parpadear() {
    if (quieto.matches) return;
    const uno = async () => {
      if (!this.hablando && !document.hidden) { this.cara(1); await espera(130); if (!this.hablando) this.cara(0); }
      setTimeout(uno, 2400 + Math.random() * 3200);
    };
    setTimeout(uno, 1800);
  }

  /* Mueve la boca con la voz grabada, o con el largo del texto si la voz está apagada */
  async hablar(voz, texto, gesto) {
    const turno = (this.turno = (this.turno || 0) + 1);
    const g = voz && this.c.voz[voz];
    this.hablando = true;
    let sono = false;
    if (g && this.m.voz) {
      const a = this.audio();
      try {
        a.currentTime = g[0];
        await a.play();
        sono = true;
        const inicio = performance.now();
        await new Promise((fin) => {
          const paso = () => {
            if (turno !== this.turno) return fin();
            const t = a.currentTime - g[0];
            if (a.paused || t >= g[1] - g[0] || performance.now() - inicio > (g[1] - g[0]) * 1000 + 4000) return fin();
            if (!quieto.matches) this.cara([0, 2, 3][Number(g[2][Math.max(0, Math.floor(t * 12))] || 0)]);
            requestAnimationFrame(paso);
          };
          paso();
        });
        if (turno === this.turno) a.pause();
      } catch { sono = false; }
    }
    if (!sono && !quieto.matches) {
      const pasos = Math.min(16, Math.max(5, Math.round(texto.length / 7)));
      for (let i = 0; i < pasos && turno === this.turno; i++) { this.cara([2, 3, 2, 0][i % 4]); await espera(105); }
    }
    if (turno !== this.turno) return;
    this.cara(gesto || 0);
    if (gesto) { await espera(1500); if (turno === this.turno) this.cara(0); }
    if (turno === this.turno) this.hablando = false;
  }

  audio() {
    if (!this.a) { this.a = new Audio(this.d.voz); this.a.preload = 'metadata'; }
    return this.a;
  }

  ponVoz(si, porToque) {
    this.m.voz = si ? 1 : 0;
    const b = this.q('.tps-voz');
    b.setAttribute('aria-pressed', String(Boolean(si)));
    b.setAttribute('aria-label', si ? 'Silenciar a Santa' : 'Oír a Santa');
    if (!porToque) return;
    this.guardar();
    if (si && this.ultimo && this.c) this.hablar(this.ultimo.v || 'inicio', this.ultimo.t);
    else if (this.a) { this.turno = (this.turno || 0) + 1; this.a.pause(); this.hablando = false; this.cara(0); }
  }

  /* ----- abrir y cerrar ----- */
  cargar() {
    this.carga ||= fetch(this.d.cerebro).then((r) => { if (!r.ok) throw new Error(r.status); return r.json(); }).then((j) => { this.c = new Cerebro(j); });
    this.carga.catch(() => { this.carga = null; });
    return this.carga;
  }

  async abrir() {
    this.globo.hidden = true;
    this.m.callado ||= 1;
    this.panel.hidden = false;
    this.q('.tps-fondo').hidden = false;
    this.classList.add('tps--abierto');
    this.boton.setAttribute('aria-expanded', 'true');
    this.panel.focus({ preventScroll: true });
    if (this.empezo) return;
    this.empezo = true;
    try { await this.cargar(); } catch {
      this.empezo = false;
      this.chat.append(crea('p', 'tps-msj', 'No pude conectarme. Cierra y vuelve a tocar a Santa, o escríbenos por WhatsApp.'));
      return;
    }
    const antes = this.m.h.splice(0);
    for (const x of antes) this.pinta(x, true);
    this.m.h = antes;
    if (antes.length) { this.bajar(); return; }
    this.responde(this.d.pagina !== 'product' ? 'inicio' : this.d.digital ? 'inicio_digital' : 'inicio_producto');
  }

  cerrar() {
    this.panel.hidden = true;
    this.q('.tps-fondo').hidden = true;
    this.classList.remove('tps--abierto');
    this.boton.setAttribute('aria-expanded', 'false');
    if (this.a) this.a.pause();
    this.boton.focus({ preventScroll: true });
  }

  avisar(t) {
    if (!t || !this.panel.hidden) return;
    this.q('.tps-globo__txt').textContent = t;
    this.globo.hidden = false;
    clearTimeout(this.quita);
    this.quita = setTimeout(() => { this.globo.hidden = true; }, 11000);
  }

  bajar() { this.chat.scrollTo({ top: this.chat.scrollHeight, behavior: quieto.matches ? 'auto' : 'smooth' }); }

  /* ----- datos vivos de la tienda ----- */
  async producto(h) {
    if (!this.lista) {
      this.lista = fetch('/collections/perros-y-mascotas/products.json?limit=100').then((r) => r.json()).then(({ products }) => {
        for (const p of products) {
          const v = p.variants.find((x) => x.available) || p.variants[0];
          this.catalogo.set(p.handle, { h: p.handle, t: p.title, i: p.images[0]?.src, p: Math.round(Number(v.price) * 100), v: v.id, n: p.variants.length, si: p.variants.some((x) => x.available) });
        }
      }).catch(() => {});
    }
    await this.lista;
    if (!this.catalogo.has(h)) {
      try {
        const p = await (await fetch(`/products/${h}.js`)).json();
        const v = p.variants.find((x) => x.available) || p.variants[0];
        this.catalogo.set(h, { h, t: p.title, i: p.featured_image, p: v.price, v: v.id, n: p.variants.length, si: p.available });
      } catch { return null; }
    }
    return this.catalogo.get(h);
  }

  async carrito() { try { return await (await fetch('/cart.js', { headers: { Accept: 'application/json' } })).json(); } catch { return null; } }

  async falta() {
    const c = await this.carrito();
    const suma = c ? c.items.filter((x) => x.requires_shipping).reduce((a, x) => a + x.final_line_price, 0) : 0;
    return { suma, falta: Math.max(0, this.d.gratis * 100 - suma), piezas: c ? c.item_count : 0, total: c ? c.total_price : 0 };
  }

  fechas() {
    if (!window.sumarHabiles) return null;
    const [a, b] = [this.d.min, this.d.max].map((n) => window.sumarHabiles(new Date(), n));
    const f = (d) => d.toLocaleDateString('es-MX', { day: 'numeric', month: 'long' });
    return [a.getMonth() === b.getMonth() ? String(a.getDate()) : f(a), f(b)];
  }

  async llena(t) {
    const d = this.fechas();
    const n = this.m.perro;
    let s = t.replace(/entre el \[d1\] y el \[d2\]/, d ? `entre el ${d[0]} y el ${d[1]}` : `en ${this.d.min} a ${this.d.max} días hábiles`)
      .replace('[dias]', `${this.d.min} a ${this.d.max}`).replace('[envio]', pesos(this.d.envio * 100)).replace('[gratis]', pesos(this.d.gratis * 100)).replace('[expres]', pesos(this.d.expres * 100))
      .replace(/\[perro\]/g, n || 'tu perro').replace(/\[Perro\]/g, n || 'Tu perro');
    if (s.includes('[falta]')) {
      const x = await this.falta();
      s = s.replace('[falta]', x.suma > 0 && x.falta > 0 ? ` Te faltan ${pesos(x.falta)} para el envío gratis.` : '');
    }
    return s;
  }

  /* ----- conversación ----- */
  pinta(x, viejo) {
    this.chat.querySelectorAll('.tps-chips').forEach((n) => n.remove());
    const m = crea('div', x.yo ? 'tps-msj tps-msj--yo' : `tps-msj${x.u ? ' tps-msj--urge' : ''}`);
    m.append(crea('p', '', x.t));
    this.chat.append(m);
    if (x.p?.length) this.tarjetas(x.p);
    if (x.c?.length) {
      const l = crea('div', 'tps-chips');
      for (const [t, a] of x.c) l.append(this.chip(t, a));
      this.chat.append(l);
    }
    if (!viejo) { this.m.h.push(x); this.guardar(); this.bajar(); }
  }

  chip(t, a) {
    const corte = a.indexOf(':');
    const tipo = corte > 0 ? a.slice(0, corte) : '';
    const dato = a.slice(corte + 1);
    if (['wa', 'ir', 'tel'].includes(tipo)) {
      const n = crea('a', tipo === 'ir' ? 'tps-chip' : 'tps-chip tps-chip--lleno', t);
      n.href = tipo === 'tel' ? a : tipo === 'ir' ? dato : `https://wa.me/${this.d.wa}?text=${encodeURIComponent(dato || 'Hola, vengo de la tienda y tengo una duda.')}`;
      if (n.origin !== location.origin && tipo !== 'tel') { n.target = '_blank'; n.rel = 'noopener'; }
      return n;
    }
    const n = crea('button', tipo === 'hacer' ? 'tps-chip tps-chip--lleno' : 'tps-chip', t);
    n.type = 'button';
    n.addEventListener('click', () => {
      if (tipo === 'hacer') { this.hacer(dato); return; }
      this.pinta({ yo: 1, t });
      this.responde(a);
    });
    return n;
  }

  tarjetas(handles) {
    const l = crea('ul', 'tps-prods');
    l.setAttribute('role', 'list');
    this.chat.append(l);
    handles.forEach(async (h) => {
      const li = crea('li', 'tps-prod');
      l.append(li);
      const p = await this.producto(h);
      if (!p) { li.remove(); return; }
      const a = crea('a', 'tps-prod__a');
      a.href = `/products/${h}`;
      if (p.i) {
        const i = crea('img');
        i.src = `${p.i}${p.i.includes('?') ? '&' : '?'}width=360`;
        i.alt = '';
        i.width = 168;
        i.height = 150;
        a.append(i);
      }
      a.append(crea('b', '', p.t));
      li.append(a, crea('span', 'tps-prod__por', this.c.p[h]?.[0] || ''), crea('span', 'tps-prod__pre', pesos(p.p)));
      if (p.si && p.n === 1) {
        const b = crea('button', 'tps-prod__b', 'Agregar');
        b.type = 'button';
        b.setAttribute('aria-label', `Agregar ${p.t} al carrito`);
        b.addEventListener('click', () => this.agrega(p, b));
        li.append(b);
      } else {
        const b = crea('a', 'tps-prod__b', p.si ? 'Ver opciones' : 'Agotado');
        b.href = a.href;
        li.append(b);
      }
      this.bajar();
    });
  }

  async agrega(p, b) {
    b.disabled = true;
    b.textContent = 'Agregando…';
    this.propio = true;
    try {
      const antes = await this.falta();
      const acc = window.Shopify?.actions?.updateCart;
      if (acc) {
        const r = await acc({ lines: [{ merchandiseId: String(p.v), quantity: 1 }] });
        if (r?.userErrors?.length) throw new Error(r.userErrors[0].message);
      } else {
        const r = await fetch('/cart/add.js', { method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify({ items: [{ id: p.v, quantity: 1 }] }) });
        if (!r.ok) throw new Error(r.status);
      }
      b.textContent = 'Agregado';
      const luego = await this.falta();
      this.responde(antes.falta > 0 && luego.falta === 0 && luego.suma > 0 ? 'gratis' : 'listo');
    } catch {
      b.textContent = 'Agregar';
      this.responde('fallo');
    }
    b.disabled = false;
    setTimeout(() => { this.propio = false; b.textContent = 'Agregar'; }, 2500);
  }

  async hacer(que) {
    if (que === 'carrito') {
      this.cerrar();
      if (window.Shopify?.actions?.openCart) window.Shopify.actions.openCart();
      else location.href = '/cart';
    } else if (que === 'descuento') {
      try {
        await fetch(`/discount/${this.d.codigo}?redirect=/cart.js`);
        try { sessionStorage.setItem('tp-primera', '1'); } catch { /* igual se activa */ }
        document.querySelectorAll('tp-primera').forEach((n) => { n.querySelector('[data-activar]')?.setAttribute('hidden', ''); n.querySelector('[data-listo]')?.removeAttribute('hidden'); });
        this.responde('descuento_listo');
      } catch { location.href = `/discount/${this.d.codigo}?redirect=${encodeURIComponent(location.pathname)}`; }
    }
  }

  async responde(clave, extra = {}) {
    if (this.d.digital && ['envio_tiempo', 'envio_navidad', 'envio_reyes', 'envio_costo', 'envio_zona'].includes(clave)) clave = 'envio_digital';
    if (clave === 'envio_reyes' && window.sumarHabiles) {
      const llega = window.sumarHabiles(new Date(), this.d.min);
      if (llega.getMonth() === 0 && llega.getDate() > 6) clave = 'envio_reyes_no';
    }
    let r = this.c.r[clave] || this.c.r.otro;
    if (Array.isArray(r)) { this.vez = (this.vez ?? Math.floor(Math.random() * 9)) + 1; r = r[this.vez % r.length]; }
    r = { ...r, ...extra };
    const pensando = crea('div', 'tps-msj tps-msj--pensando');
    pensando.setAttribute('aria-hidden', 'true');
    pensando.append(crea('i'), crea('i'), crea('i'));
    this.chat.append(pensando);
    this.bajar();
    this.cara(5);
    const [t] = await Promise.all([this.llena(r.t), espera(quieto.matches ? 0 : 420)]);
    pensando.remove();
    this.ultimo = { t, v: r.v };
    this.pinta({ t, p: r.p, c: r.c, u: r.u });
    const gestos = { chiste: 4, juego_santa: 4, gratis: 4, hola: 4, listo: 7, nombre: 7, descuento_listo: 7, duda: 5, otro: 5, gato: 7 };
    this.hablar(r.v, t, gestos[clave]);
  }

  /* Productos que nombró el cliente */
  busca(s) {
    const T = s.split(' ').filter((w) => w.length > 2 && !this.c.alto.has(w)).map((w) => w.replace(/(es|s)$/, ''));
    const P = Object.entries(this.c.p).map(([h, [, claves]]) => {
      const C = claves.split(' ').map((w) => w.replace(/(es|s)$/, ''));
      return [h, T.reduce((a, w) => a + (C.some((c) => c === w || (w.length > 4 && c.startsWith(w.slice(0, 5)))) ? 1 : 0), 0)];
    });
    return P.filter((x) => x[1]).sort((a, b) => b[1] - a[1]).slice(0, 4).map((x) => x[0]);
  }

  async pregunta(texto) {
    this.pinta({ yo: 1, t: texto });
    const s = this.c.norma(texto);
    const urge = this.c.regla(s);
    if (urge) { this.responde(urge); return; }

    const n = /como (se|te) llama/.test(s) ? null : texto.match(/(?:se llama|su nombre es|le (?:puse|pusimos|decimos)|l[oa] llamamos)\s+(\p{L}{2,14})/iu);
    if (n) {
      this.m.perro = n[1][0].toUpperCase() + n[1].slice(1).toLowerCase();
      this.guardar();
      const otro = this.c.temas(this.c.norma(texto.replace(n[0], ''))).find((x) => x[0] !== 'nombre');
      if (!(otro && otro[1] > 0.6 && s.split(' ').length > 6)) { this.responde('nombre'); return; }
    }

    const temas = this.c.temas(s);
    let [tema, p] = temas[0];
    if (tema === 'nombre') { tema = temas[1][0]; p = temas[1][1]; }
    const nombro = this.busca(s);
    const W = new Set(s.split(' '));
    const tiene = (l) => l.some((w) => W.has(w));

    /* "¿De qué trata el guante?": nombró un solo producto y pide que se lo expliquen */
    if (nombro.length === 1 && /\b(que es|de que trata|como (es|funciona|se usa|sirve)|para que sirve|sirve|que tal|explica\w*|descripcion|info\w*|caracteristicas)\b/.test(s)) tema = 'detalle';
    if (['precio', 'detalle', 'talla', 'que_venden', 'otro'].includes(tema) || p < 0.34) {
      if (nombro.length) {
        const uno = nombro.length === 1 && tema === 'detalle';
        this.responde('encontre', uno ? { t: (await this.describe(nombro[0])) || 'Encontré esto.', p: nombro, v: 'detalle' } : { t: tema === 'precio' ? 'Mira, aquí están los precios.' : 'Encontré esto.', v: tema === 'precio' ? 'precio' : 'encontre', p: nombro });
        return;
      }
      if (this.d.producto && ['precio', 'detalle'].includes(tema)) {
        const x = await this.producto(this.d.producto);
        if (x) {
          this.responde('encontre', tema === 'precio' ? { t: `${x.t}: ${pesos(x.p)}.`, v: 'precio', p: [this.d.producto] } : { t: (await this.describe(this.d.producto)) || x.t, v: 'detalle', c: [['¿Cuándo llega?', 'envio_tiempo'], ['Preguntar por WhatsApp', `wa:Hola, tengo una duda sobre: ${x.t}`]] });
          return;
        }
      }
    }
    if (tema === 'otro' || p < 0.3) {
      const nube = await this.nube(texto);
      if (nube) { this.ultimo = { t: nube }; this.pinta({ t: nube }); this.hablar(null, nube); return; }
      if (tema === 'otro' && p > 0.45) { this.responde('otro'); return; }
      const dos = temas.filter((x) => this.c.n[x[0]]).slice(0, 2).map((x) => [this.c.n[x[0]], x[0]]);
      this.responde('duda', { c: [...dos, ['Hablar con una persona', 'humano']] });
      return;
    }
    if (tema === 'envio_zona' && /\b(estados unidos|eeuu|usa|texas|california|chicago|nueva york|miami|houston|colombia|argentina|españa|peru|chile|guatemala|honduras|salvador|venezuela|ecuador|canada|extranjero|internacional\w*)\b/.test(s)) tema = 'envio_fuera';
    if (tema === 'rastreo' && /\b(pdf|descarg\w+|archivo|bajarlo|bajo)\b/.test(s)) tema = 'rastreo_pdf';
    if (tema === 'cajita' && /\b(croquetas?|alimento|comida)\b/.test(s)) tema = 'croquetas';
    if (tema === 'pelo') {
      if (/\bxolo/.test(s)) tema = 'pelo_xolo';
      else if (/\b(ropa|sillon|sofa|cama|lavadora|coche|carro)\b/.test(s)) tema = 'pelo_casa';
      else if (tiene(this.c.largo)) tema = 'pelo_largo';
      else if (tiene(this.c.corto)) tema = 'pelo_corto';
    }
    if (tema === 'barato') {
      const tope = Number(s.match(/\b(\d{2,5})\b/)?.[1] || 0) * 100;
      await this.producto('guante-quita-pelo-para-perros');
      const L = [...this.catalogo.values()].filter((x) => x.si && this.c.p[x.h] && (!tope || x.p <= tope)).sort((a, b) => (tope ? b.p - a.p : a.p - b.p)).slice(0, 4);
      this.responde('barato', L.length ? { p: L.map((x) => x.h) } : { t: 'Con eso no me alcanza para un producto con envío. Pero estos se descargan y no pagan envío.', v: null, p: this.c.r.regalo_hoy.p });
      return;
    }
    if (tema === 'carrito') {
      const x = await this.falta();
      if (x.piezas) { this.responde('carrito', { t: `Llevas ${x.piezas} ${x.piezas === 1 ? 'cosa' : 'cosas'}: ${pesos(x.total)}.[falta]`, v: 'carrito', c: [['Ver mi carrito', 'hacer:carrito'], ['Pagar', 'ir:/checkout']] }); return; }
    }
    this.responde(tema);
  }

  async describe(h) {
    try {
      const p = await (await fetch(`/products/${h}.js`)).json();
      const n = document.createElement('div');
      n.innerHTML = p.description.replace(/<(script|style|img|iframe)[\s\S]*?>/gi, '').replace(/<\/(p|li|h\d)>|<br\s*\/?>/gi, '. ');
      const t = n.textContent.replace(/\s+/g, ' ').replace(/(\s*\.){2,}/g, '.').trim();
      return t.length > 260 ? `${t.slice(0, 260).replace(/\s+\S*$/, '')}…` : t;
    } catch { return ''; }
  }

  /* IA en internet, opcional: solo si hay dirección y solo cuando él no sabe */
  async nube(q) {
    if (!this.d.nube) return '';
    try {
      const alto = new AbortController();
      setTimeout(() => alto.abort(), 9000);
      const r = await fetch(this.d.nube, { method: 'POST', signal: alto.signal, headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ q: q.slice(0, 300) }) });
      return String((await r.json()).respuesta || '').slice(0, 600).trim();
    } catch { return ''; }
  }

  /* ----- detalles ----- */
  async alAgregar(e) {
    const accion = e.action || e.detail?.action;
    if (this.propio || !this.panel.hidden || this.m.callado === 2 || (accion && accion !== 'add')) return;
    await Promise.resolve(e.promise || e.detail?.promise).catch(() => {});
    const x = await this.falta();
    if (x.suma > 0) this.avisar(x.falta > 0 ? `¡Listo! Te faltan ${pesos(x.falta)} para el envío gratis.` : '¡Jo, jo, jo! Ya tienes envío gratis.');
  }

  microfono() {
    const R = window.SpeechRecognition || window.webkitSpeechRecognition;
    const b = this.q('.tps-mic');
    if (!R) { b.remove(); return; }
    b.addEventListener('click', () => {
      if (this.oye) { this.oye.stop(); return; }
      const r = (this.oye = new R());
      r.lang = 'es-MX';
      r.interimResults = true;
      if (this.a) this.a.pause();
      b.classList.add('tps-mic--oye');
      this.campo.placeholder = 'Te escucho…';
      let fin = '';
      r.onresult = (e) => {
        const t = [...e.results].map((x) => x[0].transcript).join(' ');
        this.campo.value = t;
        if (e.results[e.results.length - 1].isFinal) fin = t;
      };
      r.onend = () => {
        this.oye = null;
        b.classList.remove('tps-mic--oye');
        this.campo.placeholder = 'Escribe tu pregunta';
        if (fin) { this.campo.value = ''; this.ponVoz(true, false); this.pregunta(fin); }
      };
      r.onerror = (e) => { if (e.error === 'not-allowed') this.campo.placeholder = 'Activa el micrófono o escribe'; };
      r.start();
    });
  }

  teclado() {
    const v = window.visualViewport;
    if (!v) return;
    const f = () => {
      if (this.panel.hidden || innerWidth > 749) { this.panel.style.removeProperty('--tapa'); return; }
      this.panel.style.setProperty('--tapa', `${Math.max(0, innerHeight - v.height - v.offsetTop)}px`);
      this.panel.style.setProperty('--alto', `${v.height}px`);
    };
    v.addEventListener('resize', f);
    v.addEventListener('scroll', f);
  }
}
if (!customElements.get('tp-santa')) customElements.define('tp-santa', TpSanta);
