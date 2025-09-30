import asyncio

from telethon import TelegramClient, events


class AdvancedTelegramAuth:

    def __init__(self):
        self.client = None
        
    async def authenticate(self):
        
        api_id = "your_api_id (https://my.telegram.org/auth)"
        api_hash = "your_api_hash (https://my.telegram.org/auth)"
        phone = "your_phone"
        
        self.client = TelegramClient("sessions", int(api_id), api_hash)
        
        await self.client.connect()
        
        if not await self.client.is_user_authorized():
            try:
                code = await self.client.send_code_request(phone)
                print("✅ Код подтверждения отправлен")

                code_input = input("Введите код из Telegram: ").strip()
                
                try:
                    await self.client.sign_in(phone, code_input, phone_code_hash=code.phone_code_hash)
                    print("✅ Вход выполнен успешно")

                except Exception as e:

                    if "two-steps" in str(e).lower():
                        print("🔐 Требуется двухфакторная аутентификация")
                        password = input("Введите пароль 2FA: ").strip()
                        await self.client.sign_in(password=password)
                        print("✅ 2FA пройдена успешно")
                    else:
                        raise e
                    
                except Exception as e:
                    print(e)
                    return

            except Exception as e:
                print(f"❌ Ошибка: {e}")
                return
        
        me = await self.client.get_me()
        print(f"\nАвторизация завершена!")
        print(f"Пользователь: {me.first_name} {me.last_name or ''}")
        print(f"Телефон: {me.phone}")
        print(f"ID: {me.id}")


    async def listen_messages(self):

        @self.client.on(events.NewMessage(incoming=True))
        async def message_handler(event):
            sender = await event.get_sender()
            entity = await self.client.get_entity(sender.id)
            if event.is_private:
                await self.client.send_message(entity, "Здравствуйте! Я автоответчик. Вам скоро ответят.")
                print(f"\nНовое сообщение от {sender.first_name}:")
                print(f"Текст: {event.message.text}")
                print("-" * 50)

        await self.client.run_until_disconnected()

async def main():
    auth = AdvancedTelegramAuth()
    await auth.authenticate()
    await auth.listen_messages()



if __name__ == "__main__":
    asyncio.run(main())
