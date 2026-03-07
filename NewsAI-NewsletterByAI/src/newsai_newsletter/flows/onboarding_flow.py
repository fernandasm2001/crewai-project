import json
import re

from crewai.flow.flow import Flow, listen, start
from pydantic import BaseModel

from ..crews.calendar.crew import CalendarCrew
from ..crews.onboarding.crew import OnboardingCrew


class OnboardingState(BaseModel):
    user_name: str = ""
    user_email: str = ""
    interests: str = ""
    avoid: str = ""
    tone: str = "professional"
    density_level: str = "detailed"
    frequency: str = "weekly"
    scheduled_time: str = ""
    calendar_event_id: str = ""


class OnboardingFlow(Flow[OnboardingState]):
    """
    Phase 1: Conversational onboarding via crew.chat() followed by
    Google Calendar recurring event creation.
    """

    @start()
    def run_interview(self):
        crew = OnboardingCrew().crew()

        print("\n" + "=" * 55)
        print("  Newsletter AI - Onboarding")
        print("=" * 55 + "\n")

        response = crew.chat(
            "Ola! Vou configurar sua newsletter personalizada. Vamos comecar?"
        )
        print(f"\nAssistente: {response}\n")

        while True:
            try:
                user_input = input("Voce: ").strip()
            except (EOFError, KeyboardInterrupt):
                print("\n[Onboarding cancelado pelo usuario]")
                return

            if not user_input:
                continue

            response = crew.chat(user_input)
            print(f"\nAssistente: {response}\n")

            profile = self._extract_profile(response)
            if profile:
                self.state.user_name = profile.get("user_name", "")
                self.state.user_email = profile.get("user_email", "")
                self.state.interests = profile.get("interests", "")
                self.state.avoid = profile.get("avoid", "")
                self.state.tone = profile.get("tone", "professional")
                self.state.density_level = profile.get("density_level", "detailed")
                self.state.frequency = profile.get("frequency", "weekly")
                self.state.scheduled_time = profile.get("scheduled_time", "")
                print("\n[Perfil coletado com sucesso!]\n")
                break

    @listen(run_interview)
    def create_calendar_schedule(self):
        if not self.state.user_email:
            print("[Erro: perfil incompleto, onboarding nao concluido]")
            return

        print("[Criando agenda recorrente no Google Calendar...]\n")

        result = CalendarCrew().crew().kickoff(
            inputs={
                "user_profile": self.state.model_dump(),
                "user_name": self.state.user_name,
                "user_email": self.state.user_email,
                "interests": self.state.interests,
                "avoid": self.state.avoid,
                "tone": self.state.tone,
                "density_level": self.state.density_level,
                "frequency": self.state.frequency,
                "scheduled_time": self.state.scheduled_time,
            }
        )

        self.state.calendar_event_id = result.raw

        print("\n" + "=" * 55)
        print(f"  Onboarding concluido para {self.state.user_name}!")
        print(f"  Frequencia: {self.state.frequency}")
        print(f"  Horario:    {self.state.scheduled_time}")
        print(f"  Email:      {self.state.user_email}")
        print("=" * 55 + "\n")

    def _extract_profile(self, text: str) -> dict | None:
        json_match = re.search(r"```json\s*(.*?)\s*```", text, re.DOTALL)
        if not json_match:
            return None
        try:
            profile = json.loads(json_match.group(1))
            required = {"user_name", "user_email", "interests", "tone", "frequency"}
            if required.issubset(profile.keys()):
                return profile
        except json.JSONDecodeError:
            pass
        return None
