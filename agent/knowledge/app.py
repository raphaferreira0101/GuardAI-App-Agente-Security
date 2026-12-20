import base64
import hashlib
import hmac
import secrets
import sqlite3


PBKDF2_ITERATIONS = 600_000
MIN_ACCEPTED_ITERATIONS = 100_000
MAX_ACCEPTED_ITERATIONS = PBKDF2_ITERATIONS
SALT_BYTES = 16
HASH_BYTES = 32


def gerar_hash_senha(senha: str) -> str:
    """Gera o valor que deve ser armazenado em usuarios.password_hash."""
    if not isinstance(senha, str) or not senha:
        raise ValueError("A senha deve ser uma string não vazia.")

    salt = secrets.token_bytes(SALT_BYTES)
    digest = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), salt, PBKDF2_ITERATIONS, dklen=HASH_BYTES
    )
    salt_b64 = base64.urlsafe_b64encode(salt).decode("ascii")
    digest_b64 = base64.urlsafe_b64encode(digest).decode("ascii")
    return f"pbkdf2_sha256${PBKDF2_ITERATIONS}${salt_b64}${digest_b64}"


def verificar_senha(senha: str, senha_hash: str) -> bool:
    """Compara a senha em tempo constante com um hash PBKDF2 válido."""
    if not isinstance(senha, str) or not isinstance(senha_hash, str):
        return False

    try:
        algoritmo, iteracoes_texto, salt_b64, digest_b64 = senha_hash.split("$")
        iteracoes = int(iteracoes_texto)
        if (
            algoritmo != "pbkdf2_sha256"
            or not MIN_ACCEPTED_ITERATIONS <= iteracoes <= MAX_ACCEPTED_ITERATIONS
        ):
            return False

        salt = base64.b64decode(salt_b64, altchars=b"-_", validate=True)
        digest_armazenado = base64.b64decode(
            digest_b64, altchars=b"-_", validate=True
        )
        if len(salt) != SALT_BYTES or len(digest_armazenado) != HASH_BYTES:
            return False
    except (ValueError, TypeError):
        return False

    digest_calculado = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), salt, iteracoes, dklen=HASH_BYTES
    )
    return hmac.compare_digest(digest_calculado, digest_armazenado)


def fazer_login(conexao: sqlite3.Connection, usuario: str, senha: str) -> str:
    """Autentica usando conexão fornecida pelo chamador e senha com hash.

    A tabela usuarios deve ter as colunas username e password_hash.
    A conexão permanece aberta; seu ciclo de vida pertence ao chamador.
    """
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return "Acesso Negado."

    cursor = conexao.cursor()
    try:
        cursor.execute(
            "SELECT password_hash FROM usuarios WHERE username = ? LIMIT 1",
            (usuario,),
        )
        resultado = cursor.fetchone()
    finally:
        cursor.close()

    if resultado and verificar_senha(senha, resultado[0]):
        return "Acesso permitido!"
    return "Acesso Negado."
