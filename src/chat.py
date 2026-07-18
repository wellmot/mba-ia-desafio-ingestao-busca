from search import search_prompt

EXIT_COMMANDS = {"sair", "exit", "quit"}


def main():
    try:
        chain = search_prompt()
    except RuntimeError as exc:
        print(f"Não foi possível iniciar o chat. Verifique os erros de inicialização.\n{exc}")
        return

    if not chain:
        print("Não foi possível iniciar o chat. Verifique os erros de inicialização.")
        return

    print("Faça sua pergunta:")

    while True:
        try:
            question = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break

        if not question:
            continue
        if question.lower() in EXIT_COMMANDS:
            break

        try:
            answer = chain(question)
        except Exception as exc:
            print(f"Erro ao processar a pergunta: {exc}")
            continue

        print(f"PERGUNTA: {question}")
        print(f"RESPOSTA: {answer}")


if __name__ == "__main__":
    main()
