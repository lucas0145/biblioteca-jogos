import dados

biblioteca = dados.carregar_do_arquivo()

import dados

def cadastrar():
    print("\n" + "="*15 + " NOVO CADASTRO DE Jogo " + "="*15)
    
    # Identificador único (importante para a função de alterar/excluir depois)
    id = input("ID (Ex: 978...): ").strip()

    for jogo in biblioteca: # ou apenas 'biblioteca' se estiver no mesmo escopo
        if jogo['id'] == id:
            print("\n⚠️  ERRO: Já existe um livro cadastrado com este ID!")
            return

    titulo = input("Título: ").strip().lower()
    desenvolvedor = input("Desenvolvedor: ").strip()
    genero = input("Gênero: ").strip()
    distribuidora = input("Distribuidora: ").strip()

    try:
        dataL = int(input("Data de Lançamento: "))
        tempoJ = int(input("Tempo de jogo em horas: "))
    except ValueError:
        print("\n❌ ERRO: Data e Tempo devem ser números inteiros. Cadastro cancelado.")
        return

    novo_jogo = {
        "id": id,
        "titulo": titulo,
        "desenvolvedor": desenvolvedor,
        "genero": genero,
        "data_lancamento": dataL,
        "distribuidora": distribuidora,
        "tempo_jogo": tempoJ
    }

    biblioteca.append(novo_jogo)
    dados.salvar_no_arquivo(biblioteca)
    
    print(f"\n✔ '{titulo}' cadastrado e salvo com sucesso!")

def listar():
    if not biblioteca:
        print("\nAcervo vazio.")
        return
    
    print("\n" + "="*40)
    for j in biblioteca:
        print(f"[{j['id']}] {j['titulo']} - {j['desenvolvedor']}")
    print("="*40)

def pesquisar():
    termo = input("\n🔍 Digite o Título ou ID para busca: ").strip().lower()
    
    # Busca por parte do título ou ID exato
    resultados = [l for l in biblioteca if termo in l['titulo'].lower() or termo == l['id']]
    
    if resultados:
        print(f"\n✅ Foram encontrados {len(resultados)} resultado(s):")
        for r in resultados:
            print("-" * 40)
            print(f"📌 TÍTULO:      {r.get('titulo', 'N/A').upper()}")
            print(f"🆔 ID:        {r.get('id', 'N/A')}")
            print(f"✍️ DESENVOLVEDOR:       {r.get('desenvolvedor', 'N/A')}")
            print(f"🎭 GÊNERO:      {r.get('genero', 'N/A')}")
            print(f"📅 DATA LANÇAMENTO:         {r.get('data_lancamento', 'N/A')}")
            print(f"🏢 distribuidora:     {r.get('distribuidora', 'N/A')}")
            print(f"📄 TEMPO DE JOGO:     {r.get('tempo_jogo', 'N/A')}")
        print("-" * 40)
    else:
        print("\n❌ Nenhum jogo encontrado com esse termo.")

def alterar_livro():
    print("\n--- ALTERAR CADASTRO DE JOGO ---")
    id_busca = input("Digite o ID exato do livro que deseja alterar: ").strip()
    
    jogo_encontrado = None
    for jogo in biblioteca:
        if jogo['id'] == id_busca:
            jogo_encontrado = jogo
            break
    
    if not jogo_encontrado:
        print("❌ Livro não encontrado com este ID.")
        return

    print(f"\nLivro Atual: {jogo_encontrado['titulo']} - {jogo_encontrado['desenvolvedor']}")
    print("O que deseja alterar?")
    print("1. Título")
    print("2. Desenvolvedor")
    print("3. Género")
    print("4. Data de Lançamento")
    print("5. Distribuidora")
    print("6. Tempo de Jogo")
    print("0. Cancelar")

    opcao = input("\nEscolha uma opção (0-6): ")

    if opcao == "0":
        return
    
    campos = {
        "1": "titulo",
        "2": "desenvolvedor",
        "3": "genero",
        "4": "dataL",
        "5": "distribuidora",
        "6": "tempoJ",
    }

    if opcao in campos:
        chave = campos[opcao]
        novo_valor = input(f"Novo valor para {chave}: ").strip()
        
        if opcao in ["4", "6"]:
            try:
                novo_valor = int(novo_valor)
            except ValueError:
                print("❌ Erro: Este campo deve ser um número inteiro. Operação cancelada.")
                return

        jogo_encontrado[chave] = novo_valor
        
        import dados
        dados.salvar_no_arquivo(biblioteca)
        
        print(f"\n✅ {chave.capitalize()} atualizado com sucesso!")
    else:
        print("❌ Opção inválida.")