import os
from src.storage import load_data, save_data
from src.weather import get_current_temperature, hydration_tip_by_weather

def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

def add_water(volume: int):
    if volume <= 0:
        raise ValueError("O volume deve ser maior que zero.")
    data = load_data()
    data["consumed"] += volume
    save_data(data)
    return data

def set_goal(nova_meta: int):
    if nova_meta <= 0:
        raise ValueError("A meta deve ser maior que zero.")
    data = load_data()
    data["goal"] = nova_meta
    save_data(data)
    return data

# Nova função de Reset que seu colega vai implementar
def reset_progress():
    data = load_data()
    data["consumed"] = 0
    save_data(data)
    return data

# Nova funcionalidade do seu colega: Calcula e salva a meta ideal baseada no peso do usuário
def calcular_meta_ideal(peso_kg: float):
    if peso_kg <= 0:
        raise ValueError("O peso deve ser maior que zero.")
    
    # Regra da OMS: 35ml de água por quilo
    nova_meta = int(peso_kg * 35)
    
    data = load_data()
    data["goal"] = nova_meta
    save_data(data)
    return nova_meta

def exibir_status_banco():
    limpar_tela()
    print("=== Status Atual de Hidratação ===")
    try:
        data = load_data()
        consumido = data["consumed"]
        meta = data["goal"]
        
        porcentagem = (consumido / meta * 100) if meta > 0 else 0
        
        print(f"\n💧 Água consumida hoje: {consumido}ml")
        print(f"🎯 Sua meta diária: {meta}ml")
        print(f"📈 Progresso: {porcentagem:.1f}% do objetivo concluído.")
        
        if consumido >= meta:
            print("\n🎉 Excelente! Você atingiu sua meta diária de hidratação!")
        else:
            print(f"\nFaltam {meta - consumido}ml para você atingir seu objetivo. Beba água!")
    except Exception as e:
        print(f"\n❌ Erro ao buscar dados: {e}")

def menu_principal():
    while True:
        limpar_tela()
        print("=== Hydrate+ ===")
        print("1 - Adicionar água")
        print("2 - Definir meta manualmente")
        print("3 - Ver status")
        print("4 - Ver clima e dica de hidratação")
        print("5 - Zerar consumo diário (Reset)")
        print("6 - Calcular Meta Ideal por Peso (Nova!)")
        print("0 - Sair")
        
        escolha = input("\nEscolha: ")
        
        if escolha == "1":
            limpar_tela()
            print("=== Adicionar Água ===")
            try:
                ml = int(input("Quantos ml de água você bebeu? "))
                add_water(ml)
                print(f"\n✅ Sucesso! {ml}ml registrados com sucesso.")
            except ValueError as e:
                print(f"\n❌ Erro: {e}")
            input("\nPressione Enter para voltar ao menu...")
            
        elif escolha == "2":
            limpar_tela()
            print("=== Definir Meta ===")
            try:
                meta = int(input("Qual sua nova meta diária (em ml)? "))
                set_goal(meta)
                print(f"\n✅ Nova meta de {meta}ml definida com sucesso!")
            except ValueError as e:
                print(f"\n❌ Erro: {e}")
            input("\nPressione Enter para voltar ao menu...")
            
        elif escolha == "3":
            exibir_status_banco()
            input("\nPressione Enter para voltar ao menu...")
            
        elif escolha == "4":
            limpar_tela()
            print("=== Clima e Dica de Hidratação ===")
            try:
                print("Buscando dados de clima em tempo real...")
                temp = get_current_temperature()
                dica = hydration_tip_by_weather(temp)
                print(f"\n🌍 Temperatura atual na sua região: {temp}°C")
                print(f"💡 Dica do Hydrate+: {dica}")
            except Exception as e:
                print(f"\n❌ Não foi possível obter o clima: {e}")
            input("\nPressione Enter para voltar ao menu...")
            
        elif escolha == "5":
            limpar_tela()
            print("=== Zerar Consumo ===")
            confirmar = input("Tem certeza que deseja zerar o consumo de hoje? (s/n): ")
            if confirmar.lower() == 's':
                reset_progress()
                print("\n🔄 Sucesso! O seu consumo diário foi zerado no Supabase.")
            else:
                print("\nOperação cancelada.")
            input("\nPressione Enter para voltar ao menu...")
            
        elif escolha == "6":
            limpar_tela()
            print("=== Calcular Meta Ideal por Peso ===")
            try:
                peso = float(input("Digite o seu peso atual (em kg): "))
                meta_calculada = calcular_meta_ideal(peso)
                print(f"\n🎯 Com base no seu peso, sua meta ideal calculada é: {meta_calculada}ml!")
                print("✅ Nova meta sincronizada e salva com sucesso no Supabase.")
            except ValueError as e:
                print(f"\n❌ Erro: {e}")
            input("\nPressione Enter para voltar ao menu...")
            
        elif escolha == "0":
            print("\nAté logo! Mantenha-se hidratado. 💧")
            break
        else:
            print("\n❌ Opção inválida!")
            input("\nPressione Enter para tentar novamente...")

if __name__ == "__main__":
    menu_principal()