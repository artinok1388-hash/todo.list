tasks = []

def show_menu():
    print("\n--- To Do List ---")
    print("1. افزودن کار جدید")
    print("2. نمایش همه کارها")
    print("3. تغییر وضعیت کار")
    print("4. حذف کار")
    print("5. خروج")

while True:
    show_menu()
    choice = input("انتخاب کنید: ")

    if choice == "1":
        task = input("نام کار را وارد کنید: ")
        tasks.append({"task": task, "done": False})
        print("✅ کار اضافه شد.")

    elif choice == "2":
        if not tasks:
            print("📭 لیست خالی است.")
        else:
            for i, t in enumerate(tasks, start=1):
                status = "✔️" if t["done"] else "❌"
                print(f"{i}. {t['task']} - {status}")

    elif choice == "3":
        num = int(input("شماره کار را وارد کنید: ")) - 1
        if 0 <= num < len(tasks):
            tasks[num]["done"] = not tasks[num]["done"]
            print("🔄 وضعیت تغییر کرد.")
        else:
            print("شماره نامعتبر ❗")

    elif choice == "4":
        num = int(input("شماره کار برای حذف: ")) - 1
        if 0 <= num < len(tasks):
            removed = tasks.pop(num)
            print(f"🗑️ {removed['task']} حذف شد.")
        else:
            print("شماره نامعتبر ❗")

    elif choice == "5":
        print("👋 خداحافظ")
        break

    else:
        print("❌ انتخاب اشتباه")
