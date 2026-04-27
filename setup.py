import subprocess
import sys

subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
print("Dependências instaladas! Agora é só executar: python main.py")


if __name__ == "__main__":
    main()
