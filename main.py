import os
import time
import random
import mysql.connector
from dotenv import load_dotenv

# 1. Carrega as configurações do arquivo .env
load_dotenv()

# 2. Dicionário de configuração usando variáveis de ambiente
db_config = {
    "host": os.getenv("DB_HOST"),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD"),
    "database": os.getenv("DB_NAME")
}


def simular_sensor(equip_id):
    """Gera dados realistas para ativos de Óleo e Gás"""
    return {
        "equip_id": equip_id,
        "pressao": round(random.uniform(1800, 2200), 2),
        "temp": round(random.uniform(65, 80), 2),
        "vibr": round(random.uniform(0.5, 9.5), 2)
    }


def salvar_no_banco(dados):
    """Persiste as leituras no MySQL Workbench"""
    conn = None
    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor()

        query = """
            INSERT INTO telemetria_sensores 
            (equipamento_id, pressao_psi, temperatura_c, vibracao_mm_s) 
            VALUES (%s, %s, %s, %s)
        """

        cursor.execute(query, (
            dados["equip_id"],
            dados["pressao"],
            dados["temp"],
            dados["vibr"]
        ))

        conn.commit()
        print(f"📊 Sucesso | Pressão: {dados['pressao']} PSI | Vibração: {dados['vibr']} mm/s")

        # Lógica de Manutenção Preditiva (Importante para o perfil de QA)
        if dados["vibr"] > 8.0:
            print(f"⚠️ ALERTA CRÍTICO: Vibração excessiva detectada no Ativo {dados['equip_id']}!")

    except mysql.connector.Error as err:
        print(f"❌ Erro de Conexão: {err}")
    finally:
        if conn and conn.is_connected():
            cursor.close()
            conn.close()


# 3. Loop principal de monitoramento
if __name__ == "__main__":
    print("🚀 PetroSync Iniciado - Monitorando ativos offshore em tempo real...")
    try:
        while True:
            leitura = simular_sensor(1)  # Monitorando a 'BOMBA-CENT-01'
            salvar_no_banco(leitura)
            time.sleep(5)  # Intervalo de 5 segundos entre leituras
    except KeyboardInterrupt:
        print("\n🛑 Monitoramento encerrado pelo usuário.")
