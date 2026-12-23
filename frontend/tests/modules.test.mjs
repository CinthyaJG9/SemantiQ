import assert from "node:assert/strict"
import { after, before, test } from "node:test"
import { createElement } from "react"
import { renderToStaticMarkup } from "react-dom/server"
import { createServer } from "vite"

let vite

before(async () => {
  vite = await createServer({
    server: { middlewareMode: true, hmr: false, watch: null },
    optimizeDeps: { noDiscovery: true },
  })
})

after(async () => {
  await vite?.close()
})

const screens = {
  Reception: "Cargar propuesta de protocolo",
  Processing: "Resultado del procesamiento",
  Representation: "Representaciones por fragmento",
  Similarity: "Pares de fragmentos comparados",
  Results: "Comparación de fragmentos",
}

for (const [name, heading] of Object.entries(screens)) {
  test(`La pantalla ${name} conserva su contenido y la navegación`, async () => {
    const module = await vite.ssrLoadModule(`/src/modules/${name}.tsx`)
    const html = renderToStaticMarkup(createElement(module[name], { go() {} }))
    assert.ok(html.includes(heading))
    assert.ok(html.includes("Flujo de análisis"))
  })
}
