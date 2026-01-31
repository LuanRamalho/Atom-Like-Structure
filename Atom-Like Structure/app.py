import py3Dmol, random

# 1. Configuração da visualização
v = py3Dmol.view(width=400, height=400)

# 2. Adiciona a esfera central vermelha
v.addSphere({
    "center": {"x": 0, "y": 0, "z": 0},
    "radius": 1.2,
    "color": "red"
})

# 3. Adiciona as 80 esferas menores aleatórias
for _ in range(80):
    v.addSphere({
        "center": {k: random.uniform(-4, 4) for k in "xyz"},
        "radius": 0.2,
        "color": "cyan",
        "opacity": 0.5
    })

# 4. Ajustes visuais
v.setBackgroundColor("black")
v.zoomTo()

# 5. COMANDO PARA GERAR O HTML:
# Extrai o conteúdo HTML da visualização
html_content = v._make_html()

# Salva o conteúdo em um arquivo físico .html
with open("modelo_3d.html", "w") as arquivo:
    arquivo.write(html_content)

print("Sucesso! O arquivo 'modelo_3d.html' foi gerado.")