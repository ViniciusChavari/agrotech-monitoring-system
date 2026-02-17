# Estrutura de dados para o monitoramento de solo (AgroTech 2026)

# Criamos um "Dicionário" para representar a leitura de um sensor
leitura_sensor = {
    "sensor_id": "SENSOR-01",
    "area_ambiente": "Setor Norte - Milho",
    "umidade_solo": 25.5,  # Valor em porcentagem
    "temperatura": 28.0,   # Valor em Celsius
    "data_hora": "2026-02-17 10:00:00"
}

# Exibindo os dados no terminal
print(f"Monitoramento da Área: {leitura_sensor['area_ambiente']}")
print(f"Umidade Atual: {leitura_sensor['umidade_solo']}%")

# Lógica de Alerta que planejamos na Issue #2
if leitura_sensor['umidade_solo'] < 30:
    print("STATUS: [ALERTA VERMELHO] - Necessita Irrigação Imediata!")
else:
    print("STATUS: Solo com umidade adequada.")
