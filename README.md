PetroSync - Real-time Offshore Asset Monitoring
[PT-BR] O PetroSync é um sistema de monitoramento de ativos industriais focado no setor de Óleo e Gás (Bacia de Campos). Ele simula o recebimento de dados de telemetria (pressão, temperatura e vibração) de equipamentos offshore, processa esses dados em tempo real e os armazena de forma segura em um banco de dados MySQL, aplicando lógica de manutenção preditiva.
[EN] PetroSync is an industrial asset monitoring system focused on the Oil & Gas sector (Campos Basin). It simulates real-time telemetry data (pressure, temperature, and vibration) from offshore equipment, processes this information, and securely stores it in a MySQL database, applying predictive maintenance logic.
Tecnologias | Technologies
Python 3.12: Backend & Simulação | Backend & Simulation
MySQL 5.7: Persistência de Dados | Data Persistence
Python-dotenv: Segurança e Variáveis de Ambiente | Security & Environment Variables
MySQL-Connector: Integração Banco-Código | Database-Code Integration
Funcionalidades Principais | Key Features
[PT] Segurança em Primeiro Lugar: Uso de arquivos .env e .gitignore para proteger credenciais de infraestrutura crítica.
[EN] Security First: Implementation of .env and .gitignore files to protect critical infrastructure credentials.
[PT] Manutenção Preditiva: Lógica integrada para detectar anomalias (ex: vibração excessiva > 8.0 mm/s) e disparar alertas preventivos.
[EN] Predictive Maintenance: Built-in logic to detect anomalies (e.g., vibration > 8.0 mm/s) and trigger preventive alerts.
[PT] Histórico de Telemetria: Armazenamento estruturado com timestamps para auditoria e análise de tendências.
[EN] Telemetry History: Structured storage with timestamps for auditing and trend analysis.
Como Rodar | How to Run
[PT] Configurar Banco: Execute o script SQL fornecido no repositório em seu MySQL Workbench.
[EN] Setup Database: Run the provided SQL script in your MySQL Workbench.
[PT] Variáveis de Ambiente: Crie um arquivo .env na raiz com suas credenciais (DB_HOST, DB_USER, DB_PASSWORD).
[EN] Environment Variables: Create a .env file in the root directory with your credentials.
[PT] Instalar Dependências: pip install mysql-connector-python python-dotenv
[EN] Install Dependencies: pip install mysql-connector-python python-dotenv
[PT] Executar: python main.py
[EN] Run: python main.py
Autor | Author
Pedro Henrique Valença Ramos
Macaé, RJ, Brazil | English Instructor & Software Engineering Student
