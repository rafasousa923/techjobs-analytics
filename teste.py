from collector import filtrar_vagas, contar_vagas

vagas = [
    {
        "title": "Python Developer",
        "category": "Software Development"
    },
    {
        "title": "UX Designer",
        "category": "Design"
    },
    {
        "title": "Backend Developer",
        "category": "Software Development"
    },
    {
        "title": "Data Analyst",
        "category": "Data"
    }
]

resultado = filtrar_vagas(vagas, "Software Development")

print(resultado)
print(f"Total: {contar_vagas(resultado)}")

assert contar_vagas(resultado) == 2

assert resultado[0]["title"] == "Python Developer"

assert filtrar_vagas(vagas, "Marketing") == []

print("Todos os testes passaram!")