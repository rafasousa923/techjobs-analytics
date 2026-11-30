from database import (
    listar_por_categoria,
    listar_empresas,
    contar_por_categoria
)

vagas = listar_por_categoria("Software Development")
empresas = listar_empresas()
categorias = contar_por_categoria()

print(f"Vagas de Software Development: {len(vagas)}")
print(f"Empresas diferentes: {len(empresas)}")
print("\n Vagas por categoria:")

for categoria, total in categorias:
    print(f"{categoria}: {total}")