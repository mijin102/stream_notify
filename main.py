from db.database import init_db, add_account, list_accounts, delete_account, update_account
from utils.notifications import check_reminders

def main():
    init_db()

    while True:
        print("\n📌 Gestor de cuentas de Streaming")
        print("1. Agregar cuenta")
        print("2. Ver cuentas")
        print("3. Ver recordatorios")
        print("4. Eliminar cuenta")
        print("5. Editar cuenta")
        print("6. Salir")

        choice = input("Selecciona una opción: ")

        if choice == "1":
            service = input("Servicio (Netflix, Disney, etc): ")
            email = input("Correo: ")
            password = input("Contraseña: ")
            start_date = input("Fecha de inicio (YYYY-MM-DD): ")
            add_account(service, email, password, start_date)
            print("✅ Cuenta agregada correctamente")

        elif choice == "2":
            accounts = list_accounts()
            print("\n--- Cuentas registradas ---")
            for acc in accounts:
                print(f"ID: {acc[0]} | {acc[1]} | {acc[2]} | Inicio: {acc[3]} | Fin: {acc[4]}")

        elif choice == "3":
            reminders = check_reminders()
            if reminders:
                print("\n🔔 Recordatorios:")
                for r in reminders:
                    print(r)
            else:
                print("✅ No hay recordatorios pendientes")

        elif choice == "4":
            account_id = input("ID de la cuenta a eliminar: ")
            delete_account(account_id)
            print("🗑️ Cuenta eliminada correctamente")

        elif choice == "5":
            account_id = input("ID de la cuenta a editar: ")
            print("Deja en blanco lo que no quieras cambiar")
            service = input("Nuevo servicio: ")
            email = input("Nuevo correo: ")
            password = input("Nueva contraseña: ")
            start_date = input("Nueva fecha inicio (YYYY-MM-DD): ")
            days = input("Nueva duración en días (ej. 30): ")
            days = int(days) if days else None

            updated = update_account(account_id, service, email, password, start_date, days)
            if updated:
                print("✏️ Cuenta actualizada correctamente")
            else:
                print("❌ No se encontró la cuenta")

        elif choice == "6":
            print("👋 Saliendo...")
            break

        else:
            print("❌ Opción inválida")

if __name__ == "__main__":
    main()
