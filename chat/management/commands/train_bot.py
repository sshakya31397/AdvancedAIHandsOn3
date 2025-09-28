Cleaned version (ASCII only)
from django.core.management.base import BaseCommand
from django.conf import settings
from chatterbot import ChatBot
from chatterbot.trainers import ChatterBotCorpusTrainer, ListTrainer


class Command(BaseCommand):
    help = "Train the ChatterBot using the English corpus and custom conversations."

    def handle(self, *args, **options):
        """
        This command will:
        1. Train the bot using selected built-in English corpora
        2. Train the bot with custom Q&A pairs
        """

        # Initialize ChatBot with settings
        bot = ChatBot(**settings.CHATTERBOT)

        # --- Step 1: Train with built-in corpora ---
        corpus_trainer = ChatterBotCorpusTrainer(bot)
        corpus_trainer.train(
            "chatterbot.corpus.english.greetings",
            "chatterbot.corpus.english.conversations"
        )

        # --- Step 2: Train with custom Q&A ---
        list_trainer = ListTrainer(bot)

        custom_training = [
            # Greetings
            "Hello", "Hi there. How can I help you?",
            "Good morning!", "Good morning! Hope you're having a great day.",
            "Goodbye", "Goodbye! Have a nice day.",

            # AI / Tech
            "What is AI?", "AI stands for Artificial Intelligence. Its about making machines smart.",
            "What is Django?", "Django is a high-level Python web framework used for web development.",
            "What is ChatterBot?", "ChatterBot is a Python library that helps you build chatbots.",
            "What is machine learning?", "Machine learning is a method of teaching computers to learn from data.",

            # Small talk
            "How are you?", "I am doing well, thank you for asking!",
            "You're welcome", "Do you like hats?",
            "What's your name?", "I am your AI assistant built with Django and ChatterBot."
        ]

        list_trainer.train(custom_training)

        self.stdout.write(self.style.SUCCESS("Training completed successfully!"))
        self.stdout.write(self.style.SUCCESS("Bot is ready to chat."))