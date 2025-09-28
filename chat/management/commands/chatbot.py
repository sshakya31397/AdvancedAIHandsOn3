from django.core.management.base import BaseCommand
from django.conf import settings
from chatterbot import ChatBot

class Command(BaseCommand):
    help = "Open a terminal chat session with the bot."

    def handle(self, *args, **options):
        bot = ChatBot(**settings.CHATTERBOT)

        self.stdout.write(self.style.WARNING(
            "Type something to begin. Say 'exit', 'quit', or 'bye' to stop."
        ))

        while True:
            try:
                user_input = input("user: ").strip()
                if user_input.lower() in ["exit", "quit", "bye"]:
                    self.stdout.write(self.style.SUCCESS("Goodbye!"))
                    break

                bot_response = bot.get_response(user_input)
                print(f"bot: {bot_response}")

            except (KeyboardInterrupt, EOFError, SystemExit):
                print()
                self.stdout.write(self.style.SUCCESS("Goodbye!"))
                break